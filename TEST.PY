import os
from dotenv import load_dotenv
from google import genai
 
# Load environment variables from .env file
load_dotenv()
 
# Replace with your actual API key
API_KEY = os.getenv("GEMINI_API_KEY")
 
# Initialize the client
client = genai.Client(api_key=API_KEY)
 
print(f"{'Model Name':<35} | {'Description'}")
print("-" * 100)
 
# Iterate through all available models
for model in client.models.list():
    # Only show models that support content generation
    if "generateContent" in model.supported_actions:
        print(f"{model.name:<35} | {model.description}")