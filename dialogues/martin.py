# dialogues/martin.py
# All dialogue for Martin Holt

RESPONSES = {

    "background": {
        "low": (
            "I'm a chartered accountant. "
            "I manage Mr. Calloway's personal financial holdings. "
            "Investment portfolios, property, estate planning. "
            "Standard private client work."
        ),
        "neutral": (
            "Nineteen years. I started managing a small property "
            "portfolio for him. It grew. The work grew with it. "
            "He was demanding, precise, and very loyal to people "
            "who served him well. As long as they continued to serve him."
        ),
        "mid": (
            "He trusted me with things that required absolute discretion. "
            "I provided that discretion. For nineteen years I told myself "
            "that was a professional quality, not a moral compromise."
            "\n"
            "I'm less certain of that distinction than I used to be."
        ),
        "high": (
            "The financial structures I manage — the offshore entities, "
            "the Channel Islands accounts, the shell companies — "
            "they are not investment portfolios."
            "\n"
            "I want to be precise about that now. "
            "They are structures designed to receive, hold, and move money "
            "that cannot be accounted for through legitimate channels."
            "\n"
            "I have known that for years. "
            "I chose to keep managing them because the alternative "
            "was to admit what I had been doing and lose everything."
        ),
        "full": (
            "Richard found me when I was 33, moderately talented, "
            "not especially ambitious, and looking for work that was interesting. "
            "He offered me work that was very interesting. "
            "By the time I understood what the interest consisted of, "
            "I was in deep enough that leaving cleanly was impossible."
            "\n"
            "I'm not asking for sympathy. "
            "I'm trying to give you the accurate version "
            "so you can use it properly."
        ),
    },

    "that_evening": {
        "low": (
            "In my cabin, then the lounge. "
            "I spoke to Mr. Voss briefly. "
            "I went to bed early. I didn't see anything relevant."
        ),
        "neutral": (
            "I stayed in the public areas. "
            "Spoke to Nikolai Voss — the Estonian gentleman — "
            "for some time. We found we had something in common."
        ),
        "mid": (
            "Voss and I spoke for about three hours. "
            "We were careful with each other at first. "
            "Both of us carrying things we didn't want to put "
            "on the table fully. But we got to a point where "
            "the conversation became more honest. More useful."
        ),
        "high": (
            "Voss told me he was being blackmailed. "
            "He didn't say by whom, but the description of the method — "
            "the collection structure, the channel — I recognised it. "
            "I manage those structures. "
            "Or I managed one that matches his description."
            "\n"
            "I didn't tell him that directly. I told him enough "
            "that he understood the blackmailer was connected to Richard. "
            "I think that was the right thing to do."
        ),
        "full": (
            "Richard set up a blackmail collection account two years ago. "
            "I processed the initial structure without asking questions "
            "because I never asked questions."
            "\n"
            "After our conversation, Voss and I both understood "
            "what Richard had been doing — using information he held "
            "over people to collect money. "
            "Running a systematic blackmail operation "
            "in parallel with his legitimate crimes."
            "\n"
            "We stayed in that lounge until after midnight. "
            "Neither of us had the heart to go anywhere else."
        ),
    },

    "other_suspects": {
        "low": (
            "I don't notice other people. It's a professional habit."
        ),
        "neutral": (
            "Ashworth is frightened. Not of the investigation — "
            "of something he already knows. "
            "There's a difference."
        ),
        "mid": (
            "The woman — Nair — she is angry but she is also frightened. "
            "Those two things together mean someone who has done something "
            "they didn't fully understand at the time."
            "\n"
            "In financial terms we call it a transaction "
            "whose full terms weren't disclosed."
        ),
        "high": (
            "Reyes."
            "\n"
            "He reminds me of the kind of counterparty who arrives "
            "at a negotiation having already decided the outcome. "
            "Calm because the uncertainty that makes other people anxious "
            "doesn't apply to them."
            "\n"
            "I've seen that in business. It usually means someone "
            "who has information nobody else has. "
            "Or has done something nobody else knows about."
        ),
        "full": (
            "I've been looking at the financial picture since Richard died. "
            "Running through what I know about the people on this yacht "
            "and what their exposure would be."
            "\n"
            "Reyes had the most to lose with Richard alive "
            "and switching suppliers. "
            "And Reyes is the kind of person who addresses losses "
            "like that professionally."
            "\n"
            "I am a man who spent nineteen years not asking "
            "the right questions. I am asking them now."
        ),
    },
}


