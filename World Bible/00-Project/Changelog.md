# Changelog — The Kingdoms of Ardovia World Bible

This document records the version history of the Ardovia World Bible. Each entry describes the version, its approximate date (where known), the major changes introduced, and which sections or documents were affected. This file should be updated whenever a new version is issued.

## v2.0 — Continuity Fix Pass (D1–D14)

**Date:** October 2026  
**Type:** Continuity / rules alignment — no new lore invented beyond locked owner decisions

**Summary:** Owner-locked continuity pass aligning Lapides supply, channeling capacity, Fallen detection, Last Mercy, Veritas, moons/calendar, elf lifespan, geography labels, Contest Stage II/III, and draft-history cleanup. Bumped `configs/book-metadata.yaml` to **v2.0**.

| ID | Section(s) | One-line summary |
|---|---|---|
| D1 | §10.12, §10.3, §23.2.3, §23.12, §24.6, §28.6 (+ check §9.11, §12.11) | Realms quarry own raw stone; Himora alone cuts/tunes/certifies; Stage 1 intake rewritten; no Terrae-to-other-Gift retuning |
| D2 | §1.2, §10.12, §19.18, §21, §23.2–§23.12, §24.6/12, §26, §28.6, §29.10, §32–§34, RQ-18 | Introduced **channeling capacity**; 10% lock retargeted off Breath-well / mana pool |
| D3 | §23.1 Rule 7, §22.15, §23.9, §29.9 | Detection = strength × distance × local blight; Whispers never a note |
| D4 | §22.13 xref, §23.10, §34.2 | Last Mercy = single unbargained Umbra exception; second use = full Amplexus price |
| D5 | §23.7.7, §15.11, §17.9, §21.9 | Veritas detects conscious false belief only; lawful under oath-ward/writ |
| D6 | §31.9, §31.11, §31.15 | Removed `Pellere` / `Animare`; replaced with *Aeris* / *Terra* / *Fauna* |
| D7 | §4.1, §4.5–4.6 | Selene 28d; Noxis 1400/73d; *Harmonia* every **4** years / 1400 days; compact calendar table |
| D8 | §14.4 | Elf lifespan **4×** human (Melanthē ~310 still fits) |
| D9 | §4.1, §9.6, §9.15, §34.2–§34.5 | Draft/correction language stripped; pending-map & OQ-03 notes kept |
| D10 | §23.4, §6.11, §17.14 | Birthplace Gift rule (soil of first breath; sea/camps/Marches) |
| D11 | §16.11, §34.8 | Ardavantes II → House **Ardavantes** (not Adar-Rostam); Keraunes unchanged |
| D12 | §3.8, §10.1–10.2, §32.6, §31.13 | Vallaris northern fjord; Thalassor eastern bay; moons Selene/Noxis |
| D13 | §24.12 | Stage II = through fused stone; Stage III = stone-free foreign cast |
| D14 | §16.11, §34.8, §31.4, §25.8 | Valerius reign split; signal flares; *Vox* telegraph limits; Spatium/Fera only in §33.4 note |

**D7 arithmetic check (committed):**
```
Selene = 28 d; Noxis = 1400/73 ≈ 19.178 d; solar year = 350 d
50 × 28 = 1400; 73 × (1400/73) = 1400; 4 × 350 = 1400
gcd(50, 73) = 1 → first coincidence at 1400 days
```

**Open questions flagged (not changed):**
- §9.12 citation "(Screenplay, Act I, Scene 1)" — owner decision pending
- Blade/Aren screenplay diffs, Lapis Itineris removal, OQ-01 maps, OQ-03 names — out of scope

---

## v1.9 — Loop 09: People-Places Polish (Parts §32–§34) — Folder Loop Complete

**Date:** October 2026
**Type:** Folder polish — Part IX People-Places (final editorial folder)

