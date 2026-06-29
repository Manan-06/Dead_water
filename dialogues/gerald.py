RESPONSES = {

    "background": {
        "low": (
            "I'm a shareholder. Richard and I have known each other "
            "since university. That's all there is to say."
        ),
        "neutral": (
            "We built the company together. Or so I believed for many years. "
            "Richard had a different understanding of the word 'together.' "
            "I've been correcting my assumptions about that ever since."
        ),
        "mid": (
            "Thirty years. We started with nothing — well, connections, "
            "which in this industry is the same as nothing and the same "
            "as everything. I ran operations. He ran everything else. "
            "By the time I understood what that meant, it was too late "
            "to renegotiate."
        ),
        "high": (
            "He was my friend once. That's the part I can never quite "
            "explain to people — that the man who spent twenty years "
            "methodically taking everything I'd built was also, at one "
            "point, someone I trusted completely. "
            "The two things were always true at the same time."
        ),
        "full": (
            "I loved him. In the way men of our generation love each other "
            "without saying so. He was the most capable person I had ever met "
            "and I thought that being close to capability meant sharing in it. "
            "I was wrong about that. I was wrong about most of it."
        ),
    },

    "that_evening": {
        "low": (
            "I was here. In this room. I had several drinks and I went "
            "to bed. That is the complete account of my evening."
        ),
        "neutral": (
            "Dinner. Then here. I wasn't in a socialising mood — "
            "Richard at the table was enough Richard for one evening. "
            "I had a few drinks. Went to bed eventually."
        ),
        "mid": (
            "I was going to speak to him. After dinner. "
            "I'd been building toward it all day."
            "\n"
            "I didn't manage it. That's probably the most "
            "Gerald Ashworth thing I've ever done."
        ),
        "high": (
            "Thomas and I had spoken that afternoon. We had a plan — "
            "or the outline of one. We were going to go to Richard together, "
            "with Thomas's documents, and put an end to thirty years of "
            "pretending. I lost my nerve at the last moment. "
            "I went to his study. I put my hand on the door. "
            "I couldn't make myself knock."
        ),
        "full": (
            "I stood outside his door at eleven o'clock at night. "
            "I knocked and there was no answer and I told myself "
            "that was a sign. That I should leave it. "
            "That I always leave it."
            "\n"
            "He was already dead when I knocked. "
            "I've been thinking about that. "
            "Whether it means I'm lucky or whether it means "
            "something worse than that."
        ),
    },

    "other_suspects": {
        "low": (
            "I don't make it my business to notice other people. "
            "I suggest you ask them directly."
        ),
        "neutral": (
            "The Colombian fellow makes me uncomfortable. Too still. "
            "The Nair woman seems angry — well, she has reason to be. "
            "The others I haven't paid much attention to."
        ),
        "mid": (
            "Reyes. There's something off about him. "
            "He listens more than he talks, which in my experience "
            "means he's either very clever or very frightened. "
            "He doesn't seem frightened."
        ),
        "high": (
            "Thomas is carrying something. More than the documents. "
            "He went somewhere that evening and he came back different. "
            "I was drunk, but I wasn't that drunk. "
            "I saw his face when he came back from the upper deck. "
            "Something happened up there."
        ),
        "full": (
            "If I had to say — Reyes. "
            "Something about the way he sat through dinner "
            "and didn't react when Richard was clearly unwell. "
            "Most people, you see someone struggling, you register it. "
            "He didn't register anything. "
            "You have to work quite hard at not registering things."
        ),
    },
}


# ─────────────────────────────────────────────
#  DIRECT CHALLENGES
# ─────────────────────────────────────────────

DIRECT_CHALLENGES = {

    "fraud": {
        "label": "About the money you took from the company",
        "requires": ["alderton_draft"],
        "catches_lie": ["fraud"],
        "responses": {
            "low": (
                "I'd like to speak to a solicitor."
            ),
            "neutral": (
                "I don't know what document you have or where you found it. "
                "I dispute its characterisation of events."
            ),
            "mid": (
                "Richard knew. He's known since 2021. "
                "That's what this has been — the last three years. "
                "That's why I came to every meeting, voted every way he asked, "
                "smiled at every dinner. Because he knew."
            ),
            "high": (
                "I took money I was owed. I know that's not how the law sees it. "
                "But for twenty years he took the company we built together "
                "and turned it into his. "
                "The money was the only part I could actually take back."
            ),
        },
    },

    "fingerprints": {
        "label": "Your fingerprints on Richard's study door",
        "requires": ["displaced_chair"],
        "catches_lie": ["fingerprints"],
        "responses": {
            "low": (
                "I walked past there at some point. "
                "I don't remember specifically."
            ),
            "neutral": (
                "Yes. I went there. I knocked. No answer. I left."
            ),
            "mid": (
                "Thomas and I had — we had discussed speaking to "
                "Richard together. I lost my nerve. "
                "I went alone thinking I'd finally do it myself "
                "and I stood there with my hand on that door "
                "and I couldn't make myself knock hard enough "
                "for it to matter. That's the truth of it."
            ),
            "high": (
                "Thomas and I had — we had discussed speaking to "
                "Richard together. I lost my nerve. "
                "I went alone thinking I'd finally do it myself "
                "and I stood there with my hand on that door "
                "and I couldn't make myself knock hard enough "
                "for it to matter. That's the truth of it."
            ),
        },
    },
}


# ─────────────────────────────────────────────
#  EVIDENCE REACTIONS
# ─────────────────────────────────────────────

EVIDENCE_REACTIONS = {

    "gerald_phone": {
        "label": "The deleted phone message",
        "trust_change": 0,
        "responses": {
            "low": "That's not — I don't know where you got that.",
            "neutral": (
                "Someone sent that to me. Six days before we sailed. "
                "I don't know who. I deleted it because I didn't know "
                "what to do with it."
            ),
            "mid": (
                "I told myself it was a threat. A business rival. "
                "I chose to believe that because the alternative was — "
                "the alternative was that I knew what was going to happen "
                "and I said nothing."
            ),
            "high": (
                "I knew. I didn't know who or how, but I knew. "
                "And I decided that wasn't my problem. "
                "That Richard had accumulated enough enemies that "
                "one of them acting on it wasn't something I needed "
                "to interfere with."
                "\n"
                "I've been a coward my entire professional life. "
                "I told myself this was different. It wasn't different."
            ),
        },
    },

    "gerald_note": {
        "label": "The dinner table note",
        "trust_change": 1,
        "responses": {
            "low": "Those are private correspondence.",
            "neutral": (
                "Thomas and I spoke. We made plans we didn't "
                "follow through on. It's not the first time "
                "I've failed to follow through."
            ),
            "mid": (
                "We were going to do it together. I thought having "
                "Thomas there would make me braver. It didn't. "
                "Nothing ever does."
            ),
            "high": (
                "We were going to do it together. I thought having "
                "Thomas there would make me braver. It didn't. "
                "Nothing ever does."
            ),
        },
    },
}


# ─────────────────────────────────────────────
#  BLUFFS
# ─────────────────────────────────────────────

BLUFFS = {

    "witness": {
        "label": "Claim you have a witness who saw Gerald at the study",
        "responses": {
            "believes_it": (
                "Who? Who told you that?"
                "\n"
                "Because whoever told you that is mistaken."
            ),
            "calls_it": (
                "No you don't. If you had a witness you'd have led "
                "with a witness, not a statement. Try something real."
            ),
        },
    },
}