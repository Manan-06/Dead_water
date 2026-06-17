CLUES = {

    # ── UPPER DECK CORRIDOR ────────────────────────────────

    "silver_tray": {
        "name": "The Silver Tray",
        "room": "upper_deck_corridor",
        "tier": 1,
        "type": "Physical",
        "description": (
            "The tray where Richard's evening drink was placed each night. "
            "Marcus Webb prepared it at 18:30. "
            "Richard collected it at 19:30."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "tray_position": {
        "name": "Tray Position Discrepancy",
        "room": "upper_deck_corridor",
        "tier": 1,
        "type": "Testimonial",
        "description": (
            "Marcus Webb noticed the glass was in a slightly different "
            "position when he collected the tray than when he set it down. "
            "Someone moved it and replaced it."
        ),
        "requires_examine": False,
        "unlock_condition": "marcus_interview",
        "revisit_triggers": [],
        "tamperable": False,
    },

    # ── SKY LOUNGE ─────────────────────────────────────────

    "cigarette_end": {
        "name": "Cigarette End",
        "room": "sky_lounge",
        "tier": 1,
        "type": "Physical",
        "description": (
            "A single cigarette stubbed out on the exterior railing. "
            "No one aboard smokes — except Dante Reyes, "
            "who has one cigarette when managing stress. "
            "The position faces directly down to the upper deck corridor."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": True,
    },

    "sight_line": {
        "name": "Sight Line to Corridor",
        "room": "sky_lounge",
        "tier": 2,
        "type": "Physical",
        "description": (
            "From the sky lounge railing, there is a direct line of sight "
            "down to the upper deck corridor — exactly where the silver tray sits. "
            "Someone standing here at 18:43 would have seen everything."
        ),
        "requires_examine": False,
        "unlock_condition": "router_log",
        "revisit_triggers": ["router_log"],
        "tamperable": False,
    },

    # ── RICHARD'S STUDY ────────────────────────────────────

    "scotch_glass_area": {
        "name": "Richard's Scotch Glass",
        "room": "richard_study",
        "tier": 1,
        "type": "Physical",
        "description": (
            "Richard's glass. Residue of an unknown compound coats the inside. "
            "Requires testing to identify the compound."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "displaced_chair": {
        "name": "Displaced Chair",
        "room": "richard_study",
        "tier": 1,
        "type": "Physical",
        "description": (
            "The chair Richard fell from. "
            "Dr. Soames can confirm the fall occurred post-cardiac event — "
            "he was incapacitated at the desk before he fell."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "desk_calendar": {
        "name": "Richard's Desk Calendar",
        "room": "richard_study",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "Open to the voyage dates. Appointments in shorthand. "
            "One entry two days before departure: 'M.H. — Alderton final.' "
            "Another: 'D.R. — confirm.'"
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "richard_tablet": {
        "name": "Richard's Encrypted Tablet",
        "room": "richard_study",
        "tier": 3,
        "type": "Documentary",
        "description": (
            "Richard's private tablet. Requires an access code to unlock. "
            "Contains private files — dossiers, the immunity agreement draft, "
            "the Adeyemi file."
        ),
        "requires_examine": True,
        "unlock_condition": "tablet_access_code",
        "revisit_triggers": ["tablet_access_code"],
        "tamperable": True,
    },

    # ── RICHARD'S CABIN ────────────────────────────────────

    "passport_docs": {
        "name": "Passport and Documents Wallet",
        "room": "richard_cabin",
        "tier": 1,
        "type": "Documentary",
        "description": (
            "Standard travel documents. Also contains a business card "
            "for Alderton and Partners with a handwritten date on the back — "
            "matching the calendar reference in the study."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "study_key": {
        "name": "Study Desk Key",
        "room": "richard_cabin",
        "tier": 2,
        "type": "Physical",
        "description": (
            "In the inner pocket of Richard's dinner jacket. "
            "Unlocks the desk drawer in the study."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "pi_correspondence": {
        "name": "Private Investigator Letters",
        "room": "richard_cabin",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "Letters from a PI firm. Surveillance on multiple individuals "
            "including Gerald Ashworth, Priya Nair, and Nikolai Voss."
        ),
        "requires_examine": True,
        "unlock_condition": "briefcase_combination",
        "revisit_triggers": [],
        "tamperable": False,
    },

    "tablet_access_code": {
        "name": "Tablet Access Code",
        "room": "richard_cabin",
        "tier": 3,
        "type": "Documentary",
        "description": (
            "Written in Richard's cipher on the inside back cover "
            "of a slim volume of Larkin poetry on the bedside table. "
            "Decipherable if you have two other cipher examples to cross-reference."
        ),
        "requires_examine": True,
        "unlock_condition": "two_cipher_examples",
        "revisit_triggers": ["desk_calendar"],
        "tamperable": False,
    },

    # ── MAIN SALOON ────────────────────────────────────────

    "gerald_glasses": {
        "name": "Gerald's Empty Glasses",
        "room": "main_saloon",
        "tier": 1,
        "type": "Physical",
        "description": (
            "Three whisky glasses on the table near Gerald. "
            "The steward confirms Gerald has been drinking since dinner — "
            "elevated blood alcohol, fragmented memory of the evening."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "gerald_note": {
        "name": "Dinner Table Note",
        "room": "main_saloon",
        "tier": 1,
        "type": "Documentary",
        "description": (
            "A folded note in Gerald's jacket pocket — "
            "one half of a note exchange with Thomas Whitfield at dinner. "
            "The handwriting is hurried. It describes a plan."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": True,
    },

    "gerald_phone": {
        "name": "Gerald's Phone",
        "room": "main_saloon",
        "tier": 2,
        "type": "Physical",
        "description": (
            "On the table, face-down. A deleted message thread — "
            "partially recoverable — from an unknown number "
            "six days before departure: '...will not leave the water.'"
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": True,
    },

    "gerald_confession": {
        "name": "Gerald's Unfinished Note",
        "room": "main_saloon",
        "tier": 3,
        "type": "Documentary",
        "description": (
            "Half-crumpled in the bin beside the bar. "
            "Gerald began writing something and stopped. "
            "Readable: 'I knew. I said nothing. I am not —' "
            "The rest is torn away."
        ),
        "requires_examine": False,
        "unlock_condition": "turn_60",
        "revisit_triggers": [],
        "tamperable": True,
    },

    # ── DINING ROOM ────────────────────────────────────────

    "dinner_seating": {
        "name": "Dinner Seating Evidence",
        "room": "dining_room",
        "tier": 1,
        "type": "Physical",
        "description": (
            "Who sat where, what they drank. "
            "Richard's placement: water glass only, no wine. "
            "Gerald: three wine glasses. "
            "Dante: ate normally, drank moderately."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "nikolai_notepad": {
        "name": "Nikolai's Notepad",
        "room": "dining_room",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "Beside his coffee cup. Mostly in Estonian. "
            "One line in English, underlined: 'RC knew. How long?' "
            "Written after Richard's death."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "napkin_note": {
        "name": "Napkin Note",
        "room": "dining_room",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "Tucked under the tablecloth edge. Small handwriting — not Nikolai's. "
            "Reads: 'after dinner — lounge — important.' "
            "Martin's note to Nikolai, passed at the table."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    # ── LIBRARY ────────────────────────────────────────────

    "priya_it_memo": {
        "name": "The IT Memo",
        "room": "library",
        "tier": 1,
        "type": "Documentary",
        "description": (
            "Folded in Priya's bag. Proves the email chain "
            "used against her in 2019 was fabricated by "
            "Richard's IT security contractor."
        ),
        "requires_examine": False,
        "unlock_condition": "priya_trust_2",
        "revisit_triggers": [],
        "tamperable": True,
    },

    "priya_notebook": {
        "name": "Priya's Notebook",
        "room": "library",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "Her own notes on Calloway Maritime's illegal routes. "
            "Meticulous. The notes stop abruptly six weeks before the voyage — "
            "around the time of the Clerkenwell meeting."
        ),
        "requires_examine": True,
        "unlock_condition": "priya_trust_3",
        "revisit_triggers": [],
        "tamperable": True,
    },

    "library_smell": {
        "name": "Chemical Trace in Library",
        "room": "library",
        "tier": 3,
        "type": "Physical",
        "description": (
            "A faint botanical chemical smell. "
            "Cross-references to the same compound as the glass residue. "
            "Priya handled the vial here before going to the upper deck corridor."
        ),
        "requires_examine": True,
        "unlock_condition": "aconitine_identified",
        "revisit_triggers": ["aconitine_identified"],
        "tamperable": False,
    },

    # ── GUEST CABIN 1 (MARTIN) ─────────────────────────────

    "martin_notebook": {
        "name": "Martin's Financial Notebook",
        "room": "guest_cabin_1",
        "tier": 1,
        "type": "Documentary",
        "description": (
            "Open on the desk. Financial notations in personal shorthand — "
            "columns of figures, account references. "
            "Looks suspicious. Is actually notes on the blackmail account structure."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "alderton_draft": {
        "name": "Alderton Report Draft",
        "room": "guest_cabin_1",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "A partial printout of the Alderton forensic finance report. "
            "It frames Martin as the sole architect of Richard's "
            "financial concealment scheme. The same mechanism used against Priya."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "martin_reminder": {
        "name": "Martin's Reminder Note",
        "room": "guest_cabin_1",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "A Post-it on the desk: 'NV — CI account — ask him.' "
            "Looks like a coded instruction. "
            "Is a reminder about the Channel Islands blackmail account."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "fund_transfer": {
        "name": "Fund Transfer Receipt",
        "room": "guest_cabin_1",
        "tier": 3,
        "type": "Documentary",
        "description": (
            "Hidden in the lining of Martin's briefcase. "
            "A transfer of £340,000 made 72 hours before the voyage "
            "using Martin's credentials — but initiated by Richard. "
            "Designed to look like flight capital."
        ),
        "requires_examine": True,
        "unlock_condition": "alderton_draft",
        "revisit_triggers": ["alderton_draft"],
        "tamperable": False,
    },

    # ── GUEST CABIN 2 (DANTE) ──────────────────────────────

    "dante_laptop": {
        "name": "Dante's Laptop",
        "room": "guest_cabin_2",
        "tier": 1,
        "type": "Physical",
        "description": (
            "Open, screen locked. Login history shows the Madrid video call "
            "ran from 21:32 to 00:18. Confirms his alibi — "
            "he was in this cabin during the relevant period."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "dante_business_cards": {
        "name": "Dante's Business Cards",
        "room": "guest_cabin_2",
        "tier": 1,
        "type": "Physical",
        "description": (
            "Iberian Maritime Solutions. Professional, clean. "
            "One card has a mobile number handwritten on the back in different ink — "
            "an unregistered number. A burner."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": True,
    },

    "dante_carry_case": {
        "name": "Dante's Carry Case",
        "room": "guest_cabin_2",
        "tier": 2,
        "type": "Physical",
        "description": (
            "Locked. Contains documents and a foam-lined interior compartment "
            "sized precisely for a small glass vial. "
            "The compartment is empty. The foam retains a faint chemical impression."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": True,
    },

    # ── COMMUNICATIONS ROOM ────────────────────────────────

    "radio_log": {
        "name": "Radio Communications Log",
        "room": "communications_room",
        "tier": 1,
        "type": "Documentary",
        "description": (
            "Official record of all communications since departure. "
            "Confirms no distress calls made, no outside contact with passengers."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "router_log": {
        "name": "Wifi Router Access Log",
        "room": "communications_room",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "All devices connected to the network with timestamps. "
            "Dante's laptop: Guest Cabin 2, 21:32 to 00:18. "
            "Unregistered device (burner phone): Upper Deck Corridor, 18:43. "
            "Dante was there. Watching."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": True,
    },

    "deleted_router_file": {
        "name": "Deleted Router File",
        "room": "communications_room",
        "tier": 3,
        "type": "Documentary",
        "description": (
            "A partially recovered deleted file. "
            "The 18:43 burner phone ping was deleted after the investigation began. "
            "The deletion timestamp confirms someone covered their tracks."
        ),
        "requires_examine": True,
        "unlock_condition": "dante_stage_2",
        "revisit_triggers": ["dante_stage_2"],
        "tamperable": False,
    },

    # ── STERN DECK ─────────────────────────────────────────

    "railing_disturbance": {
        "name": "Railing Disturbance",
        "room": "stern_deck",
        "tier": 1,
        "type": "Physical",
        "description": (
            "A smear on the stern railing — could be from hands gripping it. "
            "The steward confirms nobody was scheduled on the stern deck "
            "last evening."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "stern_tissue": {
        "name": "Discarded Tissue",
        "room": "stern_deck",
        "tier": 2,
        "type": "Physical",
        "description": (
            "Wedged into a gap in the deck furniture. "
            "Contains faint traces of the same botanical compound "
            "as the glass residue. Priya came here after administering the poison."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": ["aconitine_identified"],
        "tamperable": True,
    },

    # ── MEDICAL BAY ────────────────────────────────────────

    "medical_report": {
        "name": "Dr. Soames Preliminary Report",
        "room": "medical_bay",
        "tier": 1,
        "type": "Documentary",
        "description": (
            "Cause of death: suspected cardiac arrest. "
            "No documented cardiac history. "
            "Unusual symptom progression noted."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "body_examination": {
        "name": "Body Examination Findings",
        "room": "medical_bay",
        "tier": 2,
        "type": "Physical",
        "description": (
            "Fingertip discolouration — peripheral circulatory failure. "
            "A specific aconitine marker. "
            "Symptom onset maps precisely to 19:30 — when Richard collected his drink."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "toxicology_kit": {
        "name": "Toxicology Analysis Result",
        "room": "medical_bay",
        "tier": 2,
        "type": "Physical",
        "description": (
            "Aconitine. Extracted from Aconitum — monkshood, wolfsbane. "
            "Colourless, nearly tasteless in alcohol. "
            "Lethal within four to six hours of ingestion."
        ),
        "requires_examine": False,
        "unlock_condition": "scotch_glass_area",
        "revisit_triggers": [],
        "tamperable": False,
    },

    # ── GALLEY ─────────────────────────────────────────────

    "marcus_service_log": {
        "name": "Marcus Webb's Service Log",
        "room": "galley",
        "tier": 1,
        "type": "Documentary",
        "description": (
            "Drink prepared 18:30. Dinner called 20:00. Body found 00:40. "
            "The tray position anomaly is noted — the glass had moved. "
            "Marcus logged it but did not escalate."
        ),
        "requires_examine": False,
        "unlock_condition": "marcus_interview",
        "revisit_triggers": [],
        "tamperable": False,
    },

    "crew_observations": {
        "name": "Marcus Webb's Personal Log",
        "room": "galley",
        "tier": 2,
        "type": "Testimonial",
        "description": (
            "Priya Nair on the upper deck corridor at 18:45 — no reason to be there. "
            "Dante's cabin light on but silent until 21:32. "
            "Thomas returning from upper deck at 22:50, visibly shaken."
        ),
        "requires_examine": False,
        "unlock_condition": "marcus_trust_2",
        "revisit_triggers": [],
        "tamperable": False,
    },

    # ── ENGINE ROOM ────────────────────────────────────────

    "manifest_anomaly": {
        "name": "Manifest Override Note",
        "room": "engine_room",
        "tier": 2,
        "type": "Documentary",
        "description": (
            "An unsigned annotation in the maintenance log: "
            "'P.4 manifest override confirmed.' "
            "A reference to the West African route protocol."
        ),
        "requires_examine": False,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "hidden_manifests": {
        "name": "Falsified Cargo Manifests",
        "room": "engine_room",
        "tier": 3,
        "type": "Documentary",
        "description": (
            "Taped under the secondary generator housing. "
            "Photocopies of three falsified Calloway Maritime cargo manifests — "
            "the Lagos-Marseille route. Direct evidence of the smuggling operation."
        ),
        "requires_examine": True,
        "unlock_condition": "manifest_anomaly",
        "revisit_triggers": ["manifest_anomaly"],
        "tamperable": False,
    },

    # ── STORAGE HOLD ───────────────────────────────────────

    "thomas_luggage": {
        "name": "Thomas's Luggage False Bottom",
        "room": "storage_hold",
        "tier": 1,
        "type": "Physical",
        "description": (
            "Thomas Whitfield's main case has a false bottom — visible on examination. "
            "It is empty. He used it to transport documents, "
            "now moved to his coat."
        ),
        "requires_examine": True,
        "unlock_condition": None,
        "revisit_triggers": [],
        "tamperable": False,
    },

    "vial_packaging": {
        "name": "Vial Packaging",
        "room": "storage_hold",
        "tier": 3,
        "type": "Physical",
        "description": (
            "A small cardboard box hidden behind the stored life raft. "
            "The lot number matches the vial found in Priya's cabin — "
            "same production batch. Dante sourced both."
        ),
        "requires_examine": True,
        "unlock_condition": "vial_found",
        "revisit_triggers": ["vial_found"],
        "tamperable": False,
    },
}