# meetings.py
# The passenger meeting system for Dead Water

from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from rich.table import Table
from state import change_trust, schedule_next_meeting
from ui import (clear, show_hud, show_trust_meters, press_enter,
                get_choice, pause, show_trust_change)
from suspects import talk_to_suspect
from state import change_trust, schedule_next_meeting, trust_status

console = Console()

# ─────────────────────────────────────────────
#  MEETING STATEMENTS
#  What each suspect says at each meeting
# ─────────────────────────────────────────────

def get_statement(suspect_id, meeting_num, state):
    """
    Returns the correct statement for a suspect
    at a given meeting number based on game state.
    Meeting numbers are 1-indexed.
    """
    clues = state["clues_found"]
    flags = state

    if suspect_id == "gerald":
        return get_gerald_statement(meeting_num, clues, flags)
    elif suspect_id == "dante":
        return get_dante_statement(meeting_num, clues, flags)
    elif suspect_id == "priya":
        return get_priya_statement(meeting_num, clues, flags)
    elif suspect_id == "nikolai":
        return get_nikolai_statement(meeting_num, clues, flags)
    elif suspect_id == "martin":
        return get_martin_statement(meeting_num, clues, flags)
    elif suspect_id == "thomas":
        return get_thomas_statement(meeting_num, clues, flags)
    return "[dim]They say nothing.[/dim]"


# ─────────────────────────────────────────────
#  GERALD'S STATEMENTS
# ─────────────────────────────────────────────

def get_gerald_statement(meeting_num, clues, state):

    # Post-confession or key revelations
    if "gerald_confession" in clues:
        return (
            "I knew. I said nothing. "
            "I don't have anything further to add."
        )

    # If phone message has been found and confronted
    if state.get("gerald_message_found"):
        return (
            "I've explained my movements to Detective Okafor. "
            "I have nothing further to say."
        )

    # Default by meeting number
    statements = {
        1: (
            "I've been with Calloway Maritime for thirty years. "
            "I want to see this resolved properly. "
            "I'll cooperate with whatever the investigation requires."
        ),
        2: (
            "I keep thinking about the last time I saw him. At dinner. "
            "He seemed — not himself. "
            "I thought it was the stress of the voyage. "
            "I should have said something."
        ),
        3: (
            "Has anyone else found it strange that we've heard very little "
            "about cause of death? I'm not suggesting anything. "
            "I simply think we deserve to know what we're investigating."
        ),
        4: (
            "I've said what I have to say. "
            "I don't have anything new to add."
        ),
        5: "I just want to go home.",
        6: "Whatever happens — I'm glad it's nearly over.",
        7: (
            "Something is happening on this yacht that isn't the investigation. "
            "I don't know what. "
            "I want to go somewhere with a lock on the door."
        ),
    }
    return statements.get(meeting_num, statements[5])


# ─────────────────────────────────────────────
#  DANTE'S STATEMENTS
# ─────────────────────────────────────────────

def get_dante_statement(meeting_num, clues, state):

    # Cover blown
    if state.get("dante_cover_blown"):
        return (
            "Since my background has apparently become a subject of discussion "
            "I want to state clearly that I deny any and all allegations "
            "of criminal affiliation. "
            "I will be seeking legal representation at the earliest opportunity."
        )

    # Escalation active — redirect toward red herrings
    if state.get("escalation_stage", 0) >= 1:
        redirects = {
            1: (
                "I've been giving some thought to the evening's timeline. "
                "It seems to me that the people with the most established "
                "grievances against Richard would be the logical starting point "
                "for any investigation."
            ),
            2: (
                "I notice Mr. Whitfield hasn't been forthcoming "
                "about his movements after dinner. That seems relevant."
            ),
            3: (
                "An investigation that has made an incorrect accusation "
                "is struggling. I think it's worth asking whether "
                "the correct conclusion is reachable with the evidence "
                "currently available."
            ),
        }
        stage = min(state.get("escalation_stage", 1), 3)
        return redirects.get(stage, redirects[3])

    # Default by meeting number
    statements = {
        1: (
            "I extend my sympathies to anyone close to Mr. Calloway. "
            "I hope the investigation reaches a swift conclusion. "
            "I'm happy to assist in whatever way is useful."
        ),
        2: (
            "I've been giving some thought to the evening's timeline. "
            "It seems to me that the people with the most established "
            "grievances against Richard would be the logical starting point."
        ),
        3: (
            "I notice that Mr. Whitfield has been somewhat evasive "
            "about his movements after dinner. "
            "I think that evasiveness is worth the investigation's attention."
        ),
        4: "I have nothing to add to what I have already said.",
        5: "I have nothing to add.",
        6: "I have nothing to add.",
        7: (
            "I notice we are approaching the end of whatever window "
            "this investigation has. I find that — clarifying."
        ),
    }
    return statements.get(meeting_num, statements[5])


