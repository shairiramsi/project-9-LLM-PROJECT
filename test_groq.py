import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv(override=True)

api_key = os.getenv("GROQ_API_KEY")
model = os.getenv("GROQ_MODEL")

if not api_key:
    print("ERROR: Groq API key not found.")
    raise SystemExit

print("Groq API key loaded successfully.")
print("Testing Groq connection...")

try:
    groq = ChatGroq(
        api_key=api_key,
        model=model,
        temperature=0.2
    )

    response = groq.invoke("Say: Groq connection successful!")

    print("\nSUCCESS!")
    print(response.content)

except Exception as e:
    print("\nCONNECTION FAILED!")
    print(e)