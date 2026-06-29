# DEAD WATER — Game Mechanics Bible
### Complete Rules, Systems, and Turn Structure
### Version 2.0 — Final
---

> This document is the single source of truth for all game mechanics.
> All decisions from the mechanics addendum and subsequent discussions
> have been incorporated here. No other mechanics document is needed.

---

# 1. OVERVIEW

Dead Water is a turn-based detective mystery. The player has 120–150 turns
to identify and correctly accuse Richard Calloway's murderer before the
murderer identifies them as a threat and eliminates them. Every turn costs
actions. Every action has consequences. Time is the pressure that makes
every decision meaningful.

---

# 2. THE TURN STRUCTURE

## What Is a Turn
A turn is one unit of player agency — not a fixed measure of time, but a
discrete investigative action window. One focused effort: searching a room,
having a conversation, reviewing evidence, making a decision.

## Actions Per Turn
The player receives **2 actions per turn**. Both actions must target
different things — you cannot spend both actions on the same suspect in
the same turn for interrogation purposes. However, talking to a suspect
and presenting evidence to that same suspect within the same conversation
counts as a single interaction, not two actions.

## Action Menu

| Action | Cost | Description |
|--------|------|-------------|
| **Explore** | 1 | Search a room for clues based on current evidence state |
| **Examine** | 1 | Look closely at a specific object already identified |
| **Talk** | 1 | Speak with a suspect — menu-based, no trust cost |
| **Interrogate** | 1 | Press a suspect harder — includes Direct Challenge, costs -1 trust |
| **Re-Check** | Full turn | Auto-scans all clues for contradictions — uses both actions |
| **Connect Clues** | 1 | Manually link two clues on the evidence board |
| **Call Meeting** | 1 | Trigger the one-time player-called meeting |
| **Accuse** | 1 | Formally accuse a suspect (max 2 per game) |
| **Review Notes** | Free | Check the notebook — no turn cost |
| **View Evidence Board** | Free | Open the evidence board — no turn cost |

## Turn Limit
- **Soft limit — Turn 120:** The murderer begins active elimination.
  Each subsequent turn has a 1-in-5 chance of a fatal event.
- **Hard limit — Turn 150:** If no correct accusation has been made,
  the murderer strikes and the game ends.

Both counters are always visible to the player.

---

# 3. MOVEMENT
Travel between locations on the yacht costs no actions. Movement is free.
Only the action taken at a location costs an action. This keeps the game
focused on investigative decisions, not navigation.

---

# 4. PASSENGER MEETINGS

## Scheduled Meetings
A passenger meeting triggers automatically every 15–20 turns. The interval
varies slightly to prevent players from gaming the schedule.

Approximate schedule:
```
Meeting 1  →  Turn 15–18
Meeting 2  →  Turn 33–38
Meeting 3  →  Turn 51–58
Meeting 4  →  Turn 69–78
Meeting 5  →  Turn 89–98
Meeting 6  →  Turn 107–115
Meeting 7  →  Turn 125–135  (if game still active)
```

## The Player-Called Meeting
Once per game, the player can call an emergency meeting by spending 1 action.
Effects: every suspect's trust drops by **-1** immediately as a social cost.
This meeting cannot be reversed or repeated. Use it carefully.

## Meeting Structure

**Phase 1 — Statements**
Every suspect gives a brief unprompted statement. Content is shaped by their
current trust level, what evidence has been discovered, and whether tampering
has occurred. Statements evolve across meetings — a suspect who said nothing
in Meeting 1 may contradict themselves in Meeting 3 if the investigation
has unsettled them. Suspects lie in their statements. Lies are not flagged
in real time — the player discovers them through cross-referencing.

**Phase 2 — Open Observation**
The player observes behaviour and reactions. Unusual reactions to another
suspect's statement are automatically logged in the notebook as Behavioural
clues. These require manual interpretation on the evidence board.

**Phase 3 — Free Interrogation Window**
The player may interrogate **2 suspects per meeting at zero trust cost**.
The group setting creates pressure that private conversations don't — suspects
answer more directly and contradictions surface more readily. Each interrogated
suspect receives up to 2 leading questions with a possible back-and-forth
follow-up per question (maximum 4 exchanges per suspect per meeting). The
player can present physical evidence during a meeting interrogation — all
other suspects observe the presentation and their reactions are logged.

**Phase 4 — Tampering Check**
Only active after the first wrong accusation. Runs at the end of every
meeting. See Section 9.

---

# 5. SUSPECT LOCATIONS — HOUSE ARREST

All suspects are confined to designated areas by James's authority as
investigating officer. They cannot leave the yacht — the storm prevents
this regardless.

## Fixed Locations