# ─────────────────────────────────────────────
#  PRIYA'S STATEMENTS
# ─────────────────────────────────────────────

def get_priya_statement(meeting_num, clues, state):

    # After full confession
    if state.get("priya_confession"):
        if state.get("escalation_stage", 0) >= 1:
            return (
                "Listen to me. "
                "You have what you need. "
                "You had it before the accusation. "
                "Look at what you already found."
            )
        return (
            "I've told Detective Okafor everything I know. "
            "I have nothing further to add in this setting."
        )

    # Vial found and aconitine identified — she knows
    if state.get("vial_found") and state.get("aconitine_identified"):
        return (
            "I'm not feeling well. "
            "I'd like to be brief today if possible."
        )

    # Vial found but not yet identified
    if state.get("vial_found"):
        return (
            "I want to address something before it becomes a subject "
            "of speculation. Certain items have been found "
            "in connection with my cabin. I have an explanation. "
            "I would like the opportunity to give it properly."
        )

    # Default by meeting number
    statements = {
        1: (
            "I came on this voyage to address a legal matter "
            "relating to my settlement with Calloway Maritime. "
            "I had nothing to do with Richard Calloway's death "
            "and I intend to cooperate fully."
        ),
        2: (
            "I want to say something I think is important. "
            "Richard Calloway destroyed my career "
            "through deliberate fabrication of evidence. "
            "I had motive to harm him. "
            "I want that acknowledged openly rather than whispered about. "
            "I am telling you this because I have nothing to hide."
        ),
        3: (
            "Has the cause of death been confirmed formally? "
            "I think we all deserve to know "
            "what we're actually investigating here."
        ),
        4: (
            "I've said what I need to say. "
            "I'll wait for the investigation to reach its conclusion."
        ),
        5: (
            "The person responsible for what happened to Richard Calloway "
            "is going to try to make it impossible to prove. "
            "I think you should know that."
        ),
        6: "I'm ready for what comes next.",
        7: (
            "If something happens to Detective Okafor on this vessel "
            "before the harbour clears, everyone in this room "
            "knows what it means and who it means."
        ),
    }
    return statements.get(meeting_num, statements[5])


# ─────────────────────────────────────────────
#  NIKOLAI'S STATEMENTS
# ─────────────────────────────────────────────

def get_nikolai_statement(meeting_num, clues, state):

    # Identity revealed
    if state.get("nikolai_identity_revealed"):
        if state.get("escalation_stage", 0) >= 1:
            return (
                "I want to say directly: Dante Reyes is a Salazar "
                "cartel operative. I cannot tell you everything I know "
                "in this room. But I can tell you that."
            )
        return (
            "You all know now who I am and why I was here. "
            "My investigation and Richard Calloway's death are connected. "
            "I don't yet know how. "
            "I'm trying to find out alongside the rest of you."
        )

    # Default by meeting number
    statements = {
        1: (
            "I want to express my full cooperation with this investigation. "
            "I believe the truth will emerge through proper procedure. "
            "I am confident of that."
        ),
        2: (
            "I've been reviewing the evening's timeline in my own mind. "
            "The question of when exactly Richard became unwell "
            "seems important. "
            "Has the medical officer been able to narrow that window?"
        ),
        3: (
            "I notice that Mr. Reyes has been consistently directing "
            "this meeting's attention toward other people in this room. "
            "I think that pattern is worth observing."
        ),
        4: (
            "From a professional standpoint — this investigation "
            "has identified the right general area. "
            "The specific individual is within reach. "
            "I have confidence in that."
        ),
        5: (
            "Dante Reyes. That is my professional assessment. "
            "I have no authority here. "
            "I am telling you what I know."
        ),
        6: (
            "The evidence is in place. The conclusion is close."
        ),
        7: (
            "I want it on record — in whatever record exists — "
            "that Dante Reyes is a Salazar cartel operative. "
            "That is my formal intelligence assessment."
        ),
    }
    return statements.get(meeting_num, statements[5])


