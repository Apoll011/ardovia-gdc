**PROJECT:** ARDÓVIAM
**DOCUMENT:** MASTER MAGIC SYSTEMS GDD (v6.0 — CONSOLIDATED MASTER, ARDÓVIA ALIGNMENT)
**AUTHOR:** Lead Systems Design & Engine Architecture Teams
**ENGINE TARGET:** Unreal Engine 5
**VERSION:** v6.0 (supersedes v5.0)
**ALIGNED WITH:** Ardóvia World Overview v0.4
**NUMBERING:** §1–§8 keep the v5.0 numbering. §9–§15 are new.

> **Legend.** **[LOCKED]** = decided by the project owner. **[TUNE]** = invented number, to be balanced in playtests. **[PROPOSAL]** = design suggestion that still needs the owner's approval. **[FLAG]** = known contradiction or open point (full list in §14). Numbers inherited unchanged from v5.0 carry no tag.
>
> **Source hierarchy:** owner decisions > World Overview v0.4 > screenplay draft (to be rewritten) > old GDD v5.0.

### What changed from v5.0 (summary)
1. The element list (8 elements + 4 essences) is replaced by **seven Gift classes with branches** (§4.2). Hesperia's Gift is **Light**, not Spirit.
2. **Home-class rule, Lapides (stones), fusion slots, foreign-casting penalties, wear, Mana Reflux** (§3.5–§3.7, §9).
3. **Learning rules** for words, branches and foreign tablets (§8).
4. **Cantrips** replace the script's "Normal" class (§12).
5. **The Chosen's Awakening** — Blade only (§10).
6. **The Embrace and Corruption** — mortals who embrace Umbra (§11).
7. Undead removed. Umbra, Mortis and Chronos are no longer ordinary Mediums (§4.3). Shape `[Nimbus]` renamed `[Nebula]`.
8. Reaction matrix and botany updated; catalysts get stone sockets.

---

# **1. EXECUTIVE SUMMARY & DESIGN PILLARS**

The Ardóvian Magic System is a systemic, syntax-driven sandbox where players manipulate the physical and thermodynamic properties of the game world. Magic is not a list of pre-baked animations — it is a live language parsed by the game engine in real time, generating spatial, thermodynamic, and logical outputs from player-inputted variable strings.

In the fiction, magic is a **Gift** of the Maker. There are seven Gifts, one per kingdom, and a mage can speak only the Gift of the place they come from — unless a stone of the realm (a *Lapis*) lets them borrow another. One person is born with the power to master all seven (§10). Those who turn their back on the Gifts and **embrace the darkness** can speak Umbra instead, at a terrible price (§11).

### Core Design Pillars
1. **Linguistic Syntax (The Compiler):** Players write strings of variables (Words) that compile into unique spatial outputs.
2. **Thermodynamic Conservation (The Economy):** Energy cannot be created or destroyed, only transferred. Magic requires fuel (Mana or HP). There are zero "free" spells.
3. **Indiscriminate Physics (The Sandbox):** The engine respects mass, volume, and elemental logic over traditional RPG tagging. Fire burns friendly NPCs, healing damages the Fallen (when cast as Light), and solid walls block player and enemy movement alike.
4. **Gifted Origin (The Home-Class Rule) [LOCKED]:** Who you are decides what you can say. The Grimoire will not let you write a word from a Gift you do not hold.

---

# **2. CORE ENGINE ARCHITECTURE, HUD, AND THE STATE MACHINE**

To prevent UI-jamming and preserve fluid combat frame-data, the system separates **Drafting** (menu state, world paused) from **Execution** (combat state, world active).

### **2.1 HUD & Resource Readouts**
- **The Internal Crucible (Player Mana):** A rigid, glowing circular gauge. Dictates Internal Ignition capacity. Mana locked by fused stones (§9) or weapon infusion (§7.2) is shown as a dimmed, hatched arc that cannot be spent.
- **The Ecological Topography (Environmental Mana):** An ambient UI overlay (subtle filigree at screen edges) plus diegetic lighting. High-mana zones glow vividly; Dead Zones are desaturated and visibly wither.
- **The Tether Reticle:** A dynamic crosshair that changes shape based on the `[Shape]` syntax in the active blueprint. Locks onto enemy transform nodes or Arcane Anchor Points.
- **Stone Sockets (new):** Small gem icons beside the Crucible, one per socket on the equipped Catalyst. Each shows the stone's **Integrity** ring (§3.7). A cracked stone pulses red.
- **The Dimming Mark (new, §11):** Only for corrupted characters. Not a bar — a progressive shading of the character portrait and the character's body in the world.

### **2.2 Drafting State — The Grimoire UX**
- **State Pause:** Opening the Grimoire invokes a hard pause on world time.
- **Affordances:** Players cannot cast spells, consume potions, or change gear from this menu — they can only slot syntax strings into the 6-slot Quick-Wheel as **Blueprints**.
- **Syntax Validation Check:** The UI performs a logical validation pass with three rules:
  1. **Opposed Actions.** If diametrically opposed Actions are combined (e.g., `[Destruere]` + `[Sanare]`), the string turns red and cannot be slotted.
  2. **Foreign Medium hard-block [LOCKED].** If the Medium belongs to a class the caster does not hold (home class, awakened class, or a fused stone), the string turns red with the message "You do not hold this Gift", and it **cannot be slotted**. The player cannot write an illegal word, so the lethal Reflux of §3.5 is never a Drafting mistake.
  3. **Action–Medium compatibility [PROPOSAL].** If the Action is not compatible with the Medium (§4.1), the string turns amber and cannot be slotted.
- **Sealed words:** Words from classes you do not yet hold are visible in the Codex but greyed out ("Sealed"). They unlock the moment you hold the class (§8.4).

### **2.3 Execution State — Frame Data**
- **Real-Time Polling:** The Quick-Wheel constantly polls the player's resource pool. If a blueprint's cost exceeds available resources, the slot greys out (Uncastable).
- **Frames 1–15 (Wind-up):** The character begins the somatic gesture. Interruptible by enemy stagger attacks.
- **Frame 16 (Tether Lock):** The engine casts a Line of Sight (LoS) raycast to the target, establishing the **Mental Tether**.
- **Frame 20 (Ignition):** Internal Mana is deducted; the spell physically instantiates in the world.
- **Frame 21+ (Upkeep):** If sustained, the spell begins ticking against the Environmental Mana pool at 1 tick per 0.5 seconds.

### **2.4 Mental Tethering & LoS Breaks**
Targeted spells require an unbroken LoS raycast between the player's Catalyst (Wand/Staff) and the target.
- **Tether-Severing:** If an enemy breaks LoS after the tether is established but before impact (e.g., ducking behind solid navmesh geometry), the spell loses homing data and reverts to a dumb-fire linear projectile.
- **Forced Severance:** An enemy `[Destruere] + [Lux]` blind immediately severs all active player tethers, forcing any sustained spells to drop.

### **2.5 Magic Signature & the Fallen Sense (new)**
The Fallen feel the Gifts they were cast out from, so every cast leaves a **Magic Signature** at Ignition [LOCKED].
- Fallen AI (shadow soldiers, demonic creatures, Basilisks, Fallen Heralds) detect signatures within a radius that scales with spell volume and cost: **Cantrips 8 m, normal spells 25 m, Hemomantic or Magni spells 50 m [TUNE]**.
- Detection raises aggro, it does not reveal exact position. Signatures decay over **6 s [TUNE]**.
- **Umbra casting is sensed exactly like any other class [LOCKED].** The Embraced get no special protection and no special detection.
- Stealth play: Cantrips, mundane weapons and Mundane Siphoning (§3.4) are the quiet options against the Fallen. This is why mundane weapons stay relevant in the late game.

