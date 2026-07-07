# main.py
# The game loop for Dead Water

import sys
from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
import time

from state import (get_initial_state, spend_action,
                   check_meeting_trigger, schedule_next_meeting,
                   add_clue, change_trust, check_isolation,
                   is_suspect_available)
from ui import (clear, show_hud, show_trust_meters, show_room,
                show_notebook, show_evidence_board, show_action_menu,
                show_clue_found, show_no_clue, show_trust_change,
                show_title_screen, press_enter, get_choice, pause)
from data.rooms_data import ROOMS
from data.clues_data import CLUES
from evidence import connect_clues, run_recheck, make_accusation

console = Console()


# ─────────────────────────────────────────────
#  BUILD ACTION MENU
# ─────────────────────────────────────────────

def build_actions(state):
    """Build available actions based on current room and state."""
    actions = []
    room_id = state["current_room"]
    room = ROOMS[room_id]

    # Explore
    actions.append(("E", "Explore this room", 1))

    # Talk and Interrogate suspects in this room
    suspect_keys = ["T", "U", "V"]
    interrogate_keys = ["I", "O", "P"]
    key_index = 0
    for sid, suspect in state["suspects"].items():
        if suspect["location"] == room_id:
            talk_key = suspect_keys[key_index]
            int_key = interrogate_keys[key_index]
            if is_suspect_available(sid, state):
                actions.append((talk_key, f"Talk to {suspect['name']}", 1))
                actions.append((int_key, f"Interrogate {suspect['name']} (-1 trust)", 1))
            else:
                actions.append((talk_key, f"[dim]{suspect['name']} (hostile)[/dim]", 1))
            key_index += 1

    # Talk to crew in this room
    CREW_ROOMS = {
        "marcus":  "galley",
        "soames":  "medical_bay",
        "captain": "bridge",
    }
    CREW_KEYS = ["F", "G", "H"]
    crew_key_index = 0
    for crew_id, room_id in CREW_ROOMS.items():
        if room_id == state["current_room"]:
            key = CREW_KEYS[crew_key_index]
            crew_member = state["crew"][crew_id]
            actions.append((
                key,
                f"Talk to {crew_member['name']}",
                1
            ))
            crew_key_index += 1

    # Movement
    for i, connection in enumerate(room["connections"]):
        connected_room = ROOMS[connection]
        actions.append((str(i + 1), f"Go to {connected_room['name']}", 0))

    # Free actions
    actions.append(("N", "Review Notebook", 0))
    actions.append(("B", "View Evidence Board", 0))

    # Connect clues
    real_clues = [c for c in state["clues_found"] if c in CLUES]
    if len(real_clues) >= 2:
        actions.append(("C", "Connect clues on evidence board", 0))

    # Re-Check
    if len(real_clues) >= 3:
        actions.append(("R", "Re-Check all evidence", 99))

    # Player meeting
    if not state["player_meeting_used"]:
        actions.append(("M", "Call emergency meeting", 1))

    # Accusation
    actions.append(("A", "Make an accusation", 1))

    # Quit
    actions.append(("Q", "Quit game", 0))

    return actions


# ─────────────────────────────────────────────
#  EXPLORE ROOM
# ─────────────────────────────────────────────

def explore_room(state):
    """Search current room for clues. Returns list of new clue IDs."""
    room_id = state["current_room"]
    room = ROOMS[room_id]
    newly_found = []

    for clue_id in room["clues"]:
        if clue_id in state["clues_found"]:
            continue
        if clue_id in state["clues_destroyed"]:
            continue
        if clue_id not in CLUES:
            continue
        if not check_unlock(clue_id, state):
            continue
        if CLUES[clue_id].get("requires_examine"):
            continue

        add_clue(clue_id, state)
        newly_found.append(clue_id)

        # After add_clue(clue_id, state) in explore_room:
        if clue_id == "vial":
            state["vial_found"] = True
        if clue_id == "router_log":
            state["router_log_found"] = True
        elif clue_id == "alderton_draft":
            state["alderton_draft_found"] = True
        elif clue_id == "martin_transfer":
            state["martin_transfer_found"] = True

    state["rooms_explored"].add(room_id)
    state["rooms_revisit_flagged"].discard(room_id)

    return newly_found


