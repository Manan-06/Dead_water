RESPONSES = {

    "background": {
        "low": (
            "I knew Richard Calloway for forty-five years. "
            "He took my company from me. That's the summary."
        ),
        "neutral": (
            "We met at Oxford in 1979. We built a business together "
            "in the early nineties. He spent a decade taking it from me "
            "through means I didn't fully understand until after "
            "it was done."
        ),
        "mid": (
            "He was my closest friend for fifteen years before "
            "he was the man who ruined me. People find that "
            "difficult to understand — how both those things can "
            "be true of the same person. But they are both true."
        ),
        "high": (
            "I knew him before the ambition became what it became. "
            "There was a younger version of Richard Calloway who read "
            "poetry and was frightened of his father and helped me "
            "move flats one weekend complaining cheerfully the entire time. "
            "I have been mourning that person for forty years "
            "while hating what replaced him."
        ),
        "full": (
            "The thing you need to understand about Richard — "
            "the thing that makes him different from ordinary villains — "
            "is that he was genuinely capable of the humanity he eventually "
            "abandoned. He chose to abandon it."
            "\n"
            "That's why I came. Not just for the documents. "
            "Because I wanted to ask him why. "
            "Why he chose it. Whether it was worth it."
            "\n"
            "I got my answer. Not the one I expected."
        ),
    },

    "that_evening": {
        "low": (
            "The bow deck. My cabin. "
            "I don't have a more detailed account than that."
        ),
        "neutral": (
            "After dinner I came out here. Sat with the storm. "
            "Thought about what I was going to do. "
            "Then I went to my cabin."
        ),
        "mid": (
            "I went to see Richard."
            "\n"
            "Not at eleven o'clock the way Gerald and I had planned. "
            "Earlier. I decided I didn't want Gerald there — "
            "it wasn't his conversation to have."
        ),
        "high": (
            "I went to his study at quarter past nine. He let me in. "
            "We spoke for nearly ninety minutes."
            "\n"
            "He was dying while we talked. "
            "I didn't know that. He may not have fully known it either."
        ),
        "full": (
            "I went in there with documents and a prepared argument. "
            "I was going to make him acknowledge what he had done."
            "\n"
            "But he seemed diminished. Not frightened. Not performing. "
            "Just reduced to something more honest."
            "\n"
            "We talked about Oxford. About the company. About choices. "
            "He didn't apologise — Richard never apologised. "
            "But he spoke about things he had never spoken about before."
            "\n"
            "I left at quarter to eleven more confused than when I arrived. "
            "He was dying the whole time and neither of us knew it."
        ),
    },

    "other_suspects": {
        "low": (
            "I don't make observations about other people."
        ),
        "neutral": (
            "Ashworth is carrying guilt. Specific guilt, "
            "not general distress. I know the difference."
        ),
        "mid": (
            "The Colombian. Reyes. He was the only person at dinner "
            "who didn't react when Richard was visibly unwell. "
            "That kind of specific non-reaction takes practice."
        ),
        "high": (
            "Reyes."
            "\n"
            "At dinner he ate normally. When Richard left the table "
            "early, Reyes was the only one who didn't watch him go. "
            "Everyone else tracked Richard leaving the room. "
            "Reyes did not."
            "\n"
            "You don't watch something when you already know "
            "where it's going."
        ),
        "full": (
            "Reyes."
            "\n"
            "At dinner he ate normally. When Richard left the table "
            "early, Reyes was the only one who didn't watch him go. "
            "Everyone else tracked Richard leaving the room. "
            "Reyes did not."
            "\n"
            "You don't watch something when you already know "
            "where it's going."
        ),
    },
}


DIRECT_CHALLENGES = {

    "movements": {
        "label": "Where you actually were between 9pm and 11pm",
        "requires": ["dinner_seating"],
        "catches_lie": ["movements"],
        "responses": {
            "low": (
                "I've told you my movements. "
                "I was on the bow deck and in my cabin."
            ),
            "neutral": (
                "The steward saw me return from the upper deck."
                "\n"
                "Yes. I went to see Richard. I've told you that."
            ),
            "mid": (
                "I went to his study at quarter past nine. "
                "He let me in. We spoke for nearly ninety minutes."
                "\n"
                "I came here prepared for a confrontation. "
                "What I got was something else entirely."
            ),
            "high": (
                "He seemed unwell when I arrived. I thought it was drink. "
                "I thought he was performing for me — being vulnerable "
                "as a tactic. That was Richard's way."
                "\n"
                "I didn't understand what was actually happening to him."
            ),
        },
    },

    "documents": {
        "label": "The documents you brought aboard",
        "requires": ["thomas_luggage"],
        "catches_lie": ["documents"],
        "responses": {
            "low": "Those are personal papers. Nothing relevant.",
            "neutral": (
                "Old correspondence. Documents from the company's early years. "
                "I brought them for a conversation I never got to have."
            ),
            "mid": (
                "The original partnership agreements from 1991. "
                "Board minutes through 2001. They show exactly "
                "how Richard restructured my position."
                "\n"
                "There's more in there than I understood "
                "when I carried them here."
            ),
            "high": (
                "There are references in the early correspondence "
                "to the West African routes. 1994 and 1995. "
                "Before I understood what those routes were."
                "\n"
                "I didn't know what I was reading at the time. "
                "Looking at it now — it's the beginning of everything."
            ),
        },
    },
}


EVIDENCE_REACTIONS = {

    "thomas_envelope": {
        "label": "Thomas's documents",
        "trust_change": 1,
        "responses": {
            "low": "Those are mine. I'd like them back.",
            "neutral": (
                "Yes. I brought them. "
                "I've been deciding what to do with them."
            ),
            "mid": (
                "I carried these for forty years. Not literally — "
                "but in here."
                "\n"
                "I thought bringing them here meant something. "
                "That I was finally going to use them."
            ),
            "high": (
                "Look at them. You'll find more in there "
                "than I understood I was carrying."
            ),
        },
        "unlocks_clue": None,
    },

    "gerald_note": {
        "label": "The dinner table note",
        "trust_change": 0,
        "responses": {
            "low": "Gerald and I had a conversation.",
            "neutral": (
                "We had a plan. Gerald lost his nerve. "
                "That's the complete account."
            ),
            "mid": (
                "I went alone in the end. Gerald wasn't ready — "
                "Gerald is never ready — and I decided I'd rather "
                "do it without him."
                "\n"
                "He was dying when I arrived. I didn't know that."
            ),
            "high": (
                "I went alone in the end. Gerald wasn't ready — "
                "Gerald is never ready — and I decided I'd rather "
                "do it without him."
                "\n"
                "He was dying when I arrived. I didn't know that."
            ),
        },
    },
}


BLUFFS = {

    "witness": {
        "label": "Claim a witness heard raised voices from the study",
        "responses": {
            "believes_it": (
                "There weren't — our conversation wasn't —"
                "\n"
                "You have a witness."
            ),
            "calls_it": (
                "The study is soundproofed. Richard had it done specifically. "
                "He conducted confidential conversations in there."
                "\n"
                "I know because he told me that. Last night."
            ),
        },
    },
}