---
name: corsair-class-design
description: >-
  Design guidelines, architectural rules, mathematical invariants, omnirole philosophy, action economy tags, and narrative density standards for authoring, balancing, and refining Classes in Corsair.
---

# Corsair Class Design System

This skill codifies the architectural rules, mathematical invariants, omnirole philosophy, ability taxonomy, progression tables, and narrative density standards for authoring, balancing, and refining Classes in Corsair. Use this skill whenever creating a new class or reviewing and aligning existing class rulebooks and printable sheets.

---

## 1. In-Universe Chassis Identity & Ownership: The MANTLE System

In Corsair, a **Class** is not an abstract RPG profession, calling, or permanent biological destiny. Instead, it represents an advanced, proprietary **MANTLE** (*Modular Adaptive Neural Transmission Linked Equipment*)—a specialized, aerospace-grade cybernetic or technological chassis designed for high-intensity frontline operations (such as a Conduit's capacitor plates, a Hazard's pressurized chemical manifold, a Pilot's articulated exodrone, a Vanguard's kinetic board, or a Weaver's nanite reservoir).

* **The Neural Control Chip (NCC):** Every operative undergoing MANTLE qualification has a standardized **Neural Control Chip (NCC)** and sub-dermal cranial/spinal shunt port surgically fused into their central nervous system. Operating a MANTLE demands rigorous neuro-physical conditioning; it is an integrated cybernetic extension of the wearer's neuromuscular reflex, not an off-the-shelf tool.
* **Bespoke Full-Body Frames:** While the NCC and neural telemetry protocols are standardized across Newcomer space, each class chassis is an entirely bespoke, dedicated full-body frame engineered from the ground up. A Conduit’s dielectric-insulated suit and Peltier heat-sinks share no physical structural parts with a Pilot’s articulated exodrone harness or a Hazard's pressurized manifold pack.
* **Single Active Chassis Invariant (Synaptic Bandwidth Saturation):** The NCC maps the operative's motor cortex, endocrine system, and proprioceptive reflex directly to the chassis telemetry. The biological brain's neuro-chemical bandwidth can only sustain one active mapping; attempting to cross-link or equip multiple chassis simultaneously induces violent sensory seizures and neural stroke (**Synaptic Burnout**). Consequently, an operative can have **only one MANTLE chassis active/equipped at a time**.
* **Chassis Ownership & Acquisition (100,000 Credits):** Operatives select their initial chassis during character creation (acquired via Sponsor Candidate training pipelines, the veteran Freelancer Network, or rare salvage). During downtime (day-to-day pacing), an operative can purchase additional bespoke chassis for **100,000 Credits** each and swap their active rig. This substantial cost represents acquiring the specialized aerospace-grade hardware, procuring military-spec firmware licenses or black-market jailbreaks, and undergoing intensive medical-pod neuro-mapping recalibration.
* **Preserved Investment:** Attribute ratings, unlocked ability packages, and purchased mods belong to each specific chassis and remain intact when an operative swaps between owned chassis.

---

## 2. The Modular Omnirole Principle

Corsair rejects rigid, MMO-style holy trinity roles (e.g., dedicated healer, pure tank, or glass cannon DPS). A class must never be pigeonholed into a single operational archetype.

* **Universal Role Viability:** Every class chassis must offer viable build paths across all four core tactical pillars through its ability selections and mod choices:
  1. **Direct Damage / Offense / Burst:** Inflicting harm, penetrating armor, or clearing groups.
  2. **Protection / Defense / Tanking:** Mitigating incoming damage, shielding allies, creating cover, or contesting enemy assaults.
  3. **Restoration / Support / Buffs:** Healing light/aggravated wounds, restoring stress, granting Upgrades, or clearing debuffs.
  4. **Battlefield Control / Mobility / Utility:** Manipulating terrain, vertical/rapid movement, recon, forced repositioning, hacking, or stealth.
* **Modular Customization:** An operative's active role is defined by their chosen ability packages and mod loadouts, allowing two operatives sharing the same class to play completely differently (e.g., an offensive Pyromancer Conduit vs. a defensive/support Cryo Conduit).

---

## 3. Class Attribute Architecture & Test Resolution

Every class is defined by a signature set of **exactly three Class Attributes**.

### Character Creation Distribution
* **Base Rating:** Every Class Attribute starts at a baseline value of **1** (base `1 / 1 / 1`).
* **Creation Points:** Operatives receive **7 Class Creation Points** to distribute across their three Class Attributes.
* **Point Costs:**
  * Raising an Attribute from **1 to 4** costs **1 point** per increase.
  * Raising an Attribute from **4 to 5** costs **2 points**.
* **Starting Cap:** The maximum rating for any Class Attribute at character creation is **5**. Operatives may leave an Attribute at its starting value of 1.

### Test Engine Integration
Class Attributes seamlessly plug into Corsair's core dice resolution engine:
* **Attribute Pairs:** Class tests pair a Class Attribute with a relevant Core Attribute (`Class + Core`, e.g., *Flame + Strength* or *Create + Finesse*), or with itself / another Class Attribute (`Class + Class`, e.g., *Control + Control* or *Hazard + Hazard*).
* **Pool & Success Resolution:** As with all Corsair tests:
  * **Dice Pool:** Roll d10s equal to the **higher** Attribute in the pair.
  * **Success Pool (Complex Tests):** Select dice equal to the **lower** Attribute in the pair; the highest die among them determines **Success Points**.
  * **Hits:** Any die showing **8 or higher** is a Hit, which can be sacrificed to activate core or class-specific Effects.

---

## 4. Mathematical Invariants & Scaling Rules

Class design follows balanced mathematical invariants to prevent runaway power curves while maintaining clean table math:

* **Fractional Division Exception:** Unlike the Equipment Design system (which strictly bans division formulas), Class Design **explicitly permits fractional division formulas** (e.g., *"equal to half your [Attribute] rounded down"* or *"rounded up"*) specifically where flat integer scaling would grow too aggressive at high attribute ratings (e.g., passive Physical Protection or baseline melee attack bonuses).
* **Flat Integer Modifiers:** Where fractional scaling is not required, use flat integer bonuses (`+1`, `+2`, `+3`) or direct 1-to-1 attribute references (e.g., *"gain a damage bonus equal to your Hazard Attribute"*).
* **Stepped Threshold Scaling:** When converting Success Points into mechanical benefits, use simple integer steps (e.g., *"heal 1 Light Wound for every 2 Success Points"* or *"gain +1 Protection for every 3 Success Points"*).
* **Standard Die Steps:** Upgrade and Downgrade effects must strictly adhere to core die stepping (`d8` ↔ `d10` ↔ `d12`).

---

## 5. Unique Class Engines & Dynamic Resource Loops

Every class must be built around a distinct, dynamic mechanical engine that dictates its operational rhythm and tactical tension:

| Class | Resource Engine | Dynamic Gameplay Loop |
| :--- | :--- | :--- |
| **Conduit** | **Charges (0–3)** | Channel elemental energy via Amp abilities to gain Charges; vent all 3 Charges in massive, encounter-shifting Burst releases. |
| **Hazard** | **Pressure (0–3) & Volatile Die** | Modulate chamber pressure (`-2` to `+3`); higher pressure grants larger Volatile Dice (`d8` → `d10` → `d12`), but rolling an 8+ Hit triggers a self-damaging Rupture. |
| **Pilot** | **Battery Pool (10 max) & Avatar Stances** | Manage battery reserves; shift dynamically between Attached Mode (augmented personal stats) and Detached Mode (autonomous avatar proxy). |
| **Vanguard** | **Form Stances & Boost Dice** | Stance-dance between Shield, Glider, and Cannon; spend 1 AP to swap forms and gain d10 Boost dice to fuel momentum and explosive form transitions. |
| **Weaver** | **Reserve Pool (4 max) & Nanite Forms** | Allocate liters of physical nanites into persistent equipment/modifications or cycle them through temporary offensive/defensive commands. |

When designing or revising a class engine:
* Establish clear minimums, maximums, and recharge triggers (e.g., round start, downtime, or hit sacrifice).
* Provide a visible risk-vs-reward tension or resource pacing cycle.
* Define clear fallback states when resources are fully depleted.

---

## 6. Action Economy Standardization & Ability Tags

To eliminate table ambiguity and cleanly mesh with Corsair's **3 Action Point (AP)** economy, all class powers must be designated **Class Abilities** (never "Class Skills") and explicitly declare their action trigger tag:

* **`[Action]`**: Costs **1 AP** and requires rolling a test (Simple, Complex, or Success Test).
* **`[Rider]`**: Costs **0 additional AP**; modifies, enhances, or triggers during an existing action (such as a standard firearm attack, melee strike, or movement action).
* **`[Reaction]`**: Triggered in response to an external event (e.g., contesting an incoming attack or reacting when an enemy enters your space). Specifies whether it costs 1 AP or is free.
* **`[Free Action]`**: Instant tactical adjustment performed on your turn that requires no test and costs 0 AP.

Every ability entry must format its activation line clearly:
> **Ability Name `[Tag]`**
> * **Resource Cost:** (e.g., `+1 Pressure`, `2 Batteries`, `1 Reserve`, or `Requires 3 Charges`)
> * **Effect:** Clean, rules-precise mechanical description.

---

## 7. Ability Taxonomy & Packaging

To prevent skill bloat and maintain manageable decision-making, Class Abilities are organized into thematic packages:

* **Packaging Typologies:** Packages are tailored to the thematic identity of the chassis:
  * **Kits** (e.g., Hazard's Medic Kit, Pyro Kit — 3 abilities per kit).
  * **Modules** (e.g., Pilot's Warden Module, Arsenal Module — 3 abilities per module).
  * **Weaves** (e.g., Weaver's HardWeave, LifeWeave — 3 tripartite aspects: Create, Modify, Control).
  * **Combos** (e.g., Vanguard's Sentinel, Fallingstar, Falcon, Scorpion, Rhino, Rook, and Hawk Combos — 3 abilities per combo).
  * **Amp & Burst Pairs** (e.g., Conduit's paired charge-builder and charge-spender abilities).
* **Progression Pacing:** Every class awards new ability packages at a standardized cadence:
  * **Level 1:** Starting package (+ baseline module/touch abilities).
  * **Level 2:** +1 Package.
  * **Level 3:** +1 Package.
  * **Level 4:** +1 Package.

---

## 8. Class Mods Architecture

Class Mods represent hardware overclocks, precision calibrations, and firmware alterations to the operative's chassis.

* **Fixed Pool Size:** Exactly **5 distinct Class Mods** are designed for each class.
* **Universal Pricing:** Each Class Mod costs **25,000 Credits**.
* **Socket Slots:**
  * **Slot 1:** Unlocked at **Level 3**.
  * **Slot 2:** Unlocked at **Level 5**.
  * An operative can install a maximum of **2 Class Mods** at a time per chassis.
* **Downtime Swapping:** Operatives may swap installed mods among those they own during day-to-day pacing.
* **Design Philosophy (Lateral Rule-Bending):** Mods should **not** provide boring numerical stat bumps (`+1 Attribute`). Instead, they must offer playstyle-defining lateral changes that bend the class engine's hard rules, such as:
  * Expanding resource capacity or multi-resource banking (e.g., holding two elements/boosts).
  * Altering delivery mechanisms (e.g., delivering touch/melee abilities at ranged distances).
  * Establishing safety valves (e.g., dampening self-damage on rupture).
  * Granting alternative resource-generation vectors (e.g., recharging reserves by sacrificing test Hits).

---

## 9. Standardized Class Progression Table

All classes follow a strictly standardized credit-funded upgrade progression from Level 1 to Level 5:

| Level | Benefits Unlocked | Credit Cost |
| :---: | :--- | :---: |
| **Level 1** | Base Chassis, 7 Attribute Points (base 1/1/1), Starting Package, Class Engine | **100,000 Credits\*** |
| **Level 2** | +1 Attribute Point, +1 Ability Package | **20,000 Credits** |
| **Level 3** | +1 Attribute Point, +1 Class Mod Slot (Slot 1), +1 Ability Package | **40,000 Credits** |
| **Level 4** | +1 Attribute Point, +1 Ability Package | **75,000 Credits** |
| **Level 5** | +1 Attribute Point, +1 Class Mod Slot (Slot 2) | **150,000 Credits** |

*\*The 100,000 Credit cost for Level 1 applies only when purchasing an additional class chassis after character creation; an operative's starting class is free.*

---

## 10. Narrative Density & Hard Sci-Fi Guidelines

Class documents must strike a balance between evocative sci-fi atmosphere and scannable technical precision, calibrated to a 10th–12th grade reading level:

### Section-by-Section Density Standards
1. **Class Overview (`## Description`):** Exactly **2 to 3 well-developed paragraphs**:
   * *Paragraph 1 (Visual Silhouette & Hardware):* Describe the physical appearance, visible implants, ports, tubing, plating, or material manifestations on the operative's body.
   * *Paragraph 2 (Technical Mechanism & Combat Reality):* Explain how the technology functions internally under hard sci-fi principles and how it feels on the battlefield.
   * *Paragraph 3 (Tactical Flexibility & Cell Role):* Highlight the modular versatility of the chassis in cooperative team operations.
2. **Attributes (`## Attributes`):** Exactly **1 concise, evocative sentence** per attribute defining both its physical/in-universe nature and mechanical domain.
3. **Basic Mechanics (`## Basic Mechanics`):** Explain the unique resource engine in grounded technological terms (e.g., capacitor discharge, hydraulic pressure lines, servo draws, nanite fluid volume) before stating the exact rules.
4. **Class Abilities (`## Class Abilities`):** Exactly **1 short sentence of flavor description** introducing the technique, followed immediately by clean mechanical bullet points.
5. **Class Mods (`## Class Mods`):** 1 brief in-universe technical summary explaining what physical component or firmware is being modified, followed by the exact rule modification.

### Strict Hard Sci-Fi Constraints
In alignment with [`corsair-writing-style`](file:///c:/Users/csisz/IdeaProjects/corsair/.agents/skills/corsair-writing-style/SKILL.md):
* **No Science Fantasy / Psionics:** Do not use terms like "magic", "spells", "mana", "auras", or "psychic powers".
* **No Soft Sci-Fi Force Fields or Pure Energy Weapons:** Defensive shields are kinetic dispersion barriers, physical deployables, reactive hydro-gels, or magnetic deflector mesh. Offensive energy is grounded in high-voltage static discharge, thermal ignition, cryogenic fluid cooling, or kinetic acceleration.
* **Biotechnology & Hardware Grounding:** Frame all effects in plausible engineering: micro-servos, subdermal conduits, capacitor cells, pneumatic solenoids, pressurized canisters, and neuro-synaptic interfaces.

---

## 11. Accompanying Printable Sheets & Document Architecture

Every class rulebook file must maintain strict parity with its corresponding printable A4 HTML sheet:

* **Markdown Document Path:** `rulebook/03_classes/NN_[classname].md`
* **Printable Sheet Path:** `sheets/classes/[ClassName]_Sheet.html`
* **Single-Page A4 Guarantee:** Every class sheet must strictly adhere to [`corsair-printable-sheets`](file:///c:/Users/csisz/IdeaProjects/corsair/.agents/skills/corsair-printable-sheets/SKILL.md), utilizing Barlow typography, tokenized CSS variables, print media queries, and dense multi-column card layouts guaranteed to fit entirely on a single printed A4 page without spilling onto a second page.

### 11.1. Mechanical Vector Icons & Space-Saving Invariant
To maximize visual scannability, conserve tight vertical space on A4 sheets, and unify table presentation across all classes, every class sheet should actively incorporate the standardized SVG mechanical icons from `assets/images/icons/mechanical/`:

| Glyph Asset | File Path | Game Mechanic Represented |
| :--- | :--- | :--- |
| **Action Point** | `../../assets/images/icons/mechanical/ap.svg` | Action Point expenditure or grant (`0 [AP]`, `1 [AP]`, `+1 [AP]`) |
| **Hit** | `../../assets/images/icons/mechanical/hit.svg` | Success test Hit (`8+` die result) |
| **Crit** | `../../assets/images/icons/mechanical/crit.svg` | Critical Hit effect (+2 SP or class crit bonuses) |
| **Upgrade** | `../../assets/images/icons/mechanical/upgrade.svg` | Step die up (`d10 → d12`) or bonus upgrade dice |
| **Downgrade** | `../../assets/images/icons/mechanical/downgrade.svg` | Step die down (`d10 → d8`) or penalty downgrade dice |
| **Blocker** | `../../assets/images/icons/mechanical/blocker.svg` | Interdict / Lockout die effect |
| **Gambit** | `../../assets/images/icons/mechanical/gambit.svg` | Pushing luck / risk-taking (d10) |
| **Chain** | `../../assets/images/icons/mechanical/chain.svg` | Arc / chain to additional targets |
| **Push** | `../../assets/images/icons/mechanical/push.svg` | Displacement / forced movement |
| **Contest** | `../../assets/images/icons/mechanical/contest.svg` | Active defense / opposition test |

#### Space-Saving Invariant (Omit Redundant Effect Names)
* **Strict Space-Saving Rule:** Whenever a mechanical vector icon is placed, **do NOT write the name of the effect after it**. The icon directly substitutes for the text word to save critical horizontal and vertical space on single-page A4 sheets:
  * **Correct:** `<span class="c-icon" title="Crit"><img src="../../assets/images/icons/mechanical/crit.svg" alt="Crit"/></span> grants 3 SP instead of 2.`
  * **Incorrect:** `<span class="c-icon"><img .../></span> Crit Effects grant 3 SP instead of 2.`
  * **Correct:** `Apply 1 <span class="c-icon" title="Downgrade"><img .../></span>/Chg to physical tests.`
  * **Incorrect:** `Apply 1 <span class="c-icon"><img .../></span> Downgrade/Chg to physical tests.`
  * **Correct:** `gain <span class="c-icon" title="Upgrade"><img .../></span> = Chg to <span class="c-icon" title="Contest"><img .../></span>.`
  * **Incorrect:** `gain <span class="c-icon"><img .../></span> Upgrades = Chg to <span class="c-icon"><img .../></span> Contest.`
  * **Correct:** `0 <span class="c-icon" title="AP"><img .../></span> · +1 Chg`
  * **Incorrect:** `0 <span class="c-icon"><img .../></span> AP · +1 Chg`
* **Digital Tooltips:** Always include a `title` attribute on the wrapping span (e.g., `<span class="c-icon" title="Crit">...</span>`) so that mouse hover in PDF/browser viewers reveals the effect name without taking up physical layout space.
* **Top-Left Masthead Emblem:** Always replace generic SVG icons in `.mh-logo` with the official Corsair Five-Pointed Star emblem badge (`../../assets/images/icons/factions/insignia_corsairs.png`).