---

# **3. THERMODYNAMICS: THE RESOURCE ECONOMY**

Magic runs on a rigid Dual-Mana logic loop: **Internal Ignition** and **External Sustain**.

### **3.1 The Dual-Mana Pipeline**
1. **Internal Ignition (Base Cost):** Instantiating a spell is paid exclusively from the Internal Mana Pool.
2. **External Sustain (Upkeep):** Spells with durations (Levitation, Wall of Fire) draw Active Upkeep, siphoning the **Environmental Mana Pool** every tick (see 2.3).
3. **Passive Regeneration:** While not casting, the Internal Pool slowly siphons ambient environmental mana to refill itself.

### **3.2 Burnout & Voluntary Severance**
- If the Environmental pool hits 0 while a spell is active, the Sustain cost snaps back to the player — instantly draining the Internal Pool, then aggressively draining HP.
- **Voluntary Severance:** Pressing R3 (Click-Stick) executes a Hard Cancel on all active spells, instantly halting HP drain.
- **Interaction with stones (new):** Burnout can never drain locked mana (§9.4) and never damages a stone. A Hard Cancel does not unfuse stones.
- **Interaction with Reflux (new):** Voluntary Severance is also the only way to survive a Reflux Window (§3.5).

### **3.3 Hemomantic Overdrive (Blood Magic)** — *canon: v4.0*
Holding the Left Trigger while selecting a Quick-Wheel slot bypasses the thermodynamic pipeline entirely.
- **Cost:** Ignores Internal and Environmental Mana pools entirely. Drains **40% of the player's Maximum HP** per cast.
- **Output:** The spell automatically receives `[Ampli]` (Damage) and `[Magni]` (Size), exceeding normal one-modifier-per-category syntax limits.
- **Hyper-Armor:** Spells cast in Blood Magic cannot be interrupted by enemy attacks during the casting frames.
- **Gift restriction (new) [LOCKED]:** Blood Magic **does not allow casting a foreign class**. The Grimoire validation of §2.2 applies unchanged: only Mediums you hold can be slotted, and blood is only a different fuel, not a different Gift.
- **Stones (new):** Overdrive does not pay a stone's wear. Foreign casting through a stone still consumes Integrity (§3.7) and the stone's mana lock stays in force.
- **Reflux (new):** Overdrive cannot be started during a Reflux Window.
- **Embraced (new):** Embraced characters may use Overdrive with Umbra. It adds **+1 corruption step [TUNE]** per cast (§11.4).

### **3.4 Dead Zones & Mundane Siphoning**
- **Permanent Dead Zones:** Environments fully drained of mana turn visually desolate; passive Internal Regeneration stops completely. In the fiction, a Dead Zone is a place where the Gift is withdrawn [LOCKED].
- **Mundane Siphoning:** Killing native fauna or enemies with mundane physical weapons (steel swords/arrows) forcibly rips residual mana from corpses, dropping temporary Mana Nodes — the only way to escape a Dead Zone soft-lock. *(Fallen servants leave no nodes: they have no residual Gift [TUNE].)*
- **Umbra in Dead Zones (new) [PROPOSAL]:** Embraced casters and Fallen draw Umbra upkeep from the Dead Zone itself ("the Dim") instead of Environmental Mana, so they do not suffer Burnout there. This is what keeps Boss arenas dangerous (§7.1).
- **Cleansing (new):** `[Sanare] + [Sanatio]` with a Shape that has a ground footprint (`[Sphaera]` aura, `[Explosio]`) restores a patch of Dead Zone: **radius 4 m, costs 3× the normal Ignition [TUNE]**, and the patch reverts to Dead Zone after **120 s [TUNE]** unless the Dead Zone's source is destroyed. This is a tactical tool, not a way to cleanse the map.

### **3.5 Mana Reflux (new) [LOCKED]**
Casting a class you hold neither innately nor through a fused stone destroys the body. The Grimoire hard-block (§2.2) prevents this at Drafting, so Reflux is an **event**, not a mistake. It triggers in only two situations:
1. **A fused stone shatters mid-cast.** A stone shatters if (a) it is **Cracked** (Integrity under 10% [TUNE]) and the cast is interrupted (stagger during Frames 1–20) or (b) it is hit by a Fallen **Dissonance** effect (§11.6) while a spell through it is in Wind-up, Ignition or Upkeep.
2. **Fallen corruption.** A Fallen **Unmaking** attack (Herald-tier only [TUNE]) that lands on a caster holding a fused stone forces the stone's class off their body at once, with the same result as a shattered stone.

**The Reflux Window.** When a trigger fires, a **1.5 s [TUNE]** window opens with a screen-wide discordant tone and a white-blue flare along the caster's skin:
- **Do nothing:** character death (fail state, no HP gate). This is what "destroys the body" means.
- **Voluntary Severance (R3) inside the window:** the Reflux is cut off. Result: **Backlash** — lose **60% of max HP [TUNE]**, ragdoll stun **3 s [TUNE]**, the stone is destroyed, and that fusion slot is **unusable for 10 minutes [TUNE]**.
- **Cannot be used inside the window:** Hemomantic Overdrive, potions, Quick-Wheel slots.
- **Burnout interaction:** if Burnout is draining HP when the window opens, the HP drain **pauses** for the window.

**The Chosen is exempt [LOCKED].** For Blade, a foreign class that is Stirring or Awakened (§10) cannot cause Reflux. If a stone he relies on shatters, he suffers Backlash only (no death window).

### **3.6 Foreign Casting (new) [LOCKED rule, TUNE numbers]**
Casting a class through a fused stone ("foreign casting") is possible but costly. Compared to home casting (home class or awakened class):
- **Ignition cost: +50% [TUNE].**
- **Output: −30% damage / healing / duration [TUNE].** Size, range and velocity are unchanged.
- **Wind-up: +3 frames [TUNE].**
- **Cantrips of the foreign class are not available** (§12).
- **Cut grade** of the stone (§9.3) reduces these penalties.

### **3.7 Stone Wear (new) [LOCKED rule, TUNE numbers]**
Every stone has **Integrity 100 [TUNE]**. Each foreign cast spends Integrity equal to **1 + (Ignition cost ÷ 20)** points [TUNE], rounded up.
- **Integrity under 30:** the stone shows hairline cracks; casting works normally.
- **Integrity under 10 (Cracked):** casting still works but the shatter risk of §3.5 applies. A warning tone plays on every cast.
- **Integrity 0 (Spent):** the stone goes dark and **cannot be cast through**. It unfuses safely. It can be re-cut by a Himoran stonesmith (§9.3) for a fee, up to **3 times [TUNE]**; each re-cut lowers its maximum Integrity by 20 [TUNE].
- Home casting and awakened classes cost no Integrity.

---

# **4. THE COMPLETE ARDÓVIAN LEXICON**

The compiler reads syntax strictly left to right: **[Action] + [Medium] + [Shape] (optional) + [Modifier(s)]**.

A **Medium must belong to a class the caster holds** (home class, awakened class, or fused stone). Otherwise the Grimoire blocks the blueprint (§2.2).

