import chromadb
from google import genai
from google.genai import types

# --- PART 1: ChromaDB Knowledge Base Setup ---
chroma = chromadb.Client()
collection = chroma.create_collection(name="college_rules")

collection.add(
    documents=[
        "Attendance Rule: Exam me baithne ke liye minimum 75% attendance compulsory hai.",
        "Exam Fee Rule: Semester exam ke liye 420 Rs. fee dena hoga aur 5th May tak submit karna hoga.",
        "Library Rule: Ek student ek baar me maximum 3 books 14 din ke liye issue kar sakta hai.",
        "Hostel Rule: Hostel ka gate raat ke 9:00 PM par band ho jata hai."
    ],
    ids=["rule1", "rule2", "rule3", "rule4"]
)

# --- PART 2: Student Database ---
attendance_db = {"101": "82%", "102": "68%", "103": "98%"}
fees_db = {"101": "PAID", "102": "PENDING", "103": "PAID"}

# --- PART 3: Sabhi Tools (Database Tools + RAG Tool) ---
def check_attendance(roll_no: str) -> str:
    """Student ke roll number ke hisaab se uski attendance percentage batata hai."""
    return attendance_db.get(roll_no, "Roll number nahi mila.")

def check_fees(roll_no: str) -> str:
    """Student ke roll number ke hisaab se uski fees status (PAID/PENDING) batata hai."""
    return fees_db.get(roll_no, "Fees record nahi mila.")

def search_college_rules(query: str) -> str:
    """College ke rules (attendance, exam fee, library, hostel timing) dhoondhne ke liye use hota hai."""
    results = collection.query(query_texts=[query], n_results=1)
    return results["documents"][0][0]

# --- PART 4: Stateful Agentic RAG Chat ---
client = genai.Client()

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        tools=[check_attendance, check_fees, search_college_rules]
    )
)

# Ek aisa sawal jisme RAG + Tool Calling dono ek saath kaam karein!
response = chat.send_message(
    "Roll number 102 ki attendance aur fees check karo, aur college ke attendance rule ke hisaab se batao ki kya wo exam de sakta hai?"
)

print("College Assistant:\n", response.text)

response2 = chat.send_message(
    "Aur agar is student ko apni pending exam fees jama karni ho toh kitne rupaye aur kis date tak dene honge?"
)

print("College Assistant:\n", response2.text)