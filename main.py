# main.py
# The game loop for Dead Water

import sys
from rich.console import Console
from rich.panel import Panel

from state import (get_initial_state, spend_action,
                   check_meeting_trigger, schedule_next_meeting,
                   add_clue, change_trust, check_isolation,
                   is_suspect_available)
from ui import (clear, show_hud, show_trust_meters, show_room,
                show_notebook, show_evidence_board, show_action_menu,
                show_clue_found, show_no_clue, show_trust_change,
                show_title_screen, press_enter, get_choice)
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
        actions.append(("C", "Connect clues on evidence board", 1))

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

        # Set story flags when key clues are found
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
        spend_action(state)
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
        spend_action(state)
        return True

    # RE-CHECK
    if choice == "r":
        run_recheck(state, CLUES)
        state["actions_remaining"] = 0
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
            "[red]TURN LIMIT REACHED[/red]\n\n"
            "[white]The storm broke at dawn. The harbour cleared.\n"
            "The guests disembarked. The killer walked free.\n\n"
            "The truth was there. You were close.\n"
            "Close is not enough.[/white]",
            border_style="red"
        ))

    elif result == "loss_isolated":
        console.print(Panel(
            "[red]INVESTIGATION COLLAPSED[/red]\n\n"
            "[white]Every suspect has closed themselves off.\n"
            "No one will speak to you.\n"
            "The case is unsolvable.[/white]",
            border_style="red"
        ))

    elif result == "loss_accusations":
        console.print(Panel(
            "[red]THE KILLER MOVES[/red]\n\n"
            "[white]Two wrong accusations.\n"
            "The corridor outside your cabin goes dark.\n\n"
            "Dante Reyes is a professional.\n"
            "He has done this before.[/white]",
            border_style="red"
        ))

    elif result == "win_full":
        console.print(Panel(
            "[green]CASE CLOSED[/green]\n\n"
            "[white]The storm breaks at dawn.\n"
            "A police launch meets the yacht at the harbour mouth.\n\n"
            "Dante Reyes is taken aboard.\n"
            "He says nothing.\n\n"
            "You stand on the bow deck and watch the sky lighten.\n"
            "The truth is known.\n"
            "It is enough.[/white]",
            border_style="green"
        ))

    elif result == "win_partial":
        console.print(Panel(
            "[yellow]PARTIAL RESOLUTION[/yellow]\n\n"
            "[white]Dante is arrested. His lawyers are already working.\n"
            "Your evidence is sufficient for charges.\n"
            "Whether it survives six months of legal process\n"
            "is another question.\n\n"
            "You file your report.\n"
            "It will have to be enough.[/white]",
            border_style="yellow"
        ))

    elif result == "win_complex":
        console.print(Panel(
            "[magenta]THE WHOLE TRUTH[/magenta]\n\n"
            "[white]Two people are taken off The Meridian.\n\n"
            "Dante, who planned it.\n"
            "Priya, who carried it out.\n\n"
            "You stand on the deck for a long time after.\n\n"
            "The truth you found is the whole truth.\n"
            "What justice looks like when applied to it —\n"
            "that is not a question this voyage answered.[/white]",
            border_style="magenta"
        ))

    press_enter()


# ─────────────────────────────────────────────
#  GAME LOOP
# ─────────────────────────────────────────────

def game_loop(state):
    """The main game loop."""
    while not state["game_over"]:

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
    console.print(Panel(
        "[dim]The storm seals the yacht.\n"
        "The investigation begins.[/dim]",
        border_style="dim"
    ))
    press_enter()
    game_loop(state)


if __name__ == "__main__":
    main()
