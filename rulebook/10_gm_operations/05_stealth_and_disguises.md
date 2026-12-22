# Stealth & Infiltration

In *Corsair*, infiltration is never reduced to a single binary die roll that ends in either effortless invisibility or a base-wide firefight. Covert operations are dynamic tactical dilemmas governed by positioning, time management, sensory coverage, and active counter-measures. Whether operatives are creeping through the pressurized conduits of an orbital shipyard, bluffing their way past security checkpoints in forged corporate attire, or slicing surveillance relays to blind an automated kill-box, stealth operates on the same core mechanical engines as combat and social negotiations: **Action Points**, **Pacing Tiers**, **Blocker Effects**, and **Activating Actors**.

This guide provides Game Masters with a unified, comprehensive framework to run high-tension stealth operations, security breaches, and alarm escalations across the Sphere.

---

## 1. Hiding & Sneaking

Sneaking represents the deliberate act of moving unseen and unheard through hostile territory. In *Corsair*, an operative does not roll merely to "be hidden" while stationary behind cover; if a character breaks line of sight and sits motionless behind a solid bulkhead outside sensor coverage, they are inherently hidden. Tests are required when taking active risks: traversing open killzones, crossing patrolled corridors, moving quietly past acoustic sniffers, or rushing between cover points.

When an operative moves stealthily, the core assumption is that they are transitioning from one concealed position to another.

```
+-------------------------------------------------------------------------------------------------------------+
|                                           STEALTH MOVEMENT MATRIX                                           |
+-------------------+----------------------+------------------------+-----------------------------------------+
| Pacing Tier       | Test Type            | Movement Rate          | Primary Resolution Focus                |
+-------------------+----------------------+------------------------+-----------------------------------------+
| Moment to Moment  | Complex Test         | 2 SP per meter (Half)  | Action Roll ensures silence/cover (8+). |
|                   |                      | 1 SP per meter (Full)* | Success Roll allocates movement meters. |
|                   |                      | *Incurs 2 Downgrades   | Extra Hits bank Blockers or Downgrades. |
+-------------------+----------------------+------------------------+-----------------------------------------+
| Place to Place    | Simple / Contested   | Room / Sector Traverse | Overcoming patrol cycles, sweeps, and   |
|                   | Test                 | (1 AP per sector)      | transit corridors across minutes.       |
+-------------------+----------------------+------------------------+-----------------------------------------+
```

### Moment to Moment Stealth: The Complex Movement Test

During tactical **Moment-to-Moment** play (where rounds last roughly 10 to 15 seconds and each AP represents 3 to 5 seconds of physical effort), slipping between cover positions is resolved as a **Complex Test** costing **1 AP**.

The test pairs physical coordination and situational awareness, using a combination of **Finesse**, **Instinct**, and **Agility**:
* **Agility + Finesse**: Used for cautious physical creeping, dampening footfalls, controlling joint movement, and navigating narrow ventilation ducts.
* **Agility + Instinct**: Used for rapid dashes across corridors, timing sightlines, reading patrol rhythms, and darting into sensor blind spots.

#### Step 1: The Action Roll (Ensuring Concealment)
The operative rolls a number of dice equal to the **higher** Attribute in the pair.
* If the highest die is **7 or lower**, the Action Roll **fails**. The movement stalls or the operative is caught off-balance in partial cover. The spent **1 AP is lost**, and the nearest unaware sentry becomes **Alerted as an Activating Actor** for the GM's upcoming turn.
* If at least one die shows **8 or higher (a Hit)**, the Action Roll **succeeds**. The operative moves cleanly without exposing their silhouette or generating alarming noise. They immediately advance to the Success Roll.

#### Step 2: The Success Roll (Allocating Movement)
The operative selects dice from their Action Roll pool equal to the **lower** Attribute in the pair (carrying over any upgraded dice) and **rolls them**. The highest die rolled provides their base **Success Points (SP)**, which determine how many meters the character can traverse:
* **Half Speed (Cautious Creeping):** Costs **2 Success Points per meter** moved. An operative who rolls 6 Success Points can creep up to 3 meters into new cover; 8 Success Points yields 4 meters.
* **Full Speed (Rushing):** If the operative declares they are moving at full speed (costing **1 Success Point per meter**, up to standard 4 meters per AP), the test suffers **2 Downgrades** to reflect the increased acoustic profile and exposed posture.

