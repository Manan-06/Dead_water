# DEAD WATER — Build Workflow & Learning Plan
### A Step-by-Step Guide to Building the Game
### Version 1.0
---

> This document maps out the complete build process in order.
> Each phase has a clear goal, a list of what to learn,
> what to build, and what a working result looks like.
> Complete each phase fully before moving to the next.
> Every phase produces something you can run and see working.

---

# THE CORE PHILOSOPHY

**Learn by building, not by studying.**

You do not read about Rich for two hours and then start.
You build the simplest possible thing that uses Rich,
see it work, understand why it works, then build the
next thing on top of it.

Every phase ends with a runnable file.
Every runnable file does something visible and satisfying.
You are always making forward progress.

---

# OVERVIEW — THE 8 PHASES

```
PHASE 1 — Environment Setup          (1 session)
  Get Python, Rich, PyInstaller working.
  Run your first Rich display.

PHASE 2 — Game State Foundation      (1 session)
  Build the data structure that holds everything.
  No display yet. Just the skeleton.

PHASE 3 — The HUD & UI Layer         (2 sessions)
  Build the visual interface using Rich.
  Trust meters, turn counter, HUD panel.
  No game logic yet. Just the display.

PHASE 4 — Room & Action System       (2 sessions)
  Build the turn engine.
  Rooms explorable. Actions cost turns.
  Clues collected into notebook.

PHASE 5 — Suspect & Dialogue System  (3 sessions)
  Build the conversation menu.
  Trust changes. Topics unlock.
  Evidence presentations work.

PHASE 6 — Meeting System             (2 sessions)
  Meetings trigger at correct intervals.
  Statements display correctly.
  Interrogation window works.

PHASE 7 — Evidence Board & Accusation (2 sessions)
  Evidence board connections.
  Re-Check system.
  Accusation logic and thresholds.

PHASE 8 — Content, Polish & Build    (3 sessions)
  Fill in all dialogue content.
  Tampering system.
  Killer escalation.
  Endings.
  PyInstaller compile.
  README and submission package.
```

Total estimated sessions: **16 sessions**
Each session = 2–3 hours of focused work.

---

# PHASE 1 — ENVIRONMENT SETUP
*Goal: Everything installed, first Rich display running.*
*Duration: 1 session*

---

## WHAT TO LEARN

**Python basics you need to be comfortable with:**
If any of these feel uncertain, spend 20 minutes on them before Phase 2.

```python
# Variables and data types
name = "James"
trust = 0
clues_found = []
game_state = {}

# Dictionaries — the most important structure in this game
state = {
    "turn": 1,
    "gerald_trust": 0,
    "found_vial": False,
}
# Accessing and modifying:
state["turn"] += 1
state["found_vial"] = True

# Functions
def show_hud(state):
    print(f"Turn: {state['turn']}")

# If/elif/else
if state["gerald_trust"] >= 3:
    print("Gerald trusts you")
elif state["gerald_trust"] <= -4:
    print("Gerald refuses to talk")
else:
    print("Gerald is neutral")

# Lists and loops
clues = ["scotch_glass", "vial", "router_log"]
for clue in clues:
    print(clue)

# F-strings
turn = 47
print(f"Turn {turn} of 150")
```

**Rich basics — learn these four things only:**

```python
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich import print as rprint

console = Console()

# 1. Printing with colour
console.print("[bold cyan]DEAD WATER[/bold cyan]")
console.print("[red]Warning![/red]")
console.print("[green]Clue found.[/green]")

# 2. Panels (boxes around content)
console.print(Panel("Content here", title="Title", border_style="cyan"))

# 3. Tables
table = Table(title="Trust Meters")
table.add_column("Suspect")
table.add_column("Trust")
table.add_row("Gerald Ashworth", "+1")
table.add_row("Dante Reyes", "0")
console.print(table)

# 4. Rule (horizontal divider)
from rich.rule import Rule
console.print(Rule("TURN 1", style="cyan"))
```

