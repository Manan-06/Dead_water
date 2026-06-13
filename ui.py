import os
import time
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.rule import Rule
from rich.columns import Columns
from state import trust_status

console = Console()

# Basic utilities

def clear():
    """Clear the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def pause(seconds=1.5):
    """Brief pause for dramatic effect."""
    time.sleep(seconds)

def typewrite(text, delay=0.018):
    """Print text one character at a time."""
    import sys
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
    Show a choice menu and get valid input.
    options = [("A", "Explore the study"), ("B", "Talk to Gerald")]
    Returns chosen key as lowercase string.
    """
    valid = {k.lower() for k, _ in options}
    while True:
        console.print("\n [bold yellow]Your choice:[/bold yellow] ", end="")
        choice = input().strip().lower()
        if choice in valid:
            return choice
        console.print(
            f" [red]Invalid. Enter one of: "
            f"{', '.join(v.upper() for v in sorted(valid))}[/red]"
        )

#Hud
def show_hud(state):
    """
    The main status bar shown at the top of every screen.
    Shows turn, meeting countdown, accusations, secured rooms.
    """
    turn = state["turn"]
    max_turns = state["max_turns"]
    next_meeting = state["next_meeting_turn"]
    meeting_in = max(0, next_meeting - turn)
    accusations = state["accusations_remaining"]
    player_meeting = (
        "[green]Ready[/green]"
        if not state["player_meeting_used"]
        else "[dim]Used[/dim]"
    )

    # Warning colour when turns are running low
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

def show_trust_meters(state):
    """
    Display all 6 suspects with their current trust level,
    colour coded and with status label.
    """
    table = Table(
        title="Trust Meter",
        border_style="blue",
        header_style="bold blue",
        show_lines=False
    )
    table.add_column("Suspect", style="white", min_width=22)
    table.add_column("Trust", justify="center", min_width=8)
    table.add_column("Status", min_width=14)
    table.add_column("Available", justify="center", min_width=10)
    
    for sid, suspect in state["suspects"].items():
        trust = suspect["trust"]
        colour, status = trust_status(trust)

        # Trust bar
        filled = trust + 5
        bar = "█" * filled + "░" * (10 - filled)

        available = (
            "[green]Yes[/green]"
            if trust >= -4
            else "[red]No[/red]"
        )

        table.add_row(
            suspect["name"],
            f"[{colour}]{trust:+d}[/{colour}]",
            f"[{colour}]{status}[/{colour}]",
            available
        )

    console.print(table)

#Room display

def show_room(room_id, rooms_data, state):
    """
    Display current room name, description,
    and who is present.
    """
    room = rooms_data[room_id]

    # Find suspects
    suspects_here = [
        s["name"]
        for s in state["suspects"].values()
        if s["location"] == room_id
    ]

    #Build room content
    content = f"[white]{room['description']}[/white]"

    if suspects_here:
        names = ", ".join(suspects_here)
        content += f"\n\n[yellow]Present:[/yellow] [white]{names}[/white]"

    # revisit flag
    if room_id in state["rooms_revisit_flagged"]:
        content += (
            "\n\n[white][ Be sure to keep rechecking for new evidence][/white]"
        )
    
    console.print(Panel(
        content,
        title=f"[dim]{room['name'].upper()} - {room['deck'].upper()} Deck[/dim]",
        border_style='dim'
    ))

# Notebook

def show_notebook(state, clues_data):
    """
    Display all found clues organised by location.
    Free action - no turn cost.
    """
    if not state["clues_found"]:
        console.print(Panel(
            "[dim]No clues found yet.[/dim]",
            title="[cyan]Notebook[/cyan]",
            border_style="cyan"
        ))
        return
    
    #Group clues by room
    by_room = {}
    for clue_id in state["clues_found"]:
        if clue_id not in clues_data:
            continue
        clue = clues_data[clue_id]
        room = clue["room"]
        if room not in by_room:
            by_room[room] = []
        by_room[room].append(clue)

        #Display
        content = ""
    for room, clues in by_room.items():
        content += f"[bold cyan]{room.replace('_', ' ').upper()}[/bold cyan]\n"
        for clue in clues:
            tag = f"[dim]{clue['type']}[/dim]"
            # Mark degraded clues
            if clue_id in state["clues_degraded"]:
                tag += " [yellow][DEGRADED][/yellow]"
            content += f"  • [white]{clue['name']}[/white] {tag}\n"
            content += f"    [dim]{clue['description']}[/dim]\n"
        content += "\n"

    console.print(Panel(
        content.strip(),
        title=f"[cyan]NOTEBOOK — {len(state['clues_found'])} CLUES[/cyan]",
        border_style="cyan"
    ))

#Evidence Board
def show_evidence_board(state):
    """
    Display all manual evidence connections.
    Free action — no turn cost.
    """
    if not state["evidence_connections"]:
        console.print(Panel(
            "[dim]No connections made yet.\n"
            "Use 'Connect Clues' to link evidence.[/dim]",
            title="[magenta]EVIDENCE BOARD[/magenta]",
            border_style="magenta"
        ))
        return
    
    # Group connections by suspect
    by_suspect = {}
    for conn in state["evidence_connections"]:
        clue_a, clue_b, label, suspect = conn
        if suspect not in by_suspect:
            by_suspect[suspect] = []
        by_suspect[suspect].append((clue_a, clue_b, label))

    content = ""
    for suspect_id, connections in by_suspect.items():
        # Get suspect name
        if suspect_id in state["suspects"]:
            name = state["suspects"][suspect_id]["name"]
        else:
            name = suspect_id.upper()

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

#Action menu
def show_action_menu(actions, state):
    """
    Display available actions for this turn.
    Shows how many actions are remaining.
    """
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

#Narrative text

def show_narrative(text, colour="white", typewriter=True):
    """
    Display story text. Uses typewriter effect by default.
    """
    if typewriter:
        console.print(f"  [{colour}]", end="")
        typewrite(text)
        console.print(f"  [/{colour}]", end="")
    else:
        console.print(f"  [{colour}]{text}[/{colour}]")


def show_clue_found(clue):
    """
    Notification panel when a new clue is discovered.
    """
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
    """
    Show a trust change notification.
    """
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

def show_meeting_announcement(meeting_number):
    """Shown when a passenger meeting is triggered."""
    console.print(Panel(
        f"[bold white]PASSENGER MEETING {meeting_number}[/bold white]\n"
        f"[dim]All suspects are assembling in the dining room.\n"
        f"Listen carefully. Watch their reactions.[/dim]",
        border_style="yellow",
        title="[yellow]MEETING CALLED[/yellow]"
    ))
    pause(2)

#Title screen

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