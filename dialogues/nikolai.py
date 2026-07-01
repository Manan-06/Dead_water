# dialogues/nikolai.py
# All dialogue for Nikolai Voss

RESPONSES = {

    "background": {
        "low": (
            "Baltic Meridian Partners. Port infrastructure investment. "
            "My connection to Calloway Maritime was commercial. "
            "That is all I'm prepared to say at this time."
        ),
        "neutral": (
            "I represent a consortium with interests in Baltic port development. "
            "Calloway Maritime has significant infrastructure in that region. "
            "This voyage was an opportunity to advance those discussions. "
            "Richard Calloway's death is — professionally speaking — "
            "a significant setback."
        ),
        "mid": (
            "Richard was a complicated man to do business with. "
            "He was never entirely what he presented himself as. "
            "I found that — professionally interesting. "
            "Most people in his position aren't."
        ),
        "high": (
            "I'm going to tell you something I've been deciding "
            "whether to tell you since the first morning."
            "\n"
            "My name is Nikolai Voss. I am a Senior Intelligence Officer "
            "with EUROPOL's Maritime Crimes Division. "
            "I was here to make Richard Calloway an offer."
            "\n"
            "He knew who I was. He let me come anyway. "
            "That is the most Richard Calloway thing "
            "I have ever encountered in twenty-three years of this work."
        ),
        "full": (
            "Three years. Operation TIDEWATER. "
            "The most comprehensive picture of Salazar cartel "
            "maritime operations ever assembled by a European agency. "
            "All of it built around one keystone — "
            "Calloway Maritime and its West African routes."
            "\n"
            "And now the keystone is dead and the arch collapses. "
            "Someone has cost me three years of work and I cannot "
            "even be angry at them because I understand exactly "
            "why they did it."
        ),
    },

    "that_evening": {
        "low": (
            "In the dining room. Then the lounge. "
            "I spoke to the accountant — Holt. We had a drink. "
            "I went to bed. That is my account."
        ),
        "neutral": (
            "I remained in the public areas of the yacht "
            "for most of the evening. I spoke with Martin Holt "
            "from approximately ten o'clock until after midnight. "
            "The steward can confirm this."
        ),
        "mid": (
            "Holt and I spoke about Richard. About what he was to both of us. "
            "Not everything — we both kept things back. "
            "But enough that I understood his situation "
            "and he understood something of mine. It clarified things."
        ),
        "high": (
            "Martin Holt told me that Richard had a Channel Islands account "
            "he used for a particular financial arrangement. "
            "He was careful about how he described it. "
            "But I understood what he was telling me."
            "\n"
            "Richard was using money to blackmail someone. "
            "I have been paying an anonymous party for fourteen months. "
            "I believe now that it was Richard."
        ),
        "full": (
            "In 2021 I made a decision I would make differently now. "
            "I suppressed a piece of evidence in TIDEWATER — "
            "it implicated a Baltic politician who was a protected informant "
            "in an unrelated matter. A judgment call. Arguably defensible."
            "\n"
            "Someone found it. They have been collecting payments since. "
            "Fourteen months. I needed Richard alive to close TIDEWATER. "
            "I needed him dead to end the blackmail. "
            "Those two things could not both be true at the same time "
            "and I had not resolved that contradiction "
            "before someone resolved it for me."
        ),
    },

    "other_suspects": {
        "low": (
            "I don't have observations to share."
        ),
        "neutral": (
            "Reyes is not what he says he is. "
            "I notice professionals. "
            "He is a professional of a specific kind."
        ),
        "mid": (
            "Ashworth and Whitfield had a conversation yesterday "
            "that had the structure of a plan. "
            "Two men arriving at a shared position. "
            "They were deciding something."
            "\n"
            "The Nair woman is carrying guilt. Not grief — guilt. "
            "The distinction is visible to anyone trained to look for it."
        ),
        "high": (
            "Reyes."
            "\n"
            "If I were running this investigation — "
            "and I recognise I am not — "
            "I would look very hard at Dante Reyes. "
            "His cover is a fiction. I know what he is. "
            "His presence on this yacht was not coincidental."
        ),
        "full": (
            "He is Salazar cartel. European logistics liaison. "
            "I have been building a case around his operation for three years. "
            "He is disciplined, professional, and completely without sentiment. "
            "Richard was switching suppliers. "
            "In Reyes's world, that is not a business problem. "
            "That is a security problem with one solution."
        ),
    },
}