**Summary:**
- §32 Cities: YS 18 sovereigns on capitals; Concordia processional axis / *Suburbium Spei* / empty vigil; Contest & Portus Calda texture; map OPEN → OQ-01 pointer.
- §33 Factions: houses synced to Crowns; Heliodorus = *Imperator Belli*; Artaxias ≠ Great Mage Ardavantes; branch Latin corrected.
- §34 Characters: status tags stripped; dossiers for Crowns / Heliodorus / Thalessa; relationships as table (no ASCII); Lumen Draught / Last Mercy clean.
- **Phase 1 folder loop (§01–§34) complete.** Remaining active OQs: **OQ-01** (cartography), **OQ-03** (secondary names).

---

## v1.8 — Loop 08: Nature Expansion (Parts §30–§31) + RQ-40/41

**Date:** October 2026
**Type:** Folder polish — Part VIII Nature; author-licensed OQ closure

**Summary:**
- §30 Flora heavily expanded (+21 named species): regional biomes, Lumen flora for *Potio Luminis*, anti-blight Arcadian trade herbs, Dead Zone ash ecology.
- §31 Fauna/Bestiary expanded (+25 native; +10 Umbra aberrations): ASCII art removed; *Fera* → *Fauna*; living shadow beasts only (no undead).
- **RQ-40:** High Satrap **Artaxias Ardavantes**. **RQ-41:** *Imperator Belli* **Heliodorus Manilius** (not Niketas).

---

## v1.7 — Loop 07: Society Polish (Parts §26–§29)

**Date:** October 2026
**Type:** Folder polish — Part VII Society

**Summary:**
- §26–§27: YS 18 Crowns named in social/cultural texture; *Suburbium Spei*; *Dies Foederis* = 2; empty veiled vigil; Home-Class / reflux / *Amplexus* paranoia.
- §28: Lapides monopoly vs Niketas quotas; Melissanthe escort fees; Breath/Dead Zone logistics.
- §29: Coalition vs Fallen doctrine; Contest as recruitment cover; *Legiones Lucis* / Aegis ≠ Praetorian; no Chronos / no undead weapons.
- Logged **OQ-31** (Atropatian High Satrap personal name) and **OQ-32** (*Imperator Belli* incumbent).

---

## v1.6 — Loop 06: Magic Polish (Parts §23–§25)

**Date:** October 2026
**Type:** Folder polish — Part VI Magic

