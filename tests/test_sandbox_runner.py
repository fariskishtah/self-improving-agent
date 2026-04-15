from agent.executor import Executor
from sandbox.runner import run_python_file


def test_run_python_file():
    executor = Executor()
    executor.write_code("smoke_test.py", "print('ok')")
    result = run_python_file("smoke_test.py")
    assert result.returncode == 0
    assert "ok" in result.stdout