# ─────────────────────────────────────────────
#  MARTIN'S STATEMENTS
# ─────────────────────────────────────────────

def get_martin_statement(meeting_num, clues, state):

    # Alderton draft found — partial disclosure
    if state.get("alderton_draft_found"):
        return (
            "I've told Detective Okafor the complete picture "
            "of my situation. I have nothing further to add "
            "except that the financial architecture of "
            "Richard Calloway's affairs will be relevant "
            "to any prosecution that results from this investigation. "
            "I am prepared to assist with that."
        )

    # Default by meeting number
    statements = {
        1: (
            "I want to be helpful in whatever way I can. "
            "My role here was administrative and I'm happy to "
            "provide whatever financial records or documentation "
            "might assist the investigation."
        ),
        2: (
            "I've been thinking about whether there are financial aspects "
            "of Mr. Calloway's affairs that might be relevant here. "
            "I'm trying to decide how much I can appropriately share."
        ),
        3: (
            "I want to say something I haven't said yet. "
            "Richard was building a legal case against me. "
            "I found out two months ago. "
            "I came on this voyage — I'm still not entirely sure why. "
            "But you should know that because it's relevant."
        ),
        4: (
            "I've told Detective Okafor the complete picture. "
            "I have nothing further to add in this forum."
        ),
        5: (
            "I've said what I needed to say. "
            "I'll wait for the investigation to conclude."
        ),
        6: (
            "I'll be a full witness for the prosecution. "
            "Whatever is needed."
        ),
        7: (
            "The router logs. The carry case. "
            "The Clerkenwell records. Connect them."
        ),
    }
    return statements.get(meeting_num, statements[5])


# ─────────────────────────────────────────────
#  THOMAS'S STATEMENTS
# ─────────────────────────────────────────────

def get_thomas_statement(meeting_num, clues, state):

    # Documents handed over
    if state.get("documents_handed_over"):
        return (
            "I have nothing further to conceal. "
            "I've given what I have. "
            "The rest is for the investigation to determine."
        )

    # Private meeting admitted
    if state.get("thomas_meeting_admitted"):
        return (
            "I have told the detective that I met privately "
            "with Richard on the evening of his death. "
            "I want that on record in this room as well."
        )

    # Default by meeting number
    statements = {
        1: (
            "I came on this voyage to address a historical matter "
            "with Richard Calloway. His death before that conversation "
            "could take place is a source of considerable unresolved feeling. "
            "I will cooperate with the investigation in full."
        ),
        2: (
            "I want to say something about Richard Calloway "
            "that I think is relevant. He was not the man "
            "his public image suggested. He was also not simply a villain. "
            "He was a person who made choices across forty years "
            "that compounded into something irreversible."
        ),
        3: (
            "I have documents that may be relevant to this investigation. "
            "I've been deciding whether to hand them over."
            "\n"
            "I've decided that I should."
        ),
        4: (
            "I have nothing further to conceal. "
            "I've given what I have. "
            "The rest is yours to do with as you see fit."
        ),
        5: "We are close to the end of this.",
        6: "Finish it.",
        7: (
            "Whatever happens — it is already known. "
            "The truth of it. Someone in this room has understood it. "
            "That can't be undone."
            "\n"
            "Do what you came here to do."
        ),
    }
    return statements.get(meeting_num, statements[5])


# ─────────────────────────────────────────────
#  MEETING OBSERVATIONS
#  Behavioural clues logged automatically
# ─────────────────────────────────────────────