def check_unlock(clue_id, state):
    """Check if a clue's unlock condition is met."""
    condition = CLUES[clue_id].get("unlock_condition")

    if condition is None:
        return True
    elif condition == "marcus_interview":
        return state.get("marcus_interviewed", False)
    elif condition == "priya_trust_2":
        return state["suspects"]["priya"]["trust"] >= 2
    elif condition == "priya_trust_3":
        return state["suspects"]["priya"]["trust"] >= 3
    elif condition == "marcus_trust_2":
        return state.get("marcus_trust", 0) >= 2
    elif condition == "aconitine_identified":
        return state["aconitine_identified"]
    elif condition == "router_log":
        return "router_log" in state["clues_found"]
    elif condition == "scotch_glass_area":
        return "scotch_glass_area" in state["clues_found"]
    elif condition == "alderton_draft":
        return "alderton_draft" in state["clues_found"]
    elif condition == "vial_found":
        return state["vial_found"]
    elif condition == "manifest_anomaly":
        return "manifest_anomaly" in state["clues_found"]
    elif condition == "turn_60":
        return state["turn"] >= 60
    elif condition == "dante_stage_2":
        return state["escalation_stage"] >= 2
    elif condition == "two_cipher_examples":
        cipher_clues = {"desk_calendar", "captain_log"}
        return len(cipher_clues & state["clues_found"]) >= 2
    elif condition == "tablet_access_code":
        return "tablet_access_code" in state["clues_found"]
    elif condition == "briefcase_combination":
        return "passport_docs" in state["clues_found"]

    return False


def check_revisit_flags(state):
    """Flag previously explored rooms when new clues become available."""
    for clue_id, clue in CLUES.items():
        if clue_id in state["clues_found"]:
            continue
        if clue_id in state["clues_destroyed"]:
            continue
        for trigger in clue.get("revisit_triggers", []):
            if trigger in state["clues_found"]:
                room_id = clue["room"]
                if room_id in state["rooms_explored"]:
                    state["rooms_revisit_flagged"].add(room_id)


# ─────────────────────────────────────────────
#  TALK TO SUSPECT
# ─────────────────────────────────────────────

def talk_to_suspect(suspect_id, state, action_type="talk"):
    """Talk to a suspect using the full dialogue system."""
    from suspects import talk_to_suspect as dialogue_talk
    dialogue_talk(suspect_id, state, action_type)


# ─────────────────────────────────────────────
#  MEETING
# ─────────────────────────────────────────────

def run_meeting(state):
    """Run a passenger meeting."""
    from meetings import run_meeting as meeting_run
    meeting_run(state)


# ─────────────────────────────────────────────
#  WIN / LOSS CHECKS
# ─────────────────────────────────────────────

def check_game_end(state):
    """Check all loss conditions. Returns result string or None."""
    if state["turn"] > state["max_turns"]:
        return "loss_turns"
    if check_isolation(state):
        return "loss_isolated"
    if (state["accusations_remaining"] <= 0
            and state["wrong_accusations"] >= 2):
        return "loss_accusations"
    return None


# ─────────────────────────────────────────────
#  EXECUTE ACTION
# ─────────────────────────────────────────────

