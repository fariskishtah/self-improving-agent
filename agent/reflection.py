import requests
from config import OLLAMA_BASE_URL, OLLAMA_MODEL


class Reflector:
    def __init__(self):
        self.url = f"{OLLAMA_BASE_URL}/api/chat"

    def reflect(self, goal: str, code: str, error: str, similar_failures=None) -> str:
        similar_failures = similar_failures or []

        failure_text = "\n\n".join(
            f"- Past error: {item['error_text']}\n  Context: {item['context']}"
            for item in similar_failures
        ) or "No similar past failures found."

        prompt = f"""
You are debugging Python code.

Goal:
{goal}

Current Code:
{code}

Runtime/Test Error:
{error}

Similar Past Failures:
{failure_text}

Return:
1. Root cause
2. What to change next
Keep it short and practical.
"""

        response = requests.post(
            self.url,
            json={
                "model": OLLAMA_MODEL,
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "stream": False,
            },
            timeout=120,
        )

        response.raise_for_status()
        data = response.json()
        return data["message"]["content"].strip()
