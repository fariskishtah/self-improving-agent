import pytest
from memory.safety_checker import check_code_safety, SafetyViolation


def test_blocks_eval():
    with pytest.raises(SafetyViolation):
        check_code_safety("eval('2+2')")


def test_blocks_os_system():
    with pytest.raises(SafetyViolation):
        check_code_safety("import os\nos.system('ls')")
