"""# test_gemini.py
import os
from dotenv import load_dotenv
from google import genai

# 1️⃣ Load environment variables
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
if not api_key:
    raise ValueError("GOOGLE_API_KEY not found! Check your .env file.")

print("✅ API key loaded successfully")

# 2️⃣ Create Gemini client
client = genai.Client(api_key=api_key)

# 3️⃣ List available models
print("\n🔹 Available models:")
models = client.models.list()
for m in models:
    print(f"- {m.name}")

# 4️⃣ Pick a valid model (from the list above)
model_name = "models/gemini-2.5-flash"  # Example
prompt = "Reply with exactly: Gemini API is working"

# 5️⃣ Generate text using the new API
response = client.chats.create(
    model=model_name,
    messages=[{"author": "user", "content": prompt}]
)

print("\n🔹 Model Response:")
print(response.choices[0].content)
"""
