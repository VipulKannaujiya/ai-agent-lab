import chromadb
from google import genai
from google.genai import types

# --- 1. Real File se Data Load (Ingestion) ---
with open("college_rules.txt", "r", encoding="utf-8") as f:
    # Har line ko alag chunk ke roop me list me daalna
    rules_list = [line.strip() for line in f if line.strip()]

# --- 2. ChromaDB Setup ---
chroma = chromadb.Client()
collection = chroma.create_collection(name="college_rules_file")

# Automatic IDs (rule_0, rule_1, ...) banakar add karna
ids_list = [f"rule_{i}" for i in range(len(rules_list))]
collection.add(documents=rules_list, ids=ids_list)

# --- 3. Student Database & Tools ---
attendance_db = {"101": "82%", "102": "68%", "103": "98%"}
fees_db = {"101": "PAID", "102": "PENDING", "103": "PAID"}

def check_attendance(roll_no: str) -> str:
    """Student ke roll number ke hisaab se attendance percentage batata hai."""
    return attendance_db.get(roll_no, "Roll number nahi mila.")

def check_fees(roll_no: str) -> str:
    """Student ke roll number ke hisaab se fees status (PAID/PENDING) batata hai."""
    return fees_db.get(roll_no, "Fees record nahi mila.")

def search_college_rules(query: str) -> str:
    """College ke rules (attendance, exam fee, library, hostel) dhoondhne ke liye use hota hai."""
    results = collection.query(query_texts=[query], n_results=1)
    return results["documents"][0][0]

# --- 4. Stateful Agent Setup ---
client = genai.Client()
chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        system_instruction="Tum Government Polytechnic Jaunpur ke helpful AI Assistant ho. Short aur clear Hinglish me jawab do.",
        tools=[check_attendance, check_fees, search_college_rules]
    )
)

# --- 5. Interactive Live CLI Chat Loop ---
print("College AI Assistant Ready! (Band karne ke liye 'exit' likhein)\n")

while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit"]:
        print("Assistant: Goodbye!")
        break
    
    response = chat.send_message(user_input)
    print(f"Assistant: {response.text}\n")