MEETING_OBSERVATIONS = {
    1: [
        "Gerald glances at Dante twice during Dante's statement — quickly, away fast.",
        "Priya's arms are folded throughout. She does not look at Dante.",
        "Dante makes brief eye contact with each person in the room — methodical, not social.",
        "Nikolai's notepad is open. He writes during other people's statements.",
        "Martin's hands are flat on the table. He is very still.",
        "Thomas watches the room rather than speaking into it.",
    ],
    2: [
        "Gerald's hands are unsteady when he pours a drink.",
        "Dante looks at the table during Thomas's statement.",
        "Priya reads the room after her motive statement — checking if it's working.",
        "Nikolai writes more during Dante's statement than during others.",
        "Martin glances at Priya when he mentions the Nair case.",
        "Thomas's statement generates visible reactions — log them all.",
    ],
    3: [
        "Dante looks at Thomas's envelope longer than anyone else before looking away.",
        "When Nikolai names Dante directly, Dante looks at him for the first time.",
        "Thomas nods slightly when Nikolai points at Dante.",
        "Priya checks whether aconitine has been identified — her question reveals this.",
        "Martin is calmer than previous meetings.",
        "Gerald watches Dante during Dante's statement.",
    ],
    4: [
        "Nikolai and Martin exchange a brief glance at the start of the meeting.",
        "Martin's hands are no longer flat on the table — he has made a decision.",
        "Priya closes her eyes briefly during Thomas's closing speech.",
        "Gerald is drinking less — he is more watchful now.",
        "Dante sits slightly further back from the table than before.",
        "Thomas looks around the room slowly before speaking.",
    ],
    5: [
        "Gerald watches Dante then deliberately stops — he is frightened of Dante now.",
        "Priya finally looks at Dante directly for the first time.",
        "Dante arrives slightly late from the direction of the communications room.",
        "Martin is the calmest person in the room.",
        "Nikolai watches Dante throughout the entire meeting.",
        "Thomas says very little but misses nothing.",
    ],
}


# ─────────────────────────────────────────────
#  SUSPECT ORDER FOR STATEMENTS
# ─────────────────────────────────────────────

STATEMENT_ORDER = [
    "gerald", "dante", "priya", "nikolai", "martin", "thomas"
]


# ─────────────────────────────────────────────
#  MAIN MEETING FUNCTION
# ─────────────────────────────────────────────

def run_meeting(state):
    """
    Run a full passenger meeting.
    Phase 1: Statements
    Phase 2: Observations
    Phase 3: Free interrogations (2)
    Phase 4: Tampering check (post-accusation only)
    """
    state["meeting_counter"] += 1
    meeting_num = state["meeting_counter"]

    clear()

    # Meeting header
    console.print(Panel(
        f"[bold white]PASSENGER MEETING {meeting_num}[/bold white]\n"
        f"[dim]All suspects have assembled in the dining room.\n"
        f"Listen carefully. Watch their reactions.[/dim]",
        border_style="yellow",
        title="[yellow]MEETING CALLED[/yellow]"
    ))
    press_enter()

    # ── PHASE 1 — STATEMENTS ──────────────────
    clear()
    show_hud(state)
    console.print(Rule("[yellow]STATEMENTS[/yellow]", style="yellow"))
    console.print(
        "\n  [dim]Each suspect gives an opening statement. "
        "Listen carefully.[/dim]\n"
    )

    for suspect_id in STATEMENT_ORDER:
        suspect = state["suspects"][suspect_id]
        statement = get_statement(suspect_id, meeting_num, state)

        console.print(Panel(
            f"[white]{statement}[/white]",
            title=f"[cyan]{suspect['name']}[/cyan]",
            border_style="dim"
        ))
        pause(0.5)

    press_enter()

    # ── PHASE 2 — OBSERVATIONS ────────────────
    clear()
    show_hud(state)
    console.print(Rule("[yellow]OBSERVATIONS[/yellow]", style="yellow"))
    console.print(
        "\n  [dim]You observe the room. "
        "Reactions and body language are noted.[/dim]\n"
    )

    observations = MEETING_OBSERVATIONS.get(
        min(meeting_num, 5), MEETING_OBSERVATIONS[5]
    )
    for obs in observations:
        console.print(f"  [dim]•[/dim] [white]{obs}[/white]")
        pause(0.3)

    # Auto-log observations as behavioural clues
    obs_clue_id = f"meeting_{meeting_num}_observations"
    if obs_clue_id not in state["clues_found"]:
        state["clues_found"].add(obs_clue_id)

    press_enter()

    # ── PHASE 3 — FREE INTERROGATIONS ─────────
    clear()
    show_hud(state)
    console.print(Rule("[yellow]INTERROGATION[/yellow]", style="yellow"))
    console.print(
        "\n  [bold yellow]You may interrogate 2 suspects "
        "at no trust cost.[/bold yellow]\n"
        "  [dim]Choose carefully.[/dim]\n"
    )

    interrogations_left = 2

    while interrogations_left > 0:
        console.print(
            f"\n  [dim]Interrogations remaining: "
            f"{interrogations_left}[/dim]\n"
        )

        # Build suspect selection menu
        options = []
        console.print()
        for i, suspect_id in enumerate(STATEMENT_ORDER):
            suspect = state["suspects"][suspect_id]
            trust = suspect["trust"]
            colour, status = trust_status(suspect["trust"])
            key = str(i + 1)
            console.print(
                f"  [cyan][{key}][/cyan]  {suspect['name']}"
                f"  [dim]Trust:[/dim] [{colour}]{trust:+d} ({status})[/{colour}]"
            )
            options.append((key, suspect["name"]))

        console.print(f"  [cyan][S][/cyan]  Skip — end interrogations")
        options.append(("S", "Skip — end interrogations"))

        choice = get_choice(options)

        if choice == "s":
            break

        # Get chosen suspect
        idx = int(choice) - 1
        suspect_id = STATEMENT_ORDER[idx]

        # Run interrogation — no trust cost at meetings
        console.print(
            f"\n  [dim]Meeting interrogation — no trust cost.[/dim]"
        )
        talk_to_suspect(suspect_id, state, action_type="interrogate_meeting")
        interrogations_left -= 1

    # ── PHASE 4 — TAMPERING CHECK ─────────────
    if state.get("wrong_accusations", 0) > 0:
        run_tampering_check(state, meeting_num)

    # Schedule next meeting
    schedule_next_meeting(state)
    state["meeting_triggered"] = False

    console.print(Panel(
        "[dim]The meeting concludes. Suspects return to their assigned areas.[/dim]",
        border_style="yellow"
    ))
    press_enter()


