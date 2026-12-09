from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

text = "Hi my name is Ed and I like banoffee pie"

response = client.models.count_tokens(model="gemini-3.5-flash-lite", contents=text)

print("Token count:", response.total_tokens)


