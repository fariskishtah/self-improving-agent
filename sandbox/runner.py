import os
import shutil
import subprocess
import sys
from config import EXECUTION_TIMEOUT, SANDBOX_DIR


class RunResult:
    def __init__(self, returncode, stdout, stderr):
        self.returncode = returncode
        self.stdout = stdout
        self.stderr = stderr


def run_python_file(filename: str) -> RunResult:
    try:
        result = subprocess.run(
            [sys.executable, filename],
            cwd=SANDBOX_DIR,
            capture_output=True,
            text=True,
            timeout=EXECUTION_TIMEOUT,
        )
        return RunResult(result.returncode, result.stdout, result.stderr)
    except subprocess.TimeoutExpired:
        return RunResult(-1, "", "Execution timed out")


def run_pytest_for_task(task_path: str, solution_filename: str) -> RunResult:
    os.makedirs(SANDBOX_DIR, exist_ok=True)

    test_files = [
        f for f in os.listdir(task_path)
        if f.startswith("test_") and f.endswith(".py")
    ]

    if not test_files:
        return RunResult(-1, "", f"No test file found in task path: {task_path}")

    for test_file in test_files:
        src = os.path.join(task_path, test_file)
        dst = os.path.join(SANDBOX_DIR, test_file)
        shutil.copyfile(src, dst)

    try:
        result = subprocess.run(
            [sys.executable, "-m", "pytest", "-q", *test_files],
            cwd=SANDBOX_DIR,
            capture_output=True,
            text=True,
            timeout=EXECUTION_TIMEOUT,
        )
        return RunResult(result.returncode, result.stdout, result.stderr)
    except subprocess.TimeoutExpired:
        return RunResult(-1, "", "Pytest execution timed out")
