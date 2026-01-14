import os
from dotenv import load_dotenv

load_dotenv()

# List Gemini models
print("=== Available Gemini Models ===")
try:
    from google import genai
    client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))
    models = client.models.list()
    for model in models:
        if "generate" in str(model.supported_generation_methods):
            print(f"  {model.id}")
except Exception as e:
    print(f"Error listing Gemini models: {e}")

# List Groq models
print("\n=== Available Groq Models ===")
try:
    from groq import Groq
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    models = client.models.list()
    for model in models.data:
        print(f"  {model.id}")
except Exception as e:
    print(f"Error listing Groq models: {e}")
