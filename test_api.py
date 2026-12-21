import os
from dotenv import load_dotenv
from google import genai

load_dotenv(override=True)
api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

try:
    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Föreslå en bra karaokelåt för en nybörjare och motivera kort på svenska.",
    )
    print(response.text)
except Exception as e:
    print("FEL:", type(e).__name__, e)