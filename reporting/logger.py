from rich.console import Console


class AgentLogger:
    def __init__(self):
        self.console = Console()

    def log_iteration(self, n: int, status: str):
        self.console.print(f"[cyan]Iteration {n}[/cyan] - [bold]{status}[/bold]")

    def log_success(self):
        self.console.print("[green]SUCCESS[/green]")

    def log_failure(self, error: str):
        self.console.print(f"[red]FAILURE:[/red] {error}")

    def log_reflection(self, text: str):
        self.console.print(f"[yellow]REFLECTION:[/yellow]\n{text}")