def execute_action(choice, actions, state):
    """Run the chosen action. Returns True if action was spent."""

    # FREE ACTIONS
    if choice == "n":
        clear()
        show_hud(state)
        show_notebook(state, CLUES)
        press_enter()
        return False

    if choice == "b":
        clear()
        show_hud(state)
        show_evidence_board(state)
        press_enter()
        return False

    if choice == "q":
        console.print("\n  [dim]Quitting game...[/dim]\n")
        sys.exit(0)

    # MOVEMENT — free
    if choice.isdigit():
        room_id = state["current_room"]
        connections = ROOMS[room_id]["connections"]
        idx = int(choice) - 1
        if 0 <= idx < len(connections):
            new_room = connections[idx]
            state["current_room"] = new_room
            console.print(
                f"\n  [dim]You move to {ROOMS[new_room]['name']}.[/dim]"
            )
        return False

    # EXPLORE
    if choice == "e":
        newly_found = explore_room(state)
        if newly_found:
            for clue_id in newly_found:
                show_clue_found(CLUES[clue_id])
            check_revisit_flags(state)
        else:
            show_no_clue()
        new_turn = spend_action(state)
        if new_turn:
            console.print(
                f"\n [dim]- TURN {state['turn']} -[/dim]"
            )
        return True

    # TALK
    if choice in ("t", "u", "v"):
        room_id = state["current_room"]
        suspect_keys = ["t", "u", "v"]
        key_index = suspect_keys.index(choice)
        suspects_in_room = [
            sid for sid, s in state["suspects"].items()
            if s["location"] == room_id
        ]
        if key_index < len(suspects_in_room):
            talk_to_suspect(suspects_in_room[key_index], state, "talk")
        spend_action(state)
        return True
    
    # TALK TO CREW
    if choice in ("f", "g", "h"):
        from suspects import talk_to_crew
        CREW_ROOMS = {
            "marcus":  "galley",
            "soames":  "medical_bay",
            "captain": "bridge",
        }
        crew_keys = ["f", "g", "h"]
        key_index = crew_keys.index(choice)
        room_id = state["current_room"]
        crew_in_room = [
            cid for cid, room in CREW_ROOMS.items()
            if room == room_id
        ]
        if key_index < len(crew_in_room):
            talk_to_crew(crew_in_room[key_index], state)
        spend_action(state)
        return True

    # INTERROGATE
    if choice in ("i", "o", "p"):
        room_id = state["current_room"]
        interrogate_keys = ["i", "o", "p"]
        key_index = interrogate_keys.index(choice)
        suspects_in_room = [
            sid for sid, s in state["suspects"].items()
            if s["location"] == room_id
        ]
        if key_index < len(suspects_in_room):
            talk_to_suspect(suspects_in_room[key_index], state, "interrogate")
        spend_action(state)
        return True

    # CONNECT CLUES
    if choice == "c":
        connect_clues(state, CLUES)
        return False

    # RE-CHECK
    if choice == "r":
        run_recheck(state, CLUES)
        # Consumes full turn regardless of actions remaining
        state["actions_remaining"] = 1
        spend_action(state)
        return True

    # ACCUSATION
    if choice == "a":
        make_accusation(state, CLUES)
        spend_action(state)
        return True

    # PLAYER MEETING
    if choice == "m":
        state["player_meeting_used"] = True
        for sid in state["suspects"]:
            change_trust(sid, -1, state)
        run_meeting(state)
        return True

    return False


# ─────────────────────────────────────────────
#  ENDINGS
# ─────────────────────────────────────────────

