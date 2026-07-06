from rich.console import Console
from rich.panel import Panel
from rich.rule import Rule
from state import (change_trust, is_suspect_available,
                   spend_action, add_clue)
from ui import (press_enter, get_choice, show_trust_change,
                show_clue_found, pause, clear, show_hud)
from data.clues_data import CLUES

console = Console()


# ─────────────────────────────────────────────
#  CORE CONVERSATION FUNCTION
# ─────────────────────────────────────────────

def talk_to_suspect(suspect_id, state, action_type="talk"):
    """
    Main conversation function.
    action_type: "talk" (no direct challenge)
                 "interrogate" (includes direct challenge, costs -1 trust)
    """
    from data.rooms_data import ROOMS

    suspect = state["suspects"][suspect_id]

    # Check availability
    if not is_suspect_available(suspect_id, state):
        console.print(
            f"\n  [red]{suspect['name']} turns away. "
            f"They will not speak to you.[/red]"
        )
        press_enter()
        return

    # Apply interrogation trust cost
    if action_type == "interrogate":
        new_trust = change_trust(suspect_id, -1, state)
        show_trust_change(suspect['name'], -1, new_trust)

    # Get dialogue module for this suspect
    dialogue = get_dialogue_module(suspect_id)
    if dialogue is None:
        # Placeholder for suspects without full dialogue yet
        console.print(Panel(
            f"[white]\"{suspect['name']} regards you carefully.\"\n\n"
            f"[dim]\"I don't have anything to say to you "
            f"at the moment, Detective.\"[/dim]",
            title=f"[cyan]{suspect['name']}[/cyan]",
            border_style="dim"
        ))
        press_enter()
        return

    # Run conversation loop
    run_conversation(suspect_id, state, action_type, dialogue)


def get_dialogue_module(suspect_id):
    """Load the dialogue module for a suspect."""
    try:
        if suspect_id == "gerald":
            from dialogues import gerald
            return gerald
        elif suspect_id == "priya":
            from dialogues import priya
            return priya
        elif suspect_id == "thomas":
            from dialogues import thomas
            return thomas
        elif suspect_id == "nikolai":
            from dialogues import nikolai
            return nikolai
        elif suspect_id == "martin":
            from dialogues import martin
            return martin
        elif suspect_id == "dante":
            from dialogues import dante
            return dante
        else:
            return None
    except ImportError:
        return None

# ─────────────────────────────────────────────
#  CONVERSATION LOOP
# ─────────────────────────────────────────────

def run_conversation(suspect_id, state, action_type, dialogue):
    """
    Runs the conversation menu loop for a suspect.
    Player picks topics until they choose to leave.
    """
    suspect = state["suspects"][suspect_id]

    while True:
        clear()
        show_hud(state)

        # Show suspect header
        trust = suspect["trust"]
        console.print(Panel(
            f"[bold white]{suspect['name']}[/bold white]\n"
            f"[dim]Trust: {trust:+d}  |  "
            f"Location: {suspect['location'].replace('_', ' ').title()}[/dim]",
            border_style="cyan"
        ))

        # Build topic menu
        topics = get_available_topics(
            suspect_id, state, action_type, dialogue
        )

        if not topics:
            console.print(
                "  [dim]There is nothing more to discuss.[/dim]"
            )
            press_enter()
            return

        # Show menu
        console.print(
            "\n  [bold yellow]What do you want to ask?[/bold yellow]\n"
        )
        menu_options = []
        for i, (topic_id, topic_label) in enumerate(topics):
            key = str(i + 1)
            console.print(f"  [cyan][{key}][/cyan]  {topic_label}")
            menu_options.append((key, topic_label))

        console.print(f"  [cyan][L][/cyan]  Leave")
        menu_options.append(("L", "Leave"))

        choice = get_choice(menu_options)

        if choice == "l":
            return

        # Get chosen topic
        topic_index = int(choice) - 1
        topic_id, _ = topics[topic_index]

        # Run the topic
        run_topic(topic_id, suspect_id, state, dialogue)


# ─────────────────────────────────────────────
#  TOPIC SYSTEM
# ─────────────────────────────────────────────

