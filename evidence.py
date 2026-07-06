# evidence.py
# Evidence board connections and accusation system

from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table
from state import count_suspect_connections, add_clue
from ui import press_enter, get_choice, clear, show_hud, pause

console = Console()

# ─────────────────────────────────────────────
#  CONTRADICTION PAIRS
#  Clue combinations that catch lies
# ─────────────────────────────────────────────

CONTRADICTION_PAIRS = [
    # (clue_a, clue_b, description, suspect_id)
    (
        "crew_observations",
        "stern_tissue",
        "Marcus saw Priya on the upper deck at 18:45 — "
        "contradicts her alibi of being in her cabin all evening.",
        "priya"
    ),
    (
        "router_log",
        "cigarette_end",
        "Burner phone on upper deck corridor at 18:43 — "
        "Dante was watching from the sky lounge. "
        "Contradicts his claim of being in his cabin all evening.",
        "dante"
    ),
    (
        "dante_carry_case",
        "router_log",
        "Foam compartment sized for a vial + burner phone at scene — "
        "Dante transported and monitored the poison delivery.",
        "dante"
    ),
    (
        "gerald_phone",
        "gerald_note",
        "Anonymous warning message + dinner confrontation plan — "
        "Gerald knew the murder was coming and said nothing.",
        "gerald"
    ),
    (
        "dinner_seating",
        "medical_report",
        "Richard ate nothing and drank only water at dinner — "
        "symptoms already progressing. Onset maps to 19:30 drink collection.",
        "dante"
    ),
    (
        "alderton_draft",
        "martin_reminder",
        "Frame-up document + Channel Islands account note — "
        "Martin was being set up the same way Priya was.",
        "martin"
    ),
    (
        "toxicology_kit",
        "scotch_glass_area",
        "Aconitine in the glass — Richard was poisoned via his evening drink.",
        "dante"
    ),
    (
        "vial_packaging",
        "dante_carry_case",
        "Vial box lot number matches carry case compartment size — "
        "Dante sourced and transported the poison.",
        "dante"
    ),
    (
        "priya_it_memo",
        "crew_observations",
        "Priya had the memo and motive — "
        "and was on the upper deck at exactly the right time.",
        "priya"
    ),
    (
        "thomas_luggage",
        "thomas_envelope",
        "False bottom used to transport documents — "
        "Thomas planned this visit carefully.",
        "thomas"
    ),
]

# ─────────────────────────────────────────────
#  MINIMUM CONNECTIONS FOR ACCUSATION
# ─────────────────────────────────────────────

ACCUSATION_THRESHOLDS = {
    "gerald":  3,
    "dante":   3,
    "priya":   3,
    "nikolai": 3,
    "martin":  3,
    "thomas":  3,
}

# ─────────────────────────────────────────────
#  CONNECT CLUES
# ─────────────────────────────────────────────