DIRECT_CHALLENGES = {

    "finances": {
        "label": "The real nature of the financial structures you manage",
        "requires": ["alderton_draft"],
        "catches_lie": ["finances"],
        "responses": {
            "low": (
                "The Alderton report is a preliminary document "
                "and its characterisations are inaccurate. "
                "I intend to dispute them through the appropriate channels."
            ),
            "neutral": (
                "You found the draft."
                "\n"
                "Yes. He was building a case against me "
                "the same way he built one against Priya Nair five years ago. "
                "I found out two months ago."
            ),
            "mid": (
                "The transfer receipt you found — I didn't initiate that. "
                "Richard used my access credentials to make that transfer. "
                "It was the final piece of the frame."
                "\n"
                "A compliance officer moving funds 72 hours before a voyage "
                "looks like someone preparing to run."
            ),
            "high": (
                "No. You're right. It wasn't investment portfolios."
                "\n"
                "I told myself for years that managing money "
                "isn't the same as what the money is for. "
                "I'm not sure I believe that anymore."
            ),
        },
    },

    "transfer": {
        "label": "The £340,000 transfer made before the voyage",
        "requires": ["fund_transfer"],
        "catches_lie": ["transfer"],
        "responses": {
            "low": (
                "I didn't make that transfer."
                "\n"
                "I did not."
            ),
            "neutral": (
                "I didn't make that transfer. "
                "Richard used my credentials. "
                "The timestamp is three days before departure — "
                "he must have set it up before we boarded."
            ),
            "mid": (
                "A transfer of that size, with my credentials, "
                "before a voyage I then failed to return from. "
                "That is what a guilty man fleeing looks like. "
                "That is what he wanted it to look like."
            ),
            "high": (
                "Can you trace where that money went? "
                "Because if it went to one of the structures I manage "
                "it was never meant to move anywhere. "
                "It was meant to sit there looking like flight capital "
                "until someone found it."
            ),
        },
    },
}


EVIDENCE_REACTIONS = {

    "alderton_draft": {
        "label": "The Alderton report draft",
        "trust_change": 2,
        "responses": {
            "low": "Where did you find that?",
            "neutral": (
                "That's the document. That's what he built."
                "\n"
                "Look at how it's structured. Every decision I made "
                "on his instruction is reframed as my independent choice. "
                "It's very good work, technically speaking."
                "\n"
                "Richard always hired excellent people."
            ),
            "mid": (
                "He did the same thing to Priya Nair. The same mechanism. "
                "Find the person whose signature is on the thing "
                "you need to distance yourself from. "
                "Reframe their compliance as autonomous decision-making. "
                "Hand them to the authorities before they can hand you."
                "\n"
                "I recognised it the moment I saw the draft "
                "because I processed the compliance case against Nair. "
                "I knew exactly what I was looking at."
            ),
            "high": (
                "He did the same thing to Priya Nair. The same mechanism. "
                "Find the person whose signature is on the thing "
                "you need to distance yourself from. "
                "Reframe their compliance as autonomous decision-making. "
                "Hand them to the authorities before they can hand you."
                "\n"
                "I recognised it the moment I saw the draft "
                "because I processed the compliance case against Nair. "
                "I knew exactly what I was looking at."
            ),
        },
    },

    "fund_transfer": {
        "label": "The fund transfer receipt",
        "trust_change": 2,
        "responses": {
            "low": (
                "Where did you find that?"
                "\n"
                "That is not — I didn't initiate that transfer. I did not."
            ),
            "neutral": (
                "That was Richard. Using my credentials. "
                "The timestamp is three days before departure."
                "\n"
                "A transfer of that size, with my credentials, "
                "before a voyage I then failed to return from. "
                "That is what a guilty man fleeing looks like. "
                "That is what he wanted it to look like."
            ),
            "mid": (
                "That was Richard. Using my credentials. "
                "The timestamp is three days before departure."
                "\n"
                "A transfer of that size, with my credentials, "
                "before a voyage I then failed to return from. "
                "That is what a guilty man fleeing looks like. "
                "That is what he wanted it to look like."
            ),
            "high": (
                "Can you trace where that money went? "
                "Because if it went to one of the structures I manage "
                "it was never meant to move anywhere. "
                "It was meant to sit there looking like flight capital "
                "until someone found it."
            ),
        },
    },

    "martin_reminder": {
        "label": "The reminder note — NV, CI account",
        "trust_change": 1,
        "responses": {
            "low": "That's my notebook. That's private.",
            "neutral": (
                "That's my notebook."
                "\n"
                "The Channel Islands references — those are the blackmail "
                "accounts. I wasn't keeping a record of anything criminal. "
                "I was keeping a record of something I needed to understand "
                "and couldn't talk to anyone about."
            ),
            "mid": (
                "NV is Nikolai Voss. CI is Channel Islands. "
                "I was reminding myself to confirm with him "
                "whether the account I knew about "
                "matched the one he was being blackmailed through."
                "\n"
                "It did."
            ),
            "high": (
                "NV is Nikolai Voss. CI is Channel Islands. "
                "I was reminding myself to confirm with him "
                "whether the account I knew about "
                "matched the one he was being blackmailed through."
                "\n"
                "It did."
            ),
        },
    },
}


BLUFFS = {

    "tablet": {
        "label": "Claim you found records showing Martin accessed the tablet",
        "responses": {
            "believes_it": (
                "I didn't — the tablet — how would I have the access code?"
            ),
            "calls_it": (
                "I don't have the access code for that tablet. "
                "Richard kept that separate from everything I managed. "
                "By design."
                "\n"
                "He was careful that way."
            ),
        },
    },
}