## WHAT TO BUILD

Create a single file: `test_display.py`

```python
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.rule import Rule

console = Console()

# Test 1: Title
console.print(Panel(
    "[bold cyan]DEAD WATER[/bold cyan]\n"
    "[dim]A murder mystery aboard The Meridian[/dim]",
    border_style="cyan"
))

# Test 2: Trust table
table = Table(title="TRUST METERS", border_style="blue")
table.add_column("Suspect", style="white")
table.add_column("Trust", justify="center")
table.add_column("Status", style="dim")
table.add_row("Gerald Ashworth", "[yellow]+1[/yellow]", "Cooperative")
table.add_row("Dante Reyes",     "[white] 0[/white]",  "Neutral")
table.add_row("Priya Nair",      "[red]-1[/red]",      "Guarded")
console.print(table)

# Test 3: Turn info
console.print(Rule("TURN 47 / 150", style="cyan"))
console.print("[dim]Meeting in: 6 turns  |  Accusations: 2[/dim]")
```

## WORKING RESULT
Running `python test_display.py` shows a styled title panel,
a formatted trust table, and a turn counter line.
It looks like a real game interface, not a homework script.

---

# PHASE 2 — GAME STATE FOUNDATION
*Goal: A single Python file that holds all game data cleanly.*
*Duration: 1 session*

---

## WHAT TO LEARN

**Python dictionaries in depth:**

```python
# Nested dictionaries
suspects = {
    "gerald": {
        "name": "Gerald Ashworth",
        "trust": 0,
        "location": "main_saloon",
        "available": True,
        "bluff_used": False,
        "lies_caught": [],
    },
    "dante": {
        "name": "Dante Reyes",
        "trust": 0,
        "location": "guest_cabin_2",
        "available": True,
        "bluff_used": False,
        "lies_caught": [],
    }
}

# Accessing nested values
print(suspects["gerald"]["trust"])  # 0

# Modifying nested values
suspects["gerald"]["trust"] += 1

# Checking a condition across suspects
def is_isolated(suspects):
    return all(s["trust"] <= -5 for s in suspects.values())
```

**Python sets for tracking found clues:**

```python
# Sets are perfect for clue tracking — no duplicates
clues_found = set()
clues_found.add("scotch_glass")
clues_found.add("vial")

# Check if clue found
if "scotch_glass" in clues_found:
    print("You already have the glass sample.")
```

**Constants as dictionaries:**

```python
# Define all rooms once
ROOMS = {
    "richard_study": {
        "name": "Richard's Study",
        "deck": "top",
        "description": "Dark wood panelling. A displaced chair.",
        "connections": ["upper_deck_corridor", "richard_cabin"],
        "clues": ["scotch_glass_area", "displaced_chair",
                  "desk_calendar", "locked_drawer"],
    }
}
```

## WHAT TO BUILD

Create `state.py` — the single source of truth for all game data.

This file defines:
- Initial game state dictionary
- All suspect data
- All clue definitions (id, name, tier, room, unlock condition)
- All room definitions
- A `reset_state()` function for new games