| Suspect | Location | Reason |
|---------|----------|--------|
| Gerald Ashworth | Main Lounge | Near the bar. He didn't argue. |
| Dante Reyes | Guest Cabin 2, Upper Deck | Requested privacy. Was granted it. |
| Priya Nair | The Library | Asked for somewhere quiet. |
| Nikolai Voss | The Dining Room | Central, observable. His choice. |
| Martin Holt | Guest Cabin 1, Main Deck | Withdrawn. Barely leaves. |
| Thomas Whitfield | Bow Deck (covered) | Refuses to be inside. |

## Suspect Availability
Suspects are accessible every turn unless their trust level is **-4 or -5**,
at which point they refuse meaningful engagement and give minimal responses
at meetings only.

## Searching Occupied Rooms
The player can search any room regardless of whether a suspect is present.
James has investigative authority — suspects cannot stop him. If a suspect's
trust is +2 or above, they may offer a small hint while being searched.
If trust is -3 or below, their visible discomfort is itself a Behavioural clue.

---

# 6. THE CONVERSATION SYSTEM

## Talk vs Interrogate
Both actions use the same menu. The difference is access and cost:
- **Talk** — full menu available, no trust cost. No Direct Challenge option.
- **Interrogate** — full menu plus the Direct Challenge option. Costs -1 trust.

A smart player can extract clues through Talk using careful topic selection
and evidence presentation. Interrogate is the aggressive route for when
patience has run out or the player needs to push on a specific lie.

## Menu Structure

Every conversation with a suspect offers these categories:

| Category | Description |
|----------|-------------|
| **Background** | General history, relationship with Richard |
| **That Evening** | Their account of the night of the murder |
| **Other Suspects** | Their observations about fellow passengers |
| **Direct Challenge** | Press on a specific inconsistency — Interrogate only |
| **Present Evidence** | Show a specific clue from the notebook |
| **[Topic unlocked by clue]** | New topics appear as evidence is found |

Topics that have been exhausted at the current trust level are greyed out
but remain visible. Raising trust may reopen them with new responses.

## Presenting Evidence
Showing a suspect a physical clue can unlock new dialogue options not
previously in the menu. The suspect's reaction — nervous, dismissive,
overly calm, genuinely confused — is automatically logged as a Behavioural
clue. Even a non-verbal reaction tells you something.

## The Bluff System
Once per suspect, the player can select a **Bluff** option — claiming to
have evidence or knowledge they don't actually possess.

- **They believe it:** They respond as though the evidence is real, potentially
  revealing something they would only say if cornered. No trust change.
- **They call it:** Trust drops **-2**. They become permanently more guarded
  on that topic. The bluff for that suspect is spent regardless of outcome.

Bluff availability is displayed in the menu and tracked per suspect.

## Catching Lies
When the player identifies a contradiction through cross-referencing and
confronts the suspect with it, the suspect must either double down or
partially admit. Successfully catching a lie gives **+1 trust** — the
suspect respects being outmanoeuvred. The contradiction is logged on the
evidence board as a **Contradiction clue**, its own category.

---

# 7. THE TRUST SYSTEM

Every suspect has a trust meter ranging from **-5 to +5**.

## Starting Values
- All suspects begin at **0** (neutral)
- **Priya Nair** starts at **-1** (guarded, distrustful of authority)
- **Thomas Whitfield** starts at **+1** (respects directness, slightly open)

## Trust Change Table

| Action | Change |
|--------|--------|
| Interrogate (private room) | -1 |
| Interrogate at meeting | 0 (free window) |
| Share evidence that helps suspect's situation | +1 |
| Correctly identify their secret in conversation | +2 |
| Catch them in a lie and confront it successfully | +1 |
| Accuse them (wrong accusation) | -5 (instant) |
| Player-called meeting (all suspects) | -1 (all) |
| Bluff and they call it | -2 |
| Time passing without interaction | No change |

## Trust Rules
- Suspects do not interact with each other — trust is only affected by
  James's direct actions
- Trust does not decay or recover passively over time
- Trust cannot be recovered after an incorrect accusation (stays at -5)

## What Trust Unlocks

| Trust Level | What the Suspect Reveals |
|-------------|--------------------------|
| -5 to -4 | Refuses engagement. Minimal meeting responses only. |
| -3 to -2 | Surface information only. Deflects personal questions. |
| -1 to 0 | Answers direct questions carefully. Lies on sensitive topics. |
| +1 to +2 | Begins to volunteer information. Admits personal details. |
| +3 to +4 | Will confirm or deny specific accusations if pressed reasonably. |
| +5 | Full confidence. Tells their core secret if asked directly. |

Trust meters are always visible in the HUD.

---

# 8. THE CLUE SYSTEM

