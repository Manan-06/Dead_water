# ui.py
# All display functions for Dead Water

import os
import time
import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.rule import Rule
from state import trust_status

console = Console()


# ─────────────────────────────────────────────
#  UTILITIES
# ─────────────────────────────────────────────

def clear():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')


def pause(seconds=1.5):
    """Brief pause for dramatic effect."""
    time.sleep(seconds)


def typewrite(text, delay=0.018):
    """Print text one character at a time."""
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def press_enter():
    """Wait for player to press enter."""
    console.print("\n  [dim][ Press ENTER to continue... ][/dim]")
    input()


def get_choice(options):
    """
    Get valid player input from a list of options.
    options = [("A", "label"), ("B", "label")]
    Returns chosen key as lowercase string.
    """
    valid = {k.lower() for k, _ in options}
    while True:
        console.print("\n  [bold yellow]Your choice:[/bold yellow] ", end="")
        choice = input().strip().lower()
        if choice in valid:
            return choice
        console.print(
            f"  [red]Invalid. Enter one of: "
            f"{', '.join(v.upper() for v in sorted(valid))}[/red]"
        )


# ─────────────────────────────────────────────
#  HUD
# ─────────────────────────────────────────────

def show_hud(state):
    """Status bar shown at the top of every screen."""
    turn = state["turn"]
    max_turns = state["max_turns"]
    meeting_in = max(0, state["next_meeting_turn"] - turn)
    accusations = state["accusations_remaining"]
    player_meeting = (
        "[green]Ready[/green]"
        if not state["player_meeting_used"]
        else "[dim]Used[/dim]"
    )

    if turn >= 120:
        turn_colour = "red"
    elif turn >= 90:
        turn_colour = "yellow"
    else:
        turn_colour = "white"

    console.print(Rule(style="cyan"))
    console.print(
        f"  [bold cyan]DEAD WATER[/bold cyan]"
        f"   [dim]Turn[/dim] [{turn_colour}]{turn}[/{turn_colour}]"
        f"[dim]/{max_turns}[/dim]"
        f"   [dim]Meeting in[/dim] [white]{meeting_in}[/white]"
        f"   [dim]Accusations[/dim] [white]{accusations}[/white]"
        f"   [dim]Your meeting[/dim] {player_meeting}"
    )
    console.print(Rule(style="cyan"))


# ─────────────────────────────────────────────
#  TRUST METERS
# ─────────────────────────────────────────────

def show_trust_meters(state):
    """Display all suspects with colour-coded trust levels."""
    table = Table(
        title="TRUST METERS",
        border_style="blue",
        header_style="bold blue",
        show_lines=False
    )
    table.add_column("Suspect",   style="white", min_width=22)
    table.add_column("Trust",     justify="center", min_width=8)
    table.add_column("Status",    min_width=14)
    table.add_column("Available", justify="center", min_width=10)

    for sid, suspect in state["suspects"].items():
        trust = suspect["trust"]
        colour, status = trust_status(trust)
        available = (
            "[green]Yes[/green]"
            if trust > -4
            else "[red]No[/red]"
        )
        table.add_row(
            suspect["name"],
            f"[{colour}]{trust:+d}[/{colour}]",
            f"[{colour}]{status}[/{colour}]",
            available
        )

    console.print(table)


# ─────────────────────────────────────────────
#  ROOM DISPLAY
# ─────────────────────────────────────────────

def show_room(room_id, rooms_data, state):
    """Display current room with description and occupants."""
    room = rooms_data[room_id]

    suspects_here = [
        s["name"]
        for s in state["suspects"].values()
        if s["location"] == room_id
    ]

    content = f"[white]{room['description']}[/white]"

    turn = state["turn"]
    if room["deck"] in ("top", "main") and room_id not in (
        "library", "guest_cabin_1", "guest_cabin_2",
        "dining_room", "main_saloon"
    ):
        if turn < 50:
            content += "\n\n[dim]The storm presses hard against the hull.[/dim]"
        elif turn < 100:
            content += "\n\n[dim]The storm is easing slightly. The hull groans.[/dim]"
        else:
            content += "\n\n[dim]The storm is breaking. Dawn is close.[/dim]"

    if suspects_here:
        names = ", ".join(suspects_here)
        content += f"\n\n[yellow]Present:[/yellow] [white]{names}[/white]"

    if room_id in state["rooms_revisit_flagged"]:
        content += (
            "\n\n[dim][ There may be more to uncover here. ][/dim]"
        )

    console.print(Panel(
        content,
        title=f"[dim]{room['name'].upper()} — {room['deck'].upper()} DECK[/dim]",
        border_style="dim"
    ))


# ─────────────────────────────────────────────
#  NOTEBOOK
# ─────────────────────────────────────────────

def show_notebook(state, clues_data):
    """Display all found clues organised by location."""
    # Filter out auto-generated observation IDs
    real_clues = [
        c for c in state["clues_found"]
        if c in clues_data
    ]

    if not real_clues:
        console.print(Panel(
            "[dim]No clues found yet.[/dim]",
            title="[cyan]NOTEBOOK[/cyan]",
            border_style="cyan"
        ))
        return

    # Group by room
    by_room = {}
    for clue_id in real_clues:
        clue = clues_data[clue_id]
        room = clue["room"]
        if room not in by_room:
            by_room[room] = []
        by_room[room].append((clue_id, clue))

    content = ""
    for room, clues in by_room.items():
        content += (
            f"[bold cyan]{room.replace('_', ' ').upper()}[/bold cyan]\n"
        )
        for clue_id, clue in clues:
            tag = f"[dim]{clue['type']}[/dim]"
            if clue_id in state["clues_degraded"]:
                tag += " [yellow][DEGRADED][/yellow]"
            content += f"  • [white]{clue['name']}[/white] {tag}\n"
            content += f"    [dim]{clue['description']}[/dim]\n"
        content += "\n"

    console.print(Panel(
        content.strip(),
        title=f"[cyan]NOTEBOOK — {len(real_clues)} CLUES[/cyan]",
        border_style="cyan"
    ))