#### Step 3: Banking Hits for Defensive Camouflage
If the operative rolled additional Hits (dice showing 8+) beyond the initial success on their Action Roll or Success Roll, those excess Hits can be deployed strategically:
* **Banking Blocker Effects:** In strict accordance with the core rules for Blocker Effects, the operative spends **2 excess Hits per set-aside Blocker Hit** to hinder enemy search actions at their destination. Each set-aside Blocker Hit eliminates the highest die from an adversary's test attempting to spot them while they remain stationary in that spot.
* **Banking Downgrade Effects:** The operative spends **1 excess Hit per Downgrade** to impose **Downgrade Effects** on search tests targeting that position.
* **Crit Effects for Distance:** On the Success Roll, an operative can spend excess Hits on a **Crit Effect** (+2 Success Points per Hit spent) to extend their creeping distance across wider gaps.

```
+---------------------------------------------------------------------------------+
|                       EXPIRATION & CARRYOVER OF BANKED DICE                     |
+---------------------------------------------------------------------------------+
| 1. Positional Blockers Expire on Movement: Banked Blocker Effects are anchored  |
|    strictly to the physical cover and shadows of that specific location. When   |
|    the operative moves away from that hiding spot, all banked Blockers at that  |
|    position are immediately lost.                                               |
| 2. Upgrade / Downgrade Carryover: Any banked Downgrade dice on enemy perception |
|    that were not triggered or consumed before the operative moves again are      |
|    converted into Upgrades (+d12) on the operative's very next stealth action.  |
+---------------------------------------------------------------------------------+
```

---

### Adversary Behavior: Unaware vs. Alerted NPCs

The Game Master does not roll constant, repetitive perception checks for every guard on the map. Adversaries fall into two operational states:

#### 1. Unaware NPCs
Guards following standard patrol routes, monitoring screens casually, or chatting by a water recycler are **Unaware**. 
* Unaware NPCs **do not actively roll to search for characters**.
* During the GM's turn, Unaware NPCs follow their fixed patrol route, stand guard, or converse, and **pass their turn automatically**. They do not spend Action Points hunting for hidden operatives.

#### 2. Alerted NPCs
An NPC becomes **Alerted** when an operative fails a stealth test, trips an unsuppressed sensor, or generates suspicious acoustic or visual disturbances.
* Alerted NPCs actively spend their **Action Points (AP)** on their turn to locate and spot intruders.
* **Searching on the Grid:** When operating in **Moment to Moment** on a tactical grid, an Alerted NPC spends **1 AP** to perform an active search test (**Instinct + Instinct** or **Instinct + Knowledge**), designating a search zone strictly **within their Short Range (up to 12 meters)**.
* **Detection Threshold:** A **single Hit (8+)** on the search test spots one hidden character within line of sight in that designated search zone, **unless** that Hit is negated by the character's banked **Blocker Effects** or stymied by **Downgrades**.
* If the search test yields no un-negated Hits, the operative remains undetected in the shadows.

---

### Failed Stealth Tests: The Activating Actor Principle

When an operative fails a stealth test (scoring 0 Hits on their Action Roll), the GM must **never** grind the scene to a screeching halt or arbitrarily trigger an instantaneous base-wide alarm out of turn. Instead, *Corsair* enforces the **Activating Actor** principle:

1. **AP Lost:** The primary penalty is the loss of the spent **1 AP**. In tight tactical situations, losing 1 of your 3 AP is a serious operational setback.
2. **Exposed Position:** The character is caught between cover points, stumbles into a loose grating, or casts a visible shadow on a far bulkhead.
3. **Actor Activated:** The nearest Unaware sentry hears the scrape or notices the shadow and flips to **Alerted**. The GM declares: *"Your mag-boot clips an exposed conduit with a dull clang. The patrol guard at the end of the gangway jerks their helmet toward your alcove."*
4. **Turn Economy Preserved:** The sentry does not act instantly out of turn. The sentry is now an **Activated Actor for the GM's upcoming turn**. Because control only passes to the GM after the active player side spends 2 or more AP, the crew retains a crucial window of opportunity: an ally can spend an AP to create a distraction elsewhere, or the infiltrating operative can spend their remaining AP to dive into secondary cover or ready a suppressed takedown before the sentry takes their turn!

---

### Group Stealth & Teamwork

Infiltration often involves an entire cell moving together. Having every player roll individual stealth checks without support creates a statistical certainty of failure, disproportionately punishing heavily armored comrades.