## Notebook — Auto-Collection
When an Explore or Examine action yields a clue, it is automatically logged.
The player does not choose what to record. The notebook is organised by
location. Each entry shows:
- Brief description of what was found
- Turn number found
- Type tag: **Physical / Testimonial / Documentary / Behavioural / Contradiction**

Reviewing the notebook is a **free action** with no turn cost.

## Room Exploration Rules
One Explore action searches a room fully **based on the player's current
evidence state**. A room yields every clue available given what the player
currently knows. Returning to a previously searched room after finding new
evidence elsewhere may unlock additional clues that weren't visible before.

When a new clue makes a previously searched room relevant again, it is
flagged as **[REVISIT RECOMMENDED]** in the notebook. This is a hint, not
a requirement. A cleared room shows a ✓ marker. If new evidence makes it
relevant again, ✓ changes to [REVISIT RECOMMENDED].

The glass in Richard's study requires a specific **Examine** action on the
drinks area after the room has been explored. It is not automatically
collected during an Explore.

## Evidence Board — Manual Connection
Viewing the evidence board is **free** — no action cost. The board has
three layers:

**Layer 1 — Suspect Profiles**
Each suspect has a card. The player assigns clues to suspects to build a
case for or against them.

**Layer 2 — Timeline**
The player reconstructs the sequence of events on the night of the murder
by placing clues at their correct times.

**Layer 3 — Connection Web**
Free-form linking between any two clues. The player labels connections
themselves. This is where deduction happens.

Manually connecting two clues costs **1 action**. Viewing existing
connections costs nothing.

## The Re-Check System
The player can trigger a **Re-Check** at any time. This automatically scans
all discovered clues for contradictions and possible connections, flagging
anything the player has not yet manually linked. Cost: **1 full turn** (both
actions are consumed). Contradictions identified by Re-Check are flagged
automatically at no additional cost.

Use Re-Check deliberately — when the player believes they have gathered
enough evidence to warrant a full audit.

## Clue Tiers

**Tier 1 — Surface Clues (findable Turns 1–40)**
Findable with a single Explore action in accessible locations. Establish
that a crime occurred and introduce early contradictions. Most point in
multiple directions.

**Tier 2 — Hidden Clues (findable Turns 20–80)**
Require either a prior Tier 1 clue to make sense, a specific trust level
with a suspect, or an Examine action following an initial Explore. Begin
to narrow the field.

**Tier 3 — Deep Clues (findable Turns 60–120)**
Locked behind maximum trust with a specific suspect, a combination of
evidence board connections, or a location that becomes meaningful after
a specific story event. These are the case-breaking clues.

---

# 9. THE ACCUSATION SYSTEM

## Making an Accusation
Accusing a suspect costs **1 action** and is done outside of meetings —
James files charges as a police officer, he does not point fingers at
the dinner table. Maximum **2 accusations** per game. The counter is
always visible.

## Evidence Threshold
Accusations require a minimum number of evidence board connections
linking a suspect to the crime:

| Target | Minimum Connections |
|--------|-------------------|
| Any suspect | 3 connections |
| Dante Reyes | 5 connections (higher bar — he is the architect) |
| Priya (secondary) | 3 connections, only available after Dante is accused |

The player cannot accuse on pure instinct. James is a professional.

## First Wrong Accusation
1. The wrongly accused suspect reacts — shock, anger, or cold calculation
2. All other suspects' trust drops **-1**
3. Dante enters active threat mode (Stage 1 escalation)
4. Tampering system activates from the next meeting onward
5. **One meeting grace period** — the player must make a correct accusation
   before the end of the next scheduled meeting, or they are killed

## Second Wrong Accusation
The player is killed the turn after the second wrong accusation. No grace
period. The killer cannot afford to leave a dangerous and floundering
investigator unaddressed.

## Correct Accusation — Dante Reyes
Triggers the endgame confrontation. Dante does not confess. The player
can ask him 3 final questions. His answers — and what he refuses to say
— are the final piece of evidence. The strength of the player's case
determines the ending outcome.

---

# 10. EVIDENCE TAMPERING

Tampering activates only after the first wrong accusation.

## Who Can Tamper and What They Can Touch

| Tamperer | What They Can Tamper |
|----------|---------------------|
| Dante Reyes | Wifi router logs, Clerkenwell travel records, cartel documents in Nikolai's files |
| Priya Nair | The vial in her cabin, anonymous invitation records, her private conversation notes |
| Wrongly accused suspect | Evidence most directly connected to their own exposure |

Tamperers cannot destroy evidence about someone else's history — only
evidence connected to their own secrets.

## Tampering Probability (per undiscovered clue, per meeting)