# ─────────────────────────────────────────────
#  EVIDENCE BOARD
# ─────────────────────────────────────────────

def show_evidence_board(state):
    """Display all evidence connections."""
    if not state["evidence_connections"]:
        console.print(Panel(
            "[dim]No connections made yet.\n"
            "Use 'Connect Clues' to link evidence.[/dim]",
            title="[magenta]EVIDENCE BOARD[/magenta]",
            border_style="magenta"
        ))
        return

    by_suspect = {}
    for conn in state["evidence_connections"]:
        clue_a, clue_b, label, suspect = conn
        if suspect not in by_suspect:
            by_suspect[suspect] = []
        by_suspect[suspect].append((clue_a, clue_b, label))

    content = ""
    for suspect_id, connections in by_suspect.items():
        name = (
            state["suspects"][suspect_id]["name"]
            if suspect_id in state["suspects"]
            else suspect_id.upper()
        )
        count = len(connections)
        content += f"[bold white]{name}[/bold white] "
        content += f"[dim]({count} connection"
        content += f"{'s' if count != 1 else ''})[/dim]\n"
        for clue_a, clue_b, label in connections:
            content += f"  [cyan]→[/cyan] [dim]{label}[/dim]\n"
        content += "\n"

    console.print(Panel(
        content.strip(),
        title="[magenta]EVIDENCE BOARD[/magenta]",
        border_style="magenta"
    ))


# ─────────────────────────────────────────────
#  ACTION MENU
# ─────────────────────────────────────────────

def show_action_menu(actions, state):
    """Display available actions for this turn."""
    actions_left = state["actions_remaining"]

    console.print(
        f"\n  [bold yellow]Choose an action[/bold yellow] "
        f"[dim]({actions_left} action"
        f"{'s' if actions_left != 1 else ''} remaining this turn)[/dim]\n"
    )

    for key, label, cost in actions:
        if cost == 0:
            cost_display = "[dim](free)[/dim]"
        elif cost == 99:
            cost_display = "[dim](full turn)[/dim]"
        else:
            cost_display = f"[dim]({cost} action)[/dim]"

        console.print(
            f"  [cyan][{key.upper()}][/cyan]  {label} {cost_display}"
        )


# ─────────────────────────────────────────────
#  NOTIFICATIONS
# ─────────────────────────────────────────────

def show_clue_found(clue):
    """Notification when a new clue is discovered."""
    console.print(Panel(
        f"[green]NEW CLUE FOUND[/green]\n"
        f"[white]{clue['name']}[/white]  "
        f"[dim]{clue['type']} — Tier {clue['tier']}[/dim]\n"
        f"[dim]{clue['description']}[/dim]",
        border_style="green",
        title="[green]NOTEBOOK UPDATED[/green]"
    ))
    pause(1.5)


def show_no_clue():
    """Shown when a room search finds nothing new."""
    console.print(
        "  [dim]You search carefully but find nothing new here.[/dim]"
    )
    pause(1)


def show_trust_change(suspect_name, change, new_value):
    """Show a trust change notification."""
    colour, status = trust_status(new_value)
    direction = "↑" if change > 0 else "↓"
    console.print(
        f"  [dim]{suspect_name} trust {direction} "
        f"[{colour}]{new_value:+d} ({status})[/{colour}][/dim]"
    )
    pause(0.8)


def show_wrong_accusation(suspect_name, accusations_left):
    """Shown when the player makes a wrong accusation."""
    console.print(Panel(
        f"[red]INCORRECT ACCUSATION[/red]\n"
        f"[white]{suspect_name} is not the killer.[/white]\n\n"
        f"[yellow]The killer now knows you are close.[/yellow]\n"
        f"[dim]Accusations remaining: {accusations_left}[/dim]\n"
        f"[dim]You have until the next meeting.[/dim]",
        border_style="red",
        title="[red]⚠ WRONG ACCUSATION[/red]"
    ))
    pause(2)


def show_narrative(text, colour="white", slow=False):
    """Display story text with optional typewriter effect."""
    if slow:
        for line in text.split("\n"):
            if line.strip():
                console.print(f"  [{colour}]{line}[/{colour}]")
                time.sleep(0.04)
            else:
                console.print()
    else:
        console.print(f"  [{colour}]{text}[/{colour}]")


# ─────────────────────────────────────────────
#  TITLE SCREEN
# ─────────────────────────────────────────────

def show_title_screen():
    """The game's opening screen."""
    clear()
    console.print(Panel(
        "\n"
        "[bold cyan]  D E A D   W A T E R[/bold cyan]\n\n"
        "[dim]  A murder mystery aboard The Meridian[/dim]\n\n"
        "[white]  Richard Calloway is dead.[/white]\n"
        "[white]  The storm has sealed the yacht.[/white]\n"
        "[white]  The killer is still aboard.[/white]\n"
        "\n"
        "[dim]  You have 150 turns.[/dim]\n"
        "[dim]  Use them well.[/dim]\n",
        border_style="cyan",
        padding=(1, 4)
    ))
    console.print("\n  [cyan][P][/cyan]  Play")
    console.print("  [cyan][Q][/cyan]  Quit\n")