def show_ending(result):
    """Display the appropriate ending scene."""
    clear()

    if result == "loss_turns":
        console.print(Panel(
            "[red]TURN LIMIT REACHED[/red]",
            border_style="red"
        ))
        console.print()

        lines = [
            "The storm broke at dawn.",
            "",
            "The harbour authority confirmed clearance at 07:00.",
            "The guests disembarked at Portsmouth.",
            "Statements were taken. Details were noted.",
            "The investigation passed to a team that wasn't there.",
            "",
            "You filed a report that contained everything you found",
            "but nothing that added up to enough.",
            "",
            "Six months later, the inquest returned an open verdict.",
            "",
            "Dante Reyes returned to Madrid.",
            "",
            "You think about The Meridian sometimes.",
            "About the glass on the silver tray.",
            "About the things you found and couldn't connect.",
            "About the things you didn't find in time.",
            "",
            "The truth was there.",
            "You were close.",
            "",
            "Close is not enough.",
        ]
        for line in lines:
            if line:
                console.print(f"  [white]{line}[/white]")
            else:
                console.print()
            time.sleep(0.05)

    elif result == "loss_isolated":
        console.print(Panel(
            "[red]INVESTIGATION COLLAPSED[/red]",
            border_style="red"
        ))
        console.print()

        lines = [
            "Every door closed.",
            "",
            "One by one they stopped talking.",
            "Stopped answering. Stopped looking at you.",
            "",
            "You walked the corridors of The Meridian alone",
            "while the storm pressed against the hull",
            "and the truth sat in rooms you could no longer enter.",
            "",
            "The case is unsolvable.",
            "Not because the evidence isn't there.",
            "Because you burned every bridge that led to it.",
            "",
            "The harbour clears at dawn.",
            "You disembark with nothing.",
            "",
            "Dante Reyes walks down the gangway ahead of you.",
            "He does not look back.",
        ]
        for line in lines:
            if line:
                console.print(f"  [white]{line}[/white]")
            else:
                console.print()
            time.sleep(0.05)

    elif result == "loss_accusations":
        console.print(Panel(
            "[red]THE KILLER MOVES[/red]",
            border_style="red"
        ))
        console.print()

        lines = [
            "Two wrong accusations.",
            "",
            "That night, the lights go out in the corridor",
            "outside your cabin.",
            "",
            "You hear the sound of a door.",
            "",
            "You reach for something —",
            "your phone, the light switch —",
            "",
            "The corridor is very dark.",
            "",
            "The storm is very loud.",
            "",
            "Dante Reyes is a professional.",
            "",
            "He has done this before.",
        ]
        for line in lines:
            if line:
                console.print(f"  [white]{line}[/white]")
            else:
                console.print()
            time.sleep(0.06)

    elif result == "loss_hunted":
        console.print(Panel(
            "[red]HUNTED[/red]",
            border_style="red"
        ))
        console.print()

        lines = [
            "Turn 120.",
            "",
            "The storm is breaking.",
            "The harbour will clear soon.",
            "You were so close.",
            "",
            "The lights go out.",
            "",
            "Not a power failure.",
            "A deliberate thing.",
            "",
            "Dante Reyes has been watching you",
            "the way you have been watching him.",
            "",
            "The difference is he finished first.",
        ]
        for line in lines:
            if line:
                console.print(f"  [white]{line}[/white]")
            else:
                console.print()
            time.sleep(0.06)

    elif result == "win_full":
        console.print(Panel(
            "[green]CASE CLOSED[/green]",
            border_style="green"
        ))
        console.print()

        lines = [
            "The storm breaks at dawn.",
            "",
            "Through the porthole, the harbour lights are still on.",
            "The sky is getting lighter.",
            "Somewhere behind you, a police launch is coming.",
            "",
            "Thomas Whitfield comes to stand beside you",
            "at the bow railing.",
            "",
            "'Did you find what you needed?'",
            "",
            "'Yes.'",
            "",
            "'All of it?'",
            "",
            "You think about that.",
            "",
            "'Enough of it.'",
            "",
            "He nods. He looks at the water.",
            "",
            "'Richard spent forty years building something",
            "that required him to destroy everything around it to survive.",
            "People. Relationships.",
            "Whatever was left of himself that wasn't useful.'",
            "",
            "'And in the end the thing that killed him",
            "was that he couldn't stop.'",
            "",
            "The harbour lights are still on.",
            "The sky is getting lighter.",
            "",
            "Dante Reyes is taken aboard the launch.",
            "He says nothing.",
            "",
            "Case closed.",
        ]
        for line in lines:
            if line:
                console.print(f"  [green]{line}[/green]"
                              if line in ("Case closed.",)
                              else f"  [white]{line}[/white]")
            else:
                console.print()
            time.sleep(0.05)

    elif result == "win_partial":
        console.print(Panel(
            "[yellow]PARTIAL RESOLUTION[/yellow]",
            border_style="yellow"
        ))
        console.print()

        lines = [
            "The storm breaks. The launch comes.",
            "",
            "Dante is taken aboard. He says nothing.",
            "",
            "Your evidence is sufficient for arrest.",
            "Whether it is sufficient for prosecution",
            "depends on what survives the next six months",
            "of legal process.",
            "What gets suppressed. What gets challenged.",
            "",
            "You stand on the dock and watch the launch go.",
            "",
            "You know what you know.",
            "You are not certain the right people will know it",
            "by the time it reaches the right rooms.",
            "",
            "You file your report on the harbour master's computer.",
            "",
            "It is a good report.",
            "It will have to be enough.",
        ]
        for line in lines:
            if line:
                console.print(f"  [white]{line}[/white]")
            else:
                console.print()
            time.sleep(0.05)

    elif result == "win_complex":
        console.print(Panel(
            "[magenta]THE WHOLE TRUTH[/magenta]",
            border_style="magenta"
        ))
        console.print()

        lines = [
            "Two people are taken off The Meridian.",
            "",
            "Dante, who planned it.",
            "Priya, who carried it out.",
            "",
            "You watch them board the launch separately.",
            "Dante looks at the water.",
            "Priya looks at you.",
            "",
            "She does not look angry.",
            "She looks like someone who has been waiting",
            "for this for a long time —",
            "not the arrest,",
            "but the moment of being fully seen.",
            "",
            "'You know what I believed,' she says.",
            "'Yes.'",
            "'Does that matter?'",
            "",
            "You think about the answer honestly.",
            "",
            "'To the law? I don't know.",
            "To me — yes.'",
            "",
            "She nods once. She boards the launch.",
            "",
            "You stand on the deck for a long time after.",
            "",
            "The truth you found is the whole truth.",
            "What justice looks like when applied to it —",
            "that is not a question this voyage answered.",
            "",
            "Maybe no voyage does.",
        ]
        for line in lines:
            if line:
                console.print(f"  [white]{line}[/white]")
            else:
                console.print()
            time.sleep(0.05)

    console.print()
    console.print(Panel(
        f"[dim]Result: {result.replace('_', ' ').upper()}[/dim]",
        border_style="dim"
    ))
    press_enter()

    # Ask to play again
    console.print(
        "\n  [cyan][P][/cyan]  Play again"
        "\n  [cyan][Q][/cyan]  Quit\n"
    )
    choice = get_choice([("P", "Play again"), ("Q", "Quit")])
    if choice == "p":
        main()
    else:
        console.print("\n  [dim]Thank you for playing Dead Water.[/dim]\n")
        sys.exit(0)


