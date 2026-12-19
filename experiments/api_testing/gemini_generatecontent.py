
import os
import sys
import requests
from dotenv import load_dotenv

load_dotenv()

key = os.getenv("GEMINI_API_KEY")

if not key:
    sys.exit("No API key found. Check your .env file.")

model = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

try:
    reply = requests.post(
        url,
        headers={"x-goog-api-key": key},
        json={
            "contents": [
                {
                    "parts": [
                        {
                            "text": "Explain what an API is to a college student in two sentences."
                        }
                    ]
                }
            ]
        },
        timeout=30,
    )

    print("Status:", reply.status_code)

    if reply.status_code != 200:
        sys.exit(f"API request failed (HTTP {reply.status_code}). Check your key/model configuration.")

    data = reply.json()
    answer = data["candidates"][0]["content"]["parts"][0]["text"]

    print("\nGemini Response:")
    print(answer)

except requests.exceptions.Timeout:
    sys.exit("Request timed out. Please try again.")

except requests.exceptions.RequestException:
    sys.exit("Connection error. Check your network/API configuration.")