## **4.1 Actions (The Systemic Verbs)**
Dictate the base mathematical function the engine performs on the target's State Machine.

- **`[Destruere]` (Entropy / Destroy):** Applies a negative integer to HP or structural integrity. Converts Mediums into pure damage vectors. Synergizes with `[Ampli]` for burst damage.
- **`[Sanare]` (Restoration / Heal):** Applies a positive integer to HP or structural integrity. **Works only with Vita, Sanatio and Lux** (see compatibility note). *Biomantic Inversion Rule (revised):* against targets of the **'Umbra' taxonomy** (the Fallen's servants: shadow soldiers, demonic creatures, twisted beasts) a `[Sanare]` cast with **Lux or Sanatio** forcibly inverts into a negative multiplier, dealing massive radiant damage. A `[Sanare] + [Vita]` cast does *not* invert and simply heals them — the engine does not care who is on the receiving end (Pillar 3). *The old "Undead" taxonomy is removed from the game.*
- **`[Transmutare]` (Phase-Alteration):** Changes the material properties of a Navmesh or object for exactly 15 seconds (e.g., Solid → Liquid). *Collision Rule:* triggers Arcane Displacement on expiration, ejecting clipped entities to the nearest valid Navmesh and applying Crush damage.
- **`[Creare]` (Generation):** Instantiates new physical colliders (platforms, light sources, flora). *Economy Rule:* Creations are Arcanely Sterile and yield 0 Environmental Mana.
- **`[Pellere]` (Kinetic Push):** High-velocity outward force on the target's Rigidbody — staggering, deflecting projectiles, environmental puzzle manipulation.
- **`[Trahere]` (Kinetic Pull):** Inward force vectors — pulls enemies into melee range, triggers distant levers, or acts as a grapple hook combined with `[Aeris]` or `[Spatium]`.
- **`[Infunde]` (Infusion):** Attaches a temporary elemental damage modifier to the player's equipped weapon hitboxes (see 7.2).
- **`[Animare]` (Summon / Animate):** Spawns a friendly AI agent, transferring an upfront lump-sum of the player's Internal Mana as the AI's HP/Mana pool. **Limit: 1 active Familiar** (see 7.3).

### **4.1.1 Action–Medium Compatibility [PROPOSAL]**
A suggested rule so that the Grimoire can reject nonsense strings (for example *Sanare + Ignis*) instead of letting every combination compile. To be tested; a few strings that are rejected here may be worth allowing later.

| Action | Compatible Mediums | Never compatible |
|---|---|---|
| `[Destruere]` | Ignis, Fornax, Cinis, Aqua, Glacies, Terra, Metallum, Aeris, Vox, Fulgur, Nimbus, Tempestas, Silva, Lux, Umbra | Vita, Fera, Sanatio, Veritas, Spatium, Iter |
| `[Sanare]` | **Vita, Sanatio, Lux** | all others |
| `[Transmutare]` | Terra, Metallum, Aqua, Glacies, Fornax, Silva | Vita, Fera, Sanatio, Veritas, Lux, Umbra |
| `[Creare]` | Ignis, Terra, Metallum, Glacies, Aqua, Nimbus, Silva, Vita, Lux, Veritas (Wards) | Destruere-only effects (Cinis, Fulgur as a *created* object), Fera, Iter |
| `[Pellere]` | Aeris, Vox, Aqua, Terra, Metallum, Tempestas, Fulgur | Sanatio, Veritas, Vita, Fera |
| `[Trahere]` | Aeris, Spatium, Metallum, Silva, Terra, Aqua | Sanatio, Veritas, Lux |
| `[Infunde]` | Ignis, Fornax, Glacies, Terra, Metallum, Fulgur, Lux, Umbra | Aqua, Aeris, Nimbus, Vita, Fera |
| `[Animare]` | Terra (golem), Silva (treant), Fera (beast), Glacies (ice wight), Lux (radiant construct), Umbra (shade, Embraced only) | Mortis (forbidden necromancy — never available), the rest |

## **4.2 The Seven Gifts: Classes and Branches (replaces v5.0 "Elements" and "Essences")**
Each class is one of the **Seven Gifts** of the Maker and belongs to one kingdom. A class has **branches** — these are the GDD's **Mediums**. Branches are named in Ardovian (Latin).

| Class | Kingdom | Branches (Mediums) |
|---|---|---|
| **Fire** | Atropatia | `[Ignis]`, `[Fornax]`, `[Cinis]` |
| **Water** | Thalassia | `[Aqua]`, `[Glacies]` |
| **Earth** | Himora | `[Terra]`, `[Metallum]`, `[Iter]` |
| **Air** | Anemoria | `[Aeris]`, `[Vox]`, `[Spatium]` |
| **Weather** | Keraunia | `[Fulgur]`, `[Nimbus]`, `[Tempestas]` |
| **Nature** | Arcadia | `[Vita]`, `[Silva]`, `[Fera]` |
| **Light** | Hesperia | `[Lux]`, `[Sanatio]`, `[Veritas]` |

**Separating the classes by what they command [LOCKED]:** Air commands motion, voice and distance. Water commands liquid and ice. Weather commands the charged sky. Nature commands life. **Healing:** Nature heals the body by growth (`[Vita]`), Light heals by cleansing (`[Sanatio]`, `[Lux]`). **Water has no healing.**

**Talent branch [LOCKED]:** every mage has one innate talent branch inside their class that casts cheaper (§8.2). Any mage can learn the other branches of their home class.

### **4.2.1 Fire — Atropatia**
- **`[Ignis]` (Flame):** High burst damage; applies `[Burn]` DoT. Ignites flammable objects, provides dynamic light, evaporates `[Aqua]`.
- **`[Fornax]` (Forge-heat):** Low area damage, high precision heat. Applies `[Sear]`: reduces the target's armor by **10% per tick for 4 ticks [TUNE]**. Heats metal (see *Heat-Soak*, §5.1), softens ore, powers forge Anchor Points. Primary Medium for weapon infusion (§7.2): Fornax infusions cost **25% less locked mana [TUNE]**.
- **`[Cinis]` (Ash, smoke):** Zero base damage. Creates smoke/ash volumes that **break LoS and sever Mental Tethers** like steam does. Applies `[Choke]`: **25% chance [TUNE]** to interrupt enemy casts in Wind-up each tick. Ash muffles footsteps.

### **4.2.2 Water — Thalassia**
- **`[Aqua]` (Liquid, tides):** Low base damage, high blunt kinetic force; applies `[Wet]`. Extinguishes fire. `[Wet]` targets take 200% bonus damage from `[Fulgur]`. *(v5.0 healing removed.)*
- **`[Glacies]` (Ice):** Medium damage; applies `[Freeze]` (slows enemy animation frame-data by 40%). Freezes water into traversable bridges; creates low-friction surfaces on stone.

### **4.2.3 Earth — Himora**
- **`[Terra]` (Stone, mass):** Extreme mass; applies `[Crush]` and high stagger. Cannot be cast mid-air. Creates the most durable barriers and platforms.
- **`[Metallum]` (Ore, metal):** High armor-piercing against unarmored targets, **−50% [TUNE] damage against heavy armor**. Needs a metal source within 5 m (ore vein, worn metal, or a carried **Ore Charge** consumable). `[Trahere] + [Metallum]` pulls or disarms metal weapons. `[Murum]` of Metallum is durable but conducts (see *Conduction*, §5.1).
- **`[Iter]` (Travel through stone):** Passes the caster through stone surfaces up to **6 m [TUNE]** deep and up to **30 m [TUNE]** in a straight line. Allies within 5 m [TUNE] can follow. Both ends must be valid Navmesh. Cannot pass **Magically Warded** stone. Level-critical use is limited to Arcane Anchor Points (§6.3). **Does not** ignore armor or shields — it is travel, not an attack.

### **4.2.4 Air — Anemoria**
- **`[Aeris]` (Wind, force):** Zero base damage; multiplies momentum and kinetic physics. Blows away `[Nebula]` hazard clouds; amplifies `[Ignis]` spread rate. Camouflage by air currents (blur) at Cantrip level.
- **`[Vox]` (Sound, voice, far-speech):** Sound as a medium. As a `[Surge]`, deals low damage, applies `[Daze]` (**interrupts Wind-up and breaks ice/glass [TUNE]**). **Far-speech:** a sustained link between the caster and allies in range **2 km [TUNE]**, active while Upkeep is paid; enemies cannot eavesdrop unless they also hold Vox. Vox can mimic voices to lure AI.
- **`[Spatium]` (Distance, blink and return):** Self-teleport (**Blink**, up to **15 m [TUNE]**, needs a valid Navmesh destination, ignores intervening collision but **not** Magically Warded volumes), swap places with enemies, yank distant objects. **Return Mark:** places a single saved location; recall from any distance in the same level. Spatium moved here from the old Essences and is **no longer a late-game 4th-dimension phasing Medium**.

### **4.2.5 Weather — Keraunia**
- **`[Fulgur]` (Lightning):** Hitscan (instant travel); applies `[Stun]`. Arcs to secondary targets within 5m; arcing distance doubles in rain or against `[Wet]` targets.
- **`[Nimbus]` (Cloud, fog, rain):** Creates rain, fog and cloud volumes. Rain doubles Fulgur arcs, douses Ignis, and makes `[Wet]` zones. Fog **halves enemy detection range [TUNE]** (but not Fallen signature sense, §2.5). *Rain does not heal and does not cleanse.*
- **`[Tempestas]` (Storm, hail):** Sustained wide-area bombardment: hail applies `[Pummel]` (kinetic damage and stagger) and wind gusts that push projectiles. Needs open sky or an existing Nimbus volume [TUNE]. Upkeep is expensive: **2× tick cost [TUNE]**. Battlefield artillery.

### **4.2.6 Nature — Arcadia**
- **`[Vita]` (Growth, regeneration):** Strong HP regen and stamina recovery by accelerating growth. Accelerates flora growth into climbable vines or natural bridges. Heals over time, not instantly.
- **`[Silva]` (Plants, wood):** Shapes plants and wood. Roots entangle enemies (`[Root]`: **immobilize 3 s [TUNE]**), thorn walls, living wood bridges. Plants are flammable (see *Wildfire*, §5.1). Elven cities are grown with Silva; nothing living is cut.
- **`[Fera]` (Beast-speech):** Calm, command or befriend **native beasts** (Wyverns, wolves, stags). Does **not** work on the Fallen's twisted servants or Basilisks (**Fera fails against the 'Umbra' taxonomy [TUNE]**). `[Animare] + [Fera]` calls a wild beast as a Familiar.

### **4.2.7 Light — Hesperia**
- **`[Lux]` (Radiance, dispel, anti-Umbra):** Zero physical mass; dispels illusions, applies `[Blind]` (temporarily removes enemy aggro). Instantly destroys `[Umbra]` constructs; crits subterranean/nocturnal enemies and the Fallen.
- **`[Sanatio]` (Cleansing):** Instant moderate healing; purges status effects (Burn, Freeze, Fear, Choke, Daze), curses, and Dead Zone corruption (§3.4). Against an Embraced character it **pauses the Dimming for 60 s [TUNE]** but cannot reverse it (§11.5).
- **`[Veritas]` (Sight, wards, oaths):** Reveals hidden things (invisibility, illusions, **Umbra veils**, §11.7). `[Veritas]` with `[Sigillum]` places a **Ward** — a Magically Warded volume that blocks Phasing (Iter, Spatium) and detects the Fallen and the Embraced crossing it. *Absorbs what Spirit was in v5.0 and earlier drafts.*

## **4.3 Forbidden and Relic Mediums (not Gifts) [LOCKED]**
These Mediums exist in the engine but belong to no kingdom and cannot be slotted by ordinary Gift-holders.
- **`[Umbra]` (Shadow) — the Fallen's own.** The absence of Light. Bypasses physical armor reduction; applies `[Fear]` (forces enemy AI to flee). Extinguishes light sources, drastically boosting stealth. **Available only to the Fallen and to the Embraced** (§11). The **Lux + Umbra Annihilation** reaction remains (§5.1).
- **`[Mortis]` (Death) — forbidden necromancy, Fallen only.** Applies `[Necrosis]` (permanently reduces target's max HP for the fight's duration). Cast on corpses to trigger volatile corpse-explosions. Never available to the player, Embraced included [TUNE]. Consulting the dead is forbidden in the faith. **Undead do not exist in the game.**
- **`[Chronos]` (Time) — Herald relics only (late game) [LOCKED].** Modifies local frame-data — `[Haste]` on the player, `[Slow]` on enemies. Freezes collapsing structures mid-air at Arcane Anchor Points. Only castable by activating a **Herald relic** (single-use or long-cooldown, never a Grimoire word). *Its role in the story is [FLAG]: undecided.*

## **4.4 Shapes (Spatial Geometry)**
- **`[Sagitta]` (Arrow / Bolt):** Small-radius capsule, high velocity. Linear projectile; high precision, high crit multiplier.
- **`[Sphaera]` (Orb):** Medium-radius sphere, slow velocity. Lobbed in an arc, or held as a localized point-blank aura (requires Active Upkeep).
- **`[Surge]` (Wave / Cone):** Wide expanding frustum. Sweeping AoE, great for multi-target status application; damage diminishes at the cone's edge.
- **`[Murum]` (Wall / Barrier):** Rectangular solid. Blocks movement and projectiles; durability scales with Internal Mana invested.
- **`[Explosio]` (Blast):** Rapidly expanding omni-directional sphere. Instant detonation at targeted coordinates; high kinetic knockback.
- **`[Solidificare]` (Crystallize):** Modifies existing fluid/gas volumes into static solid meshes.
- **`[Liqueficio]` (Melt):** Removes static meshes, replacing them with a slowing fluid volume.
- **`[Sigillum]` (Rune / Trap):** 2D decal placed on surfaces. Stores the spell blueprint and casts a raycast proximity check; an entity breaking the raycast triggers the spell, siphoning environmental mana to fire it. **Engine Limit: max 3 active per level.**
- **`[Nebula]` (Cloud) — renamed from `[Nimbus]` in v5.0:** Large, lingering volumetric fog. DoT to anything inside; drifts slowly with wind direction. *Renamed because Nimbus is now a Weather branch.*

## **4.5 Modifiers (The Engine Augments)**
*Limit: 1 per category per spell, to prevent integer overflow.*
- **`[Ampli]` (Amplify) vs `[Debil]` (Weaken):** Multiplies/divides base damage or healing by 1.5x.
- **`[Magni]` (Enlarge) vs `[Minu]` (Shrink):** Scales physical 3D mesh volume by 200% or 50%. *`Magni` requires a Staff; `Minu` requires a Wand.*
- **`[Accel]` (Hasten) vs `[Tardus]` (Delay):** Modifies projectile velocity. `Accel` increases speed; `Tardus` delays spawn by 3 seconds (enabling trap setups).
- **`[Prolix]` (Extend):** Doubles the duration of Active Upkeep spells before decay.
- **`[Focal]` (Focus):** Reduces spell volume by 80%, grants 100% Armor Piercing, massively increases Stagger damage.
- **`[Melior]` (Enhance):** Guarantees a 100% proc-rate for the branch's inherent Status Effect.
- **`[Reson]` (Echo):** Triggers a recursive compiler loop — the spell casts 3 consecutive times. *Acoustic Degradation:* iterations 2 and 3 suffer a 50% decay multiplier to both damage and size. *(Not to be confused with Resonance upgrades, §8.5.)*

### **4.5.1 Catalysts and Stone Sockets (new) [LOCKED rule, TUNE numbers]**
Staffs and wands are **Catalysts**. Each has **Stone Sockets** that physically hold fused stones (§9).
- **Wand:** 1 socket [TUNE]. Allows `[Minu]`.
- **Staff:** 2 sockets [TUNE]. Allows `[Magni]`.
- **Arcane-Forged Staff (end-game):** 3 sockets [TUNE]. Reserves a permanent lock as per §7.2 if infused.
- A stone must be **both socketed in the equipped Catalyst and fused to the mage** (§9.2) to be cast through. Foreign casting is therefore limited by `min(sockets, fusion slots)`.
- Home casting does not require a socket; cantrips need no Catalyst.
- Swapping Catalysts re-seats the stones (takes **3 s [TUNE]** out of combat). Dropping or losing the Catalyst cuts the foreign class at once (no Reflux: no cast is in progress).
- **Baharam's staff** (Blade's starting Catalyst) holds an Anemorian stone [I, proposal in the World Overview]. In the game it is a **Staff with 2 sockets, 1 filled**.

