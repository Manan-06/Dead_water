from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.rule import Rule

console = Console()

# Test 1 — Title panel
console.print(Panel(
    "[bold cyan]DEAD WATER[/bold cyan]\n"
    "[dim]A murder mystery aboard The Meridian[/dim]",
    border_style="cyan",
    padding=(1, 4)
))

# Test 2 — Trust meters table
table = Table(
    title="TRUST METERS",
    border_style="blue",
    header_style="bold blue"
)
table.add_column("Suspect", style="white", min_width=20)
table.add_column("Trust", justify="center", min_width=6)
table.add_column("Status", style="dim", min_width=15)

table.add_row("Gerald Ashworth",  "[yellow] +1 [/yellow]", "Cooperative")
table.add_row("Dante Reyes",      "[white]  0 [/white]",   "Neutral")
table.add_row("Priya Nair",       "[red]   -1 [/red]",     "Guarded")
table.add_row("Nikolai Voss",     "[white]  0 [/white]",   "Neutral")
table.add_row("Martin Holt",      "[white]  0 [/white]",   "Neutral")
table.add_row("Thomas Whitfield", "[yellow] +1 [/yellow]", "Cooperative")

console.print(table)

# Test 3 — HUD bar
console.print(Rule(style="cyan"))
console.print(
    f"  [bold cyan]TURN[/bold cyan] [white]1 / 150[/white]"
    f"   [bold cyan]MEETING IN[/bold cyan] [white]17 turns[/white]"
    f"   [bold cyan]ACCUSATIONS[/bold cyan] [white]2 remaining[/white]"
)
console.print(Rule(style="cyan"))

# Test 4 — Narrative text
console.print(Panel(
    "[white]You are standing in the Upper Deck Corridor.\n"
    "The silver tray is on the sideboard outside Richard's study.\n"
    "The storm presses against the hull.[/white]",
    title="[dim]UPPER DECK CORRIDOR[/dim]",
    border_style="dim"
))

# Test 5 — Action menu
console.print("\n  [bold yellow]What do you do?[/bold yellow]\n")
console.print("  [cyan][A][/cyan]  Enter Richard's Study")
console.print("  [cyan][B][/cyan]  Go to the Dining Room")
console.print("  [cyan][C][/cyan]  Go to the Medical Bay")
console.print("  [cyan][D][/cyan]  Find Marcus Webb\n")