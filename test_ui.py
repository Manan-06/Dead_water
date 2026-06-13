from state import get_initial_state, change_trust, add_clue
from ui import (clear, show_hud, show_trust_meters,
                show_evidence_board, show_title_screen,
                show_trust_change, show_clue_found)

# Fake rooms data for testing
ROOMS = {
    "upper_deck_corridor": {
        "name": "Upper Deck Corridor",
        "deck": "top",
        "description": "The corridor outside Richard's study. "
                       "The silver tray sits on the sideboard."
    }
}

# Fake clue for testing
TEST_CLUE = {
    "name": "Richard's Scotch Glass",
    "type": "Physical",
    "tier": 1,
    "description": "Residue of an unknown compound coats the inside.",
    "room": "upper_deck_corridor"
}

s = get_initial_state()

# Test title screen
show_title_screen()
input("Press enter to continue...")

# Test HUD
clear()
show_hud(s)

# Test trust meters — all neutral at start
show_trust_meters(s)

# Change some trust values and show again
change_trust("gerald", 3, s)
change_trust("dante", -4, s)
change_trust("priya", 2, s)
show_trust_change("Gerald Ashworth", 3, 3)
show_trust_meters(s)

# Test clue found notification
add_clue("scotch_glass", s)
show_clue_found(TEST_CLUE)

# Test evidence board empty
show_evidence_board(s)

# Add a connection and show board
s["evidence_connections"].append((
    "scotch_glass", "aconitine_identified",
    "Glass residue matches aconitine compound", "dante"
))
show_evidence_board(s)