---

# **5. SYSTEMIC CHEMISTRY & ALCHEMY**

### **5.1 Elemental Reaction Matrix**
When two spell Mediums collide in the physical world (player-, enemy-, or weather-sourced), the engine generates systemic reactions.

**Inherited from v5.0 (updated names):**
- **Ignis + Aqua = Steam Cloud:** Generates a harmless `[Nebula]` that breaks LoS and severs Mental Tethers.
- **Fulgur + Aqua = Electrification:** Water volumes become lethal shock-zones.
- **Terra + Ignis = Magma:** Solid earth walls become molten hazards that apply `[Burn]` to attackers.
- **Lux + Umbra = Annihilation:** Mutually assured destruction — both spells instantly cancel out in a loud, harmless visual flash.

**New in v6.0 (6 added) [PROPOSAL, all numbers TUNE]:**
- **Fornax + Metallum = Heat-Soak:** Metal weapons and armor in the area glow red and apply `[Burn]` to their wearer for 5 s. Strong against knights, weak against mages.
- **Glacies + Nimbus = Rime Fog:** A cold fog that applies `[Freeze]` at half strength and halves movement speed in the volume.
- **Fulgur + Metallum = Conduction:** Metal-armored targets and `[Murum]` of Metallum extend Fulgur arcs to **10 m**, and the wearer takes `[Stun]` for double duration.
- **Cinis + Aeris = Ash Storm:** The ash cloud spreads over a wide area, severs tethers, and gives `[Blind]`-lite (enemy aggro range −50%) — a stealth tool.
- **Silva + Ignis = Wildfire:** Plants and wooden structures burn and spread fire quickly, ignoring `[Aqua]` reaction rules in its first 5 s (needs rain from `[Nimbus]` to stop). Dangerous in elven forests.
- **Vox + Terra = Resonant Fracture:** Sound shatters brittle stone and ice, collapsing unreinforced barriers (`[Murum]` of Terra with Integrity < 50%).

