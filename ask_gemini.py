
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

if not key:
    sys.exit("No key found. Add GEMINI_API_KEY to the .env file.")

reply = requests.post(
    "https://generativelanguage.googleapis.com/v1beta/interactions",
    headers={"x-goog-api-key": key},
    json={
        "model": os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite"),
        "input": "Explain what an API is to a college student in two sentences.",
        "store": False,
    },
    timeout=90,
)

print("Status:", reply.status_code)

if reply.status_code != 200:
    sys.exit(f"API request failed (HTTP {reply.status_code}). Check your key/model configuration.")

for step in reply.json()["steps"]:
    if step["type"] == "model_output":
        for item in step["content"]:
            if item["type"] == "text":
                print(item["text"])
