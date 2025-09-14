# from rich.table import Table
# from rich.console import Console
# from rich.progress import Progress
# import time

# console = Console()

# table = Table(title="Student info")

# table.add_column("ID")
# table.add_column("Name")
# table.add_column("Age")

# table.add_row("1", "[magenta]Christian[/magenta]", "22")
# table.add_row("2", "[green]Emmy[/green]", "22")
# table.add_row("3", "[red]Joshua[/red]", "33")

# console.print(table)

# with Progress() as progress:
#     task = progress.add_task("[cyan]Installing packages...", total=4)

#     for pkg in ["django", "djangorestframework", "psycopg2", "gunicorn"]:
#         time.sleep(1.5)  # simulate work
#         progress.advance(task)   # move bar forward
#         progress.console.log(f"✅ Installed {pkg}")
        
