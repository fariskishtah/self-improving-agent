from config import BLOCKED_PATTERNS


class SafetyViolation(Exception):
    pass


def check_code_safety(code: str) -> None:
    for pattern in BLOCKED_PATTERNS:
        if pattern in code:
            raise SafetyViolation(f"Blocked pattern detected: {pattern}")