### **5.2 Arcane Botany & Harvesting**
Casting magic near mundane map flora forces genetic mutations, enabling harvesting for the Alchemy crafting system.
- **Ember-Weed:** `[Ignis]` cast on tall grass → brewed into Potions of Thermal Resistance.
- **Cryo-Root:** `[Glacies]` cast on marsh reeds → brewed into Potions of Quickness (cooling the body's internal clock). *Renamed from "Potions of Haste": Haste is a Chronos effect and Chronos is relic-only; this potion is a mundane physiological buff.*
- **Ash-Cap** *(was Void-Cap)*: **`[Cinis]`** cast on cave mushrooms → brewed into Elixirs of Stealth (muffles footsteps). **[FLAG]** The v5.0 recipe used Umbra, which is now Fallen-only. Cinis is proposed as the replacement because it already muffles footsteps (§4.2.1).
- **Storm-Thistle:** `[Fulgur]` cast on hillside thistles → brewed into Potions of Stun Resistance.
- **Heartwood Sap:** `[Vita]` cast on an old tree → brewed into Potions of Fortitude (temporary max HP).
- **Cleansing Moss:** `[Sanatio]` cast on bog moss → brewed into **Lumen Draught**, the antidote to the Fallen's corruption infection (§11.8). **[PROPOSAL]**
- **Economy Cap:** Mutated plants are Arcanely Sterile and cannot be used to harvest raw Mana — preserving Dead Zone threat and preventing infinite-mana loops via Alchemy.
- **Gift rule:** A plant can only be mutated by a class you hold (home, awakened or fused). Foreign-class botany therefore requires a stone or a travelling companion.

---

# **6. SPATIAL PHYSICS & WORLD INTERACTION**

### **6.1 Geometrical Compression (The "Closet" Rule)**
- If a `[Magni]` spell is cast in an environment smaller than its target volume, density — and damage — scales up as the volume compresses (a fireball compressed by 20% deals 20% more damage per square inch).
- **Integrity Shatter Limit:** If forced to compress below 50% of its intended volume, the spell's matrix shatters: it deals 0 damage and knocks the player down. This mathematically prevents players from stacking infinite damage in tiny map closets. *(This shatter is a spell shatter, not a stone shatter: it never triggers Reflux.)*

### **6.2 Phase-State Normalization & Arcane Displacement**
- **The Undo Rule:** Transmutation of static level geometry (e.g., stone floor → liquid mud) lasts exactly 15 seconds before the environment normalizes back to its original state.
- **Arcane Displacement:** If an enemy AI is caught mid-volume when it solidifies, the engine calculates the shortest vector to a safe Navmesh and violently expels the AI, dealing extreme Crush damage on landing. No entity can be permanently clipped into the map. *(Also applies to `[Iter]` arrivals and `[Spatium]` destinations.)*

### **6.3 Arcane Anchor Points (Level Design Constraint)**
While combat spells interact with systemic physics anywhere, **puzzle and traversal geometry** only functions at pre-defined **Arcane Anchor Points (AAPs)**. Level designers place visually distinct AAPs on critical-path objects to prevent sequence-breaking the main campaign or glitching outside map bounds.
- `[Iter]` through level-critical stone and `[Spatium]` Return Marks across level borders only work at AAPs.
- Herald-relic `[Chronos]` (e.g., freezing a collapsing bridge) only works at AAPs.
- Each AAP is tagged with the **class** it responds to, so a Himoran stone door can be a puzzle for Earth (Iter) and an Atropatian forge-door can be one for Fire (Fornax). Puzzles are designed so that **every critical-path puzzle has at least two solutions in different classes** (so players without a given stone are never blocked) [PROPOSAL].

---

# **7. COMBAT, AI & GEAR INTEGRATION**

### **7.1 Enemy AI, Counter-Magic & The Boss Economy**
Enemies operate on an **Asymmetrical Economy** — they cannot be defeated purely by hiding and waiting for them to Burnout.

**Enemy taxonomy (v6.0):**
- **Fallen servants ('Umbra' taxonomy):** shadow soldiers, demonic creatures, Basilisks (twisted beasts and servants, not Heralds). They sense every cast (§2.5) and are weak to Light.
- **Fallen Heralds:** the Umbrae themselves; rare, boss-tier. **[FLAG]** Whether they appear in play is open (World Overview §9).
- **The Embraced:** mortals who cast Umbra (§11). They use the Dimming as a resource and carry Marks.
- **Beasts and mundane soldiers:** no signature-sense, no Gifts.
- **Mages of the seven Gifts:** use home-class spells with their own talent branch.
- *There are no undead.*

**Resonant Warding:** High-tier enemies (Archmages, Fallen Heralds, powerful Embraced) read the player's HUD/drafting inputs. If the player begins drafting `[Ignis]`, the AI dynamically casts `[Aqua] + [Murum]` to erect a water barrier and trigger elemental nullification on impact. Players must use `[Tardus]` to trick AI timing, or `[Spatium]` to teleport behind the ward. *(Resonant Warding only counters Mediums the AI could plausibly counter; it cannot read foreign class words the player does not hold.)*

**The Boss Economy:** Bosses siphon Environmental Mana aggressively, turning the arena into a dark, withered Dead Zone (a cinematic, diegetic phase-shift). Once the room is dead, Bosses rely on their massive, hyper-regenerating Internal Mana — defensive stalling leaves the player starved of resources while the Boss continues attacking at full strength, so players must engage aggressively rather than wait it out. **Umbra-casting Bosses draw from the Dead Zone itself and never Burnout there** (§3.4).

### **7.2 Weapon Infusion & Equipment States (`[Infunde]`)**
Players can execute hybrid melee/magic builds.
- **Mundane Gear:** Standard steel weapons can be infused, but suffer durability drain and permanently shatter after 20 hits.
- **Arcane-Forged Gear:** End-game loot with internal conduits. Does not shatter when infused, but reserves a permanent lock on 15% of the player's max Internal Mana while the infusion is active.
- **Stacking [TUNE]:** the total of all locks (stones at ~10% each, plus infusion at 15%) can never exceed **50% of max Internal Mana [TUNE]**; a new lock that would exceed it is refused.
- **Fornax** is the natural infusion Medium for smiths and Atropatian priest-judges; see §4.2.1. Other classes' infusions follow §4.1.1.

### **7.3 Familiars & Autonomous AI (`[Animare]`)**
- Summoning a Familiar transfers a lump-sum chunk of the player's Internal Mana directly into it, serving as its local HP/Mana pool.
- The Familiar runs standalone AI logic to cast spells and draw aggro; it dies when its transferred pool hits 0.
- **Limit: 1 active Familiar.**
- Allowed Familiar types follow §4.1.1 (golem, treant, beast, ice wight, radiant construct, Umbra shade for the Embraced). No undead.

---

# **8. ECOLOGY & LEXICAL PROGRESSION (RESONANCE)**

Player progression is entirely diegetic and exploration-based — no arbitrary XP bars. Power scales **horizontally via vocabulary** and **vertically via Resonance**. v6.0 adds explicit rules for how words, branches and foreign tablets are learned.

**Design basis [PROPOSAL].** The system is **knowledge-gated rather than stat-gated**: the player's progress depends on what they have found and understood, not on grinding. Research on knowledge-gated games (Outer Wilds is the usual reference) describes this as gating by the player's understanding instead of by items or stats. Here the gate is **finding the word and holding the Gift**, with a small mastery layer (Resonance) on top.

### **8.1 Three layers**
1. **Gift (what you may say):** the classes you hold — home class, awakened classes (Blade only, §10), fused stones (§9).
2. **Branch (what you may learn):** the branches of your classes. One is your talent branch; the others must be opened.
3. **Word (what you know):** individual words (Actions, Mediums, Shapes, Modifiers). A Medium is a branch word; Shapes and Modifiers are shared across classes.

### **8.2 The talent branch [LOCKED]**
- Every mage has **one** innate talent branch in their home class.
- At the start, the talent branch's **Root Word** and **3 starter Words** are known.
- All Words of the talent branch cost **25% less Internal Ignition [TUNE]** and have **−2 frames Wind-up [TUNE]**.
- The other branches of the home class cost normal Ignition.
- Talent branch is chosen at character creation or fixed by the story for named characters. **Blade's talent branch is [FLAG]: undecided** (Fire branches are latent).

### **8.3 Opening a non-talent branch (home class) [LOCKED rule, PROPOSAL mechanism]**
Any mage can learn the other branches of their home class. A branch is opened by finding its **Primer**, a single Root Tablet found in a place that suits the branch:
- Examples: an *Iter* Primer in a Himoran deep mine; a *Vox* Primer in an Anemorian wind-hall; a *Fornax* Primer in an Atropatian forge-temple.
- A Primer can also be taught by a **master of the branch** after a short trial (a scripted scene or small challenge). Masters are named NPCs and are one of the quest hooks of each kingdom.
- Once opened, the branch's Words appear in the world as ordinary tablets.

### **8.4 Foreign tablets are never wasted (anti-soft-lock)**
- Tablets of a class you do not hold can still be **collected**. They go to the Codex as **Sealed**.
- The moment you **hold the class** (fuse a stone), Sealed words of that class **unlock** and become slottable (subject to the Primer rule of §8.3 for non-talent branches: foreign classes have no talent branch, so their Primers are needed in the same way).
- Exploration is never punished; it is stored for later.

### **8.5 Resonance (upgrades) — retained**
- **Vocabulary:** Words are found on ancient tablets scattered through the world.
- **Resonance (Upgrades):** Finding a duplicate tablet of an owned word upgrades it:
  - **Tier 1:** Base Ignition Cost and casting speed.
  - **Tier 2:** −10% Internal Ignition Cost.
  - **Tier 3 (Max):** −15% Internal Ignition Cost, plus 20% faster casting frame-data (reduces Wind-Up from 15 frames to 12).
- This rewards deep map exploration and tomb-raiding over grinding.
- **Stacking [TUNE]:** talent-branch discount and Resonance discounts multiply (they do not add) and cannot reduce a word below **40% of its base cost [TUNE]**.

### **8.6 Sightings (optional) [PROPOSAL]**
Watching an NPC cast a word you do not know (a Himoran guild mage using Metallum, say) logs a **Sighting**, which marks a rough region on the map where a matching tablet or master can be found. This keeps discovery diegetic and costs no extra systems.

### **8.7 Cantrips and Primers**
Cantrips are never learned from tablets: every mage knows the cantrips of their home class from the start (§12).

---

# **9. STONES, FUSION AND THE HOME-CLASS RULE (new)**

### **9.1 The rule [LOCKED]**
You can only cast the **class of the place you come from**. A **Lapis** (stone of the realm) is a stone quarried only in one kingdom and attuned to that kingdom's Gift. Fused with your own mana, a Lapis lets you cast that kingdom's class.

| Kingdom | Stone | Class |
|---|---|---|
| Atropatia | *Lapis Ignis* | Fire |
| Thalassia | *Lapis Aquae* | Water |
| Himora | *Lapis Terrae* | Earth |
| Anemoria | *Lapis Aeris* | Air |
| Keraunia | *Lapis Fulguris* | Weather |
| Arcadia | *Lapis Silvae* | Nature |
| Hesperia | *Lapis Lucis* | Light |

### **9.2 Fusion slots [LOCKED]**
- **1 fusion slot at the start, up to 3 later.** [How and when the 2nd and 3rd slots unlock is [PROPOSAL]: slot 2 at the end of the first act, slot 3 in the late game, each unlocked by a short ritual with a Himoran stonesmith. **[TUNE]**]
- Each fused stone **locks ~10% of the player's max Internal Mana** while it is fused [LOCKED value; the 10% is approximate].
- Fusing takes a ritual (**30 s [TUNE]**, out of combat). Unfusing is instant and free, but the stone then needs a new ritual to fuse again.
- A fused stone must also be **socketed** in the equipped Catalyst (§4.5.1).

### **9.3 Cutting and tuning**
- **Himora's guilds cut and tune every stone** [LOCKED]. A stone found in the world is **Rough**.
- **Cut grades [PROPOSAL, TUNE]:** *Rough* (full penalties of §3.6), *Cut* (−10 percentage points on cost and output penalties), *Tuned* (−20 points, and +20 Integrity).
- Cutting, tuning and re-cutting (§3.7) are paid services of Himoran stonesmiths; they are also quest hooks.

### **9.4 What locking means**
Locked mana is not spent and not drained by Burnout. It is simply unavailable until the stone is unfused or destroyed. See also the total lock cap of §7.2.

### **9.5 Rarity and availability [LOCKED]**
Stones are rare but **findable** and never block the campaign. At least one stone of each class is guaranteed to be reachable on the main path [PROPOSAL]. Economy details (price, drop tables) are [TUNE].

### **9.6 People of mixed origin**
**[FLAG]** The rule for mixed-origin characters (parents from two kingdoms) is undefined. Candidates: (a) home class is the mother's; (b) home class is where you were born; (c) a mixed-origin mage may choose one at coming of age; (d) mixed-origin mages have a latent second class. The Chosen's case (§10) interacts with this.

### **9.7 Embraced and stones [PROPOSAL]**
An Embraced character **cannot fuse stones**: the stone cracks on contact with Umbra-marked mana. They are locked to Umbra (§11).

---

# **10. THE CHOSEN'S AWAKENING (new)**

### **10.1 The Promise [LOCKED]**
When the Maker gave the Seven Gifts to mankind, the Maker made a promise: one day, to overcome a great evil, someone would be born with the power to use **all** the Gifts. Everyone in Ardóvia knows the Promise. **Blade is the one**, but he discovers it late in the story.

**Working title:** *the Vindex* (Latin: champion, protector) [PROPOSAL]. The Chosen is a **champion**, not an atoning saviour [LOCKED]: no one dies for the sins of others in this faith.

### **10.2 What the gift is [LOCKED]**
- It is an **innate power**, given by the Maker and allowed by the Promise. It is **not** a stone effect and does not use fusion slots, sockets or locks.
- It is **only for Blade.** No other character can learn or copy it.
- It **awakens gradually**, as he grows, matures and learns. Awakening is not a level-up; it is tied to story beats and to what he understands (§10.4).
- He is **Fire by birth** (home class); Fire is latent until late in the game.
- He **starts with Air through the Anemorian stone in his father's staff**: one fusion slot filled. This is a normal stone at first.

### **10.3 Class states**
Each of the seven classes has one of four states for Blade:

| State | What he can do |
|---|---|
| **Dormant** | Nothing (or only via a fused stone, with foreign penalties). |
| **Stirring** | Cantrips of the class work. Foreign penalties for the class are **halved [TUNE]**. No Reflux risk. |
| **Awakened** | Full home-class casting for that class: no stone, no penalty, no Integrity, no lock. Root Words of all its branches are opened (no Primer needed, §8.3). Words still have to be found on tablets. |
| **Latent (Fire only)** | Held but suppressed. Unlocks on a story beat [FLAG]. |

- When a class becomes **Awakened**, any stone he has fused for it can be unfused permanently at no cost, freeing the slot.
- He can hold **up to 7 classes Awakened.** The Reflux immunity of §3.5 applies to every Stirring or Awakened class.
- The Grimoire hard-block still applies to **Dormant** classes.

### **10.4 Awakening triggers [PROPOSAL]**
Each class awakens through one story event tied to understanding that Gift: a master's trial, a place of that kingdom, a loss or a choice. **Order is [FLAG]**. Proposed rough order: Air (staff) → Earth (the contest at Vallaris) → one of Water/Nature → the others → Fire (native, last) → Light (final).

### **10.5 The Promise-Rune and the seven shards [LOCKED outline, PROPOSAL details]**
The Maker's sign of the Promise (the **Promise-Rune**, see World Overview §6.1) shattered into **seven shards** when the Fallen came. The shards **come together as Blade awakens**: each awakening re-joins one shard to the whole. In-game it is the **awakening tracker**: the Promise-Rune in the Grimoire's front page shows seven segments, filled as classes awaken. It replaces XP bars (§8) and has no numeric value.

### **10.6 Concord Syntax [PROPOSAL, endgame]**
Once at least three classes are Awakened, the Chosen could be allowed **one extra Medium from a different Awakened class** in a single blueprint (the normal limit is one Medium). This is a "mastery of all seven" power and not part of the locked decisions; it is flagged for the owner's approval.

---

# **11. THE EMBRACE AND CORRUPTION (new)**

### **11.1 The Embrace [LOCKED]**
Mortals can **embrace the darkness** to use Umbra. It is **not** a contract with a person, a named being or a document: it is a choice to **take Umbra in** and give up the Gift they were born with. *Ardovian: Amplexus* [PROPOSAL, mirrors the belief that the dead rest in the arms of the Maker].
- The Embraced loses **access to their home class** (the Gift is "silenced").
- The Embraced gains **`[Umbra]`**.
- The Embraced gains a **corruption track** and pays a cost.

### **11.2 The cost [LOCKED]**
Two costs:
1. **Lifespan.** Each cast consumes years of the caster's natural life. These are hidden in game (shown only in the Codex as "Years burned") and are used by the story and by the aging of the body.
2. **Memories.** Each step of corruption erases memories (§11.3).

**It is visible in the body [LOCKED].** See §11.3.

### **11.3 The Dimming track [TUNE]**
A 5-step track. It advances by cast count, spell size and Overdrive casts (§3.3).

| Step | Name | Body | Memory cost |
|---|---|---|---|
| 0 | Clean | Normal | — |
| 1 | **Tinged** | Dark veins at the fingertips, eyes lose reflection in dim light | One minor memory fades |
| 2 | **Shadowed** | Pale skin, the character's shadow lags behind movement | A named relationship or place fades |
| 3 | **Hollowed** | Sunken features, hair loses colour, eyes fully dark | A skill or a word fades |
| 4 | **Consumed** | The body is mostly shadow | The self is gone: becomes a Fallen servant (an enemy) |

**Memory loss as gameplay [PROPOSAL]:** for player-controlled corruption, a lost memory removes **one Codex entry** (journal text blanked), **one Lexicon Word** (grayed out as "Faded") or **one NPC name label** (shown as "?"). The effects are cosmetic or minor-tactical and never permanently block the main path.

### **11.4 Casting Umbra**
- Umbra uses the standard pipeline (§3). Umbra casting **is sensed like any other class** [LOCKED] (§2.5).
- Overdrive with Umbra adds **+1 Dimming step per cast** [TUNE].
- In Dead Zones, Umbra upkeep draws from the Dim and does not Burnout (§3.4).
- Casting a **home class after the Embrace** is treated as casting a class you do not hold: **Reflux** (§3.5). *The old Gift is not an option.*
- The Embraced cannot fuse stones (§9.7).

### **11.5 Can it be undone?**
**[FLAG]** Whether a fully Embraced character can ever recover is open. Light's **`[Sanatio]`** pauses the Dimming (§4.2.7) but does not reverse it. See §11.8 for the temporary corruption infection, which can be cured.

### **11.6 Dissonance (Fallen counter to stones) [PROPOSAL]**
Fallen and Embraced have an effect called **Dissonance** that strikes fused stones (§3.5): it forces an Integrity check at **−20 [TUNE]**. This is one of the two Reflux triggers and is why a stone-heavy build is a risk against the Fallen.

### **11.7 Hiding the Mark [LOCKED]**
**Powerful Embraced can hide the Mark with magic.** [PROPOSAL] They use Umbra's own stealth: a **Veil** that costs extra Internal Mana and makes Steps 1–3 invisible to ordinary sight. **`[Veritas]` sees through the Veil.** Veils drop when the caster is stunned or enters Light.

### **11.8 Corruption infection (temporary) [LOCKED outline, PROPOSAL details]**
Later in the game, Blade **is infected by corruption for a time** and needs an **antidote** to avoid being corrupted. This is a separate status, **not** the Embrace: it comes from contact with the Fallen or a Dead Zone core and can be cured.
- Status: **Creeping Dim**. Visible as dark veins; slows passive regen; shows a hidden timer.
- **Cure:** the **Lumen Draught** (§5.2), brewed from Sanatio-mutated moss; brewing needs a Light-class caster or a Lapis Lucis fused stone (a cross-kingdom errand).
- **[PROPOSAL]** To save someone, Blade may cast Umbra **once** in a scripted scene ("the Last Mercy"). It costs a Dimming step. This is a story beat, not a general rule: it does not remove his Gift.
- **Whether the player is ever tempted by the Embrace is [FLAG]: undecided.**

---

# **12. CANTRIPS (new) [LOCKED rule, PROPOSAL contents]**
The script's "Normal" magic (lighting candles, levitating light objects) **is not a class**. It is the **lowest tier of each class's cantrips**, available without stones and without a Catalyst.

- **Cantrip tier:** cost **1–3% of Internal Mana [TUNE]**, no Upkeep, duration **10 s [TUNE]**, signature radius 8 m (§2.5).
- **Only the home class** (or an Awakened class for Blade) has cantrips. Foreign stones give no cantrips.
- Examples [PROPOSAL]:

| Class | Cantrips |
|---|---|
| Fire | Light a candle, warm hands, spark a tinder |
| Water | Purify a cup of water, draw a drop |
| Earth | Shape a pebble, steady a loose stone |
| Air | **Levitate a light object**, blur outline, carry a whisper a few paces |
| Weather | A passing breeze of rain, small static spark, a patch of mist |
| Nature | Coax a seed open, soothe a sleeping animal |
| Light | A steady glow, mend a small scratch, reveal a faint sign |

---

# **13. SCRIPT SPELL WORDS — PLACEHOLDERS AND LATIN PROPOSALS (new) [PROPOSAL]**
The script's Ardovian lines (*Letilm*, *Kage lowatiom*, the garbled link spell) are **placeholders**. They are not Latin and do not follow the compiler grammar. The script itself is **not rewritten here.**

| Script word | What it does | Branch | Proposed Latin | Meaning |
|---|---|---|---|---|
| *Letilm* | Teleport back to the saved spot | Air / `[Spatium]` | **Redi** | "Go back" (imperative of *redire*) |
| *Kage lowatiom* | Set the saved location | Air / `[Spatium]` | **Signa locum** | "Mark the place" |
| *Womewt ik by tfe kimw…* | Link two minds across distance | Air / `[Vox]` | **Voces coniunge** | "Join the voices" |
| (Grannus teleports through stone) | Moves through stone | Earth / `[Iter]` | **Per saxa** | "Through the stones" |

*Verify the Latin with a Latinist before it becomes canon.* In the rewritten script, Baharam is no longer a friend of the mages and is not captured, so the spells above may move to different characters.

---

# **14. FLAGS, CONTRADICTIONS AND OPEN QUESTIONS (new)**

### **14.1 Contradictions found and how they were handled**
| # | Contradiction | Handling |
|---|---|---|
| 1 | v5.0 element list vs script's seven classes vs World Overview | **Resolved:** seven classes + branches (§4.2). |
| 2 | Script's "Normal" class | **Resolved:** cantrips (§12). |
| 3 | Grannus (Earth) teleports; Baharam (Air) casts telepathy and return | **Resolved:** Iter / Vox / Spatium (§4.2). Script moot after rewrite. |
| 4 | Lux and Umbra in a single list of elements | **Resolved:** Lux is Hesperia's Light; Umbra is Fallen-only. |
| 5 | Old healing in Water | **Resolved:** removed (§4.2.2). |
| 6 | Old "Undead" taxonomy | **Resolved:** removed (§4.1, §4.3, §7.1). |
| 7 | Void-Cap used Umbra | **Handled:** Cinis (Ash-Cap) proposed (§5.2). |
| 8 | Haste potion used Chronos | **Handled:** renamed Quickness (§5.2). |
| 9 | Essences phase through all collision (v5.0) | **Changed:** only warded volumes block Phasing; Iter and Spatium are limited, not "ignore all collision" (§4.2). |
| 10 | "All the Gifts" vs home-class rule, 3-slot cap and Reflux | **Resolved:** the Chosen's Awakening (§10) is a separate innate power outside slots and Reflux. |

### **14.2 Open questions**
1. Role of the **Chronos** relics in the story.
2. Final tuning of stone numbers (foreign-cast cost and power, wear, the 10% lock, cut grades, lock cap).
3. The rule for **people of mixed origin** (§9.6).
4. **When Blade's latent Fire unlocks**, and his talent branch (§8.2, §10.3).
5. Whether each Gift has a **presiding Herald**; whether Heralds appear in play.
6. **Umbra branches:** does Umbra have branches like the Gifts?
7. **Recovery** from the Embrace (§11.5).
8. Whether the **player is tempted** by the Embrace (§11.8).
9. Final **Dimming memory mechanic** (§11.3).
10. Slot unlock timing for fusion slots 2 and 3 (§9.2).
11. **Concord Syntax** for the Chosen (§10.6).
12. Final **Latin spell words** (§13).
13. Whether Embraced characters can ever hold a **Catalyst** with sockets (currently yes, empty sockets).

---

# **15. CHANGELOG**
- **v5.0:** consolidated master (eight elements, four essences).
- **v6.0:** seven Gift classes with branches replace elements and essences; home-class rule, stones, fusion slots, foreign casting, wear and Mana Reflux; learning rules for words, branches and foreign tablets; cantrips; the Chosen's Awakening; the Embrace and corruption; reaction matrix, botany and catalysts updated; undead removed; `[Nimbus]` shape renamed `[Nebula]`; Latin proposals for script spell words; flags and open questions.
