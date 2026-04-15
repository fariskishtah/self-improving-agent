import os

from agent.planner import Planner
from agent.executor import Executor
from agent.reflection import Reflector
from agent.circuit_breaker import CircuitBreaker, CircuitBreakerOpen
from sandbox.runner import run_pytest_for_task
from memory.safety_checker import check_code_safety, SafetyViolation
from memory.failure_memory import FailureMemory
from memory.success_memory import SuccessMemory
from persistence.state_manager import StateManager
from reporting.logger import AgentLogger


class Agent:
    def __init__(self):
        self.planner = Planner()
        self.executor = Executor()
        self.reflector = Reflector()
        self.circuit_breaker = CircuitBreaker()
        self.failure_memory = FailureMemory()
        self.success_memory = SuccessMemory()
        self.state_manager = StateManager()
        self.logger = AgentLogger()

    def run_task(self, task_path: str):
        goal_file = os.path.join(task_path, "goal.txt")
        if not os.path.exists(goal_file):
            raise FileNotFoundError(f"Missing goal.txt in {task_path}")

        with open(goal_file, "r", encoding="utf-8") as f:
            goal = f.read().strip()

        task_name = os.path.basename(os.path.normpath(task_path))
        filename = f"{task_name}.py"

        session_id = self.state_manager.create_session(goal)
        feedback = ""

        for iteration in range(1, 1000):
            try:
                self.circuit_breaker.check(iteration - 1)
                self.logger.log_iteration(iteration, "planning")

                plan = self.planner.create_plan(
                    goal,
                    filename_hint=filename,
                    feedback=feedback,
                )
                code = plan["code"]

                check_code_safety(code)

                self.state_manager.save_state(
                    session_id=session_id,
                    goal=goal,
                    current_file_content=code,
                    iteration_number=iteration,
                    status="generated",
                    filename=filename,
                )

                self.executor.write_code(filename, code)
                result = run_pytest_for_task(task_path, filename)

                if result.returncode == 0:
                    self.success_memory.store(goal, code, iteration)
                    self.state_manager.save_state(
                        session_id=session_id,
                        goal=goal,
                        current_file_content=code,
                        iteration_number=iteration,
                        status="success",
                        filename=filename,
                    )
                    self.logger.log_success()
                    return {
                        "session_id": session_id,
                        "status": "success",
                        "filename": filename,
                        "stdout": result.stdout,
                        "stderr": result.stderr,
                    }

                error_text = ((result.stdout or "") + "\n" + (result.stderr or "")).strip()
                if not error_text:
                    error_text = "Unknown test failure"

                self.logger.log_failure(error_text)

                similar_failures = self.failure_memory.retrieve(error_text)
                reflection = self.reflector.reflect(goal, code, error_text, similar_failures)
                self.logger.log_reflection(reflection)

                self.failure_memory.store(
                    error_text=error_text,
                    context=f"Goal: {goal}\nCode:\n{code}\nReflection:\n{reflection}",
                )

                feedback = f"""The previous solution failed the tests.

Test output:
{error_text}

Reflection:
{reflection}

Please fix the code and return a full corrected solution.
"""

                self.state_manager.save_state(
                    session_id=session_id,
                    goal=goal,
                    current_file_content=code,
                    iteration_number=iteration,
                    status="failed_iteration",
                    filename=filename,
                )

            except SafetyViolation as e:
                self.state_manager.save_state(
                    session_id=session_id,
                    goal=goal,
                    current_file_content="",
                    iteration_number=iteration,
                    status="blocked_by_safety",
                    filename=filename,
                )
                return {
                    "session_id": session_id,
                    "status": "blocked_by_safety",
                    "error": str(e),
                }

            except CircuitBreakerOpen as e:
                self.state_manager.save_state(
                    session_id=session_id,
                    goal=goal,
                    current_file_content="",
                    iteration_number=iteration - 1,
                    status="max_iterations_reached",
                    filename=filename,
                )
                return {
                    "session_id": session_id,
                    "status": "max_iterations_reached",
                    "error": str(e),
                }

        return {
            "session_id": session_id,
            "status": "failed",
            "error": "Unexpected loop termination",
        }
