from fastapi import FastAPI
from pydantic import BaseModel
import os
import requests

app = FastAPI()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

class Query(BaseModel):
    query: str

@app.post("/chat")
def chat(q: Query):
    if not OPENROUTER_API_KEY:
        return {"answer": "OPENROUTER_API_KEY not set"}

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://autochatbot.online",
        "X-Title": "Auto Sector AI"
    }

    payload = {
        "model": "liquid/lfm-2.5-1.2b-instruct:free",
        "messages": [
            {"role": "system", "content": "You are an automobile expert."},
            {"role": "user", "content": q.query}
        ]
    }

    response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=30
    )

    if response.status_code != 200:
        return {
            "answer": f"OpenRouter error {response.status_code}: {response.text}"
        }

    data = response.json()
    return {"answer": data["choices"][0]["message"]["content"]}