**Summary:**
- §23 Seven Gifts: Home-Class + 10% lock; tiered Reflux; Aren immunity; Gift Latin locks (*Vita*, *Aeris*/*Velum*, *Fulgur*, *Aestus*); no Chronos/undead; Dead Zone anchor reclaim; Lumen Draught / Last Mercy; awakening order; renumbered Chosen section **§23.16** (was §23.25).
- §24 Institutions: Contest Crucible detail; Great Mage roster clean (Thalessa living Water); status labels stripped.
- §25 Science/Tech/Education: aligned to Concentus vocabulary and wartime academies.

---

## v1.5 — Loop 05: Religion Polish (Parts §19–§22)

**Date:** October 2026
**Type:** Folder polish — Part V Religion

**Summary:**
- §19 Faith: empty veiled vigil; *Dies Foederis* = 2; *Insula Sanctuarii* Light shard; Niketas / Larentia dual-sword wartime texture; Nature = *Vita*.
- §20 Regional traditions: named sovereigns (Melissanthe, Thalessa, Thoas fourth-omen, Melanthē sealed canopy, Larentia Aegis); Edict of Concordia without RQ meta.
- §21 Promise: Promise ≠ Rune; shard map + empty Concordia altar; Elven Root-Song clean; Aerion / Larentia claimant protocol.
- §22 Heralds & Fallen: Phobos tags stripped; Dead Zone anchor reclaim; no *Mortis*/Chronos; YS 18 political responses named.

---

## v1.4 — Loop 04: Government Polish + Sovereign Dossiers (RQ-34–39)

**Date:** October 2026
**Type:** Folder polish — Part IV Government; author-licensed OQ closure

**Summary:**
- Polish §16–§18: named YS 18 electors; Keeper **Larentia II**; Praetorian ≠ Aegis; Chronos purge in law; wartime *Lex Defensionis* friction; penitential pilgrimage diplomacy.
- Author creative license closed **OQ-25–OQ-30** as **RQ-34–RQ-39**: Melanthē, Larentia II, Aerion, Thoas, Melissanthe, Thalessa (Nereon historical only).
- Cross-links in §08, kingdom dossiers, §24 Water Mage, §34 Great Mage roster (status column pruned; branch Latin corrected).

---

## v1.3 — Loop 03: Kingdoms Polish (Parts §08–§15)

**Date:** October 2026
**Type:** Folder polish — Part III Kingdoms

**Summary:**
- Light polish of §08 Political Geography and gold-standard §09 Atropatia (Edict AF 1450 / EF 1; unanimous Basileus; *Insula Sanctuarii* Light shard; Vallaris Contest nomenclature).
- Full publication rewrites of sketch kingdoms §10–§15 (Himora, Thalassia, Anemoria, Keraunia, Arcadia, Hesperia) to Atropatia depth; status callouts stripped.
- Canon locks enforced: Grannus = Light / Devakles = Earth + Contest host; House Lithodoulos + Prorex under Niketas III; Nature Gift = *Vita*; *Fulgur* for Keraunia; Auraea (mother) ≠ Auraea Zephyris (founder); Valerius VI → Niketas succession; no undead/Chronos; tiered Mana Reflux; *Dies Foederis* = 2 days.
- Sovereign dossiers initially quarantined as OQ-25–30; resolved in v1.4 under author license.

---

## v1.2 — Loop 02: History Polish (Parts §05–§07)

**Date:** October 2026
**Type:** Folder polish — Part II History

**Summary:**
- Corrected AF era end (**AF 1450**), Gift Latin (*Aeris* / *Fulgur*), named **Phobos** in prehistoric rebellion, Edict of Concordia (EF 620) in Elven relations, wartime pilgrimage/Contest/Niketas anchors.
- Peoples: fixed broken Ancestor-Tree markup; YS 18 political/heresy cross-links.
- Languages: stripped GDD meta; *Velum* (not *Spatium*); glossary updated for unanimous Basileus, *Vita*, tiered Reflux, Promise/Rune distinction; OQ-03 name queue de-cluttered.
- Author Loop 01 decisions locked: **RQ-32** (*Dies Foederis* = 2 days), **RQ-33** (Nature Gift = *Vita*).

---

## v1.1 — Loop 01: Foundations Polish (Parts §01–§04)

**Date:** October 2026
**Type:** Folder polish — Part I Foundations

**Summary:**
- Corrected typos and canon drift (unanimous Basileus / Niketas III; Grannus Light + Devakles Earth; Promise at EF 1; twelve-century Rune dormancy; AF era end at AF 1450).
- Retired secondary-moon alias *Phobos* (collision with Archon Phobos).
- Aligned Nature Gift naming to *Vita* (branches *Silva / Fauna / Herba*); stripped status tags; pruned AI-slop / meta-commentary.
- Updated Insula Sanctuarii to Light-shard working placement; logged **OQ-24** (2 vs 4 intercalary *Dies Foederis*).

---

## v1.0 — Phase 0 Project-Wide Baseline Alignment

**Date:** October 2026
**Type:** Baseline rough-in of TODO-01–TODO-09, RQ integration, and author-licensed OQ implementations

**Summary:**
Executed Phase 0 of the World Bible editorial protocol before folder-by-folder polish loops:

1. **TODO-01–TODO-09 rough-ins** across History, Government, Religion, Magic, Society, Nature, and People-Places (Wars of the First Crowns relocation; unanimous *Conclave Lucis*; YS 18 wartime postures; penitential pilgrimages; wartime heresies; elevated *Foedus Promissum*; Basileus Niketas III + landmark High Monarchs; three-tier Mana Reflux; full Contest of Vallaris redesign).
2. **RQ-01–RQ-26** verified/embedded; Himora Grannus-as-Earth trap corrected to Devakles (RQ-08); 4-of-7 election language purged in favor of unanimous rule.
3. **Author-licensed OQs** implemented as **RQ-27–RQ-31** (Gift awakening order; seven shard working map; Lumen Draught & Last Mercy; Dead Zone healing; named Harmony spells).
4. **Quarantined** OQ-01 (cartography) and OQ-03 (secondary naming palettes) — no invented answers.
5. Project registers updated: `TODO.md`, `Open-Questions.md`.

**Primary files touched:** §05, §10, §15, §16, §18, §19–§24, §28–§30, §32–§34, and Foundations magic-law language.

---

## v0.9 — Canonization of the First Word (Prima Lux)

**Date:** October 2026
**Type:** Cosmogony canonization and scriptural opening establishment

**Summary:**
- Codified **«Prima Lux»** (*First Light*) as the canonical First Word (*Verbum Primum*) spoken by the Maker (*Auctor*) into the Primordial Darkness (*Tenebrae Primordiales*).
- Integrated *«Prima Lux»* as the opening sentence of the World Bible in `01-Foundations/01-Introduction-to-Ardovia.md` (§1.1).
- Harmonized cosmology, history, and religious doctrine across:
  - `01-Foundations/02-Cosmology-and-Creation.md` (§2.1, §2.3)
  - `02-History/05-History-of-Ardovia.md` (§5.2)
  - `05-Religion/19-The-Faith-of-the-Maker.md` (§19.3)
  - `05-Religion/21-The-Makers-Promise.md` (§21.12)
  - `07-Society/26-Society-and-Social-Structures.md` (§26.7 — *Festum Primae Lucis*)
- Resolved and catalogued under **RQ-26** in `World Bible/00-Project/Open-Questions.md`.

---

## v0.8 — Section 03 (Geography of Ardovia) Completed

**Date:** October 2026
**Type:** Foundation section authoring and macro-geographic canonization

**Summary:** 
Authoring of **Section 03: Geography of Ardovia** in **PART I — Foundations of the World** fully completed:
- `World Bible/01-Foundations/03-Geography-of-Ardovia.md` (§3.1–§3.16): Macro-geography, continental layout, islands, mountain ranges, river networks, climate zones, trade passages, and travel timelines.
- **Key Decisions Codified:**
  - **Northeast Island Resolved:** Established as **Insula Sanctuarii** (*Holy Sanctuary Isle*), an ancient pre-Covenant monastic haven suspected of harboring one of the seven shattered shards of the Prophecy Rune (resolving Q1-A).
  - **Continental Mountain Spine Resolved:** Established as **The Dragon's Teeth (*Montes Serrati*)**, a treacherous alpine cordillera running from Himora southwestward into Keraunia, acting as the continental divide (resolving Q2-B).
  - **Hydrological Network Resolved:** Established as the **Twin Fluvii System**: the broad western *Fluvium Aethelonis* (River Lethe) through Arcadia and Hesperia, and the mineral-rich eastern *Fluvium Rubrum* (Red River) through Atropatia to Portus Calda (resolving Q3-B).
  - **Continental Travel Scale Resolved:** Standardized on realistic medieval continental distances (~1,800–2,000 km across; 2–3 weeks by sea from Portus Calda to Vallaris, 1–2 months overland on foot) (resolving Q4-A).
  - **Natural Hazards Defined:** Confirmed as minor, realistic environmental constraints (dust-squalls, pass snowdrifts, localized lightning, coastal fogs) rather than unmanageable apocalypses (resolving Q5-Minor).
- Updated `tools/pdf-builder/book-metadata.yaml` activating Section 03 under `part-01-foundations`.

---

## v0.7 — Complete PART VII (Society, Economy and Daily Life: Sections 26–29)

**Date:** October 2026
**Type:** Complete Part authoring and canon expansion

**Summary:** 
Authoring of **PART VII — Society, Economy and Daily Life** fully completed:
- `World Bible/07-Society/26-Society-and-Social-Structures.md` (§26.1–§26.15): Castes, nobility, commoners, mages, family, kinship, gender equality, and social stigma of Amplexus.
- `World Bible/07-Society/27-Cultures-and-Everyday-Life.md` (§27.1–§27.15): Regional identities, hospitality law (*Lex Foci*), cuisines, costumes, architecture, seven-note musical motifs, and funerary beliefs.
- `World Bible/07-Society/28-Economy-and-Trade.md` (§28.1–§28.17): Monetary system (Aureus, Argenteus, Aes), Himoran lapidary monopoly, manufacturing hubs, banking, debt, and the Long War economy.
- `World Bible/07-Society/29-Warfare-and-Military-Organization.md` (§29.1–§29.17): Coalition legion organizations, combined-arms doctrine, Northern Bastion Line, the critical tactical dilemma of the "Fallen Sense", and major historical battles.
- Updated `tools/pdf-builder/book-metadata.yaml` activating Sections 26–29 under `part-07-society`.

---

## v0.6 — Section 09 (Atropatia) & Full PART IX (Sections 32, 33, 34)

**Date:** October 2026
**Type:** Kingdom file creation, complete Part IX authoring, and canon harmonization

**Summary:** 
1. Created `World Bible/03-Kingdoms/09-Atropatia-Kingdom-of-Fire.md` fulfilling Section 9 (subsections 9.1–9.20).
2. Authoring of **PART IX — Places, People and Organizations** fully completed:
   - `World Bible/09-People-Places/32-Cities-Settlements-and-Landmarks.md` (§32.1–§32.20)
   - `World Bible/09-People-Places/33-Factions-and-Organizations.md` (§33.1–§33.14)
   - `World Bible/09-People-Places/34-Characters-and-Historical-Figures.md` (§34.1–§34.18)
3. Consolidated all scattered lore on Aren, Baharam, Aren's mother, Grannus, Devakles, and companions into Section 34.
4. Cleaned up Section 09 so that §9.18 properly links to Section 34, preventing duplicate maintenance.
5. Harmonized cross-references across `05-History-of-Ardovia.md`, `06-Peoples-and-Species.md`, and `21-The-Makers-Promise.md`.

**Major Changes:**
- **Full Part IX Established:** 
  - **Section 32 (Settlements & Landmarks):** Detailed taxonomies for Concordia, Adarpolis, Himapolis, Thalassor, Zephyra, Nimbara, Sylvara, Vallaris, Portus Calda, Cineria, Fort Caelum, the Umbrath Scar, and transit corridors.
  - **Section 33 (Factions & Organizations):** Detailed dossiers on the Council of Crowns, noble houses (Ardavantes, Mithradex), religious orders (Chancery of Light, Flame-Priests), guilds (Himoran Lapidary monopoly), military legions, and cults of the Fallen.
  - **Section 34 (Master Character Dossier):** Detailed profiles for Aren, Baharam, Aren's Anemorian mother, Grannus, Devakles, companions (Reina, Aiara, Håkon, Aamir), the High Monarch (Basileus), Great Mages roster, relationship matrix, and 18-year chronological timeline.
- **Aren Confirmed CANON:** Canonical Atropatian name **Aren** established (resolving Q1); resolving previous draft name.
- **Mother Anemorian (Deceased) Confirmed CANON:** Mother confirmed as Anemorian, providing lore foundation for Baharam's *Lapis Aeris* staff (resolving Q2).
- **Innate Talent Branch Confirmed CANON:** Aren's innate talent within Fire confirmed as **Ignis** (resolving Q3).
- **Atropatian Response Confirmed CANON:** Split response (**B + C**): theological pride from the College of Flame-Priests vs. political suspicion of foreign imperial manipulation from the High Satrap and House of Ardavantes (resolving Q4).
- **Birth-Night Portent Confirmed CANON:** Locked as **Option A**: simultaneous prismatic flare of all seven elemental constellations for seven heartbeats with golden halo around *Selene* (resolving Q5).
- **PDF Builder Manifest Updated:** `book-metadata.yaml` updated to register Section 9 in Part III and Sections 32, 33, and 34 in Part IX.

---

## v0.5 — World Bible Folder Structure Created

**Date:** October 2026
**Type:** Major structural revision — first formal World Bible folder

**Summary:** The scattered source documents (World Overview v0.4, WB_Additions companion document, screenplay notes) were synthesized into a formal, structured World Bible with standardized file organization, canon status tracking, and frontmatter conventions.

**Major Changes:**

- **New folder structure established:** `00-Project/`, `01-Foundations/`, `02-History/` created; further folders anticipated for `03-Kingdoms/`, `04-Characters/`, `05-Magic/`, `06-Factions/`, `07-Locations/`, `08-Art-and-Audio/`.
- **[`Open-Questions.md`](Open-Questions.md) created** — all 23 open questions from WB v0.4 §9 catalogued; resolved questions from WB_Additions documented; seven political tensions from Architecture doc Section 3 added as a dedicated section.
- **[`Canon-Rules.md`](Canon-Rules.md) created** — formal canon hierarchy (CANON / PROVISIONAL / PROPOSED / DEPRECATED) established; source-of-truth hierarchy defined; the Promise vs. Prophecy Rune terminological distinction codified.
- **Cosmology additions integrated:** The primordial darkness as neutral pre-creation state (not Umbra); the three-element origin of mortals (earth, water, breath); the meteor as the Fallen's physical escape from dimensional imprisonment — all from WB_Additions §1–2, confirmed CANON.
- **The Long War confirmed CANON:** 18-year duration; Dead Zone expansion; war economy in all kingdoms; Shadow patrol mechanics defined; the Portus Calda rift established as a perimeter sweep, not a targeted assault.
- **Seven Great Mages introduced** as PROVISIONAL: Grannus (Light/Hesperia), Devakles (Earth/Himora), Ardavantes (Fire/Atropatia), Nereon (Water/Thalassia), Boreon (Air/Anemoria), Keraunes (Weather/Keraunia), Sylvandros (Nature/Arcadia).
- **Grannus character stub introduced** as PROVISIONAL, including the Lapis Itineris (Runestone of Extended Iter) as his travel mechanism.
- **Runestone of Extended Iter introduced** as PROPOSED — rare relic allowing continental stone-road travel along geological fault lines.
- **Nature Magic axiom codified** as PROVISIONAL — symbiotic energetic exchange; over-extraction consequences detailed.
- **Visual Direction: Three Darknesses introduced** as PROPOSED (for future Art Bible): Primordial Dark (warm black), Dead Zone (cold grey), Umbra (absolute void black).
- **Deprecated:** The earlier identification of Grannus as Great Mage of Earth; the earlier claim that Aren has no Fire access early in the game.
- **Confirmed resolutions recorded:** Baharam's Gift (Fire); Aren's early cantrips; Aren's primary combat affinity (Air via staff); the Prophecy Rune terminology; the meteor's true nature; Aren's mother as deceased.

**Sections Affected:** All newly created files in v0.5 folder structure.

---

## v0.4 — World Overview Expansion

**Date:** [Approximate — pre-October 2026]
**Type:** Substantial content expansion

**Summary:** The v0.4 World Overview document significantly expanded the world structure from v0.3. It introduced the full political and cultural profiles of all seven kingdoms, detailed the magic system branches, defined the naming conventions per kingdom, and provided the first full treatment of the Heralds, the Fallen, and the Prophecy Rune.

**Major Changes:**

- **Seven Kingdoms fully profiled:** Terrain, capital, secondary settlements, cultural character, government structure, and Gift branches defined for all seven kingdoms.
- **Magic system branches defined:** All branch names established per Gift (Ignis/Fornax/Cinis; Terra/Metallum/Iter; Aqua/Glacies; Aeris/Vox/Spatium; Fulgur/Nimbus/Tempestas; Vita/Silva/Fera; Lux/Sanatio/Veritas).
- **Lapides system detailed:** One Lapis type per kingdom; Himoran monopoly on cutting and tuning all stones; fusion slots introduced; the 10% mana-lock working figure.
- **Naming conventions defined:** Six human kingdom palettes and one elven palette, each with distinct Greek-Latin flavour.
- **High Monarchy defined:** Basileus as working title; four-of-seven election rule; Hesperia as Keeper of the Seat; Light Chancery as oath-keepers.
- **Religion detailed:** The Maker (Auctor); the Covenant (Foedus); the Heralds (Angeli); the seven-day rest; pilgrimage to Concordia; afterlife doctrine (souls to the Maker; Embrace as corruption of the soul).
- **Elven culture detailed:** Lifespan (~10x human); psychology (seasonal thinking, slow decisions, rare children, long mourning); ancestor-trees; the 'thin ice' of human-elf relations; the elven variant of the Promise.
- **The Prophecy Rune introduced:** Signum Prophetiae; kept in the Temple of the Maker in Concordia; shattered at the meteor's fall; seven shards.
- **Aren character file created:** Age, personality, origin (Cineria, Atropatia), father (Baharam), deceased mother, the staff, the Lapis Aeris, the Chosen's nature.
- **Open Questions §9 introduced:** 23 open questions identified for future resolution.

**Sections Affected:** All sections of the World Overview v0.4.

---

## v0.3 — Geographic and Faction Expansion

**Date:** [Unknown]
**Type:** Moderate expansion

**Summary:** v0.3 expanded the geographic detail of the continent and introduced the Fallen (Shadow faction) with their mechanics. The Umbrath Scar was named and located. Dead Zones were defined as mana-drained regions. The Fallen's sensory ability (detecting all cast magic) was established.

**Major Changes:**

- **Geography expanded:** The continent name Ardóvia formalized; Mare Ardovium named; rough positions of all seven kingdoms established; Thalassia identified as the large eastern island kingdom.
- **The Fallen introduced:** Defined as rebel Heralds (Angeli); the Umbrath Scar named as their crater-fortress; Dead Zones defined.
- **Shadow mechanics:** Standard sweep incursions; Basilisks introduced as a Shadow creature type; portal/rift mechanic introduced.
- **Umbra defined:** Distinct from the Seven Gifts; embraceable by mortals (Amplexus); costs: lifespan reduction, memory loss, bodily corruption, loss of home Gift.
- **Forbidden categories established:** Mortis (necromancy) — Fallen only; Chronos — Herald relic only; consulting the dead — forbidden.

**Sections Affected:** Geography, Factions/Fallen, Magic System.

---

## v0.2 — Kingdom and Gift Structure Established

**Date:** [Unknown]
**Type:** Foundational expansion

**Summary:** v0.2 established the seven-kingdom framework and the Gift system. The one-affinity-per-birthplace rule was introduced. The home-class rule was codified. The Lapis system was sketched in preliminary form.

**Major Changes:**

- **Seven kingdoms named and assigned Gifts:** Atropatia (Fire), Himora (Earth), Thalassia (Water), Anemoria (Air), Keraunia (Weather), Arcadia (Nature), Hesperia (Light).
- **Home-class rule established:** Each person's Gift affinity determined by kingdom of birth.
- **Lapides introduced:** Stones as conduits for casting non-native Gift classes.
- **The Chosen concept introduced:** One person born with innate access to all Seven Gifts — the Maker's Promise.
- **Elves introduced:** Arcadia as an elven realm; Nature Gift as theirs.

**Sections Affected:** Magic System, Kingdom Overviews, Foundations.

---

## v0.1 — Initial Concept Document

**Date:** [Unknown]
**Type:** Origin document

**Summary:** The initial concept document established the core premise of Ardovia: a continent of seven kingdoms, a coming-of-age mage protagonist, a Shadow invasion, and the Maker's Promise of a Chosen hero. This was a brief premise document rather than a full World Bible.

**Major Changes:**

- **Core premise established:** Seven kingdoms, seven Gifts, one Chosen, Shadow invasion.
- **Protagonist concept:** A young Fire mage from the desert kingdom who will grow to master all Gifts.
- **Tone and genre:** Fantasy action-RPG; coming-of-age story; the world as a living, threatened place.
- **Project name:** The Kingdoms of Ardovia.

**Sections Affected:** All — first document.
