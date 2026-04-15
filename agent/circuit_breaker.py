from config import MAX_ITERATIONS


class CircuitBreakerOpen(Exception):
    pass


class CircuitBreaker:
    def __init__(self, max_iterations: int = MAX_ITERATIONS) -> None:
        self.max_iterations = max_iterations

    def check(self, iteration: int) -> None:
        if iteration >= self.max_iterations:
            raise CircuitBreakerOpen(
                f"Maximum iterations reached: {iteration}/{self.max_iterations}"
            )