To maintain fairness and reward coordination, group infiltration utilizes *Corsair's* standard **Teamwork** engine:
* **Coordination Cost:** Every operative participating in the coordinated move spends **1 AP** and declares their approach.
* **Simultaneous Rolls:** Each participant rolls their appropriate Attribute Pair (e.g., the scout rolls **Agility + Instinct**, while an armored Vanguard rolls **Agility + Finesse**).
* **Dice Swapping:** After rolling, participants in proximity can freely swap dice between their pools before finalizing results. A nimble scout who rolls multiple Hits can transfer high dice to a slower ally, effectively guiding their footfalls, timing their sprint, or muffling their gear.
* **Resolution:** 
  - Participants who retain at least one Hit (`8+`) complete their hidden movement into new cover.
  - If any operative still ends with **zero Hits** after all dice swapping is finalized, that specific operative stalls in partial cover and activates the nearest sentry as an Alerted Actor.

---

## 2. Disguises & Social Camouflage

Sneaking through shadows is not the only path into a fortified installation. In corporate complexes, orbital transit terminals, and industrial foundries, walking through the front entrance wearing a technician's jumpsuit, a security badge, or an executive courier uniform is often far more effective than crawling through air ducts.

```
+----------------------------------------------------------------------------------------------------+
|                                      DISGUISE SYSTEM OVERVIEW                                      |
+---------------------+------------------------------------------------------------------------------+
| 1. Preparation      | Simple Test (Disguise + Knowledge or Forgery + Finesse) in PtP/DtD.  |
|    Crafting Test    | Generates a Sustained Blocker rating: every 2 Hits buys 1 Sustained Blocker. |
+---------------------+------------------------------------------------------------------------------+
| 2. Authentic Props  | Genuine badges, security chits, or uniforms grant +1 free Blocker.   |
|    & Tool Bonuses   | Higher-tier kits (Infiltrator/Spy/Chameleon) raise the item Attribute.|
+---------------------+------------------------------------------------------------------------------+
| 3. MANTLE Frames    | HARD INVARIANT: MANTLE chassis CANNOT be disguised.                          |
|    Are Incompatible | Must be smuggled in separately (freight crates, shafts) and donned inside.  |
+---------------------+------------------------------------------------------------------------------+
| 4. Concealed Gear   | Concealing items under uniforms imposes Downgrades equal to their Load:      |
|    Load Penalty     | * Load 1/2 items = 0 Downgrades (stims, micro-tools, holdout blades).       |
|                     | * Load 1 items = 1 Downgrade each (sidearms, cyberdecks, scanners).          |
|                     | * Load 2 items = 2 Downgrades each (carbines, riot armor, heavy tools).      |
+---------------------+------------------------------------------------------------------------------+
| 5. Security Scrutiny| Inspectors roll an inspection test against the Sustained Blocker rating.     |
|    & Piercing       | Scrutiny does NOT wear down the disguise. An inspector must score strictly   |
|                     | MORE Hits than the Sustained Blocker rating to pierce the disguise.         |
+---------------------+------------------------------------------------------------------------------+
```

### Crafting a Disguise: The Preparation Test

A disguise is assembled prior to infiltration during **Place to Place** preparation or **Day to Day** downtime. Using an infiltration toolkit (*Infiltrator Kit*, *Spy Kit*, or *Chameleon Kit*), the operative makes a **Simple Test** combining garment tailoring and persona prep (**Disguise + Knowledge**) or technical credential spoofing (**Forgery + Finesse**):
* **Purchasing Sustained Blockers (2 Hits per Blocker):** In strict accordance with the core rules for **Blocker Effects** and **Persistent Blocker Effects**, Blockers cost **2 Hits per set-aside Blocker Hit** and are never derived from Success Points. For every two Hits (dice showing 8+) scored on the crafting roll, the operative purchases **1 Sustained Blocker** for the disguise (e.g., 2 Hits = 1 Sustained Blocker, 4 Hits = 2 Sustained Blockers).
* **Sustained Protection:** Mechanically, this functions as a **Persistent Blocker Effect**: security guards and automated terminals are merely observing, scanning, or inspecting credentials, so repeated routine scrutiny **does not wear down or degrade the disguise**. The disguise provides its full Blocker rating against every inspection test encountered.
* **Authentic Credentials:** Acquiring genuine security badges, biometric identity chits, or official uniforms grants **+1 free Sustained Blocker** directly added to the disguise's rating.
* **Specialized Tools & Skills:** Higher-grade toolkits (*Spy Kit* at Disguise 4 / Forgery 4, or *Chameleon Kit* at Disguise 6 / Forgery 6) expand the base dice pool via their Item Attribute, while relevant Skills or advance recon grant **Upgrades (+d12)** to maximize the chance of rolling 8+ Hits.

### The MANTLE Chassis Invariant

