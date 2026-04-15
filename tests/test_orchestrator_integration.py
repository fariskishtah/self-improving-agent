from agent.orchestrator import Agent


def test_agent_runs_bubble_sort_task(monkeypatch):
    agent = Agent()

    def fake_create_plan(goal, filename_hint="solution.py", feedback=""):
        return {
            "filename": "bubble_sort.py",
            "code": (
                "def bubble_sort(arr):\n"
                "    arr = arr[:]\n"
                "    n = len(arr)\n"
                "    for i in range(n):\n"
                "        for j in range(0, n - i - 1):\n"
                "            if arr[j] > arr[j + 1]:\n"
                "                arr[j], arr[j + 1] = arr[j + 1], arr[j]\n"
                "    return arr\n"
            ),
        }

    def fake_reflect(goal, code, error, similar_failures=None):
        return "Mock reflection"

    monkeypatch.setattr(agent.planner, "create_plan", fake_create_plan)
    monkeypatch.setattr(agent.reflector, "reflect", fake_reflect)

    result = agent.run_task("tasks/bubble_sort")
    assert result["status"] == "success"
    assert result["filename"] == "bubble_sort.py"
    assert "passed" in result["stdout"].lower()
