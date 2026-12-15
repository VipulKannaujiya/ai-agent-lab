import math

from google import genai

client = genai.Client()

# Step 1: Hamara Knowledge Base (Chunks)
chunks = [
    "Attendance Rule: Exam me baithne ke liye minimum 75% attendance compulsory hai.",
    "Exam Fee Rule: Semester exam ke liye 420 Rs. fee dena hoga aur 5th May tak submit karna hoga.",
    "Library Rule: Ek student ek baar me maximum 3 books 14 din ke liye issue kar sakta hai.",
    "Hostel Rule: Hostel gate raat 9:00 PM par band ho jata hai."
]

# Helper Function: Text ko Vector me badalne ke liye
def get_embedding(text: str) -> list[float]:
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )
    return result.embeddings[0].values

# Helper Function: Do vectors ke beech similarity (0 se 1) nikalne ke liye
def cosine_similarity(v1: list[float], v2: list[float]) -> float:
    dot_product = sum(a * b for a, b in zip(v1, v2))
    norm1 = math.sqrt(sum(a * a for a in v1))
    norm2 = math.sqrt(sum(b * b for b in v2))
    return dot_product / (norm1 * norm2)

# Step 2: Sabhi chunks ke embeddings pehle se bana kar store karo
print("Knowledge base index ho raha hai...")
chunk_embeddings = [get_embedding(chunk) for chunk in chunks]

# Step 3: User ka sawal aur Semantic Search
user_question = "Exam form bharne ki last date aur fees kitni hai? aur mujhe hostel kab tak milega?"
question_embedding = get_embedding(user_question)

# Har chunk ka similarity score calculate karo
scores = [cosine_similarity(question_embedding, emb) for emb in chunk_embeddings]

# Sabse high score wale chunk ka index nikalo
best_index = scores.index(max(scores))
best_chunk = chunks[best_index] 

print(f"\nMatched Rule (Score {scores[best_index]:.2f}): {best_chunk}\n")

# Step 4: Context ke saath Gemini se Final Answer generate karo
prompt = f"""
Neeche diye gaye Context ke basis par user ke sawal ka seedha jawab do.
Agar jawab Context me nahi hai, toh bolo ki 'Mujhe iski jaankari nahi hai.'

Context: {best_chunk}
Question: {user_question}
"""

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print("AI Agent Answer:", response.text)
