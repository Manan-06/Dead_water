# dialogues/crew.py
# Dialogue for crew members — Marcus, Dr. Soames, Captain Marsh

# ─────────────────────────────────────────────
#  MARCUS WEBB — THE STEWARD
# ─────────────────────────────────────────────

MARCUS = {
    "topics": {
        "evening_drink": {
            "label": "Tell me about Richard's evening drink routine",
            "response": (
                "Every evening without fail. Half past six I prepare it —\n"
                "Glenfarclas 25, single measure, no ice, the good crystal.\n"
                "Goes on the silver tray on the sideboard in the upper deck\n"
                "corridor, just outside his study door.\n"
                "He collects it himself at half past seven.\n"
                "Always exactly half past seven.\n\n"
                "I collected the tray the following morning.\n"
                "The glass was in a slightly different position\n"
                "than I'd left it.\n"
                "I noticed because I always put it at the near end of the tray.\n"
                "It was at the far end.\n"
                "Someone had moved it and put it back.\n\n"
                "I didn't think anything of it at the time."
            ),
            "unlocks_flag": "marcus_interviewed",
            "unlocks_clue": "tray_position",
        },
        "that_evening": {
            "label": "Walk me through everything you saw last night",
            "response": (
                "Dinner service at 20:00. Mr. Calloway came down at 20:25,\n"
                "which was late for him. He seemed off-colour. Pale.\n"
                "Said he had a headache.\n\n"
                "Late rounds at midnight. Mr. Voss and Mr. Holt were\n"
                "still in the lounge, talking quietly.\n"
                "I brought them a second round.\n\n"
                "Upper deck at 00:40. The study light was on.\n"
                "I knocked — no answer. Door was unlocked.\n"
                "That's when I found him."
            ),
            "unlocks_flag": None,
            "unlocks_clue": "marcus_service_log",
        },
        "observations": {
            "label": "What else did you notice about the guests?",
            "response": (
                "Miss Nair. Upper deck corridor, quarter to seven\n"
                "in the evening. She had no reason to be there —\n"
                "the library's on the main deck.\n\n"
                "Mr. Reyes. His cabin light was on from before dinner\n"
                "but no sounds from inside until his call started\n"
                "at half nine.\n\n"
                "Mr. Whitfield. He came back from the upper deck\n"
                "at quarter to eleven looking shaken.\n"
                "Not frightened. Shaken. Like someone who had\n"
                "received news they hadn't expected."
            ),
            "unlocks_flag": None,
            "unlocks_clue": "crew_observations",
        },
    }
}

# ─────────────────────────────────────────────
#  DR. HARRIET SOAMES — MEDICAL OFFICER
# ─────────────────────────────────────────────

SOAMES = {
    "topics": {
        "cause_of_death": {
            "label": "What do you think happened to Richard Calloway?",
            "response": (
                "Cardiac arrest is my preliminary assessment.\n"
                "I want to be precise about the word preliminary.\n\n"
                "Richard Calloway had no documented cardiac history.\n"
                "His pre-voyage medical, which I conducted three weeks ago,\n"
                "was normal. Blood pressure slightly elevated — nothing\n"
                "unusual for a man of 63 under stress.\n\n"
                "The symptom progression gives me pause.\n"
                "Dizziness, nausea beginning between 19:30 and 20:00\n"
                "based on his appearance at dinner.\n"
                "Progressive at the table. Rapid deterioration after.\n"
                "Cardiac event at approximately 00:30.\n\n"
                "That progression is compressed.\n"
                "Faster than I would expect from natural causes."
            ),
            "unlocks_flag": None,
            "unlocks_clue": "medical_report",
        },
        "body_examination": {
            "label": "Can you examine the body more carefully?",
            "response": (
                "The fingertips."
                "\n\n"
                "There is a slight discolouration — peripheral\n"
                "circulatory failure. I noted it and set it aside\n"
                "because it can occur in cardiac events.\n\n"
                "But in combination with the progression timeline...\n\n"
                "That is an aconitine marker. Specifically aconitine.\n"
                "I should have been more specific in my initial assessment."
            ),
            "unlocks_flag": None,
            "unlocks_clue": "body_examination",
        },
        "toxicology": {
            "label": "Run a toxicology test on the glass residue",
            "response": (
                "Aconitine.\n\n"
                "Extracted from Aconitum — monkshood, wolfsbane.\n"
                "One of the oldest poisons in recorded history.\n"
                "Colourless, nearly tasteless in alcohol.\n\n"
                "This was deliberate. Very deliberate.\n"
                "Someone knew exactly what they were doing."
            ),
            "unlocks_flag": "aconitine_identified",
            "unlocks_clue": "toxicology_kit",
            "requires_clue": "scotch_glass_area",
        },
    }
}

# ─────────────────────────────────────────────
#  CAPTAIN OWEN MARSH
# ─────────────────────────────────────────────

CAPTAIN = {
    "topics": {
        "yacht_layout": {
            "label": "Tell me about the yacht — areas I should know about",
            "response": (
                "The Meridian is 58 metres. Three main decks,\n"
                "two below-deck spaces. Every room accessible\n"
                "from the internal corridor system.\n\n"
                "The study is soundproofed. Mr. Calloway had it done\n"
                "specifically. He conducted confidential conversations\n"
                "in there and didn't want the sound carrying.\n\n"
                "The communications room has the only external\n"
                "signal capability. Everything else is internal.\n"
                "In this storm, satellite is degraded.\n"
                "The wifi router runs on internal power — functioning normally."
            ),
            "unlocks_flag": None,
            "unlocks_clue": None,
        },
        "boarding": {
            "label": "Tell me about when everyone boarded",
            "response": (
                "Mr. Calloway boarded first, as always.\n"
                "His guests arrived over a two-hour window.\n\n"
                "Reyes arrived with minimal luggage — one carry case\n"
                "he kept with him rather than sending to storage.\n"
                "I noted it because we log everything.\n\n"
                "Whitfield arrived last. He seemed — prepared.\n"
                "Like a man who had packed carefully for a specific purpose."
            ),
            "unlocks_flag": None,
            "unlocks_clue": "passenger_manifest",
        },
        "routes": {
            "label": "Tell me about the West African shipping routes",
            "response": (
                "I've been with this vessel for twenty-two years.\n"
                "I know what the manifests said.\n"
                "I know what was in the containers.\n"
                "Those are two different things.\n\n"
                "I sailed those routes because I was paid to sail them\n"
                "and because Mr. Calloway made it clear that questions\n"
                "were not part of the arrangement.\n\n"
                "I am telling you this because he is dead\n"
                "and I am not willing to end my career\n"
                "protecting a dead man's secrets.\n\n"
                "I am not a good man. But I am not a murderer."
            ),
            "unlocks_flag": "captain_unlocked_routes",
            "unlocks_clue": "route_charts",
            "requires_flag": "identity_revealed",
        },
    }
}