def run_escalation(state):
    """
    Dante's Stage 2 scripted movement after wrong accusation.
    Visits three locations in sequence to tamper with evidence.
    """
    import random

    stage = state.get("escalation_stage", 0)
    escalation_turn = state.get("escalation_turn", 0)

    if stage < 2:
        return

    # Which location Dante visits depends on how many
    # turns since escalation started
    turns_since = state["turn"] - escalation_turn
    visited = state.get("dante_visited", [])

    locations = [
        ("communications_room", "router_log",
         "The steward reports seeing Dante Reyes "
         "near the communications room."),
        ("upper_deck_corridor", "stern_tissue",
         "Dante was seen on the upper deck corridor."),
        ("richard_study", "richard_tablet",
         "Dante was found outside Richard's study.\n"
         "He says nothing when questioned."),
    ]

    for i, (room, clue, message) in enumerate(locations):
        if i not in visited and turns_since >= (i * 5):
            visited.append(i)
            state["dante_visited"] = visited

            # Move Dante to this location
            state["suspects"]["dante"]["location"] = room

            # Show narrative message
            console.print(Panel(
                f"[yellow]{message}[/yellow]",
                border_style="yellow",
                title="[yellow]MOVEMENT OBSERVED[/yellow]"
            ))
            pause(1.5)

            # Attempt to tamper with the clue
            if clue not in state["clues_found"]:
                import random
                roll = random.random()
                if roll < 0.35:
                    state["clues_destroyed"].add(clue)
                    console.print(
                        f"  [red]Evidence may have been disturbed.[/red]"
                    )
                elif roll < 0.65:
                    state["clues_degraded"].add(clue)
            break


