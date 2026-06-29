import random
from rich.console import Console
from state import (get_initial_state, spend_action,
                   check_meeting_trigger, schedule_next_meeting,
                   add_clue, change_trust, check_isolation,
                   is_suspect_available)
from ui import (clear, show_hud, show_trust_meters, show_room,
                show_notebook, show_evidence_board, show_action_menu,
                show_narrative, show_clue_found, show_no_clue,
                show_trust_change, show_meeting_announcement,
                show_title_screen, press_enter, get_choice)
from data.rooms_data import ROOMS
from data.clues_data import CLUES

console = Console()

#Action menu
def build_actions(state):
    """
    Build the list of available actions based on
    current room and game state.
    Returns list of (key, label, cost) tuples.
    """
    actions = []
    room_id = state["current_room"]
    room = ROOMS[room_id]

    # Always available — Explore current room
    actions.append(("E", "Explore this room", 1))

    # Talk to suspects in this room
    suspect_keys = ["T", "U", "V"]
    key_index = 0
    for sid, suspect in state["suspects"].items():
        if suspect["location"] == room_id:
            key = suspect_keys[key_index]
            if is_suspect_available(sid, state):
                actions.append((
                    key,
                    f"Talk to {suspect['name']}",
                    1
                ))
            else:
                actions.append((
                    key,
                    f"Talk to {suspect['name']} [dim](hostile — won't engage)[/dim]",
                    1
                ))
            key_index += 1

    suspect_keys = ["T", "U", "V"]
    interrogate_keys = ["I", "O", "P"]
    key_index = 0
    for sid, suspect in state["suspects"].items():
        if suspect["location"] == room_id:
            talk_key = suspect_keys[key_index]
            int_key = interrogate_keys[key_index]
            if is_suspect_available(sid, state):
                actions.append((talk_key, f"Talk to {suspect['name']}", 1))
                actions.append((int_key, f"Interrogate {suspect['name']} [dim](-1 trust)[/dim]", 1))
            else:
                actions.append((talk_key, f"[dim]{suspect['name']} (hostile)[/dim]", 1))
            key_index += 1

    # Movement options
    for i, connection in enumerate(room["connections"]):
        connected_room = ROOMS[connection]
        key = str(i + 1)
        actions.append((
            key,
            f"Go to {connected_room['name']}",
            0
        ))

    # Free actions — always available
    actions.append(("N", "Review Notebook", 0))
    actions.append(("B", "View Evidence Board", 0))

    # Re-Check — costs full turn
    if len(state["clues_found"]) >= 3:
        actions.append(("R", "Re-Check all evidence", 99))

    # Player meeting — once per game
    if not state["player_meeting_used"]:
        actions.append(("M", "Call emergency meeting", 1))

    # Accusation — when enough evidence exists
    actions.append(("A", "Make an accusation", 1))

    actions.append(("Q", "Quit game", 0))
    return actions


# ─────────────────────────────────────────────
#  EXPLORE ROOM
# ─────────────────────────────────────────────

def explore_room(state):
    """
    Search the current room for clues.
    Returns list of newly found clue ids.
    """
    room_id = state["current_room"]
    room = ROOMS[room_id]
    newly_found = []

    for clue_id in room["clues"]:
        # Skip already found clues
        if clue_id in state["clues_found"]:
            continue
        # Skip destroyed clues
        if clue_id in state["clues_destroyed"]:
            continue
        if clue_id not in CLUES:
            continue

        clue = CLUES[clue_id]

        # Check unlock condition
        if not check_unlock(clue_id, state):
            continue

        # Examine-required clues need extra action
        if clue.get("requires_examine"):
            continue

        # Found it
        add_clue(clue_id, state)
        newly_found.append(clue_id)

    # Mark room as explored
    state["rooms_explored"].add(room_id)

    # Remove revisit flag if set
    state["rooms_revisit_flagged"].discard(room_id)

    return newly_found


def check_unlock(clue_id, state):
    """
    Check if a clue's unlock condition is met.
    Returns True if the clue is available to find.
    """
    if clue_id not in CLUES:
        return False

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
    """
    After finding a new clue, check if any previously
    explored rooms should be flagged for revisit.
    """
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
#  MOVEMENT
# ─────────────────────────────────────────────

def move_to_room(room_id, state):
    """Move player to a new room. Free action."""
    state["current_room"] = room_id
    console.print(
        f"\n  [dim]You move to {ROOMS[room_id]['name']}.[/dim]"
    )


# ─────────────────────────────────────────────
#  SIMPLE SUSPECT CONVERSATION (PROTOTYPE)
# ─────────────────────────────────────────────

def talk_to_suspect(suspect_id, state, action_type="talk"):
    """Talk to a suspect using the full dialogue system."""
    from suspects import talk_to_suspect as dialogue_talk
    dialogue_talk(suspect_id, state, action_type)


# ─────────────────────────────────────────────
#  MEETING (PROTOTYPE)
# ─────────────────────────────────────────────

