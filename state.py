# state.py
# Game state and helper functions for Dead Water

import random


# ─────────────────────────────────────────────
#  TRUST HELPER
# ─────────────────────────────────────────────

def trust_status(value):
    """Returns (colour, status_label) based on trust value."""
    if value >= 3:
        return "green", "Confident"
    elif value >= 1:
        return "yellow", "Cooperative"
    elif value == 0:
        return "white", "Neutral"
    elif value >= -3:
        return "red", "Guarded"
    else:
        return "red", "Hostile"


# ─────────────────────────────────────────────
#  INITIAL GAME STATE
# ─────────────────────────────────────────────

def get_initial_state():
    return {
        # Core counters
        "turn":                  1,
        "max_turns":             150,
        "actions_remaining":     2,
        "accusations_remaining": 2,
        "wrong_accusations":     0,
        "meeting_counter":       0,
        "next_meeting_turn":     14,
        "player_meeting_used":   False,
        "escalation_stage":      0,
        "last_accused_suspect":  None,

        # Player
        "identity_revealed": False,
        "current_room":      "upper_deck_corridor",

        # Suspects
        "suspects": {
            "gerald": {
                "name":       "Gerald Ashworth",
                "trust":      0,
                "location":   "main_saloon",
                "available":  True,
                "bluff_used": False,
                "lies_caught": [],
            },
            "dante": {
                "name":       "Dante Reyes",
                "trust":      0,
                "location":   "guest_cabin_2",
                "available":  True,
                "bluff_used": False,
                "lies_caught": [],
            },
            "priya": {
                "name":       "Priya Nair",
                "trust":      0,
                "location":   "library",
                "available":  True,
                "bluff_used": False,
                "lies_caught": [],
            },
            "nikolai": {
                "name":       "Nikolai Voss",
                "trust":      0,
                "location":   "dining_room",
                "available":  True,
                "bluff_used": False,
                "lies_caught": [],
            },
            "martin": {
                "name":       "Martin Holt",
                "trust":      0,
                "location":   "guest_cabin_1",
                "available":  True,
                "bluff_used": False,
                "lies_caught": [],
            },
            "thomas": {
                "name":       "Thomas Whitfield",
                "trust":      0,
                "location":   "bow_deck",
                "available":  True,
                "bluff_used": False,
                "lies_caught": [],
            },
        },

        # Crew
        "crew": {
            "marcus": {
                "name": "Marcus Webb",
                "location": "galley",
                "trust": 0,
                "interviewed": False,
            },
            "soames": {
                "name": "Dr. Harriet Soames",
                "location": "medical_bay",
                "trust": 0,
                "interviewed": False,
            },
            "captain": {
                "name": "Captain Owen Marsh",
                "location": "bridge",
                "trust": 0,
                "interviewed": False,
            },
        },

        # Clues
        "clues_found":          set(),
        "clues_destroyed":      set(),
        "clues_degraded":       set(),
        "evidence_connections": [],
        "contradictions_caught": set(),

        # Rooms
        "rooms_explored":        set(),
        "rooms_revisit_flagged": set(),
        "secured_locations":     set(),

        # Story flags
        "aconitine_identified":      False,
        "vial_found":                False,
        "router_log_found":          False,
        "priya_confession":          False,
        "priya_accused":             False,
        "thomas_meeting_admitted":   False,
        "documents_handed_over":     False,
        "dante_cover_blown":         False,
        "nikolai_identity_revealed": False,
        "captain_unlocked_routes":   False,
        "gerald_message_found":      False,
        "alderton_draft_found":      False,
        "martin_transfer_found":     False,
        "marcus_interviewed":        False,

        # Game status
        "game_over":   False,
        "game_result": None,
    }


# ─────────────────────────────────────────────
#  STATE HELPERS
# ─────────────────────────────────────────────

def change_trust(suspect_id, amount, state):
    """Change trust, enforce -5 to +5. Returns new value."""
    suspect = state["suspects"][suspect_id]
    new_trust = max(-5, min(5, suspect["trust"] + amount))
    suspect["trust"] = new_trust
    return new_trust


def is_suspect_available(suspect_id, state):
    """Returns True if suspect will engage with James."""
    trust = state["suspects"][suspect_id]["trust"]
    available = state["suspects"][suspect_id]["available"]
    return available and trust >= -3


def spend_action(state):
    """
    Use one action. Advances turn when both actions used.
    Returns True if a new turn started.
    """
    state["actions_remaining"] -= 1
    if state["actions_remaining"] <= 0:
        state["turn"] += 1
        state["actions_remaining"] = 2
        return True
    return False


def check_meeting_trigger(state):
    """Returns True if a meeting should trigger this turn."""
    return state["turn"] >= state["next_meeting_turn"]


def schedule_next_meeting(state):
    """Set the next meeting turn after one completes."""
    state["next_meeting_turn"] = state["turn"] + 14
    state["meeting_counter"] += 1


def add_clue(clue_id, state):
    """Add clue to found set. Returns True if newly found."""
    if clue_id not in state["clues_found"]:
        state["clues_found"].add(clue_id)
        return True
    return False


def check_isolation(state):
    """Returns True if all suspects are at -4 or below."""
    return all(
        s["trust"] <= -4
        for s in state["suspects"].values()
    )


def count_suspect_connections(suspect_id, state):
    """Count evidence board connections pointing at a suspect."""
    return sum(
        1 for conn in state["evidence_connections"]
        if conn[3] == suspect_id
    )