def connect_clues(state, clues_data):
    """
    Let the player manually connect two clues
    and link them to a suspect.
    Costs 1 action.
    """
    clear()
    show_hud(state)
    console.print(Rule("[magenta]CONNECT CLUES[/magenta]", style="magenta"))

    if len(state["clues_found"]) < 2:
        console.print(Panel(
            "[dim]You need at least 2 clues to make a connection.[/dim]",
            border_style="magenta"
        ))
        press_enter()
        return

    # Show available clues
    console.print(
        "\n  [bold yellow]Available clues:[/bold yellow]\n"
    )
    clue_list = list(state["clues_found"])
    # Filter to only real clues (not observation logs)
    clue_list = [
        c for c in clue_list
        if c in clues_data
    ]

    for i, clue_id in enumerate(clue_list):
        clue = clues_data[clue_id]
        console.print(
            f"  [cyan][{i+1}][/cyan]  {clue['name']} "
            f"[dim]({clue['type']})[/dim]"
        )

    console.print("\n  [cyan][C][/cyan]  Cancel")

    # Select first clue
    options = [(str(i+1), c) for i, c in enumerate(clue_list)]
    options.append(("C", "Cancel"))

    console.print(
        "\n  [bold yellow]Select first clue:[/bold yellow]"
    )
    choice1 = get_choice(options)
    if choice1 == "c":
        return

    clue_a = clue_list[int(choice1) - 1]

    # Select second clue
    console.print(
        "\n  [bold yellow]Select second clue:[/bold yellow]"
    )
    choice2 = get_choice(options)
    if choice2 == "c":
        return

    clue_b = clue_list[int(choice2) - 1]

    if clue_a == clue_b:
        console.print("  [red]Select two different clues.[/red]")
        press_enter()
        return

    # Select suspect to link to
    console.print(
        "\n  [bold yellow]Link this connection to a suspect:[/bold yellow]\n"
    )
    suspect_options = []
    for i, (sid, suspect) in enumerate(state["suspects"].items()):
        key = str(i + 1)
        console.print(f"  [cyan][{key}][/cyan]  {suspect['name']}")
        suspect_options.append((key, sid))
    suspect_options.append(("N", "No suspect — general connection"))

    choice3 = get_choice(
        suspect_options + [("N", "No suspect")]
    )

    if choice3 == "n":
        suspect_id = "general"
    else:
        suspect_id = suspect_options[int(choice3) - 1][1]

    # Get connection label
    console.print(
        "\n  [bold yellow]Describe this connection "
        "(press Enter to use default):[/bold yellow]"
    )
    console.print("  ", end="")
    label = input().strip()

    if not label:
        clue_a_name = clues_data[clue_a]["name"]
        clue_b_name = clues_data[clue_b]["name"]
        label = f"{clue_a_name} links to {clue_b_name}"

    # Check if already connected
    existing = [
        conn for conn in state["evidence_connections"]
        if set([conn[0], conn[1]]) == set([clue_a, clue_b])
    ]
    if existing:
        console.print(
            "\n  [yellow]These clues are already connected.[/yellow]"
        )
        press_enter()
        return

    # Add connection
    state["evidence_connections"].append(
        (clue_a, clue_b, label, suspect_id)
    )

    console.print(Panel(
        f"[green]CONNECTION MADE[/green]\n"
        f"[white]{label}[/white]\n"
        f"[dim]Linked to: "
        f"{state['suspects'][suspect_id]['name'] if suspect_id != 'general' else 'General'}[/dim]",
        border_style="green"
    ))
    pause(1.5)


# ─────────────────────────────────────────────
#  RE-CHECK SYSTEM
# ─────────────────────────────────────────────

def run_recheck(state, clues_data):
    """
    Auto-scan all discovered clues for contradictions.
    Costs a full turn.
    """
    clear()
    show_hud(state)
    console.print(Rule("[cyan]RE-CHECK[/cyan]", style="cyan"))
    console.print(
        "\n  [dim]Scanning all evidence for contradictions "
        "and connections...[/dim]\n"
    )
    pause(1.0)

    new_contradictions = []

    for clue_a, clue_b, desc, suspect in CONTRADICTION_PAIRS:
        # Both clues must be found
        if clue_a not in state["clues_found"]:
            continue
        if clue_b not in state["clues_found"]:
            continue

        # Not already caught
        pair = (clue_a, clue_b)
        if pair in state["contradictions_caught"]:
            continue

        # Found a new contradiction
        state["contradictions_caught"].add(pair)
        new_contradictions.append((clue_a, clue_b, desc, suspect))

        # Auto-add to evidence board
        state["evidence_connections"].append(
            (clue_a, clue_b, desc, suspect)
        )

        # Trust increase for catching a lie
        if suspect in state["suspects"]:
            from state import change_trust, trust_status
            from ui import show_trust_change
            new_trust = change_trust(suspect, 1, state)
            show_trust_change(
                state["suspects"][suspect]["name"], 1, new_trust
            )

    if new_contradictions:
        console.print(
            f"  [green]{len(new_contradictions)} new contradiction"
            f"{'s' if len(new_contradictions) != 1 else ''} found.[/green]\n"
        )
        for clue_a, clue_b, desc, suspect in new_contradictions:
            suspect_name = (
                state["suspects"][suspect]["name"]
                if suspect in state["suspects"]
                else "General"
            )
            console.print(Panel(
                f"[green]CONTRADICTION CAUGHT[/green]\n"
                f"[white]{desc}[/white]\n"
                f"[dim]Points to: {suspect_name}[/dim]",
                border_style="green"
            ))
            pause(0.5)
    else:
        console.print(
            "  [dim]No new contradictions found with current evidence.[/dim]"
        )

    press_enter()


