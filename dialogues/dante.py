# dialogues/dante.py
# All dialogue for Dante Reyes

RESPONSES = {

    "background": {
        "low": (
            "I represent a logistics consultancy with interests in "
            "European port infrastructure. My connection to Mr. Calloway "
            "was professional. I find this entire situation deeply inconvenient."
        ),
        "neutral": (
            "Iberian Maritime Solutions has had an ongoing relationship "
            "with Calloway Maritime for four years. We were exploring "
            "options for expanded collaboration in the Baltic "
            "and West African corridors. Standard industry work."
        ),
        "mid": (
            "Richard Calloway was a careful businessman. "
            "He built relationships slowly and on his own terms. "
            "I found that admirable. Most people in this industry are reckless. "
            "He was not."
        ),
        "high": (
            "We had a productive relationship for four years. "
            "I would say we understood each other. "
            "That kind of mutual comprehension is rarer than "
            "most businessmen admit."
            "\n"
            "The circumstances of his death concern me professionally. "
            "There are interests that his absence will affect."
        ),
        "full": (
            "We had a productive relationship for four years. "
            "I would say we understood each other. "
            "That kind of mutual comprehension is rarer than "
            "most businessmen admit."
            "\n"
            "The circumstances of his death concern me professionally. "
            "There are interests that his absence will affect."
        ),
    },

    "that_evening": {
        "low": (
            "In my cabin. I had a scheduled call. It ran late. "
            "I went to sleep. I heard the alarm."
        ),
        "neutral": (
            "I left the dinner table early — I find extended social "
            "occasions tiring. I had a video call with my Madrid office "
            "scheduled for 21:30. The call ran until after midnight. "
            "After that I slept."
        ),
        "mid": (
            "I noticed Richard seemed unwell at dinner. I assumed stress. "
            "Men in his position carry a great deal of operational pressure. "
            "It manifests physically."
            "\n"
            "I did not anticipate it was anything more serious than that."
        ),
        "high": (
            "I was in my cabin for the entire relevant period. "
            "I can provide the call log, the participants, the duration. "
            "I am happy to have that verified through whatever channels "
            "you consider appropriate."
        ),
        "full": (
            "I was in my cabin for the entire relevant period. "
            "I can provide the call log, the participants, the duration. "
            "I am happy to have that verified through whatever channels "
            "you consider appropriate."
        ),
    },

    "other_suspects": {
        "low": (
            "I don't concern myself with other people's business."
        ),
        "neutral": (
            "The older man — Whitfield — seemed to have an agenda. "
            "People who carry old grievances tend to announce it "
            "in the way they hold their bodies. "
            "He was very tense at dinner."
        ),
        "mid": (
            "Ashworth drank too much and talked too little "
            "about the right things. In my experience, that combination "
            "indicates someone managing a specific anxiety "
            "rather than general distress."
            "\n"
            "The woman — Nair — watched Richard in a way that "
            "suggested history. Not fondness. Something older than that."
        ),
        "high": (
            "You should look carefully at Whitfield and Ashworth. "
            "They had a conversation yesterday afternoon that seemed "
            "purposeful. Men of that age don't usually find each other "
            "so quickly unless they have a specific shared interest."
            "\n"
            "I notice things. It's a professional habit."
        ),
        "full": (
            "You should look carefully at Whitfield and Ashworth. "
            "They had a conversation yesterday afternoon that seemed "
            "purposeful. Men of that age don't usually find each other "
            "so quickly unless they have a specific shared interest."
            "\n"
            "I notice things. It's a professional habit."
        ),
    },
}