```python
# state.py — skeleton structure

def get_initial_state():
    return {
        # CORE COUNTERS
        "turn": 1,
        "max_turns": 150,
        "accusations_remaining": 2,
        "meeting_counter": 0,
        "next_meeting_turn": 17,  # randomised 15-18
        "player_meeting_used": False,
        "identity_revealed": False,
        "escalation_stage": 0,   # 0, 1, 2, 3
        "wrong_accusations": 0,

        # SUSPECTS
        "suspects": {
            "gerald": {"name": "Gerald Ashworth",
                       "trust": 0, "available": True,
                       "bluff_used": False, "lies_caught": set()},
            "dante":  {"name": "Dante Reyes",
                       "trust": 0, "available": True,
                       "bluff_used": False, "lies_caught": set()},
            "priya":  {"name": "Priya Nair",
                       "trust": -1, "available": True,
                       "bluff_used": False, "lies_caught": set()},
            "nikolai":{"name": "Nikolai Voss",
                       "trust": 0, "available": True,
                       "bluff_used": False, "lies_caught": set()},
            "martin": {"name": "Martin Holt",
                       "trust": 0, "available": True,
                       "bluff_used": False, "lies_caught": set()},
            "thomas": {"name": "Thomas Whitfield",
                       "trust": 1, "available": True,
                       "bluff_used": False, "lies_caught": set()},
        },

        # CLUES
        "clues_found": set(),
        "clues_destroyed": set(),
        "clues_degraded": set(),
        "evidence_connections": [],  # list of (clue_a, clue_b, label) tuples

        # ROOMS
        "rooms_cleared": set(),
        "rooms_revisit_flagged": set(),
        "secured_locations": set(),  # max 2

        # STORY FLAGS
        "identity_revealed": False,
        "priya_confession": False,
        "thomas_meeting_admitted": False,
        "documents_handed_over": False,
        "dante_cover_blown": False,
        "nikolai_identity_revealed": False,
        "captain_unlocked_routes": False,
        "aconitine_identified": False,
        "vial_found": False,
        "router_log_found": False,
    }
```

## WORKING RESULT
`python -c "from state import get_initial_state; s = get_initial_state(); print(s['suspects']['gerald']['trust'])"` prints `0`.
The foundation exists. Nothing displays yet.

---

# PHASE 3 — THE HUD & UI LAYER
*Goal: A complete visual interface driven by state data.*
*Duration: 2 sessions*

---

## WHAT TO LEARN

**Rich Layout for multi-panel displays:**

```python
from rich.layout import Layout
from rich.panel import Panel

layout = Layout()
layout.split_column(
    Layout(name="header", size=3),
    Layout(name="main"),
    Layout(name="footer", size=5),
)
layout["header"].update(Panel("DEAD WATER"))
layout["main"].update(Panel("Story text goes here"))
layout["footer"].update(Panel("Actions go here"))

console.print(layout)
```

**Rich progress bars for trust meters:**

```python
from rich.progress import Progress, BarColumn, TextColumn

# Simple manual bar
def trust_bar(value):
    # value is -5 to +5
    filled = value + 5       # shift to 0-10 range
    bar = "█" * filled + "░" * (10 - filled)
    if value >= 3:
        color = "green"
    elif value <= -3:
        color = "red"
    else:
        color = "yellow"
    return f"[{color}]{bar}[/{color}] {value:+d}"
```

**Rich Columns for side-by-side display:**

```python
from rich.columns import Columns
console.print(Columns([panel1, panel2]))
```

## WHAT TO BUILD

**Session 1:** `ui.py` — all display functions

```python
# ui.py — what to build

def show_hud(state):
    """The always-visible top panel."""
    # Shows: turn counter, meeting countdown,
    # accusations remaining, secured locations

def show_trust_meters(state):
    """Trust table for all 6 suspects."""

def show_notebook(state, clues_data):
    """Formatted clue list organised by location."""

def show_evidence_board(state):
    """All manual connections the player has made."""

def show_room(room_id, rooms_data):
    """Room name, description, available actions."""

def show_action_menu(available_actions):
    """The action choices for this turn."""

def show_narrative(text):
    """Story text display with typing effect."""

def show_clue_found(clue):
    """Notification when a new clue is found."""

def clear_screen():
    """Clear and redraw."""
```

**Session 2:** Wire `ui.py` to `state.py`

Create `display_test.py` — loads fake state data
and renders every UI component so you can see
the full interface with placeholder content.

## WORKING RESULT
Running `display_test.py` shows the complete game
interface — HUD at top, trust meters, a room panel,
an action menu — all driven by state data.
No game logic yet. Just the display working perfectly.

---