def run_fatal_event_check(state):
    """
    Turn 120+ danger. Each turn has a 1-in-5 chance
    of a fatal event ending the game.
    """
    import random

    if state["turn"] < 120:
        return False
    if state.get("escalation_stage", 0) < 3:
        return False

    roll = random.random()
    if roll < 0.20:
        clear()
        console.print(Panel(
            "[red]THE KILLER MOVES[/red]\n\n"
            "[white]The lights go out in the corridor "
            "outside your cabin.\n\n"
            "You reach for something — your phone, "
            "the light switch —\n\n"
            "The corridor is very dark.\n\n"
            "The storm is very loud.\n\n"
            "Dante Reyes is a professional.\n\n"
            "He has done this before.[/white]",
            border_style="red"
        ))
        press_enter()
        state["game_over"] = True
        state["game_result"] = "loss_hunted"
        return True

    return False


# ─────────────────────────────────────────────
#  GAME LOOP
# ─────────────────────────────────────────────

def game_loop(state):
    """The main game loop."""
    while not state["game_over"]:


        # Check win condition first
        if state.get("game_result") in (
            "win_full", "win_partial", "win_complex"
        ):
            show_ending(state["game_result"])
            break

        # Check loss conditions
        result = check_game_end(state)
        if result:
            state["game_over"] = True
            state["game_result"] = result
            show_ending(result)
            break

        # Advance escalation to Stage 2 if needed
        stage2_turn = state.get("escalation_stage_2_turn", 999)
        if (state["escalation_stage"] == 1
                and state["turn"] >= stage2_turn):
            state["escalation_stage"] = 2
            state["dante_visited"] = []
            console.print(Panel(
                "[red]Dante Reyes has stopped cooperating "
                "with the house arrest.[/red]\n"
                "[dim]He has been seen moving through the yacht.[/dim]",
                border_style="red"
            ))
            press_enter()

        # Run Dante's scripted movement
        if state.get("escalation_stage", 0) >= 2:
            run_escalation(state)

        # Fatal event check Turn 120+
        if state["turn"] >= 120:
            if state.get("escalation_stage", 0) >= 1:
                state["escalation_stage"] = 3
            if run_fatal_event_check(state):
                show_ending("loss_hunted")
                break

        # Check loss conditions
        result = check_game_end(state)
        if result:
            state["game_over"] = True
            state["game_result"] = result
            show_ending(result)
            break

        # Check win condition (set by accusation system)
        if state.get("game_result") in (
            "win_full", "win_partial", "win_complex"
        ):
            show_ending(state["game_result"])
            break

        # Check meeting trigger
        if check_meeting_trigger(state):
            run_meeting(state)
            continue

        # Draw screen
        clear()
        show_hud(state)
        show_trust_meters(state)
        show_room(state["current_room"], ROOMS, state)

        # Build and show actions
        actions = build_actions(state)
        show_action_menu(actions, state)

        # Get and execute player choice
        choice = get_choice([(k, l) for k, l, c in actions])
        execute_action(choice, actions, state)