# ─────────────────────────────────────────────
#  TAMPERING SYSTEM
# ─────────────────────────────────────────────

TAMPERABLE_BY = {
    "dante": [
        "router_log", "dante_business_cards", "dante_carry_case",
        "cigarette_end",
    ],
    "priya": [
        "priya_it_memo", "priya_notebook", "stern_tissue",
        "gerald_note",
    ],
}


def run_tampering_check(state, meeting_num):
    """
    After a wrong accusation, tamperers may destroy
    undiscovered clues connected to their secrets.
    """
    import random

    wrong = state.get("wrong_accusations", 0)
    if wrong == 0:
        return

    # Who can tamper
    tamperers = ["dante", "priya"]

    # Add wrongly accused suspect if applicable
    last_accused = state.get("last_accused_suspect")
    if last_accused and last_accused not in tamperers:
        tamperers.append(last_accused)

    # Escalation stage affects probabilities
    stage = state.get("escalation_stage", 0)
    destroy_chance = 0.20 if stage < 2 else 0.35
    degrade_chance = 0.30

    tampered_any = False

    for tamperer in tamperers:
        clues_to_check = TAMPERABLE_BY.get(tamperer, [])

        for clue_id in clues_to_check:
            # Only tamper with undiscovered clues
            if clue_id in state["clues_found"]:
                continue
            if clue_id in state["clues_destroyed"]:
                continue

            # Check if room is secured
            from data.clues_data import CLUES
            if clue_id in CLUES:
                room = CLUES[clue_id]["room"]
                if room in state["secured_locations"]:
                    continue

            # Roll for tampering
            roll = random.random()
            if roll < destroy_chance:
                state["clues_destroyed"].add(clue_id)
                tampered_any = True
            elif roll < destroy_chance + degrade_chance:
                state["clues_degraded"].add(clue_id)
                tampered_any = True

    if tampered_any:
        console.print(Panel(
            "[yellow]During the meeting, someone moved through "
            "the yacht.[/yellow]\n"
            "[dim]Evidence may have been disturbed.[/dim]",
            border_style="red",
            title="[red]WARNING[/red]"
        ))
        pause(1.5)