def get_available_topics(suspect_id, state, action_type, dialogue):
    topics = []

    standard = [
        ("background",     "Ask about their background"),
        ("that_evening",   "Ask about the evening of the murder"),
        ("other_suspects", "Ask what they've noticed about others"),
    ]
    topics.extend(standard)

    # Direct challenge available for both interrogate types
    if action_type in ("interrogate", "interrogate_meeting"):
        challenges = get_direct_challenges(suspect_id, state, dialogue)
        topics.extend(challenges)

    evidence_topics = get_evidence_topics(suspect_id, state, dialogue)
    topics.extend(evidence_topics)

    if not state["suspects"][suspect_id]["bluff_used"]:
        bluffs = get_bluff_topics(suspect_id, state, dialogue)
        topics.extend(bluffs)

    return topics


def talk_to_crew(crew_id, state):
    """
    Conversation system for crew members.
    Simpler than suspects — no trust system,
    just topic selection and clue unlocking.
    """
    from dialogues.crew import MARCUS, SOAMES, CAPTAIN
    from data.clues_data import CLUES

    crew_data = {
        "marcus": MARCUS,
        "soames": SOAMES,
        "captain": CAPTAIN,
    }

    crew_info = state["crew"][crew_id]
    dialogue = crew_data.get(crew_id)

    if not dialogue:
        console.print(
            f"\n  [dim]{crew_info['name']} nods but says nothing useful.[/dim]"
        )
        press_enter()
        return

    while True:
        clear()
        console.print(Panel(
            f"[bold white]{crew_info['name']}[/bold white]\n"
            f"[dim]Crew member — {crew_id.title()}[/dim]",
            border_style="cyan"
        ))

        # Build topic menu
        topics = dialogue["topics"]
        available = []

        for topic_id, topic_data in topics.items():
            # Check if requires a clue
            required_clue = topic_data.get("requires_clue")
            if required_clue and required_clue not in state["clues_found"]:
                continue

            # Check if requires a flag
            required_flag = topic_data.get("requires_flag")
            if required_flag and not state.get(required_flag):
                continue

            available.append((topic_id, topic_data))

        if not available:
            console.print(
                "  [dim]There is nothing more to discuss.[/dim]"
            )
            press_enter()
            return

        console.print(
            "\n  [bold yellow]What do you want to ask?[/bold yellow]\n"
        )
        menu_options = []
        for i, (topic_id, topic_data) in enumerate(available):
            key = str(i + 1)
            console.print(
                f"  [cyan][{key}][/cyan]  {topic_data['label']}"
            )
            menu_options.append((key, topic_id))

        console.print("  [cyan][L][/cyan]  Leave")
        menu_options.append(("L", "Leave"))

        choice = get_choice(menu_options)

        if choice == "l":
            return

        topic_id = menu_options[int(choice) - 1][1]
        topic_data = topics[topic_id]

        # Show response
        show_response(crew_info["name"], topic_data["response"])

        # Set flags
        unlock_flag = topic_data.get("unlocks_flag")
        if unlock_flag:
            state[unlock_flag] = True
            if unlock_flag == "marcus_interviewed":
                state["marcus_interviewed"] = True
            if unlock_flag == "aconitine_identified":
                console.print(
                    "\n  [green]Aconitine identified. "
                    "The poison is confirmed.[/green]"
                )

        # Unlock clue
        unlock_clue = topic_data.get("unlocks_clue")
        if unlock_clue and unlock_clue not in state["clues_found"]:
            from state import add_clue
            add_clue(unlock_clue, state)
            if unlock_clue in CLUES:
                show_clue_found(CLUES[unlock_clue])

        # Mark as interviewed
        crew_info["interviewed"] = True
        

def get_direct_challenges(suspect_id, state, dialogue):
    """
    Returns available direct challenge topics
    based on evidence found.
    """
    challenges = []
    if not hasattr(dialogue, 'DIRECT_CHALLENGES'):
        return challenges

    for challenge_id, challenge_data in dialogue.DIRECT_CHALLENGES.items():
        # Check if required evidence is found
        required = challenge_data.get("requires", [])
        if all(r in state["clues_found"] or
               state.get(r, False)
               for r in required):
            challenges.append((
                f"challenge_{challenge_id}",
                f"[red]Challenge:[/red] {challenge_data['label']}"
            ))

    return challenges

