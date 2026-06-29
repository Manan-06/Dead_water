RESPONSES = {

    "background": {
        "low": (
            "I worked for him. He destroyed my career. "
            "That's the relationship. "
            "I don't have anything more to say about it."
        ),
        "neutral": (
            "Head of Compliance, Calloway Maritime Holdings, "
            "2014 to 2019. I was good at my job. "
            "That turned out to be a problem."
        ),
        "mid": (
            "I trusted him. Professionally. I thought his instinct "
            "for self-preservation would protect the company "
            "and by extension the people in it. "
            "I was wrong. His instinct for self-preservation "
            "protected one person and one person only."
        ),
        "high": (
            "I was the best compliance officer that company ever had. "
            "I made it legitimate — genuinely, not just on paper. "
            "And he used that legitimacy to cover what he was doing, "
            "and when the cover started to slip he handed me "
            "to the regulators and walked away."
            "\n"
            "Five years. My career. My marriage. My professional identity. "
            "I've spent five years being exactly as angry as that deserves."
        ),
        "full": (
            "I knew something was wrong before the NCA audit. "
            "Not the specifics — I didn't know about the routes "
            "or the cartel. But I knew the West African manifests "
            "didn't add up and I chose not to look too hard "
            "because I loved my job."
            "\n"
            "That choice is the thing I can't put down. "
            "Everything Richard did to me came after. "
            "But I handed him the space to do it "
            "by deciding not to see."
        ),
    },

    "that_evening": {
        "low": (
            "My cabin. All evening. "
            "I don't have anything further to say about that."
        ),
        "neutral": (
            "Dinner, then my cabin. I had no desire to socialise. "
            "Being at the same table as Richard Calloway was already "
            "more than I had prepared myself for."
        ),
        "mid": (
            "I went to bed after dinner. I lay there and listened "
            "to the storm and thought about what I was going to do — "
            "whether I was going to do anything at all "
            "or whether I was going to leave this yacht "
            "with what I came with and nothing more."
        ),
        "high": (
            "I wasn't in my cabin all evening."
            "\n"
            "I went somewhere I shouldn't have gone. "
            "I did something I thought — I was told — was harmless. "
            "I need you to understand that before I tell you what it was."
        ),
        "full": (
            "I met a man in London six weeks ago. He called himself Daniel. "
            "He said he had been wronged by Richard the same as me."
            "\n"
            "He gave me a vial. He said it was Midazolam. A sedative. "
            "He said if I put it in Richard's evening drink "
            "Richard would be unconscious for six to eight hours. "
            "Long enough for me to get into his cabin and copy his files."
            "\n"
            "I believed him. I needed to believe there was something "
            "I could do."
            "\n"
            "I put it in his drink."
            "\n"
            "I didn't know it was going to kill him. "
            "I didn't know what it was. "
            "I thought I was incapacitating him. "
            "I thought I was finally doing something."
            "\n"
            "I'll tell you everything."
        ),
    },

    "other_suspects": {
        "low": (
            "I'm not here to speculate about other people."
        ),
        "neutral": (
            "The older man — Whitfield — seems like someone "
            "who came here for a reason. "
            "Not the reason he's stated."
        ),
        "mid": (
            "Ashworth is frightened. Not of the investigation — "
            "of something specific. "
            "He keeps looking at Reyes and then looking away."
        ),
        "high": (
            "Reyes."
            "\n"
            "I've been thinking about him since last night. "
            "About the man in Clerkenwell. "
            "About how calm they both are."
        ),
        "full": (
            "The photograph you showed me. That is him. "
            "I don't know his real name but that is him."
            "\n"
            "He used me. He found the person with the clearest motive "
            "and the most specific pain and he turned me into his "
            "instrument without me knowing what I was holding."
            "\n"
            "I want to be clear that I understand what I did. "
            "I am not asking you to excuse it. "
            "I am asking you to understand it in full."
        ),
    },
}


DIRECT_CHALLENGES = {

    "movements": {
        "label": "About your movements on the evening",
        "requires": ["crew_observations"],
        "catches_lie": ["movements"],
        "responses": {
            "low": (
                "I was in my cabin. "
                "Whoever told you otherwise is mistaken."
            ),
            "neutral": (
                "The steward has a lot of corridors to keep track of. "
                "He may be misremembering."
            ),
            "mid": (
                "If I tell you where I was — if I tell you what I did — "
                "I need you to understand something first."
                "\n"
                "I need you to let me explain the whole thing. "
                "Not just the part that looks the way it looks."
            ),
            "high": (
                "Yes. I was on the upper deck corridor at 18:45. "
                "I was on the stern deck afterward."
                "\n"
                "I need to tell you what I did and why I did it "
                "before you make up your mind about what it means."
            ),
        },
    },
}


EVIDENCE_REACTIONS = {

    "scotch_glass_area": {
        "label": "Richard's Scotch Glass",
        "trust_change": 0,
        "responses": {
            "low": "I don't know what that is.",
            "neutral": (
                "Where did you find that?"
            ),
            "mid": (
                "That's — that's the glass."
                "\n"
                "He told me it was Midazolam."
            ),
            "high": (
                "That's the glass. Yes."
                "\n"
                "Whatever is in that residue — "
                "that's what he gave me to put in it."
            ),
        },
    },

    "toxicology_kit": {
        "label": "The toxicology results — aconitine",
        "trust_change": 2,
        "responses": {
            "low": "I don't understand what that means.",
            "neutral": (
                "Aconitine."
                "\n"
                "That's not — that's not what he told me it was."
                "\n"
                "That's not a sedative."
            ),
            "mid": (
                "Aconitine."
                "\n"
                "That's not — that's not what he told me it was."
                "\n"
                "That's not a sedative."
            ),
            "high": (
                "So that's what he gave me."
                "\n"
                "I need to sit down."
                "\n"
                "I need a moment."
            ),
            "full": (
                "So that's what he gave me."
                "\n"
                "I need to sit down."
                "\n"
                "I need a moment."
            ),
        },
        "unlocks_clue": None,
    },

    "priya_it_memo": {
        "label": "The IT memo",
        "trust_change": 1,
        "responses": {
            "low": "Where did you get that?",
            "neutral": (
                "That's the document. That's what proved "
                "they fabricated the email chain."
                "\n"
                "How do you have that?"
            ),
            "high": (
                "I've carried a copy of that for six months. "
                "Someone sent it to me anonymously. "
                "It was the first real evidence I'd had in five years."
                "\n"
                "I understand now that the person who sent it to me "
                "knew exactly what it would make me willing to do."
            ),
            "full": (
                "I've carried a copy of that for six months. "
                "Someone sent it to me anonymously. "
                "It was the first real evidence I'd had in five years."
                "\n"
                "I understand now that the person who sent it to me "
                "knew exactly what it would make me willing to do."
            ),
        },
    },
}


BLUFFS = {

    "footage": {
        "label": "Claim you have footage of Priya on the upper deck",
        "responses": {
            "believes_it": (
                "Footage."
                "\n"
                "From where? The yacht has cameras?"
            ),
            "calls_it": (
                "This yacht does not have cameras in the corridors. "
                "I checked."
                "\n"
                "Why did I check? That's a fair question. "
                "Because I knew I'd been on that corridor "
                "and I needed to know if it mattered."
            ),
        },
    },
}