DIRECT_CHALLENGES = {

    "identity": {
        "label": "Your real identity and purpose on this yacht",
        "requires": ["nikolai_notepad"],
        "catches_lie": ["identity"],
        "responses": {
            "low": (
                "I don't know what you've found or what you think it means. "
                "I'd like to speak to a legal representative."
            ),
            "neutral": (
                "How did you access that?"
                "\n"
                "I think it's time we had a more honest conversation, "
                "Detective. A more professional one."
            ),
            "mid": (
                "Yes. EUROPOL. Three years on TIDEWATER. "
                "Richard Calloway was the centre of my investigation "
                "and now he is dead and I need you to understand "
                "that makes me want to find his killer "
                "almost as much as you do — "
                "for completely different reasons."
            ),
            "high": (
                "Yes. EUROPOL. Three years on TIDEWATER. "
                "Richard Calloway was the centre of my investigation "
                "and now he is dead and I need you to understand "
                "that makes me want to find his killer "
                "almost as much as you do — "
                "for completely different reasons."
            ),
        },
    },

    "blackmail": {
        "label": "The Channel Islands blackmail account",
        "requires": ["martin_notebook"],
        "catches_lie": ["blackmail"],
        "responses": {
            "low": (
                "I don't know what account that is "
                "or why you're showing it to me."
            ),
            "neutral": (
                "Where did Holt find that?"
                "\n"
                "That is consistent with a collection structure "
                "I'm familiar with from financial surveillance."
            ),
            "mid": (
                "If that account is what I think it is —"
                "\n"
                "I have been paying an unknown party for fourteen months. "
                "The collection method was always indirect. "
                "Always through a Channel Islands intermediary."
                "\n"
                "Show me the account number."
            ),
            "high": (
                "Then it was him. It was him the whole time."
                "\n"
                "I've been paying for fourteen months."
            ),
        },
    },
}


EVIDENCE_REACTIONS = {

    "martin_notebook": {
        "label": "Martin's financial notebook",
        "trust_change": 1,
        "responses": {
            "low": "I don't know what that is.",
            "neutral": (
                "Where did Holt find that?"
                "\n"
                "That is consistent with a collection structure "
                "I'm familiar with from financial surveillance."
            ),
            "mid": (
                "I have been paying an unknown party for fourteen months. "
                "The collection method was always indirect. "
                "Always through a Channel Islands intermediary."
                "\n"
                "If that account is what I think it is — "
                "show me the account number."
            ),
            "high": (
                "Then it was him. It was him the whole time."
                "\n"
                "I've been paying for fourteen months."
            ),
        },
    },

    "nikolai_notepad": {
        "label": "Nikolai's notepad",
        "trust_change": 2,
        "responses": {
            "low": "That is my personal property.",
            "neutral": (
                "How did you access that?"
                "\n"
                "I think it's time we had a more honest conversation."
            ),
            "mid": (
                "Yes. EUROPOL. I was here professionally, not personally. "
                "Richard knew who I was. "
                "He let me come anyway because he was planning to use me."
                "\n"
                "That is the most Richard Calloway thing "
                "I have ever encountered."
            ),
            "high": (
                "Yes. EUROPOL. I was here professionally, not personally. "
                "Richard knew who I was. "
                "He let me come anyway because he was planning to use me."
                "\n"
                "That is the most Richard Calloway thing "
                "I have ever encountered."
            ),
        },
    },

    "dante_business_cards": {
        "label": "Dante's business card with burner number",
        "trust_change": 1,
        "responses": {
            "low": "I'm not familiar with that number.",
            "neutral": (
                "An unregistered number. "
                "That is consistent with what I know about Reyes."
            ),
            "mid": (
                "An unregistered number on a card from a man "
                "whose company does not appear in any legitimate "
                "European business registry."
                "\n"
                "You're building the right picture, Detective."
            ),
            "high": (
                "An unregistered number on a card from a man "
                "whose company does not appear in any legitimate "
                "European business registry."
                "\n"
                "You're building the right picture, Detective."
            ),
        },
    },
}


BLUFFS = {

    "tidewater": {
        "label": "Claim you know about the suppressed TIDEWATER evidence",
        "responses": {
            "believes_it": (
                "Who told you about that?"
                "\n"
                "I need to know who told you."
            ),
            "calls_it": (
                "If you knew about that you would have led with it. "
                "And you'd be asking about it differently."
                "\n"
                "You're good. But not that good yet."
            ),
        },
    },
}