def run_meeting(state):
    """
    Prototype meeting — will be replaced
    by full meeting system in Phase 6.
    """
    state["meeting_counter"] += 1
    show_meeting_announcement(state["meeting_counter"])

    console.print(Panel(
        "[dim]All suspects have assembled.\n"
        "Full meeting system coming in Phase 6.\n\n"
        "For now — the meeting passes.[/dim]",
        border_style="yellow"
    ))
    press_enter()

    schedule_next_meeting(state)
    state["meeting_triggered"] = False


# ─────────────────────────────────────────────
#  CHECK WIN / LOSS
# ─────────────────────────────────────────────

def check_game_end(state):
    """Check all loss conditions. Returns result string or None."""

    # Turn limit
    if state["turn"] > state["max_turns"]:
        return "loss_turns"

    # Isolation
    if check_isolation(state):
        return "loss_isolated"

    # Accusations used up with wrong answers
    if (state["accusations_remaining"] <= 0
            and state["wrong_accusations"] >= 2):
        return "loss_accusations"

    return None


# ─────────────────────────────────────────────
#  EXECUTE ACTION
# ─────────────────────────────────────────────

def execute_action(choice, actions, state):
    """
    Run the chosen action.
    Returns True if a full turn was used,
    False if it was a free action.
    """
    from rich.panel import Panel

    # Find what this key maps to
    action_map = {k.lower(): (k, label, cost)
                  for k, label, cost in actions}

    if choice not in action_map:
        return False

    key, label, cost = action_map[choice]

    # FREE ACTIONS — no turn cost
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

    # MOVEMENT — free, just changes room
    if cost == 0 and choice.isdigit():
        room_id = state["current_room"]
        connections = ROOMS[room_id]["connections"]
        idx = int(choice) - 1
        if 0 <= idx < len(connections):
            move_to_room(connections[idx], state)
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
            suspect_id = suspects_in_room[key_index]
            talk_to_suspect(suspect_id, state)
        spend_action(state)
        return True
    
    if choice in ("i", "o", "p"):
        room_id = state["current_room"]
        interrogate_keys = ["i", "o", "p"]
        key_index = interrogate_keys.index(choice)
        suspects_in_room = [
            sid for sid, s in state["suspects"].items()
            if s["location"] == room_id
        ]
        if key_index < len(suspects_in_room):
            suspect_id = suspects_in_room[key_index]
            talk_to_suspect(suspect_id, state, action_type="interrogate")
        spend_action(state)
        return True

    # RE-CHECK
    if choice == "r":
        console.print(
            "\n  [dim]Re-checking all evidence...[/dim]"
        )
        # Full Re-Check system in Phase 7
        console.print(
            "  [dim](Full Re-Check system coming in Phase 7)[/dim]"
        )
        press_enter()
        # Costs full turn
        state["actions_remaining"] = 0
        spend_action(state)
        return True

    # ACCUSATION
    if choice == "a":
        console.print(
            "\n  [dim](Accusation system coming in Phase 7)[/dim]"
        )
        press_enter()
        return False

    # PLAYER MEETING
    if choice == "m":
        state["player_meeting_used"] = True
        # Drop all trust by 1
        for sid in state["suspects"]:
            change_trust(sid, -1, state)
        run_meeting(state)
        return True
    
    # GAME ENDING
    if choice == "q":
        import sys
        console.print("\n  [dim]Quitting game...[/dim]\n")
        sys.exit(0)

    return False


# ─────────────────────────────────────────────
#  GAME LOOP
# ─────────────────────────────────────────────

def game_loop(state):
    """The main game loop."""
    from rich.panel import Panel

    while not state["game_over"]:

        # Check win/loss
        result = check_game_end(state)
        if result:
            state["game_over"] = True
            state["game_result"] = result
            show_ending(result)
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

        # Get player choice
        valid_keys = [k for k, _, _ in actions]
        choice = get_choice([(k, l) for k, l, c in actions])

        # Execute
        execute_action(choice, actions, state)


# ─────────────────────────────────────────────
#  ENDINGS (PROTOTYPE)
# ─────────────────────────────────────────────

def show_ending(result):
    """Prototype endings — full versions in Phase 8."""
    from rich.panel import Panel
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
            "The corridor outside your cabin goes dark.\n"
            "Dante Reyes is a professional.\n"
            "He has done this before.[/white]",
            border_style="red"
        ))
    press_enter()


# ─────────────────────────────────────────────
#  TITLE SCREEN & START
# ─────────────────────────────────────────────

def main():
    show_title_screen()
    choice = get_choice([("P", "Play"), ("Q", "Quit")])

    if choice == "q":
        console.print("\n  [dim]Goodbye.[/dim]\n")
        return

    # Start game
    state = get_initial_state()
    console.print(
        "\n  [dim]The storm seals the yacht. "
        "The investigation begins.[/dim]\n"
    )
    press_enter()
    game_loop(state)


if __name__ == "__main__":
    main()

