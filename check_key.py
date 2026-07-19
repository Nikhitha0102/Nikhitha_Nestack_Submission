from dotenv import load_dotenv
import os

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

if key:
    print("Loaded:", key[:15] + "...")
else:
    print("No key found")