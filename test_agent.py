from google import genai

# Client automatically tumhare terminal ke GEMINI_API_KEY ko read kar lega
client = genai.Client()

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Ek line me batao AI Agent kya hota hai?"
)

print(response.text)