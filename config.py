import os
from dotenv import load_dotenv

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3")
MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", 10))
EXECUTION_TIMEOUT = int(os.getenv("EXECUTION_TIMEOUT", 30))
SANDBOX_DIR = os.getenv("SANDBOX_DIR", "./sandbox_workspace")
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

ALLOWED_EXTENSIONS = {".py"}
BLOCKED_PATTERNS = [
    "os.system",
    "subprocess.Popen",
    "__import__('os')",
    '__import__("os")',
    "eval(",
    "exec(",
]