DIRECT_CHALLENGES = {

    "cover": {
        "label": "Your real connection to Calloway Maritime",
        "requires": ["dante_business_cards"],
        "catches_lie": ["cover"],
        "responses": {
            "low": (
                "That photograph — or whatever it is you're referring to — "
                "places me at a conference in the presence of a large number "
                "of people I may or may not have met. "
                "A surveillance photograph is not evidence of a relationship."
            ),
            "neutral": (
                "That photograph — or whatever it is you're referring to — "
                "places me at a conference in the presence of a large number "
                "of people I may or may not have met. "
                "A surveillance photograph is not evidence of a relationship."
                "\n"
                "Is there something specific you'd like to ask me, Detective? "
                "I find imprecision wasteful."
            ),
            "mid": (
                "That photograph — or whatever it is you're referring to — "
                "places me at a conference in the presence of a large number "
                "of people I may or may not have met. "
                "A surveillance photograph is not evidence of a relationship."
                "\n"
                "Is there something specific you'd like to ask me, Detective? "
                "I find imprecision wasteful."
            ),
            "high": (
                "That photograph — or whatever it is you're referring to — "
                "places me at a conference in the presence of a large number "
                "of people I may or may not have met. "
                "A surveillance photograph is not evidence of a relationship."
                "\n"
                "Is there something specific you'd like to ask me, Detective? "
                "I find imprecision wasteful."
            ),
        },
    },

    "alibi": {
        "label": "The burner phone on the upper deck at 18:43",
        "requires": ["router_log"],
        "catches_lie": ["alibi"],
        "responses": {
            "low": (
                "I don't know what device that is. "
                "Anyone could have been on that corridor."
            ),
            "neutral": (
                "A device logged in a corridor. Yes. That's what you have."
                "\n"
                "I think you'll find you need more than a router entry "
                "to build what you're trying to build."
            ),
            "mid": (
                "Router logs show device locations. "
                "They don't show who is holding a device. "
                "Or whether the device belongs to anyone in particular."
                "\n"
                "You're close to something, Detective. "
                "But close isn't there."
            ),
            "high": (
                "Router logs show device locations. "
                "They don't show who is holding a device. "
                "Or whether the device belongs to anyone in particular."
                "\n"
                "You're close to something, Detective. "
                "But close isn't there."
            ),
        },
    },
}


EVIDENCE_REACTIONS = {

    "router_log": {
        "label": "The wifi router log — burner phone at 18:43",
        "trust_change": 0,
        "responses": {
            "low": (
                "I don't know what device that is. "
                "Anyone could have been on that corridor."
            ),
            "neutral": (
                "A device logged in a corridor. Yes. That's what you have."
                "\n"
                "I think you'll find you need considerably more than "
                "a router entry to build what you're trying to build."
            ),
            "mid": (
                "Router logs show device locations. "
                "They don't show who is holding a device."
                "\n"
                "You're close to something, Detective. "
                "But close isn't there."
            ),
            "high": (
                "Router logs show device locations. "
                "They don't show who is holding a device."
                "\n"
                "You're close to something, Detective. "
                "But close isn't there."
            ),
        },
    },

    "dante_carry_case": {
        "label": "The carry case foam compartment",
        "trust_change": 0,
        "responses": {
            "low": (
                "A foam-lined case. For equipment protection. "
                "I travel with sensitive materials. Standard precaution."
            ),
            "neutral": (
                "A foam-lined case. For equipment protection. "
                "I travel with sensitive materials. Standard precaution."
            ),
            "mid": (
                "You've measured the compartment."
                "\n"
                "And you've compared it to something else."
                "\n"
                "You're careful. I appreciate careful."
            ),
            "high": (
                "You've measured the compartment."
                "\n"
                "And you've compared it to something else."
                "\n"
                "You're careful. I appreciate careful."
            ),
        },
    },

    "dante_business_cards": {
        "label": "The business card with the handwritten number",
        "trust_change": 1,
        "responses": {
            "low": (
                "A contact number. Nothing unusual about that."
            ),
            "neutral": (
                "A contact number. Nothing unusual about that."
            ),
            "mid": (
                "People in my industry use multiple contact methods. "
                "That is not unusual."
            ),
            "high": (
                "People in my industry use multiple contact methods. "
                "That is not unusual."
            ),
        },
    },
}


BLUFFS = {

    "priya_meeting": {
        "label": "Claim Priya told you about the Clerkenwell meeting",
        "responses": {
            "believes_it": (
                "Has she."
                "\n"
                "And what exactly did she say?"
            ),
            "calls_it": (
                "If she had told you about a meeting I would know about it "
                "by now. You'd be asking different questions."
                "\n"
                "Try again."
            ),
        },
    },

    "burner_phone": {
        "label": "Claim you found the burner phone",
        "responses": {
            "believes_it": (
                "That's — where?"
                "\n"
                "In the water? You'd need a diver and you'd need —"
                "\n"
                "I'd like to see this phone."
            ),
            "calls_it": (
                "No you didn't."
                "\n"
                "If you'd found the phone you'd have opened with the phone. "
                "You're testing me."
                "\n"
                "I'm not easily tested."
            ),
        },
    },
}