# PHASE 4 — ROOM & ACTION SYSTEM
*Goal: The turn engine. Player can explore rooms,
actions cost turns, clues are collected.*
*Duration: 2 sessions*

---

## WHAT TO LEARN

**Python functions that modify and return state:**

```python
def spend_action(state):
    """Decrement available actions. New turn if 0."""
    state["actions_this_turn"] -= 1
    if state["actions_this_turn"] <= 0:
        state["turn"] += 1
        state["actions_this_turn"] = 2
        check_meeting_trigger(state)
    return state

def check_meeting_trigger(state):
    if state["turn"] >= state["next_meeting_turn"]:
        state["meeting_triggered"] = True
```

**Python input handling:**

```python
def get_player_choice(options):
    """
    options = [("A", "Explore the study"),
               ("B", "Talk to Gerald")]
    Returns the chosen key as lowercase string.
    """
    valid = {k.lower() for k, _ in options}
    while True:
        choice = input("  Your choice: ").strip().lower()
        if choice in valid:
            return choice
        print(f"  Please enter one of: {', '.join(v.upper() for v in valid)}")
```

**Clue unlock conditions:**

```python
# clues_data.py — define each clue
CLUES = {
    "scotch_glass": {
        "name": "Richard's Scotch Glass",
        "room": "richard_study",
        "tier": 1,
        "type": "Physical",
        "description": "Residue of an unknown compound coats the inside.",
        "requires_examine": True,    # needs Examine action not just Explore
        "unlock_condition": None,    # always available
        "revisit_triggers": [],      # clues that make this room revisitable
    },
    "vial": {
        "name": "Empty Glass Vial",
        "room": "priya_cabin",
        "tier": 2,
        "type": "Physical",
        "description": "Wrapped in tissue. Faint chemical smell. "
                       "Partial fingerprint on the base.",
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
    },
    "router_log": {
        "name": "Wifi Router Access Log",
        "room": "communications_room",
        "tier": 2,
        "type": "Documentary",
        "description": "Two devices logged. Dante's laptop in cabin. "
                       "Unregistered device on upper deck corridor at 18:43.",
        "requires_examine": True,   # needs specific Examine action
        "unlock_condition": None,
        "revisit_triggers": ["aconitine_identified"],
    },
}
```

## WHAT TO BUILD

**Session 1:** `rooms.py` and `clues_data.py`

- All 16 rooms defined with descriptions and clue lists
- All 30+ clues defined with their properties
- `explore_room(room_id, state)` function that returns
  available clues based on current evidence state
- `examine_object(clue_id, state)` function
- Revisit flagging logic

**Session 2:** `main.py` — the game loop skeleton

```python
# main.py — skeleton

def game_loop(state):
    while state["turn"] <= state["max_turns"]:

        # 1. Display HUD and current room
        ui.clear_screen()
        ui.show_hud(state)
        ui.show_room(state["current_room"])

        # 2. Build available actions for this turn
        actions = build_action_menu(state)

        # 3. Get player choice
        ui.show_action_menu(actions)
        choice = get_player_choice(actions)

        # 4. Execute action
        execute_action(choice, state)

        # 5. Check for meeting trigger
        if state.get("meeting_triggered"):
            run_meeting(state)

        # 6. Check win/loss conditions
        result = check_game_end(state)
        if result:
            run_ending(result, state)
            break

if __name__ == "__main__":
    state = get_initial_state()
    game_loop(state)
```

## WORKING RESULT
Running `main.py` starts the game. You are in the
upper deck corridor. You can choose Explore Study.
The study's Tier 1 clues appear in the notebook.
The turn counter increments. Revisit flags work.
The game is playable in its most basic form.

---

# PHASE 5 — SUSPECT & DIALOGUE SYSTEM
*Goal: Full conversation menus. Trust changes work.
Topics unlock based on evidence. Bluff system works.*
*Duration: 3 sessions*

---

## WHAT TO LEARN

