import chromadb
from google import genai

# 1. ChromaDB aur Gemini start karo
chroma = chromadb.Client()
collection = chroma.create_collection(name="college_rules")
gemini = genai.Client()

# 2. Apne documents/rules database me daalo (Chunking + Storing ek saath)
collection.add(
    documents=[
        "Attendance Rule: Exam me baithne ke liye minimum 75% attendance compulsory hai.",
        "Exam Fee Rule: Semester exam ke liye 420 Rs. fee dena hoga aur 5th May tak submit karna hoga.",
        "Library Rule: Ek student ek baar me maximum 3 books 14 din ke liye issue kar sakta hai.",
        "Hostel Rule: Hostel ka gate raat ke 9:00PM par band ho jata hai."
    ],
    ids=["rule1", "rule2", "rule3", "rule4"]
)

# 3. User ke sawal se matching rule dhoondho (Zero Math!)
user_question = "Hostel Ka closing time kya hai??"
results = collection.query(query_texts=[user_question], n_results=1)

# Sabse matching chunk nikalo
matched_rule = results["documents"][0][0]
print("Matched Rule:", matched_rule)

# 4. Gemini ko wo rule dekar final answer lo
response = gemini.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=f"Is rule ke hisaab se jawab do:\nRule: {matched_rule}\nSawal: {user_question}"
)

print("Answer:", response.text)