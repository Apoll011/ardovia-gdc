
---

# DOCUMENTATION ARCHITECTURE

I recommend storing these as **two collections of smaller documents**, not two enormous files.

For example:

```text
The-Kingdoms-of-Ardovia/
│
├── 00-Project/
│   ├── Project-Overview.md
│   ├── Creative-Vision.md
│   ├── Canon-Rules.md
│   ├── Open-Questions.md
│   └── Changelog.md
│
├── 01-World-Bible/
│   │
│   ├── 01-Foundations/
│   │   ├── World-Overview.md
│   │   ├── Cosmology.md
│   │   ├── Geography.md
│   │   └── Calendar-and-Astronomy.md
│   │
│   ├── 02-History/
│   │   ├── Historical-Overview.md
│   │   ├── Historical-Timeline.md
│   │   └── Historical-Events/
│   │
│   ├── 03-Civilizations/
│   │   ├── Peoples-and-Species.md
│   │   ├── Languages.md
│   │   └── Cultural-History.md
│   │
│   ├── 04-Kingdoms/
│   │   ├── Political-Geography.md
│   │   ├── Atropatia/
│   │   ├── Himora/
│   │   ├── Thalassia/
│   │   ├── Anemoria/
│   │   ├── Keraunia/
│   │   ├── Arcadia/
│   │   └── Hesperia/
│   │
│   ├── 05-Politics/
│   │   ├── High-Monarchy.md
│   │   ├── Law-and-Justice.md
│   │   └── Diplomacy.md
│   │
│   ├── 06-Religion/
│   │   ├── Faith-of-the-Maker.md
│   │   ├── Regional-Traditions.md
│   │   ├── Makers-Promise.md
│   │   └── Heralds-and-Fallen.md
│   │
│   ├── 07-Magic/
│   │   ├── Seven-Gifts.md
│   │   ├── Magical-Institutions.md
│   │   └── Magical-Artifacts.md
│   │
│   ├── 08-Society/
│   │   ├── Social-Structures.md
│   │   ├── Daily-Life.md
│   │   ├── Economy.md
│   │   └── Warfare.md
│   │
│   ├── 09-Nature/
│   │   ├── Flora.md
│   │   └── Bestiary.md
│   │
│   ├── 10-People-and-Places/
│   │   ├── Settlements/
│   │   ├── Factions/
│   │   └── Characters/
│   │
│   └── 11-Reference/
│       ├── Atlas/
│       ├── Glossary.md
│       ├── Research/
│       └── Canon-Registry.md
│
├── 02-Game-Design/
│   │
│   ├── 01-Foundations/
│   ├── 02-Player/
│   ├── 03-Combat-and-Magic/
│   ├── 04-World-and-Exploration/
│   ├── 05-NPC-and-AI/
│   ├── 06-Narrative-and-Quests/
│   ├── 07-Economy-and-Systems/
│   ├── 08-Enemies-and-Encounters/
│   ├── 09-UI-and-Presentation/
│   ├── 10-Technical/
│   └── 11-Production/
│
├── 03-Narrative/
│   ├── Story-Outline.md
│   ├── Screenplay/
│   ├── Character-Arcs/
│   ├── Dialogue/
│   └── Quest-Scripts/
│
├── 04-Art-and-Audio/
│   ├── Art-Bible/
│   ├── Concept-Art/
│   ├── Maps/
│   ├── Music/
│   └── Sound-Design/
│
└── 05-Research/
    ├── Historical/
    ├── Cultural/
    ├── Linguistic/
    └── References/
```

---

# Important recommendations

There are five decisions I would make before expanding the documentation.

### 1. Treat the World Bible as independent of Blade

Your world should make sense even if Blade never existed.

The Seven Crowns, the Maker's faith, the economy, the conflicts between Himora and Keraunia, and the relationship between humans and elves should all have histories and motivations independent of the protagonist.

Blade's story then becomes something that happens **within an already functioning world**.

That makes Ardovia more convincing and gives you more freedom for future stories or games.

(Inside the blase section on the WB add everything about him)

### 2. Separate the world's magic from the game's magic mechanics

Your existing Magic System GDD v6.0 appears to combine two different things.

**World Bible:** Why the Maker granted seven Gifts, why stones allow foreign casting, why Umbra corrupts, and how society regulates magic.

**GDD:** How many fusion slots the player has, the percentage of mana locked by each stone, spell damage, progression, and balancing.

This distinction matters because you may rebalance a spell twenty times without changing the lore.


(It should be done... from the magic system use the usefull data that should go on wb and the other data in the GDD)

### 3. Give politics considerably more attention

One of the strongest aspects of your setting is the political arrangement.

You have seven kingdoms under one High Monarch, each controlling a unique magical resource, while Himora processes the stones that allow people to use foreign Gifts.

That raises important questions:

- Why would the other kingdoms tolerate Himora's monopoly?
- What prevents one kingdom from monopolizing magical stones?
- Can the Basileus command another kingdom's army?
- What happens when the Seven Crowns disagree during a war?
- Can a monarch refuse the authority of the Basileus?
- Who controls the Temple of the Maker?
- What happens when the Chosen can use all seven Gifts without stones?

These are not minor details. They could shape the central conflicts of the game.

(Add this as questions in a file with the other confligs flags and other stuff to do from the WOrld overview documetn all in one file)

### 4. Establish a canon hierarchy

The documents already contains confirmed decisions, inventions, proposals, and material from a screenplay.

I recommend four statuses:

| Status | Meaning |
|---|---|
| **CANON** | Officially established and approved |
| **PROVISIONAL** | Currently accepted but subject to revision |
| **PROPOSED** | Idea awaiting approval |
| **DEPRECATED** | Previously used but no longer valid |

Keep source references separately from approval status. A historically verified etymology is not automatically approved Ardovian canon, and an owner-approved fictional rule does not need historical verification.

Source-of-truth rule: if the rewritten screenplay and World Bible and magic system disagree, the discrepancy should be flagged for a decision rather than silently changing either document.

### 5. Avoid turning every index entry into an obligation

The indexes above are intentionally comprehensive. They are a **reference architecture**, not a requirement to write hundreds of sections before development.

For example, you do not yet need to determine the exact banking system of Anemoria or the full genealogy of every Hesperian noble family.

Develop details when they satisfy at least one of these purposes:

- Explain an important aspect of the world.
- Support the story or a character.
- Influence gameplay.
- Resolve an inconsistency.
- Establish a constraint needed for future development.

**My strongest recommendation:** Start by formalizing the World Bible's cosmology, history, seven kingdoms, religion, magic, and political structure. These six areas are deeply interconnected in your existing draft. Once their foundations are stable, the remaining worldbuilding will be much easier to keep consistent.

For the GDD, prioritize the core gameplay loop, movement, combat, magic, progression, and the first playable region. Those will determine whether *The Kingdoms of Ardovia* succeeds as a game, rather than only as a fictional universe.