**Nested conditional logic for dialogue:**

```python
def get_gerald_background_response(state):
    trust = state["suspects"]["gerald"]["trust"]
    if trust >= 5:
        return GERALD_DIALOGUES["background"]["full"]
    elif trust >= 3:
        return GERALD_DIALOGUES["background"]["high"]
    elif trust >= 1:
        return GERALD_DIALOGUES["background"]["mid"]
    elif trust == 0:
        return GERALD_DIALOGUES["background"]["neutral"]
    else:
        return GERALD_DIALOGUES["background"]["low"]
```

**Dialogue stored as data, not logic:**

```python
# dialogues/gerald.py
GERALD_DIALOGUES = {
    "background": {
        "low": "I'm a shareholder. Richard and I have known "
               "each other since university. That's all.",
        "neutral": "We built the company together. Or so I "
                   "believed for many years...",
        "mid": "Thirty years. We started with nothing — well, "
               "connections...",
        "high": "He was my friend once. That's the part I can "
                "never quite explain...",
        "full": "I loved him. In the way men of our generation "
                "love each other without saying so...",
    },
    "that_evening": {
        "low": "I was here. I had drinks and went to bed.",
        # etc.
    }
}
```

**Topic availability based on state:**

```python
def get_available_topics(suspect_id, state):
    topics = ["background", "that_evening", "other_suspects"]

    # Direct challenge only if Interrogate action
    # and relevant evidence exists
    if state["action_type"] == "interrogate":
        if suspect_id == "gerald":
            if "alderton_draft" in state["clues_found"]:
                topics.append("direct_challenge_fraud")

    # Evidence presentation topics
    for clue_id in state["clues_found"]:
        topic = f"present_{clue_id}"
        if is_relevant_to_suspect(clue_id, suspect_id):
            topics.append(topic)

    return topics
```

## WHAT TO BUILD

**Session 1:** `dialogues/` folder — all dialogue strings

One file per suspect:
`dialogues/gerald.py`, `dialogues/dante.py`, etc.
Each file is just a dictionary of strings.
No logic. Just the words.

**Session 2:** `suspects.py` — the conversation engine

```python
# suspects.py
def talk_to_suspect(suspect_id, state, action_type="talk"):
    """
    Main conversation function.
    Builds topic menu, handles choice,
    returns updated state.
    """

def apply_trust_change(suspect_id, change, state):
    """Modify trust, enforce -5/+5 limits."""

def check_lie_caught(suspect_id, topic, state):
    """Detect if this topic catches a lie."""

def handle_bluff(suspect_id, bluff_id, state):
    """Run bluff logic — believe or call it."""
```

**Session 3:** Wire conversations to game loop

- Talk/Interrogate options appear when in same room as suspect
- Evidence presentation works (show clue, see reaction)
- Trust meter updates visibly after each conversation
- Bluff option appears once, disappears after use

## WORKING RESULT
You can walk to the Main Saloon, Talk to Gerald,
see his trust-appropriate response to Background.
Show him the dinner notes. Watch his trust change.
Interrogate him on the fraud. His Direct Challenge
response appears. Trust drops -1. All visible in HUD.

---

# PHASE 6 — MEETING SYSTEM
*Goal: Meetings trigger correctly. Statements display.
Free interrogations work. Observations logged.*
*Duration: 2 sessions*

---

## WHAT TO LEARN

**Python functions that run a sequence:**

```python
def run_meeting(state):
    """Full meeting sequence."""
    ui.show_meeting_header(state["meeting_counter"])

    # Phase 1 — Statements
    for suspect_id in STATEMENT_ORDER:
        statement = get_meeting_statement(suspect_id, state)
        ui.show_suspect_statement(suspect_id, statement, state)
        log_observations(suspect_id, state)

    # Phase 2 — Free interrogations
    run_free_interrogations(state)

    # Phase 3 — Tampering check
    if state["wrong_accusations"] > 0:
        run_tampering_check(state)

    # Update meeting counter
    state["meeting_counter"] += 1
    state["next_meeting_turn"] = (
        state["turn"] + random.randint(15, 20)
    )
    state["meeting_triggered"] = False
```