# ─────────────────────────────────────────────
#  ACCUSATION SYSTEM
# ─────────────────────────────────────────────

def make_accusation(state, clues_data):
    """
    The accusation system.
    Player selects a suspect and the game checks
    if they have enough evidence.
    """
    clear()
    show_hud(state)
    console.print(Rule("[red]MAKE AN ACCUSATION[/red]", style="red"))

    if state["accusations_remaining"] <= 0:
        console.print(Panel(
            "[red]You have no accusations remaining.[/red]",
            border_style="red"
        ))
        press_enter()
        return

    console.print(Panel(
        f"[yellow]Accusations remaining: "
        f"{state['accusations_remaining']}[/yellow]\n"
        f"[dim]Choose carefully. A wrong accusation alerts the killer\n"
        f"and begins evidence tampering.[/dim]",
        border_style="yellow"
    ))

    # Show evidence counts per suspect
    console.print(
        "\n  [bold yellow]Evidence connections per suspect:[/bold yellow]\n"
    )
    suspect_options = []
    for i, (sid, suspect) in enumerate(state["suspects"].items()):
        connections = count_suspect_connections(sid, state)
        threshold = ACCUSATION_THRESHOLDS.get(sid, 3)
        key = str(i + 1)

        if connections >= threshold:
            status = f"[green]{connections}/{threshold} — sufficient[/green]"
        else:
            status = f"[red]{connections}/{threshold} — insufficient[/red]"

        console.print(
            f"  [cyan][{key}][/cyan]  {suspect['name']}  {status}"
        )
        suspect_options.append((key, sid))

    console.print("\n  [cyan][C][/cyan]  Cancel — return to investigation")
    suspect_options.append(("C", "Cancel"))

    choice = get_choice(suspect_options)
    if choice == "c":
        return

    suspect_id = suspect_options[int(choice) - 1][1]
    suspect = state["suspects"][suspect_id]
    connections = count_suspect_connections(suspect_id, state)
    threshold = ACCUSATION_THRESHOLDS.get(suspect_id, 3)

    # Check threshold
    if connections < threshold:
        console.print(Panel(
            f"[red]INSUFFICIENT EVIDENCE[/red]\n\n"
            f"[white]You need {threshold} evidence connections "
            f"linking {suspect['name']} to the crime.\n"
            f"You currently have {connections}.[/white]\n\n"
            f"[dim]Keep investigating.[/dim]",
            border_style="red"
        ))
        press_enter()
        return

    # Confirm accusation
    console.print(Panel(
        f"[yellow]Accuse {suspect['name']}?[/yellow]\n\n"
        f"[white]You have {connections} evidence connections.\n"
        f"This action cannot be undone.[/white]",
        border_style="yellow"
    ))
    console.print(
        "\n  [cyan][Y][/cyan]  Yes — make the accusation"
        "\n  [cyan][N][/cyan]  No — go back\n"
    )
    confirm = get_choice([
        ("Y", "Yes — make the accusation"),
        ("N", "No — go back")
    ])
    if confirm == "n":
        return

    # Process accusation
    state["accusations_remaining"] -= 1
    state["last_accused_suspect"] = suspect_id

    if suspect_id == "dante":
        # Correct accusation
        run_correct_accusation(suspect_id, state, connections)
    else:
        # Wrong accusation
        run_wrong_accusation(suspect_id, state)


def run_wrong_accusation(suspect_id, state):
    """Handle a wrong accusation."""
    from ui import show_wrong_accusation
    suspect = state["suspects"][suspect_id]

    state["wrong_accusations"] += 1

    # Trust drops -1 for all suspects
    from state import change_trust
    for sid in state["suspects"]:
        change_trust(sid, -1, state)

    # Accused suspect goes to -5
    state["suspects"][suspect_id]["trust"] = -5

    # Activate escalation
    state["escalation_stage"] = 1

    show_wrong_accusation(
        suspect["name"],
        state["accusations_remaining"]
    )

    # Stage 2 activates after 5 turns
    # (checked in game loop)
    state["escalation_stage_2_turn"] = state["turn"] + 5

    if state["accusations_remaining"] <= 0:
        state["game_over"] = True
        state["game_result"] = "loss_accusations"