def _check_standard_flags(topic_id, suspect_id, trust_level, state):
    """Set story flags based on conversation outcomes."""

    # Priya confession — trust +5, that_evening topic
    if (suspect_id == "priya"
            and topic_id == "that_evening"
            and trust_level == "full"
            and not state.get("priya_confession")):
        state["priya_confession"] = True
        console.print(
            "\n  [green]Priya has told you everything.[/green]"
        )

    # Thomas admits private meeting — trust high+, that_evening
    if (suspect_id == "thomas"
            and topic_id == "that_evening"
            and trust_level in ("high", "full")
            and not state.get("thomas_meeting_admitted")):
        state["thomas_meeting_admitted"] = True

    # Nikolai reveals identity — trust high+, background
    if (suspect_id == "nikolai"
            and topic_id == "background"
            and trust_level in ("high", "full")
            and not state.get("nikolai_identity_revealed")):
        state["nikolai_identity_revealed"] = True
        console.print(
            "\n  [cyan]Nikolai Voss has revealed his true identity.[/cyan]"
        )

    # Dante cover blown — other_suspects at high trust with Nikolai
    if (suspect_id == "nikolai"
            and topic_id == "other_suspects"
            and trust_level in ("high", "full")
            and not state.get("dante_cover_blown")):
        state["dante_cover_blown"] = True


def _check_evidence_flags(clue_id, suspect_id, state):
    """Set story flags when specific evidence is presented."""

    # Aconitine identified — toxicology presented to Dr Soames
    if clue_id == "toxicology_kit":
        state["aconitine_identified"] = True

    # Vial found flag
    if clue_id == "scotch_glass_area" and suspect_id == "priya":
        state["vial_found"] = True

    # Gerald message found
    if clue_id == "gerald_phone":
        state["gerald_message_found"] = True

    # Thomas documents handed over
    if (clue_id == "thomas_envelope"
            and suspect_id == "thomas"
            and not state.get("documents_handed_over")):
        state["documents_handed_over"] = True
        console.print(
            "\n  [green]Thomas has handed over the original documents.[/green]"
        )

        
def get_evidence_topics(suspect_id, state, dialogue):
    """
    Returns topics for presenting found clues
    that are relevant to this suspect.
    """
    topics = []
    if not hasattr(dialogue, 'EVIDENCE_REACTIONS'):
        return topics

    for clue_id, reaction_data in dialogue.EVIDENCE_REACTIONS.items():
        if clue_id in state["clues_found"]:
            topics.append((
                f"evidence_{clue_id}",
                f"Present: {reaction_data['label']}"
            ))

    return topics


def get_bluff_topics(suspect_id, state, dialogue):
    """Returns available bluff options."""
    bluffs = []
    if not hasattr(dialogue, 'BLUFFS'):
        return bluffs

    for bluff_id, bluff_data in dialogue.BLUFFS.items():
        bluffs.append((
            f"bluff_{bluff_id}",
            f"[dim]Bluff:[/dim] {bluff_data['label']}"
        ))

    return bluffs


def run_topic(topic_id, suspect_id, state, dialogue):
    """Execute a conversation topic and handle consequences."""
    suspect = state["suspects"][suspect_id]
    trust = suspect["trust"]

    if trust >= 5:    trust_level = "full"
    elif trust >= 3:  trust_level = "high"
    elif trust >= 1:  trust_level = "mid"
    elif trust == 0:  trust_level = "neutral"
    else:             trust_level = "low"

    # Standard topics
    if topic_id in ("background", "that_evening", "other_suspects"):
        responses = getattr(dialogue, 'RESPONSES', {})
        topic_responses = responses.get(topic_id, {})
        response = topic_responses.get(
            trust_level,
            topic_responses.get("neutral", "[dim]They say nothing useful.[/dim]")
        )
        show_response(suspect["name"], response)

        # Flag wiring for standard topics
        _check_standard_flags(topic_id, suspect_id, trust_level, state)

    # Direct challenge
    elif topic_id.startswith("challenge_"):
        challenge_id = topic_id.replace("challenge_", "")
        handle_challenge(challenge_id, suspect_id, state, dialogue, trust_level)

    # Evidence presentation
    elif topic_id.startswith("evidence_"):
        clue_id = topic_id.replace("evidence_", "")
        handle_evidence(clue_id, suspect_id, state, dialogue, trust_level)

        # Flag wiring for evidence
        _check_evidence_flags(clue_id, suspect_id, state)

    # Bluff
    elif topic_id.startswith("bluff_"):
        bluff_id = topic_id.replace("bluff_", "")
        handle_bluff(bluff_id, suspect_id, state, dialogue, trust_level)


