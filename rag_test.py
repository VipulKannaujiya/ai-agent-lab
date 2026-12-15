from google import genai

client = genai.Client()

# Ek sentence ko vector numbers me convert kar rahe hain
result = client.models.embed_content(
    model="gemini-embedding-001",
    contents="Semester Exam ke liye 420Rs. ka fee dena hoga aur 5th May tak submit karna hoga."
)

# Embedding values (numbers ki list) nikalna
vector = result.embeddings[0].values

print("Total numbers (Dimensions):", len(vector))
print("Shuru ke 5 numbers:", vector[:5])