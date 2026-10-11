# Canon Rules — The Kingdoms of Ardovia

This document defines the canon hierarchy, status conventions, and source-of-truth rules for the Ardovia World Bible. All contributors to the project — writers, designers, artists — must follow these conventions when creating, updating, or referencing any World Bible material.

---

## 1. The Four Canon Statuses

Every claim, element, or section in the World Bible carries one of four canon statuses. These statuses must be declared explicitly in the frontmatter of each section file and may be applied inline using bold-bracket markers.

---

### CANON

A **CANON** element is approved by the project owner and is binding across all project documents. Canon elements may not be contradicted by any other document without an explicit deprecation and revision process.

Canon elements include: the existence and names of the seven kingdoms; the seven elemental Gifts; the Long War and its 18-year duration; the Maker as the world's creator; the Covenant (Foedus); the Fallen as rebel Heralds; the Umbrath Scar as the Fallen's landing point and fortress; Baharam's Fire Gift; the distinction between the Promise (Foedus) and the Prophecy Rune (Signum Prophetiae); the Primordial Dark as neutral pre-creation state; the meteor as the Fallen's physical escape.

Use inline: **[CANON]**

---

### PROVISIONAL

A **PROVISIONAL** element has been accepted for use across the project and may be treated as working canon, but it remains explicitly open to revision without a formal deprecation process. Most world details not yet reviewed by the project owner carry this status.

Provisional elements include: Great Mage names and characterizations; the Runestone of Extended Iter and its mechanics; the seven-branch structure of each Gift; most geographic details below the macro level; cultural practices described for each kingdom.

Provisional status does not mean the element is weak or likely to change — it means it has not yet received a formal owner review stamp. In most cases provisional content will be confirmed as canon after review.

Use inline: **[PROVISIONAL]**

---

### PROPOSED

A **PROPOSED** element has been drafted and submitted but has not yet been accepted for use. Proposed elements should not be treated as canon in other documents. They may appear in design discussions, option lists, or open-question responses, but must be marked clearly.

Proposed elements include: the seven elemental constellations; the Visual Direction for the Three Darknesses; individual spell-word proposals; draft political detail about specific houses and factions.

Use inline: **[PROPOSED]**

---

### DEPRECATED

A **DEPRECATED** element was once canon or provisional but has been explicitly overturned. Deprecated elements must be retained in the record to prevent their accidental reintroduction, but must not be used in any active document.

Known deprecated elements:
- The earlier draft identifying Grannus as the Great Mage of Earth (DEPRECATED — Grannus is Great Mage of Light; Devakles is Great Mage of Earth).
- Any reference to Aren having no access to Fire magic early in the game (DEPRECATED — basic Ignis cantrips are active from the start).

Use inline: **[DEPRECATED]**

---

## 2. Source-of-Truth Hierarchy

The following hierarchy determines which document is authoritative when sources conflict.

### Tier 1 — Owner-Approved Resolutions (Highest Authority)
Explicit decisions made by the project owner in formal review sessions, recorded in [`Open-Questions.md`](../../World%20Bible/00-Project/Open-Questions.md) (Section 2: Resolved Questions). These override all other sources.

### Tier 2 — The World Bible
The World Bible section files in this folder structure constitute the primary ongoing world record. When a screenplay and a World Bible document disagree, the World Bible is correct unless the screenplay contains a more recent owner-approved update.

### Tier 3 — The Magic System Document
The magic system document is authoritative for mechanical lore rules (what magic can and cannot do, the cost structure, the stone rules). Where the World Bible and magic system disagree on lore implications, **flag it rather than silently resolving it**.

### Tier 4 — The Screenplay
The screenplay is a creative document and may deviate from established lore for narrative reasons. Deviations do not retroactively change the World Bible — they generate a flag that the discrepancy must be resolved.

### Tier 5 — Source Notes and Draft Documents
Early draft files (e.g., `[Ardovia_World_Overview_v0.4.md](../../sketches/source-drafts/Ardovia_World_Overview_v0.4.md)`) are valuable source material but are not authoritative. They represent working thinking, not settled canon.