def handle_challenge(challenge_id, suspect_id, state, dialogue,
                     trust_level):
    """Handle a direct challenge topic."""
    challenges = dialogue.DIRECT_CHALLENGES.get(challenge_id, {})
    responses = challenges.get("responses", {})
    response = responses.get(
        trust_level,
        responses.get("neutral", "[dim]They deflect.[/dim]")
    )
    show_response(state["suspects"][suspect_id]["name"], response)

    # Check if this catches a lie
    if challenge_id in challenges.get("catches_lie", []):
        if challenge_id not in state["suspects"][suspect_id]["lies_caught"]:
            state["suspects"][suspect_id]["lies_caught"].append(challenge_id)
            new_trust = change_trust(suspect_id, 1, state)
            console.print(
                f"\n  [green]Contradiction caught. "
                f"Trust increases.[/green]"
            )
            show_trust_change(
                state["suspects"][suspect_id]["name"], 1, new_trust
            )


def handle_evidence(clue_id, suspect_id, state, dialogue, trust_level):
    """Handle presenting a clue to a suspect."""
    reactions = dialogue.EVIDENCE_REACTIONS.get(clue_id, {})
    responses = reactions.get("responses", {})
    response = responses.get(
        trust_level,
        responses.get("neutral", "[dim]They look at it carefully.[/dim]")
    )
    show_response(state["suspects"][suspect_id]["name"], response)

    # Trust change from evidence presentation
    trust_change = reactions.get("trust_change", 0)
    if trust_change != 0:
        new_trust = change_trust(suspect_id, trust_change, state)
        show_trust_change(
            state["suspects"][suspect_id]["name"],
            trust_change, new_trust
        )

    # Unlock new clue if reaction triggers it
    unlocks = reactions.get("unlocks_clue")
    if unlocks and unlocks not in state["clues_found"]:
        add_clue(unlocks, state)
        show_clue_found(CLUES[unlocks])


def handle_bluff(bluff_id, suspect_id, state, dialogue, trust_level):
    """Handle a bluff attempt."""
    bluffs = dialogue.BLUFFS.get(bluff_id, {})
    trust = state["suspects"][suspect_id]["trust"]

    # Mark bluff as used
    state["suspects"][suspect_id]["bluff_used"] = True

    # Higher trust = more likely to call the bluff
    if trust >= 1:
        response_key = "calls_it"
        trust_change = -2
    else:
        response_key = "believes_it"
        trust_change = 0

    responses = bluffs.get("responses", {})
    response = responses.get(
        response_key,
        "[dim]They look at you carefully.[/dim]"
    )
    show_response(state["suspects"][suspect_id]["name"], response)

    if trust_change != 0:
        new_trust = change_trust(suspect_id, trust_change, state)
        console.print(
            f"\n  [red]They saw through it. Trust drops.[/red]"
        )
        show_trust_change(
            state["suspects"][suspect_id]["name"],
            trust_change, new_trust
        )


# ─────────────────────────────────────────────
#  DISPLAY HELPER
# ─────────────────────────────────────────────

def show_response(name, text):
    """Display a suspect's dialogue response."""
    console.print()
    console.print(Rule(style="dim"))
    console.print(
        f"\n  [bold white]{name}:[/bold white]\n"
    )
    # Handle multi-paragraph responses
    paragraphs = text.strip().split("\n")
    for para in paragraphs:
        if para.strip():
            console.print(f"  [white]{para.strip()}[/white]")
        else:
            console.print()
    console.print()
    console.print(Rule(style="dim"))
    press_enter()