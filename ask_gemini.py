
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")

if not key:
    sys.exit("No API key found. Check your .env file.")

reply = requests.post(
    "https://generativelanguage.googleapis.com/v1beta/interactions",
    headers={
        "x-goog-api-key": key,
        "Content-Type": "application/json"
    },
    json={
        "model": os.getenv("GEMINI_MODEL", "gemini-3.8-flash"),
        "input": "Explain what an API is to a college student in two sentences.",
        "store": False
    },
    timeout=30
)

print("Status:", reply.status_code)

if reply.status_code != 200:
    sys.exit(reply.text)

data = reply.json()

for step in data.get("steps", []):
    if step.get("type") == "model_output":
        for item in step.get("content", []):
            if item.get("type") == "text":
                print(item.get("text"))
