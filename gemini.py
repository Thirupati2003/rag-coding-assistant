import requests
import dotenv
import os

dotenv.load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")
API_URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"

def ask_gemini(user_query):
    headers = {
        "Content-Type": "application/json",
        "X-goog-api-key": API_KEY,
    }

    data = {
        "contents": [
            {
                "parts": [{"text": user_query}]
            }
        ],
        "generationConfig": {
            "maxOutputTokens": 100, 
            "temperature": 0.5,  
            "topP": 0.8,
            "topK": 40
        }
    }

    response = requests.post(API_URL, headers=headers, json=data)

    if response.status_code == 200:
        result = response.json()
        try:
            return result['candidates'][0]['content']['parts'][0]['text']
        except (KeyError, IndexError):
            return "Could not parse response."
    else:
        return f"Error {response.status_code}: {response.text}"

'''
query = input("Enter your query for Gemini: ")
query += " Answer briefly in atmost 3-4 sentences. Keep the language simple and easy to understand"
answer = ask_gemini(query)
print("\nGemini's Response:\n", answer)
'''