Under the hard sci-fi constraints of *Corsair*, **MANTLE combat chassis cannot be disguised**. 

A MANTLE (*Modular Adaptive Neural Transmission Linked Equipment*) is a full-body, high-output neuro-cybernetic exoskeleton laced with external hydraulic cabling, thermal heat sinks, and reinforced armor plating. There is no trench coat, coverall, or medical smock in the Sphere capable of concealing a powered combat frame without arousing immediate alarm.

Operatives who rely on MANTLE chassis must solve this logistical puzzle tactically:
* The cell must smuggle their inert MANTLE frames into the facility through secondary freight channels, industrial garbage chutes, pressurized cargo crates, or exterior service conduits.
* Operatives infiltrate in civilian or maintenance disguises to secure the staging area, disable local perimeter sensors, and rendezvous with their smuggled chassis.
* Donning a MANTLE chassis requires securing an isolated compartment and spending operational time hooking up the spinal neuro-shunt before engaging in heavy combat.

### Concealing Weapons, Armor, and Gear

Concealing military-grade equipment beneath tailored coveralls or uniforms is exceptionally difficult. Every piece of equipment carried beneath a disguise adds bulk, printing, and unnatural weight, imposing **Downgrades to the disguise pre-crafting test equal to the item's Load**:
* **Load 1/2 Items:** Small items—such as holdout knives, micro-communicators, neuro-stims, or lock-bypass shims—are compact enough to slip into pockets and boot seams without penalty (**0 Downgrades**).
* **Load 1 Items:** Standard sidearms, electronic cyberdecks, magnetic grapples, and folding tools impose **1 Downgrade** each.
* **Load 2+ Items:** Submachine guns, long-barreled carbines, ballistic vests, and heavy toolkits impose **2 Downgrades** each.

Operatives must make hard tactical compromises: either carry minimal concealed gear to ensure an airtight disguise, or smuggle heavier armaments inside sealed maintenance toolboxes and rolling equipment bins.

---

### Security Scrutiny & Piercing the Disguise

While wearing a valid disguise, operatives move freely through matching facility sectors without rolling tests. However, when an operative passes through a biometric checkpoint, encounters a supervisor, or attempts to access a restricted sector, security personnel or automated identity terminals conduct an **Inspection Test**:
* The inspector rolls an appropriate test (typically **Instinct + Knowledge** for a suspicious guard, or a flat dice pool based on the terminal's security tier).
* **Sustained Absorption:** The disguise's **Sustained Blocker Rating** automatically eliminates incoming inspector Hits on a 1-for-1 basis. Because observers are merely scrutinizing the uniform and credentials, this Blocker rating does **not** degrade from encounter to encounter; it resets to its full value for every new inspection.
* **Clean Passage:** If the inspector's roll yields Hits equal to or fewer than the disguise's Sustained Blocker rating, all incoming Hits are eliminated. The inspector detects nothing amiss, waving the operative through or receiving a green confirmation light.
* **Piercing the Disguise:** An inspector only pierces the disguise if they roll **strictly more Hits than the disguise's Sustained Blocker rating in a single inspection**. For example, against a disguise with a Sustained Blocker rating of 2, an inspector who rolls 2 Hits is blocked completely; an inspector who rolls 3 Hits scores 1 net Hit, piercing the cover (e.g., the scanner displays a red mismatch, or the guard notices an expired authorization code).

#### What Happens When Cover Is Blown?
When an inspector pierces the disguise, that NPC immediately becomes an **Active Actor for the GM's upcoming turn**.

Rather than immediately opening fire or sounding a base-wide klaxon, the NPC acts according to their role, orders, and temperament:
* **The Social Interrogation:** In the vast majority of commercial and corporate settings, guards do not immediately assume an intruder is a lethal assassin. The guard steps forward with a hand on their holster: *"Hold on, technician. Your authorization chit expired two cycles ago. Put that tool case down and step over to the console."*
* **The Interrogation Engine:** The scene immediately zooms into a high-stakes **Social Interaction** (as detailed in Chapter 10: *Social Interactions & Negotiations*). The GM sets the guard's **Patience** clock (typically 1 to 2 rounds). Operatives have an immediate window to spend AP delivering convincing lies (**Presence + Knowledge**), offering bribes, showing fabricated emergency work orders, or executing a silent takedown before the guard's patience expires and an alarm is raised.
* **Hostile Sectors:** In black-ops research labs or active military red-zones, an alert sentry may skip social questioning entirely, spending their AP to draw a sidearm or trigger an alarm switch.