**Conditional statements based on multiple flags:**

```python
def get_meeting_statement(suspect_id, state):
    """
    Returns the correct statement for this suspect
    at this meeting given current game state.
    """
    meeting_num = state["meeting_counter"]
    clues = state["clues_found"]
    flags = state  # the whole state is available

    if suspect_id == "priya":
        # Highest priority conditions first
        if state["priya_confession"]:
            return PRIYA_STATEMENTS["post_confession"][
                min(meeting_num, 6)]
        elif "vial" in clues and state["aconitine_identified"]:
            return PRIYA_STATEMENTS["vial_found_aconitine"]
        elif "vial" in clues:
            return PRIYA_STATEMENTS["vial_found"]
        else:
            return PRIYA_STATEMENTS["default"][
                min(meeting_num, 6)]
```

## WHAT TO BUILD

**Session 1:** `meetings.py`

- `run_meeting()` — full sequence
- `get_meeting_statement()` — conditional logic for all 6 suspects
- `run_free_interrogations()` — player picks 2 suspects, runs
  condensed conversation (2 questions, same menu as private talk)
- `log_observations()` — auto-adds Behavioural clues to notebook

**Session 2:** Meeting statement content

- All default statements for all 7 meetings for all suspects
- All conditional alternate statements
- All observation strings
- Wire player-called meeting to action menu

## WORKING RESULT
After 15–18 turns the screen transitions to Meeting 1.
All 6 suspects give statements. You pick 2 to interrogate.
Observations auto-log. Meeting ends, game resumes.
Statements evolve correctly by Meeting 2.

---

# PHASE 7 — EVIDENCE BOARD & ACCUSATION
*Goal: Manual clue connections. Re-Check system.
Accusation with evidence threshold.*
*Duration: 2 sessions*

---

## WHAT TO LEARN

**Storing connections as tuples in a list:**

```python
# A connection is (clue_a, clue_b, label, suspect_linked)
state["evidence_connections"].append(
    ("scotch_glass", "aconitine_identified",
     "Glass residue = aconitine", "dante")
)

# Count connections pointing at a suspect
def count_suspect_connections(suspect_id, state):
    return sum(
        1 for conn in state["evidence_connections"]
        if conn[3] == suspect_id
    )
```

**Auto-detecting contradictions in Re-Check:**

```python
CONTRADICTION_PAIRS = [
    # (clue_a, clue_b, contradiction_description, suspect_id)
    ("marcus_observations_log", "priya_lie_evening",
     "Marcus saw Priya on upper deck at 18:45 — "
     "contradicts her alibi", "priya"),
    ("router_log", "dante_lie_evening",
     "Burner phone on upper deck corridor at 18:43 — "
     "contradicts Dante's cabin alibi", "dante"),
]

def run_recheck(state):
    """Scan all found clues for unlinked contradictions."""
    new_contradictions = []
    for clue_a, clue_b, desc, suspect in CONTRADICTION_PAIRS:
        if (clue_a in state["clues_found"] and
            clue_b in state["clues_found"] and
            (clue_a, clue_b) not in state["caught_contradictions"]):
            new_contradictions.append((clue_a, clue_b, desc, suspect))
            state["caught_contradictions"].add((clue_a, clue_b))
    return new_contradictions
```

## WHAT TO BUILD

**Session 1:** `evidence.py`

- `connect_clues()` — manual connection with label
- `view_evidence_board()` — formatted display of all connections
- `run_recheck()` — auto-contradiction scanner
- `count_suspect_connections()` — for accusation threshold

**Session 2:** Accusation system in `main.py`

