from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.rule import Rule

console=Console()

#Title panel
console.print(Panel(
    "[bold cyan]DEAD WATER[/bold cyan]\n"
    "[dim]A murder mystery abroad the Meridian[/dim]",
    border_style="cyan",
    padding=(1,4)
))

#Trust meters table
table=Table(
    title="Trust Meters",
    border_style="blue",
    header_style="bold blue"
)
table.add_column("Suspect", style="white", min_width=20)
table.add_column("Trust", justify="center", min_width=6)
table.add_column("Status", style="dim", min_width=15)

table.add_row("Gerald Ashworth",  "[white] 0 [/white]", "Neutral")
table.add_row("Dante Reyes",      "[white] 0 [/white]", "Neutral")
table.add_row("Priya Nair",       "[white] 0 [/white]", "Neutral")
table.add_row("Nikolai Voss",     "[white] 0 [/white]", "Neutral")
table.add_row("Martin Holt",      "[white] 0 [/white]", "Neutral")
table.add_row("Thomas Whitfield", "[white] 0 [/white]", "Neutral")

console.print(table)

#HUD bar
console.print(Rule(style="cyan"))
console.print(
    f"  [bold cyan]Turn:[/bold cyan] [white]1 / 150[/white]"
    f"  [bold cyan]All table meet in:[/bold cyan] [white]13 turns[/white]"
    f"  [bold cyan]Accusations Remaining:[/bold cyan] [white]2[/white]"
)
console.print(Rule(style="cyan"))

