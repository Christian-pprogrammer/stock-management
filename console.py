from rich.console import Console

console = Console()

class Texts:
    @staticmethod
    def title(text):
        return f"[black bold]{text.upper()}[/black bold]"

    @staticmethod
    def error(text):
        return f"[red]{text}[/red]"
    
    @staticmethod
    def info(text):
        return f"[blue]{text}[/blue]"
    
    @staticmethod
    def success(text):
        return f"[green bold]{text}[/green bold]"
    
