import os
from config import SANDBOX_DIR


class Executor:
    def __init__(self):
        os.makedirs(SANDBOX_DIR, exist_ok=True)

    def write_code(self, filename: str, code: str) -> str:
        file_path = os.path.join(SANDBOX_DIR, filename)

        with open(file_path, "w") as f:
            f.write(code)

        return file_path