**The golden rule: when Tier 2, 3, and 4 conflict on the same point, create an entry in [`Open-Questions.md`](../../World%20Bible/00-Project/Open-Questions.md) and mark the relevant World Bible claim as OPEN until the owner resolves it. Do not silently pick one version.**

---

## 3. How to Mark Content

### Document Presentation
World Bible section files begin directly with their level-1 heading `# [Section Title]` followed immediately by content subsections (`## [X.1 ...]`). Repetitive status/source metadata header blocks have been retired to keep all documents clean, professional, and directly readable. Global change records are maintained in [`Changelog.md`](Changelog.md), while open dilemmas are catalogued in [`Open-Questions.md`](Open-Questions.md).

### Inline Markers
Use bold-bracket markers for specific claims within a document:

- **[CANON]** — This specific claim is approved canon.
- **[PROVISIONAL]** — Accepted working detail; not yet formally confirmed.
- **[PROPOSED]** — Drafted but not yet accepted.
- **[DEPRECATED]** — Overturned; retained for record only.

### Open Placeholders
When a narrative or mechanical element is deliberately unresolved:
1. Mark it clearly in the text using `### [OPEN — SUBJECT]` or inline `**[OPEN PLACEHOLDER: OQ-xx]**`.
2. Do not leave open questions embedded invisibly in prose.
3. Every unresolved question must be catalogued in [`Open-Questions.md`](Open-Questions.md) with candidate options and setting impact. Do not use blockquoted notes (`>`) for setting lore or open placeholders.

---

## 4. Etymology, Fiction, and Verification

**A note on classical language use:** Many names, titles, and terms in Ardovia are derived from Greek and Latin roots. This derivation is a worldbuilding aesthetic choice, not a claim to historical accuracy.

The following principle applies:

**Principle:** Historically-verified etymology does **not** automatically confer canon status. The project owner's approval confers canon status.

A name may be etymologically impeccable Latin and still require owner approval before it is used in canon documents. Conversely, a name that stretches or departs slightly from strict etymology may be approved canon if the project owner finds it tonally correct.

Etymology research is a tool for generating good candidates, not a substitute for the approval process. Etymological notes may be included in parentheses or footnotes for reference, but they do not constitute a rationale for treating a proposed name as canon.

---

## 5. The Promise and the Prophecy Rune — Terminological Distinction

This distinction is recorded here as a canon rule because the two concepts are frequently conflated in common in-world speech and in early draft documents.

| Term | Latin Name | Nature | Status |
|---|---|---|---|
| The Promise | *Foedus* | Theological concept — the Maker's declaration at the Covenant that one person would be born with power over all Seven Gifts | CANON |
| The Prophecy Rune | *Signum Prophetiae* | Physical object — the rune that embodied the Promise, kept in the Temple of the Maker in Concordia; shattered into seven shards at the meteor's fall | CANON |

**In-world common usage:** Most Ardovians say 'the Prophecy' to refer to both concept and rune interchangeably. This imprecision is accurate to the world — theologians and scholars use the correct terms; common people do not.

**In World Bible documents:** Always use the precise terms. Do not use 'Prophecy' to mean 'Promise' or vice versa.

---

## 6. The Principle of Selective Detail

The World Bible is a reference document, not an obligation engine. Not every element listed in an index entry must be fully developed. The following principle applies:

**Principle of Selective Detail:** Add detail where the story needs it. Mark gaps clearly. Do not manufacture false specificity.

A placeholder or OPEN marker is preferable to invented detail that has not been approved. If a question is genuinely open, say so. If a detail is genuinely provisional, mark it. Accurate ambiguity is more useful to the project than confident inaccuracy.

This applies especially to numerical specifics (magic costs, population figures, distances, dates) and to character backstory elements that intersect with open narrative decisions. Where detail is provided, it should be specific and usable. Where it is not yet decided, it should be clearly flagged.

---

## 7. Version Control and Changelog

All significant changes to World Bible content should be recorded in [`Changelog.md`](../../World%20Bible/00-Project/Changelog.md). A 'significant change' includes: any status upgrade (PROPOSED → PROVISIONAL → CANON), any deprecation, any resolution of an open question, and any addition of a new section.

Minor corrections (typos, phrasing improvements that do not change meaning) do not require changelog entries but should still be committed with descriptive notes if the project uses version control software.
