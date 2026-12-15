student = {
    "101" : "82%",
    "102" : "68%",
    "103" : "98%"
}

marks = {
    "101" : "8.4SGPA",
    "102" : "6.9SGPA",
    "103" : "9.2SGPA"
}

fees = {
    "101" : "PAID",
    "102" : "PENDING",
    "103" : "PAID"
}

def check_result(roll_no : str) -> str:
    """Students ke roll number ke hisaab se uske marks batata hai."""
    return marks.get(roll_no, "Apka Roll Number database me nahi hai.")

def check_attendance(roll_no : str) -> str:
    """Student ke roll number ke hisaab me uske attendence percentage batata hai."""
    return student.get(roll_no, "Roll Number Database me nahi mila.")

def check_fees(roll_no : str) -> str:
    """Students ke roll number ke hisaab se unke fees ka status batata hai."""
    return fees.get(roll_no, "Roll Number Database me nahi mila.")



from google import genai
from google.genai import types

client = genai.Client()

chat = client.chats.create(
    model="gemini-3.5-flash-lite",
    config=types.GenerateContentConfig(
        tools=[check_attendance, check_result, check_fees]
    )
)

response = chat.send_message(
    "Roll number 102 ki attendance, result aur fee teeno check karke batao?"
)
print(response.text)

# Ab bina roll number dobara bataye follow-up sawal puchh kar memory test karo:
response2 = chat.send_message(
    "Aur iska roll number kya tha? Kya ye exam ke liye eligible hai?"
)
print("\nFollow-up:", response2.text)

print(response.text)