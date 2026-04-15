import pytest
from agent.circuit_breaker import CircuitBreaker, CircuitBreakerOpen


def test_circuit_breaker_raises():
    cb = CircuitBreaker(max_iterations=2)
    with pytest.raises(CircuitBreakerOpen):
        cb.check(2)