def show_opening_sequence(state):
    """
    The case file briefing shown before Turn 1.
    Sets the scene and establishes James's situation.
    """
    clear()

    # Screen 1 — Case file
    console.print(Panel(
        "\n"
        "[bold white]METROPOLITAN POLICE SERVICE[/bold white]\n"
        "[dim]Organised Crime Unit — Operation GROUNDSWELL[/dim]\n"
        "[dim]Subject Briefing — DS James Okafor[/dim]\n\n"
        "[cyan]SUBJECT:[/cyan]      [white]Richard Calloway, 63[/white]\n"
        "[dim]              Chairman, Calloway Maritime Holdings[/dim]\n\n"
        "[cyan]MANDATE:[/cyan]      [white]Board the subject's private vessel,\n"
        "              The Meridian, under cover as a security\n"
        "              consultant retained for a pre-voyage\n"
        "              risk assessment.[/white]\n\n"
        "[dim]              Objective: identify and document evidence\n"
        "              of involvement in controlled substance\n"
        "              trafficking via West African shipping routes.\n\n"
        "              No operational action to be taken aboard.\n"
        "              Observe. Document. Return.[/dim]\n\n"
        "[cyan]DURATION:[/cyan]     [white]3-day voyage, Portsmouth to Monaco[/white]\n"
        "[cyan]DEPARTURE:[/cyan]    [white]Friday, 07:00[/white]\n\n"
        "[dim]              — Authorised: DCI Hargreaves, OCU[/dim]\n",
        border_style="dim",
        title="[dim]CONFIDENTIAL[/dim]"
    ))
    press_enter()

    # Screen 2 — Operation suspended stamp
    clear()
    console.print(Panel(
        "\n"
        "[bold white]METROPOLITAN POLICE SERVICE[/bold white]\n"
        "[dim]Organised Crime Unit — Operation GROUNDSWELL[/dim]\n\n"
        "[red]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/red]\n\n"
        "[bold red]  OPERATION SUSPENDED[/bold red]\n\n"
        "[red]  Subject deceased — aboard vessel[/red]\n"
        "[red]  Pending investigation[/red]\n"
        "[red]  DS Okafor to assume investigating officer role[/red]\n"
        "[red]  Authorised: DCI Hargreaves[/red]\n"
        "[dim]  [timestamp: 01:22][/dim]\n\n"
        "[red]━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[/red]\n",
        border_style="red"
    ))
    press_enter()

    # Screen 3 — The situation
    clear()
    console.print(Panel(
        "\n"
        "[white]Your mission changed at 01:00 this morning.[/white]\n\n"
        "[bold white]Richard Calloway is dead.[/bold white]\n\n"
        "[white]You came here to build a case against him.\n"
        "Now you have to solve his murder.[/white]\n\n"
        "[dim]The storm has sealed the yacht.\n"
        "No one is leaving until morning — at the earliest.\n"
        "That includes the killer.[/dim]\n\n"
        "[white]You have time.\n"
        "You have authority.\n"
        "You have everything you observed before he died.[/white]\n\n"
        "[bold white]Use it.[/bold white]\n",
        border_style="cyan"
    ))
    press_enter()

    # Screen 4 — Vignettes
    clear()
    console.print(Rule("[dim]EARLIER THAT EVENING[/dim]", style="dim"))

    vignettes = [
        (
            "17:30 — THE WELCOME GATHERING",
            "You watched them the way you always watch rooms —\n"
            "from the edges, reading exits, reading faces.\n\n"
            "Richard Calloway made a toast. Glenfarclas 25, neat.\n"
            "He raised the glass toward the group and smiled\n"
            "the smile you had studied in two years of photographs.\n\n"
            "\"To new business,\" he said. \"And old friendships.\"\n\n"
            "Thomas Whitfield did not smile back."
        ),
        (
            "20:25 — DINNER",
            "Richard arrived late. Pale. He said: a headache.\n\n"
            "He ate almost nothing. Drank only water.\n"
            "You noted it — a man who controlled every room\n"
            "he entered, suddenly not quite controlling this one.\n\n"
            "Across the table, Dante Reyes ate normally.\n"
            "He did not look at Richard once."
        ),
        (
            "21:15 — THE CORRIDOR",
            "After dinner. You were in the corridor when Richard\n"
            "passed you on his way back upstairs.\n\n"
            "He stopped.\n\n"
            "\"Okafor.\" He said your name the way powerful men\n"
            "say names — testing the weight of it.\n"
            "\"Enjoying the voyage?\"\n\n"
            "\"Very much, Mr. Calloway.\"\n\n"
            "He looked at you for a moment longer than necessary.\n"
            "Then he smiled. \"Good,\" he said. And went upstairs.\n\n"
            "You went to bed thinking you had three more days."
        ),
        (
            "00:40 — THE ALARM",
            "The sound of running in the corridor.\n\n"
            "Marcus Webb's face at your door — the steward,\n"
            "trying to hold his voice steady.\n\n"
            "\"Mr. Okafor. Sir. You need to come.\""
        ),
    ]

    for title, text in vignettes:
        console.print(f"\n  [bold dim]{title}[/bold dim]\n")
        for line in text.split("\n"):
            if line:
                console.print(f"  [white]{line}[/white]")
            else:
                console.print()
        press_enter()

    # Screen 5 — James's private moment
    clear()
    console.print(Rule("[dim]01:15[/dim]", style="dim"))
    console.print()

    james_thoughts = [
        "Richard Calloway is on the floor of his study.",
        "",
        "He is still warm.",
        "",
        "Dr. Soames says cardiac arrest.",
        "She says it carefully, the way doctors say things",
        "they are not certain of.",
        "",
        "You stand in the doorway of his study",
        "and you look at the room.",
        "",
        "The chair, displaced.",
        "The glass on the sideboard — a residue around the rim.",
        "The silver tray in the corridor outside.",
        "",
        "You think about the headache at dinner.",
        "You think about the glass.",
        "You think about the fact that someone on this yacht",
        "killed the man you came here to investigate.",
        "",
        "You hold your badge for a moment.",
        "",
        "Then you go back out into the corridor",
        "and you tell Marcus Webb to wake everyone up.",
    ]

    for line in james_thoughts:
        if line:
            console.print(f"  [white]{line}[/white]")
        else:
            console.print()
        time.sleep(0.06)

    press_enter()

    # Screen 6 — House arrest announcement
    clear()
    console.print(Panel(
        "[bold white]01:30 — THE DINING ROOM[/bold white]\n\n"
        "[dim]All six suspects present.\n"
        "Some in dressing gowns. Some still dressed.\n"
        "Everyone trying to read the room.[/dim]",
        border_style="dim"
    ))
    press_enter()

    console.print(Panel(
        "[bold cyan]DS James Okafor:[/bold cyan]\n\n"
        "[white]\"My name is Detective Sergeant James Okafor.\n"
        "Metropolitan Police, Organised Crime Unit.\n"
        "I was aboard this vessel in a covert capacity.\n"
        "That capacity has changed.\n\n"
        "Richard Calloway's death is suspicious.\n"
        "Until I determine otherwise, it is a murder investigation.\n\n"
        "The harbour authority has confirmed no vessel movement\n"
        "before 07:00 at the earliest.\n"
        "That means no one leaves The Meridian tonight.\n\n"
        "You are not under arrest.\n"
        "You are persons of interest in an active investigation.\n"
        "You are required to cooperate fully\n"
        "and to remain in the areas I designate.\n\n"
        "Are there any questions?\"[/white]",
        border_style="cyan"
    ))
    press_enter()

    console.print(Panel(
        "[dim]Silence.[/dim]\n\n"
        "[white]Then Gerald Ashworth says, very quietly:\n"
        "\"Christ.\"\n\n"
        "Nobody else speaks.[/white]\n\n"
        "[bold white]You nod once.[/bold white]\n\n"
        "[bold cyan]\"Then let's begin.\"[/bold cyan]",
        border_style="dim"
    ))
    press_enter()

# ─────────────────────────────────────────────
#  MAIN
# ─────────────────────────────────────────────

def main():
    show_title_screen()
    choice = get_choice([("P", "Play"), ("Q", "Quit")])

    if choice == "q":
        console.print("\n  [dim]Goodbye.[/dim]\n")
        return

    state = get_initial_state()
    
    # Show opening sequence before Turn 1
    show_opening_sequence(state)
    
    game_loop(state)

if __name__ == "__main__":
    main()
