ROOMS = {

    # ── TOP DECK ───────────────────────────────────────────

    "upper_deck_corridor": {
        "name": "Upper Deck Corridor",
        "deck": "top",
        "description": (
            "The corridor outside Richard's study. "
            "A silver tray sits on the sideboard by the study door. "
            "The storm is loudest here."
        ),
        "connections": ["richard_study", "sky_lounge", "main_saloon"],
        "clues": ["silver_tray", "tray_position"],
    },

    "sky_lounge": {
        "name": "Sky Lounge",
        "deck": "top",
        "description": (
            "Glass on three sides, rain-streaked and dark. "
            "Two chairs face the harbour. "
            "The lights of the dock are smeared orange blurs."
        ),
        "connections": ["upper_deck_corridor", "bridge"],
        "clues": ["cigarette_end", "sight_line"],
    },

    "bridge": {
        "name": "The Bridge",
        "deck": "top",
        "description": (
            "Navigation consoles, radar screens, the wheel. "
            "Captain Marsh's domain. "
            "Through the forward windows, the harbour is rain and orange light."
        ),
        "connections": ["sky_lounge", "upper_deck_corridor"],
        "clues": ["harbour_log", "passenger_manifest", "captain_log",
                  "route_charts"],
    },

    "richard_study": {
        "name": "Richard's Study",
        "deck": "top",
        "description": (
            "Dark wood panelling. A large mahogany desk. "
            "Bookshelves lined with volumes that look read rather than decorative. "
            "A leather chair, slightly displaced from where Richard fell. "
            "The silver tray from the corridor sits empty on the sideboard."
        ),
        "connections": ["upper_deck_corridor", "richard_cabin"],
        "clues": ["scotch_glass_area", "displaced_chair", "desk_calendar",
                  "locked_drawer", "richard_tablet"],
    },

    "richard_cabin": {
        "name": "Richard's Cabin",
        "deck": "top",
        "description": (
            "The stern suite. A king bed, dressing area, private terrace. "
            "Everything chosen by someone who understood comfort as power. "
            "Immaculate and impersonal."
        ),
        "connections": ["richard_study"],
        "clues": ["passport_docs", "medication_bottles", "study_key",
                  "pi_correspondence", "tablet_access_code", "hidden_compartment"],
    },

    # ── MAIN DECK ──────────────────────────────────────────

    "bow_deck": {
        "name": "Bow Deck",
        "deck": "main",
        "description": (
            "The forward exterior deck. Storm-exposed. "
            "A covered section at the rear offers shelter — "
            "two teak chairs, a small table. "
            "Thomas Whitfield sits in the covered section with a blanket."
        ),
        "connections": ["main_saloon"],
        "clues": ["thomas_envelope", "bow_scuff_marks", "thomas_notes"],
    },

    "main_saloon": {
        "name": "Main Saloon",
        "deck": "main",
        "description": (
            "The social heart of the yacht. Sofas around a low table, "
            "a bar along the starboard wall. "
            "Gerald Ashworth has colonised the sofa nearest the bar."
        ),
        "connections": ["bow_deck", "dining_room", "library",
                        "guest_cabin_1", "guest_cabin_2", "communications_room", "upper_deck_corridor"],
        "clues": ["gerald_glasses", "gerald_note", "gerald_phone",
                  "gerald_confession"],
    },

    "dining_room": {
        "name": "Dining Room",
        "deck": "main",
        "description": (
            "A formal table seating twelve, still set from last night's dinner. "
            "Glasses uncleared, napkins unfolded. "
            "Nikolai Voss sits at the far end, facing the door. Always facing the door."
        ),
        "connections": ["main_saloon", "galley"],
        "clues": ["dinner_seating", "richard_dinner_placement",
                  "nikolai_notepad", "napkin_note"],
    },

    "library": {
        "name": "The Library",
        "deck": "main",
        "description": (
            "A small wood-panelled room off the main saloon. "
            "Floor-to-ceiling shelves, a reading chair, a writing desk. "
            "Priya Nair sits at the desk staring at the middle distance."
        ),
        "connections": ["main_saloon"],
        "clues": ["priya_it_memo", "library_annotation", "priya_notebook",
                  "library_smell"],
    },

    "guest_cabin_1": {
        "name": "Guest Cabin 1",
        "deck": "main",
        "description": (
            "One of the standard guest cabins. A single bed, small desk, "
            "porthole showing rain-streaked darkness. "
            "Martin Holt sits at the desk with a leather notebook open, writing nothing."
        ),
        "connections": ["main_saloon"],
        "clues": ["martin_notebook", "alderton_draft", "martin_reminder",
                  "fund_transfer"],
    },

    "guest_cabin_2": {
        "name": "Guest Cabin 2",
        "deck": "main",
        "description": (
            "The larger guest cabin. Dante Reyes has personalised it precisely — "
            "laptop open, one jacket hung neatly, one glass of water. "
            "The room tells you almost nothing about the person in it."
        ),
        "connections": ["main_saloon"],
        "clues": ["dante_laptop", "dante_business_cards", "dante_carry_case"],
    },

    "communications_room": {
        "name": "Communications Room",
        "deck": "main",
        "description": (
            "A small technical room. Satellite systems, wifi router, radio. "
            "The satellite connection is degraded by the storm. "
            "The wifi router runs on internal power and functions normally."
        ),
        "connections": ["main_saloon"],
        "clues": ["radio_log", "router_log", "deleted_router_file"],
    },

    "stern_deck": {
        "name": "Stern Deck",
        "deck": "main",
        "description": (
            "The aft exterior deck. Sun loungers folded against the storm. "
            "The stern railing overlooks the harbour. "
            "Below the railing, dark water."
        ),
        "connections": ["dining_room", "main_saloon"],
        "clues": ["railing_disturbance", "stern_tissue", "object_in_water"],
    },

    # ── LOWER DECK ─────────────────────────────────────────

    "medical_bay": {
        "name": "Medical Bay",
        "deck": "lower",
        "description": (
            "A small but properly equipped medical room. "
            "Dr. Soames sits at her desk with a medical report open. "
            "A covered shape on the examination table is very still."
        ),
        "connections": ["galley"],
        "clues": ["medical_report", "body_examination", "toxicology_kit"],
    },

    "galley": {
        "name": "Crew Quarters and Galley",
        "deck": "lower",
        "description": (
            "The working underbelly of The Meridian. "
            "A compact galley kitchen, a mess table, crew corridors. "
            "Marcus Webb moves between here and the service routes above."
        ),
        "connections": ["main_saloon", "engine_room", "medical_bay"],
        "clues": ["marcus_service_log", "glenfarclas_bottle",
                  "crew_observations", "galley_bin"],
    },

    # ── BELOW DECK ─────────────────────────────────────────

    "engine_room": {
        "name": "Engine Room",
        "deck": "below",
        "description": (
            "Loud even at rest — the generator runs constantly. "
            "The smell of diesel and oil. "
            "Not a space anyone comes to willingly."
        ),
        "connections": ["galley", "storage_hold"],
        "clues": ["manifest_anomaly", "hidden_manifests"],
    },

    "storage_hold": {
        "name": "Storage Hold",
        "deck": "below",
        "description": (
            "The lowest accessible space on The Meridian. "
            "Provisions, spare equipment, guest luggage stored for the voyage. "
            "Single bulkhead light. The sound of water against the hull is immediate."
        ),
        "connections": ["engine_room"],
        "clues": ["thomas_luggage", "dante_second_case", "vial_packaging"],
    },
}

# Rooms where suspects are stationed
SUSPECT_LOCATIONS = {
    "gerald":  "main_saloon",
    "dante":   "guest_cabin_2",
    "priya":   "library",
    "nikolai": "dining_room",
    "martin":  "guest_cabin_1",
    "thomas":  "bow_deck",
}

# Crew locations
CREW_LOCATIONS = {
    "marcus":  "galley",
    "soames":  "medical_bay",
    "captain": "bridge",
}