- Accuse action appears in menu when threshold met
- Accusation scene runs (confrontation dialogue for Dante)
- Wrong accusation consequences trigger
- Correct accusation triggers ending sequence

## WORKING RESULT
You can open the evidence board and see your connections.
Re-Check finds the glass-aconitine contradiction automatically.
Accusing Dante with 5 connections triggers the confrontation scene.
Accusing Gerald triggers wrong accusation consequences.

---

# PHASE 8 — CONTENT, POLISH & BUILD
*Goal: All content in. All systems connected.
Compiled to .exe. Submission ready.*
*Duration: 3 sessions*

---

## WHAT TO BUILD

**Session 1 — Fill all content**

At this point the engine works but dialogue strings
may be placeholders. Fill in:
- All dialogue from the dialogue documents
- All clue descriptions
- All room descriptions
- All meeting statements and evolution conditions
- Opening sequence screens
- All ending scenes

**Session 2 — Remaining systems + polish**

- Tampering system (`tampering.py`)
- Killer escalation Stage 1, 2, 3
- Dante's scripted Stage 2 movement
- Fatal event roll (Turn 120+)
- Isolation loss condition check
- Sound of rain / atmospheric text on title screen
- Turn pacing — add brief pause between narrative beats
- Typewriter effect on story text

**Session 3 — Build, test, package**

```bash
# Install PyInstaller
pip install pyinstaller

# Compile to single .exe
pyinstaller --onefile --console --name DeadWater main.py

# Test the .exe on a clean machine if possible
dist/DeadWater.exe

# Build installer with Inno Setup (optional brownie points)
# Download Inno Setup, use the setup.iss script from
# the earlier project files

# Create submission zip
zip -r DeadWater_submission.zip dist/DeadWater.exe README.md
```

## WORKING RESULT
`DeadWater.exe` runs on any Windows machine.
Full game playable start to finish.
All four endings reachable.
All loss conditions work.
Submission zip ready.

---

# LEARNING MAP — WHAT YOU NEED TO KNOW BY PHASE

```
PHASE 1:  Python basics (variables, dicts, functions, if/else)
          Rich: console.print, Panel, Table, Rule

PHASE 2:  Nested dictionaries
          Sets for clue tracking
          Constants as data dictionaries

PHASE 3:  Rich: Layout, Columns, custom formatting
          Functions that take state and return displays

PHASE 4:  Functions that modify state
          Input handling and validation
          While loops (the game loop)
          Data-driven design (clues as dictionaries)

PHASE 5:  Nested conditionals
          Dialogue stored as data not code
          Functions with multiple parameters
          String formatting for long text

PHASE 6:  Sequences of function calls
          Random for meeting interval variation
          Priority-ordered conditional logic

PHASE 7:  Tuples and lists of tuples
          List comprehensions (for counting connections)
          Sets for tracking caught contradictions

PHASE 8:  PyInstaller basics (one command)
          File organisation for packaging
          Testing and debugging
```

---

# RECOMMENDED RESOURCES

**Python:**
- docs.python.org/3/tutorial — official, thorough
- realpython.com — practical, project-based

**Rich:**
- rich.readthedocs.io — complete documentation
- github.com/Textualize/rich — examples in the README

**PyInstaller:**
- pyinstaller.org/en/stable/usage.html — basic usage
- One command is all you need: `pyinstaller --onefile main.py`

---

# SESSION CHECKLIST

Before each session:
```
□ Know what phase you are on
□ Know what the working result looks like
□ Have the relevant planning document open
```

After each session:
```
□ Can you run the file and see it working?
□ Does it match the working result description?
□ Commit your code (git or just zip a backup)
```

If stuck:
```
□ Read the error message carefully — it tells you the line
□ Print intermediate values to see what state holds
□ Build the smallest possible version of the thing first
□ Ask for help with the specific error, not the whole system
```

---

*Document version 1.0*
*This is the build guide. The game design bible is complete.*
*Start with Phase 1. Build one phase at a time.*