def run_correct_accusation(suspect_id, state, connections):
    """Handle the correct accusation of Dante Reyes."""
    clear()

    if connections >= 5:
        result = "win_full"
        state["game_over"] = True
        state["game_result"] = result
    elif connections >= 3:
        result = "win_partial"
        # Don't end the game — Dante deflected
        state["game_result"] = result
        
        # Trust drops -1 for all suspects
        # (they're unsettled by the accusation)
        from state import change_trust
        for sid in state["suspects"]:
            change_trust(sid, -1, state)
        
        # Escalation activates — Dante knows you're onto him
        state["escalation_stage"] = 1

    if state.get("priya_accused"):
        result = "win_complex"
        state["game_over"] = True
        state["game_result"] = result

    run_dante_confrontation(state)


def run_dante_confrontation(state):
    """The final confrontation with Dante Reyes."""
    clear()

    result = state.get("game_result", "win_partial")

    # Opening varies based on evidence strength
    if result == "win_full":
        opening = (
            "Dante Reyes is at his desk when you enter.\n"
            "He looks up. He sees your face.\n"
            "He does not say anything for a moment.\n\n"
            "Then: \"Sit down, Detective.\"\n\n"
            "He closes the laptop.\n\n"
            "\"You have enough. Or you wouldn't be here like this.\""
        )
    else:
        opening = (
            "Dante Reyes is at his desk when you enter.\n"
            "He looks up. He sees your face.\n\n"
            "\"Detective.\" A pause. \"I think you may want to speak\n"
            "with Ms. Nair before you make any formal accusations.\n"
            "She was on the upper deck corridor that evening.\n"
            "I was not.\"\n\n"
            "He is already building his defence.\n"
            "You need more evidence to break it."
        )

    console.print(Panel(
        f"[bold white]GUEST CABIN 2 — UPPER DECK[/bold white]\n"
        f"[dim]{opening}[/dim]",
        border_style="cyan"
    ))
    press_enter()

    # Only show full confrontation on strong case
    if result != "win_full":
        console.print(Panel(
            "[yellow]Dante deflects suspicion toward Priya Nair.\n"
            "Your case is not strong enough to counter this.\n\n"
            "[dim]Find more evidence connecting Dante directly\n"
            "to the poison source and the burner phone.[/dim][/yellow]",
            border_style="yellow"
        ))
        console.print(
            f"\n  [red]One accusation used. "
            f"{state['accusations_remaining']} remaining.[/red]"
        )
        press_enter()
        return  # Returns to game loop, game_over is False so game continues

    # Full confrontation — 3 questions
    questions = [
        (
            "Why Richard? Why this way?",
            (
                "Richard was switching suppliers. In my industry, "
                "that is not a business decision. It is a security decision.\n\n"
                "He died the same way he destroyed people. "
                "A mechanism he didn't see, working before he understood "
                "anything was wrong, with no moment to negotiate or "
                "leverage his way out.\n\n"
                "I found that — appropriate."
            )
        ),
        (
            "What about Priya Nair?",
            (
                "Ms. Nair made a choice.\n\n"
                "She was provided with a vial and told what it would do. "
                "She was not told everything it would do. "
                "That is a distinction I understand you may not appreciate.\n\n"
                "She is not innocent. "
                "But what she believed she was doing and what she did "
                "are genuinely different things. "
                "How the law treats that difference is your problem, not mine."
            )
        ),
        (
            "Is there anything you want to say?",
            (
                "I want to say that Richard Calloway was not a good man. "
                "The people in this room — Ashworth, Nair, Whitfield, Holt — "
                "they all lost something real because of him.\n\n"
                "I am not a good man either. "
                "I did this for professional reasons, not moral ones. "
                "I am not pretending it was justice.\n\n"
                "But every person on this yacht had sufficient reason. "
                "That is not an accident. "
                "That is what Richard Calloway created around himself.\n\n"
                "You are a good investigator. "
                "You found things I expected to remain hidden.\n\n"
                "That's all I have to say."
            )
        ),
    ]

    for question, answer in questions:
        console.print(Panel(
            f"[bold cyan]James Okafor:[/bold cyan]\n"
            f"[white]\"{question}\"[/white]",
            border_style="cyan"
        ))
        press_enter()

        console.print(Panel(
            f"[bold white]Dante Reyes:[/bold white]\n\n"
            f"[white]{answer}[/white]",
            border_style="dim"
        ))
        press_enter()