import re
import requests
from config import OLLAMA_BASE_URL, OLLAMA_MODEL


class Planner:
    def __init__(self):
        self.url = f"{OLLAMA_BASE_URL}/api/chat"

    def _clean_code(self, code: str) -> str:
        code = code.strip()
        code = re.sub(r"^\[PYTHON\]\s*", "", code)
        code = re.sub(r"\s*\[/PYTHON\]$", "", code)
        return code.strip()

    def _parse_response(self, text: str) -> dict:
        text = text.strip()

        filename_match = re.search(r"FILENAME:\s*(.+)", text)
        code_match = re.search(r"CODE:\s*(.*)", text, re.DOTALL)

        if filename_match and code_match:
            filename = filename_match.group(1).strip()
            code = self._clean_code(code_match.group(1))
            if not filename.endswith(".py"):
                filename += ".py"
            return {"filename": filename, "code": code}

        py_block = re.search(r"\[PYTHON\](.*?)\[/PYTHON\]", text, re.DOTALL)
        if py_block:
            return {
                "filename": "generated_solution.py",
                "code": self._clean_code(py_block.group(1)),
            }

        plain_def = re.search(r"(def\s+\w+\(.*)", text, re.DOTALL)
        if plain_def:
            return {
                "filename": "generated_solution.py",
                "code": plain_def.group(1).strip(),
            }

        raise ValueError("Model did not return expected format:\n" + text)

    def create_plan(self, goal: str, filename_hint: str = "solution.py", feedback: str = "") -> dict:
        system_prompt = """
You are an AI coding agent.

Return your answer in exactly this format and nothing else:

FILENAME: file.py
CODE:
def example():
    pass

Rules:
- Do not use markdown
- Do not use backticks
- Do not explain anything
- CODE must be raw Python only
""".strip()

        user_prompt = f"""
Goal:
{goal}

Required filename:
{filename_hint}

Previous feedback or test failure:
{feedback if feedback else "None"}
""".strip()

        response = requests.post(
            self.url,
            json={
                "model": OLLAMA_MODEL,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                "stream": False,
            },
            timeout=120,
        )

        response.raise_for_status()
        data = response.json()
        text = data["message"]["content"].strip()
        print("\nMODEL OUTPUT:\n", text[:800], "\n")
        plan = self._parse_response(text)
        plan["filename"] = filename_hint
        return plan