| Outcome | Normal | Stage 2 Active |
|---------|--------|----------------|
| Safe | 50% | 35% |
| Degraded (partial information lost) | 30% | 30% |
| Destroyed (gone permanently) | 20% | 35% |

The player is not notified when tampering occurs. They discover it on arrival.

## Protecting Against Tampering
The player can **secure a location** by spending 1 action. Secured locations
cannot be tampered with. Rules:
- Maximum **2 secured locations** at any time
- Changing which locations are secured costs **1 action**
- Once a room is fully explored and all clues collected, securing it is
  unnecessary — discovered clues are permanently safe
- Securing is only valuable for rooms known (or suspected) to contain
  undiscovered evidence

---

# 11. KILLER ESCALATION

After the first wrong accusation, Dante Reyes begins actively working
against the investigation.

## Stage 1 — Alert (immediate on first wrong accusation)
- Dante's trust drops to **-3** permanently and cannot be raised
- He begins making meeting statements designed to redirect suspicion
  toward Gerald and Thomas
- The player is informed that Dante was observed speaking privately
  with Priya — content unknown

## Stage 2 — Active (5 turns after first wrong accusation)
- Dante stops respecting house arrest
- He moves through three scripted locations in sequence, each for
  a specific tampering objective:
  1. **Communications Room** — to delete wifi router logs (burner phone evidence)
  2. **Upper Deck Corridor** — to check for anything left at the poisoning site
  3. **Richard's Study** — to access and wipe the private tablet
- If the player is in Richard's study when Dante arrives, they come face
  to face. He will not attack. What he says in that encounter confirms
  everything — if the player is paying attention.
- Tampering destruction probability rises to **35%**

## Stage 3 — Hunting (after second wrong accusation OR turn 120+)
- Each turn carries a **1-in-5 chance of a fatal event**
- Fatal events are narrated as accidents: a loose railing, a door that
  locks from outside, equipment failure
- The player has one final chance at a correct accusation before the
  next fatal event check

---

# 12. WIN AND LOSS CONDITIONS

## Win Conditions

| Ending | Condition |
|--------|-----------|
| **Full Resolution** | Accuse Dante before turn 120 with 5+ evidence connections. Full prosecution. |
| **Partial Resolution** | Accuse Dante before turn 150 with 3–4 connections. Case is weak but holds. |
| **Complex Resolution** | Accuse both Dante and Priya. Morally complete ending — neither comfortable nor clean. |

## Loss Conditions

| Loss | Condition |
|------|-----------|
| **Turn Limit** | Reach turn 150 without a correct accusation |
| **Wrong ×2** | Two wrong accusations, fail to correct before the next meeting |
| **Hunted** | Fatal event roll succeeds during Stage 3 |
| **Isolation** | All six suspects reach trust -5 — case becomes unsolvable |

---

# 13. THE INTERFACE — ALWAYS VISIBLE

```
┌─────────────────────────────────────────────────────────┐
│  DEAD WATER                            TURN: 047 / 150  │
│  ───────────────────────────────────────────────────    │
│  ACCUSATIONS REMAINING: 2    MEETING IN: 6 turns        │
│  PLAYER MEETING: READY                                  │
│  ───────────────────────────────────────────────────    │
│  TRUST                                                  │
│  Gerald Ashworth    [▓▓▓▓▓▓░░░░]  +1                   │
│  Dante Reyes        [░░░░░░░░░░]   0                   │
│  Priya Nair         [▓▓▓▓▓▓▓░░░]  +2                   │
│  Nikolai Voss       [▓▓▓▓▓▓░░░░]  +1                   │
│  Martin Holt        [░░░░░░░░░░]   0                   │
│  Thomas Whitfield   [▓▓▓▓▓▓▓░░░]  +2                   │
│  ───────────────────────────────────────────────────    │
│  SECURED: Library  |  [empty]                           │
│  CLUES FOUND: 14   CONNECTIONS: 7   BLUFFS USED: 1/6   │
└─────────────────────────────────────────────────────────┘
```

---

# 14. TURN FLOW SUMMARY

```
START OF TURN
  ↓
Player takes Action 1
  ↓
Narrative result displayed
Notebook auto-updates if clue found
  ↓
Player takes Action 2
  ↓
Narrative result displayed
Notebook auto-updates if clue found
  ↓
Turn counter increments
  ↓
CHECK — Meeting turn?
  YES → Run meeting sequence:
        Statements → Observation → Free interrogations → Tampering check
  NO  → Continue
  ↓
CHECK — Turn 120 or above?
  YES → Run fatal event roll (1-in-5)
  NO  → Continue
  ↓
Display updated HUD
  ↓
Player chooses next actions
```

---

*Document version 2.0 — Final*
*Companion documents: Character Bible | What Actually Happened*
