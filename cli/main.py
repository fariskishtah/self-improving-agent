import click
from agent.orchestrator import Agent
from persistence.state_manager import StateManager


@click.group()
def cli():
    pass


@cli.command()
@click.option("--task", required=True, help="Path to the task folder")
def run(task):
    agent = Agent()
    result = agent.run_task(task)
    print(result)


@cli.command()
@click.option("--task", required=True, help="Path to the task folder")
@click.option("--session-id", required=True, type=int)
def resume(task, session_id):
    agent = Agent()
    result = agent.resume_task(task, session_id)
    print(result)


@cli.command()
@click.option("--session-id", required=False, type=int)
def report(session_id):
    state_manager = StateManager()

    if session_id is not None:
        session = state_manager.load_state(session_id)
        if not session:
            print("Session not found")
            return
        print(session)
        return

    sessions = state_manager.list_sessions()
    for session in sessions:
        print(session)


if __name__ == "__main__":
    cli()
