import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
print(f"Loaded API Key: {api_key}")

try:
    client = genai.Client(api_key=api_key)
    print("Available Models:")
    # We will try both common list methods depending on the SDK version
    if hasattr(client.models, 'list_models'):
        for model in client.models.list_models():
            print(model.name)
    else:
        for model in client.models.list():
            print(model.name)
except Exception as e:
    print(f"Error during API call: {type(e).__name__} - {e}")
