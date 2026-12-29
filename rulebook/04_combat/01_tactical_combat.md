# Chapter 4: Tactical Combat

In the world of Corsair, conflict is inevitable. Whether serving an arrest warrant on a squad of corporate enforcers, fending off territorial fauna inside a frontier ravine, or trading fire with syndicate smugglers across a cargo bay, combat is a fast and dangerous part of the job.

When a confrontation turns violent and every second counts, play shifts into **Moment to Moment** pacing. While small skirmishes can be resolved in "theater of the mind," using a grid-based battle map is strongly recommended to keep positioning, range bands, cover, and close-quarters engagements clear at the table.

---

## Combat Rounds & Turn Flow

Every combat encounter follows the core Moment-to-Moment action economy established in Chapter 1:

* **Rounds & Action Points:** Each combat round represents roughly 10 to 15 seconds of frantic action. At the start of every round, all player characters and standard or elite adversaries refill to **3 Action Points (AP)** (Boss adversaries receive 6 to 8 AP as listed in their profiles). Every test—moving, attacking, contesting, or activating gear—costs **1 AP** unless noted otherwise.
* **Alternating Turns (The 2-AP Swap):** Every round begins with the **Player Turn**. Players act in whatever order they choose, combining maneuvers and setting up tactical openings. Once the active side has spent **2 or more Action Points** and resolved their current action (including all participants of a **Teamwork** action), control passes to the opposing side for the **GM Turn**, alternating back and forth until every combatant has spent their AP or passed.
* **Contests & Delayed Actions:** Any combatant in range and position can spend **1 AP** out of turn to **Contest** an incoming attack or movement roll, eliminating one of the attacker's highest dice per Hit (`8+`) rolled. Combatants can also spend **1 AP** on their turn to declare a **Delayed Action** with a clear trigger and timing (*Before* or *After* the trigger resolves), executing that action for **0 additional AP** when the trigger occurs later in the round.

---

## Movement

Navigating the battlefield is crucial for survival. Smart positioning determines line of sight, cover angles, and your ability to close with or evade hostile fire.

In combat, you can spend **1 Action Point** to move. When you move, you perform a **Success Test**—typically rolling your **Agility** attribute—and move a number of meters equal to your **base speed** (by default, **4 meters**) plus your **Success Points** (the highest single die value rolled on the test, plus any **Crit Effects** activated).

While **Agility** governs standard sprinting, vaulting, and footwork, the Game Master may call for a different Attribute Pair when the terrain demands it (such as **Strength** to haul yourself up a sheer rock face) or when you activate specialized mobility gear (such as **Mobility + Agility** with a jetpack).

### Movement on a Grid

When playing on a tactical map, each square or hex represents a **4-meter diameter space**. Grid movement is calculated in two steps:

* Your default base speed of 4 meters translates to **1 space**.
* Your Success Test adds extra distance: divide your **Success Points** (the extra meters rolled on the test) by four, rounding up, and move that many additional spaces.

With an un-upgraded `d10` pool, a single move action covers up to 14 meters (**4 spaces** on a grid), and even further when enhanced by **Upgrades**, **Crit Effects**, or mobility hardware. Because a character can spend multiple Action Points on movement during a round, an operative who commits to sprinting can cross wide hangars and open plazas rapidly.

### Difficult Terrain

Battlefields are rarely clean, flat parade grounds. Rubble, knee-deep mud, tangled undergrowth, low barricades, and elevation changes are treated as **Difficult Terrain**.

Moving through Difficult Terrain costs **2 meters of movement for every 1 meter of progress**. On a 4-meter grid, entering a space of Difficult Terrain—or crossing a difficult boundary between two clear spaces, such as vaulting a cargo barrier or clambering onto a raised platform—costs **8 meters (2 spaces)** of movement instead of 4 meters.

### Verticality & Falling

Firefights across multi-tier hangars, canyon scaffolding, and station concourses frequently move vertically as well as horizontally. You can model elevation on a battle map by stacking horizontal layers separated by **2 meters** (roughly half a building story per layer). Moving up or down between layers by climbing ladders, stairs, or ledges always counts as **Difficult Terrain**—unless you drop.

Whenever a character falls **more than 2 meters**, they suffer physical damage equal to **3 times the number of meters fallen**. Damage from falling comes from sudden deceleration against the deck and **is not reduced by Protection** from armor, shields, or cover.

### Flying

Certain MANTLE abilities, jetpacks, and winged fauna grant **Flight**, allowing a creature to move through the air using its movement pool while ignoring ground-based **Difficult Terrain**.

* **Ascending & Descending:** Climbing against gravity costs **double movement** (ascending 2 meters consumes 4 meters of movement), whereas flying horizontally or descending costs normal movement (1 meter per meter).
* **Losing Flight:** During the turn in which your flight effect ends, you remain aloft in your space until the end of that turn, at which point you drop to the surface below—suffering standard falling damage if you drop more than 2 meters (unless the ability or gear explicitly cushions your landing).

### Contesting Movement

Hostile combatants do not have to step aside and let an operative sprint past them. Whenever a creature's movement path enters or passes through a space occupied by a hostile combatant, that defender can spend **1 AP** to **Contest** the movement Success Test:

1. **The Contester Narrates:** The defender describes how they physically impede the runner (body-checking them in a doorway, sweeping their legs, or grabbing their harness).
2. **The GM Chooses an Attribute:** The GM calls for a relevant Simple Test, such as **Strength** to grab and hold or **Agility** to trip and cut off an angle.
3. **Eliminating Dice:** Each Hit (`8+`) on the Contest Roll removes one of the highest dice from the runner's movement Success Test pool. If no `8+` dice remain in the movement roll after the contest, the runner's advance stalls immediately and their movement ends inside the contester's space.

> #### Example: Contesting Movement
> Jax needs to sprint past a burly syndicate enforcer to reach an airlock control panel. Jax spends **1 AP** on a move action and rolls an **Agility (4)** Success Test: `[9, 7, 5, 2]`. His highest die is `9`, giving him his 4-meter base speed + 9 meters = 13 meters of movement—on a grid, **1 base space + 3 extra spaces** (`9 ÷ 4`, rounded up) for **4 spaces** total.
>
> As Jax enters the enforcer's space along his route, the GM spends **1 AP** for the enforcer (**Strength 5**) to lunge out and grab Jax's webbing. Rolling `5d10`, the enforcer gets `[10, 8, 6, 4, 1]`—two Hits (`10` and `8`), eliminating Jax's `9` and `7` and leaving `[5, 2]`. With zero `8+` dice left in his movement pool, Jax is stopped dead in the enforcer's space, locked in Close Quarters Combat short of the panel.

---

## Space, Occupancy & Creature Size

A single 4-by-4-meter grid space is wide enough for dynamic close-quarters brawling rather than locking a single combatant into rigid isolation. Up to **4 standard-sized creatures** can occupy the same space at once, and many melee strikes and Teamwork maneuvers require sharing a space with your target or allies.

### Creature Size

Larger combatants and machines consume additional occupancy inside a 4-meter space:

* **Standard:** Humanoid operatives, regular infantry, and pack predators count as **1** occupant.
* **Large:** Hulking shock-troopers, heavy vault constructs, and armored megafauna count as **2** standard creatures.
* **Huge:** Combat walkers, light vehicles, and apex behemoths count as **4** standard creatures (filling an entire 4-meter space on their own).

Truly colossal entities may span multiple spaces simultaneously, with limbs, prows, or tails counting as Large or Huge occupants across several adjacent spaces for targeting and capacity.

### Entering Full Spaces & Climbing Larger Units

When a combatant tries to move into a space that lacks enough open capacity to hold them, resolution depends on their relative size:

* **Climb a Larger Unit:** If an occupant in the space is at least **one size category larger** than you (such as a Corsair rushing a **Large** or **Huge** adversary), you may spend **1 Hit** from your movement **Success Test** to clamber directly onto it. While perched on the larger unit, you share its space without counting against room capacity and **move along with it** whenever it repositions.
* **Shove an Equal-Sized Unit:** Against an occupant of the **same size**, you must spend **1 Hit** from your movement test on a **Push Effect**, shoving them 4 meters (1 space) out of the space to clear room. Without pushing an occupant out, you cannot enter the full space.
* **Automatically Shove Smaller Units:** If you are **larger** than the occupants (such as a **Huge** combat walker striding into standard infantry), you **automatically shove** smaller creatures out of the space along your direction of travel unless they stop you by **Contesting Movement**.

**Terrain Collision:** Whenever a shoved or pushed creature cannot move into the destination space because solid terrain—such as a bulkhead, pillar, or cliff wall—blocks its path, it slams into the obstacle. If the push came from an attack, add a flat **+3 damage** per blocked 4-meter push directly to the attack's damage total (reduced by Protection once as part of the attack). If the push came from a non-damaging movement shove, the target suffers physical **damage equal to the Success Points of the movement test** (reduced by Protection as normal).

---

## Melee Combat

Close-quarters fighting in *Corsair* is fast, brutal, and decisive. Spending **1 AP** lets you make a melee attack against a hostile target in **your own space** or an **adjacent space**, resolved as a **Complex Test**:

* **Stepping into the Fray:** When you make a melee attack against a target in an adjacent space, you automatically step into their space as part of the strike, provided their space holds fewer than 4 standard occupants. If the target's space is already full, you deliver the strike across the boundary from your current space—counting yourself and all allies in your space as if you were inside the target's space for **Outnumbering**.
* **Outnumbering:** Ganging up on an isolated foe grants a decisive edge. Whenever your side outnumbers hostile occupants within a space, you and your allies gain **Upgrades** on melee attack tests equal to the difference between allied and hostile creatures there (for example, 3 Corsairs sharing a space with 1 syndicate bruiser each gain `3 - 1 =` **2 Upgrades** on melee attacks).

### Melee Attribute Pairs & Damage Types

Every melee attack pairs **two separate Physical Attributes** chosen from **Strength**, **Agility**, and **Finesse** (you cannot pair the same Physical Attribute with itself on a standard melee strike). While you are always free to narrate any physical combination that fits the fiction, melee weapons are engineered around three **Damage Types**, each tied to a **Favored Attribute Pair**:

* **Piercing (Agility + Finesse):** Swift, pinpoint thrusts into armor seams, joints, and visor gaps.
* **Slashing (Agility + Strength):** Wide, sweeping cleaves combining footwork momentum with heavy cutting power.
* **Striking (Strength + Finesse):** Controlled, bone-cracking blunt impacts driven by leverage and placement.

**Favored Pair Damage Bonus:** Whenever you attack using your weapon's **Favored Attribute Pair**, you add a bonus to your damage equal to the **lower Attribute** in that pair, stacked directly on top of your **Success Points**, any **Crit Effects**, and the weapon's flat **Damage Bonus**. Unarmed strikes work the same way with `+0` flat weapon Damage Bonus unless enhanced by Traits (such as *Striker*) or MANTLE hardware.

### Dual Wielding Melee Weapons

An operative holding a **one-handed (`1H`)** melee weapon in each hand—meeting each weapon's **Minimum Strength** score individually—combines the offensive pressure of both blades or clubs:

* **Combined Damage Bonus:** Add the flat **Damage Bonus** of both wielded `1H` weapons together on every melee attack.
* **Leading Weapon:** Declare which of your two weapons is leading the strike to set the attack's **Damage Type** (*Piercing*, *Slashing*, or *Striking*) and its corresponding **Favored Attribute Pair** (adding the lower Attribute to damage as normal when attacking with that favored pair).

---

## Ranged Combat

From compact polymer holdout pistols to magnetic-assisted anti-materiel rifles, ranged combat is governed by distance, burst control, and line of fire. Firing a ranged weapon costs **1 AP** and is resolved as a **Complex Test** pairing your character's **Finesse** with the weapon's **Accuracy** at your target's distance (**Accuracy + Finesse**):

1. **Check Range Band & Accuracy:** Measure the distance to your target to find the firearm's **Accuracy** rating at that Range Band.
2. **Action Roll:** Roll dice equal to the **higher** of your **Finesse** or the weapon's **Accuracy** (applying situational Upgrades and Downgrades). At least one Hit (`8+`) lands the shot, while extra Hits can fuel Action Effects such as **Chain** or **Upgrade**.
3. **Success Roll:** Select dice from your Action Roll pool equal to the **lower** Attribute (carrying over upgraded `d12`s first) and **roll them**. Your highest rolled die sets your base **Success Points**, plus any **Crit Effects** (`+2 SP` per Hit) and the weapon's flat **Damage Bonus**.

### Range Bands

Every firearm lists an **Accuracy Array** of four numbers (*Short / Medium / Long / Extreme*) corresponding to the four tactical Range Bands:

| Range Band | Grid Spaces | Distance | Typical Engagement Zone |
| :--- | :---: | :---: | :--- |
| **Short Range (S)** | `0–5 spaces` | `0–20 m` | Tight ship corridors, airlocks, small rooms, and point-blank breaches. |
| **Medium Range (M)** | `6–12 spaces` | `24–48 m` | Cargo bays, hangar decks, streets, and station concourses. |
| **Long Range (L)** | `13–20 spaces` | `52–80 m` | Exterior hull gantries, transit tunnels, and open plazas. |
| **Extreme Range (E)** | `20+ spaces` | `80+ m` | Canyon rims, badlands approaches, and high-perch overwatch. |

A dash (`-`) in a firearm's Accuracy array indicates the weapon's spread or projectile drop renders it unable to effectively attack targets at that Range Band. (An Accuracy of `0` can still be fired if your **Finesse** scores a Hit on the Action Roll, though `0` kept dice on the Success Roll means you would need to spend a **Gambit** die during the Success Roll to generate Success Points beyond the weapon's flat Damage Bonus.)

### Rate of Fire (RoF)

A firearm's **Rate of Fire (RoF)** measures its cyclic speed, recoil recovery, and burst volume. Mechanically, **RoF sets the strict upper limit on the combined number of Crit Effects and Chain Effects** you can activate on a single ranged attack:

* **Single-Shot Heavy Hitters (`RoF 0`):** Heavy revolvers, pump trench shotguns, battle rifles, and bolt sniper rifles rely on high flat Damage Bonuses rather than rapid bursts; they **cannot** activate RoF-based **Crit Effects** or **Chain Effects**.
* **Semi-Auto & Burst Platforms (`RoF 1–2`):** Service pistols, DMRs, combat shotguns, SMGs, and assault rifles allow **1 to 2** combined Crits or Chains per attack.
* **Automatic Suppression & Rotary (`RoF 3–4`):** Tactical SMGs, squad automatic weapons, heavy machine guns, and rotary autocannons allow up to **3 to 4** combined Crits or Chains, letting gunners either focus devastating bursts onto a hard target or sweep multiple enemies across the same Range Band.

*(Remember that when using a **Chain Effect** with a firearm, every chained secondary target must be within the **same Range Band** as the primary target.)*

### Close Quarters Combat (CQC)

Whenever you share a 4-meter space with at least one active hostile creature, you are locked in **Close Quarters Combat (CQC)**, making long guns awkward to bring to bear and turning outside gunfire into a hazard for allies:

* **Firing in CQC (`3 Downgrades`):** Making a ranged attack while an active enemy occupies your space suffers **3 Downgrades**.
* **Firing into CQC (`2 Downgrades`):** Firing from outside into a space where allies and enemies are engaged together in CQC suffers **2 Downgrades**.

### Dual Wielding Firearms

An operative holding a **one-handed (`1H`)** sidearm in each hand can unleash a hail of close-range fire at the cost of sight alignment:

* **Combined Firepower:** Add both the flat **Damage Bonus** and the **Rate of Fire (RoF)** of the two `1H` firearms together for the attack.
* **Worse Accuracy:** Resolve the attack test using the **lower (worse) Accuracy** rating between the two wielded sidearms at your target's Range Band.

---

## Area Attacks & Explosives

Explosive ordnance, chemical dispersal canisters, Boss shockwaves, and wide-arc MANTLE abilities hit whole spaces rather than single combatants.

* **Targeting & Shared Roll (`1 AP`):** Hand-thrown grenades target any space within **Short Range (`0–5 spaces`)**, while dedicated shoulder or tube launchers extend delivery out to **Medium**, **Long**, or **Extreme Range**. Instead of rolling a Complex Test, an Area Attack resolves with a **single shared Success Test**—rolling a pure **Ordnance (X)** dice pool for explosives (without pairing a character Attribute) or the specified MANTLE/NPC Attribute—applied against every creature inside the blast radius or target spaces.
* **Blast & Crit Scaling:** Extra Hits (`8+`) rolled on an Area Attack's Success Test can be sacrificed for **Crit Effects** (`+2` damage per Hit by default). High-explosive munitions with the **Blast (X)** property replace that bonus, adding **`+X` damage per Hit spent** instead of `+2`.
* **Contesting Area Attacks:** Every creature caught in the affected area may individually spend **1 AP** to **Contest** the roll (such as rolling **Agility** to dive behind a bulkhead or **Strength** to brace against a concussive blast). Your Contest Hits eliminate the highest dice from **your own personal copy** of the attacker's roll rather than removing dice for everyone else. If your Contest eliminates every `8+` die from your personal copy, you take **0 damage** and ignore any secondary rider (such as a Push or Stun); otherwise, you take damage from the highest remaining die on your copy, and only un-eliminated Hits on your copy can fuel **Crit** or **Blast** bonuses against you.
* **Source Interception:** Dedicated area-defense hardware that intercepts a projectile mid-flight—such as an **APS Beacon** rolling its free **Intercept** reaction—is the sole exception: its Contest Hits remove dice from the **shared pool for everyone** in the blast zone, destroying the munition outright if all `8+` dice are eliminated.

---

## Cover, Protection & Battlefield Triage

Surviving a firefight in the Sphere means putting solid steel between yourself and incoming slugs, managing your armor layers, and getting downed crewmates back on their boots before a wound turns fatal.

### Cover & Destroying Cover

Crates, structural pillars, engine blocks, and bulkhead corners provide **Cover** to combatants occupying their space. Cover grants a flat bonus to **Protection** that stacks directly with worn armor and held shields, applying **only against attacks originating from outside the defender's space**:

* **Light Cover (`+1 Protection`):** Partial barriers such as thin pipes, light barrels, or console desks (`12 HP`, Innate Protection `4`).
* **Medium Cover (`+2 Protection`):** Solid barriers such as heavy freight crates, industrial machinery, or thick railings (`24 HP`, Innate Protection `8`).
* **Heavy Cover (`+3 Protection`):** Fortified bunker walls, structural hull ribs, or armored blast shields (`36 HP`, Innate Protection `12`).

**Destroying Cover:** Cover can be chewed apart by concentrated fire. Directly targeting cover resolves as a **Success Test** rather than a Complex Test, subtracting the cover's **Innate Protection** (`4`, `8`, or `12`). For every **12 damage** the cover suffers, its Protection bonus drops by **1** until demolished. Specialized breaching charges, demolition explosives, and anti-materiel weapons completely ignore cover's Innate Protection.

### Protection Stacking & Marking Damage

Whenever an attack lands, combine your worn **Armor Protection**, held **Shield bonus**, and applicable **Cover bonus** (plus any situational armor property such as **Blast-Dampened** `+2` against Area Attacks) into a single flat **Protection** total and subtract it from the incoming physical damage:

* **Non-Player Characters:** Standard, Elite, and Boss adversaries subtract their Protection and deduct remaining damage directly from their flat **Health (HP)** pool, dropping at `0 HP`.
* **Player Characters:** Operatives mark remaining physical damage onto their three sequential **Physical Condition Tracks** (`4 + Endurance` segments each, detailed in Chapter 2). Filling a Track with **Light Wounds** marks one Physical Attribute as **Impaired** (`1 Downgrade`); overflow damage on a filled Track converts Light Wounds into **Aggravated Wounds**, and filling a Track entirely with Aggravated Wounds leaves that Attribute **Crippled** (`2 Downgrades`).

### Downed Operatives & Mid-Fight Triage

If all three of an operative's Physical Condition Tracks fill with any mix of Light and Aggravated Wounds, they collapse **Unconscious** and cannot act. If every segment across all three Physical Tracks fills completely with **Aggravated Wounds**, the operative **Dies**.

In the middle of Moment-to-Moment combat, an ally in the same or an adjacent space can get a fallen comrade back into the fight by spending **1 AP** on battlefield triage—such as applying a **Field Medi-Kit** or **Trauma Rig** (**Medicine + Knowledge** Success Test) or activating restorative MANTLE abilities (like a Hazard's *Bio-Gel*, a Weaver's *Heal*, a Conduit's *Restoration* package, or a Pilot's *First Aid* and *Trauma Protocol*). Clearing even **1 segment** from a downed operative's Physical Condition immediately restores consciousness so they can act again on their turn.

---

## Perilous Terrain

Not every threat on a battlefield is holding a rifle. Ruptured fuel lines, exposed high-voltage junctions, venting steam manifolds, spilled industrial acids, unshielded reactor leaks, and choking chemical clouds can turn a routine breach into a lethal puzzle. Alongside **Difficult Terrain** and **Cover**, the Game Master can mark specific 4-meter spaces on the battle map as **Perilous Terrain**—active environmental zones that punish careless footing and reward clever positioning, **Push Effects**, and tactical countermeasures.

Every **Perilous Terrain** space is defined by two traits: its **Trigger** (when it affects creatures in the space) and its **Effect** (what happens when it triggers).

### Trigger Types: Contact vs. Exposure

Because *Corsair* alternates between **Player Turns** and **GM Turns** within a single combat round, Perilous Terrain uses two distinct trigger timings so that lingering in a dangerous space is genuinely risky without double-triggering multiple times in the same round:

* **Contact Terrain (Enter or Start):** Immediate physical dangers such as open fuel fires, live electrical arcs, pressurized steam jets, corrosive puddles, or tangled razor wire. A Contact space triggers **immediately whenever a creature enters the space** (whether voluntarily or forced inside by a **Push Effect** or shove), and also triggers **once per Round at the start of that creature's side's Turn** if the creature is already inside the space.
* **Exposure Terrain (Start Only):** Accumulating environmental threats such as radiation pockets, toxic gas clouds, cryo-leaks, strobing floodlights, or low-oxygen vents. Creatures can safely sprint *through* an Exposure space during a movement action without triggering it. However, if a creature is inside the space **at the start of its side's Turn**, the Exposure terrain triggers (**once per Round** per creature). Ending your turn inside an Exposure space—or getting shoved into one during the opposing side's turn—means you will absorb its effect the moment control passes back to your side.

*(A creature can only suffer a given space's start-of-turn trigger once per Round, regardless of how many Player Turns or GM Turns occur during that Round. Entering a **Contact** space multiple times in a single round—such as getting knocked back in—triggers it each time you enter.)*

### Perilous Terrain Effects

Perilous Terrain is not limited to raw damage. A single space can inflict physical harm, disrupt vision and aim, lock down movement or electronics, or shove combatants across the deck. When placing Perilous Terrain on a map, the Game Master assigns one (or a combination) of the following Effects:

* **Damaging (Rating 3–6):** The terrain rolls a pure **Success Test** using its **Rating** (typically **3** for minor burns or shocks, **4–5** for serious industrial fires or acid baths, and **6** for extreme lethal zones), following the same resolution as an **Ordnance** Area Attack. Extra **Hits** (`8+`) can be spent on **Crit Effects** (`+2` damage per Hit) for severe or unstable terrain. Affected creatures may spend **1 AP** to **Contest** their own personal copy of the roll (for example, rolling **Agility** to leap clear of an electrical arc or **Strength** to brace against a steam blast); eliminating all `8+` dice avoids the damage completely. Physical, thermal, and electrical damage is reduced by **Protection** as normal, while **Unmitigated** dangers—such as hard radiation, inhaled toxins, or vacuum exposure—bypass standard armor Protection unless the creature wears sealed environmental gear.
* **Downgrading (1–3 Downgrades):** Dense smoke, blinding steam, slick hydraulic oil, or disorienting strobe flares impose **1 to 3 Downgrades** on specific tests—such as ranged attacks, **Agility** movement rolls, or vision-based **Instinct** tests—while the creature occupies the space (or until the end of the current turn if triggered on Contact).
* **Blocking (Sustained Blocker 1–2):** Sticky fire-suppressant foam, tangled cables, intense electromagnetic interference, or thick particulate static acts as a **Sustained Blocker** (`1` or `2` set-aside Hits) against a designated action type—such as moving out of the space, firing guided or electronic gear, or maintaining a comm link. Because the terrain itself sustains the effect, the set-aside Hits reset for each affected action until the creature leaves the space or clears the terrain.
* **Displacing (Rating 3–6):** Venting airlocks, high-pressure water mains, or heavy exhaust fans roll a **Rating (3–6) Success Test** (Contestable for **1 AP**, typically with **Strength** or **Agility**). For each surviving **Hit** (`8+`), the creature is pushed **4 meters (1 space)** in the terrain's fixed direction. If solid terrain blocks the push, the creature slams into the obstacle and suffers physical damage equal to the test's **Success Points** (reduced by Protection as normal), just like a non-attack movement shove.
* **Stressing (Rating 3–6):** Deafening hull-breach klaxons, claustrophobic collapsing ceilings, or nerve-jangling industrial resonance roll a **Rating (3–6) Success Test** (Contestable for **1 AP** with **Willpower** or **Instinct**), inflicting **Light Stress** equal to the highest remaining die on the creature's **Mental Condition Tracks** (bypassing physical Protection).

### Reference: Sample Perilous Terrain

| Terrain Example | Trigger | Effect & Rating | Countermeasure / Notes |
| :--- | :---: | :--- | :--- |
| **Burning Fuel Slick** | Contact | Damaging (`Rating 4`), physical thermal | Reduced by Protection; extinguished by foam or venting atmosphere. |
| **Exposed Power Junction** | Contact | Damaging (`Rating 5`) + `1 Downgrade` to electronics | Reduced by Protection; disabled at breaker panel (`1 AP`, **Knowledge**). |
| **Pressurized Steam Vent** | Contact | Damaging (`Rating 4`) + `2 Downgrades` (vision) | Shut off via manifold valve (`1 AP`, **Strength** or **Finesse**). |
| **Toxic Coolant Leak** | Exposure | Damaging (`Rating 4`, Unmitigated) | Bypassed by `Environmental Immunity` (**Vacuum / Thermal Hazard Suit**). |
| **Magnetic Coil Discharge** | Exposure | Sustained Blocker (`1 Hit` vs firearms & comms) | Affects electronic sights and links; purely mechanical gear ignores it. |
| **Venting Cargo Airlock** | Exposure | Displacing (`Rating 5`, toward outer hatch) | Magnetic boots or tethers grant **+2 Upgrades** on Contest rolls. |

### Countermeasures & Clearing Terrain

Perilous Terrain is meant to be interacted with, not just endured. Operatives can turn the environment to their advantage or neutralize it outright:

* **Protective Gear:** Equipment with matching defensive properties bypasses relevant terrain automatically. For example, a **Vacuum / Thermal Hazard Suit** (`Environmental Immunity`) renders its wearer immune to extreme heat, cold, atmospheric toxins, and vacuum tiles.
* **Disabling & Clearing (`1 AP`):** A character in an adjacent or matching space who has a sensible narrative method—turning a shutoff wheel, flipping a breaker, welding a ruptured pipe, or tossing a fire-suppression canister—can spend **1 AP** to make a **Simple Test** (typically **Knowledge**, **Finesse**, or **Strength**). A single Hit shuts down or clears the Perilous Terrain in that space (or reduces its Rating/Blocker strength on larger multi-space zones at the GM's discretion).
* **Weaponizing the Map:** Shoving or pushing a hostile combatant into a **Contact** space triggers its effect immediately—making **Push Effects**, melee shoves, and choke-point positioning devastating tools in cramped ship corridors and industrial bays.

> #### Example: Navigating Perilous Terrain
> During a warrant raid inside a **Port Zenith** refinery bay, the GM marks two adjacent spaces near a ruptured manifold: a **Burning Fuel Slick** (**Contact**, Damaging `Rating 4`) and a drifting **Toxic Coolant Cloud** (**Exposure**, Damaging `Rating 4`, Unmitigated).
>
> **Tessa** needs to reach the manifold shutoff valve on the far side of the **Toxic Coolant Cloud**. She spends **1 AP** to move (`Agility 4`), sprinting straight through the Exposure space and ending her move in the clear space beside the valve. Because **Exposure** terrain only triggers if you are still inside it at the start of your side's Turn, Tessa passes through safely with no roll.
>
> Meanwhile, **Jax** is locked in melee with an **Iron Fang** bruiser right next to the **Burning Fuel Slick**. Jax hits with his **Boarding Axe** and spends `1 Hit` from his Success Roll on a **Push Effect**, driving the bruiser `4 meters` into the burning fuel. Because the slick is **Contact** terrain, it triggers immediately: the GM rolls `Rating 4` (`4d10`), getting `[9, 6, 4, 2]`. The bruiser has already spent all his AP this round and cannot **Contest**, taking `9` thermal damage (reduced by his `Protection 2` to `7` net damage). If the bruiser is still standing in the flames when the next GM Turn begins in the following round, the fire will trigger again.

---

## Combat Walkthrough: The Dockside Warrant Breach

To see how movement, range bands, favored melee pairs, squad volleys, ordnance blasts, and CQC penalties lock together in live play, follow this breach inside Bay 14 of **Port Zenith**, where **Jax**, **Tessa**, and **Silas** execute an ICC seizure warrant against an **Iron Fang** smuggling crew loading illegal coilgun parts.

### The Combatants

* **The Corsairs (3 AP each per round, acting first):**
  * **Jax (Frontline Breacher):** Strength 4, Agility 3, Finesse 4. Wears an **Armored Jacket** (`Protection 3`) and carries a **Riot Shield** (`+2 Protection`, total **Protection 5**), a **Boarding Axe** (*Slashing: Agility + Strength*, `+2 Dmg Bonus`), and a **Heavy Revolver** (`Acc 3/2/1/-`, `RoF 0`, `+2 Dmg Bonus`).
  * **Tessa (Assault Support):** Agility 4, Finesse 4, Instinct 3. Wears **Light Combat Armor** (`Protection 4`) behind a low loader (**Light Cover `+1`**, total **Protection 5**), armed with an **Assault Carbine** (`Acc 3/3/2/1`, `RoF 2`, `+2 Dmg Bonus`), a **Tactical Grenade Rig**, and a **Grenade Launcher Rig** (*Delivery: Medium Range*).
  * **Silas (Overwatch Marksman):** Finesse 5, Instinct 4, Agility 3. Positioned on an elevated catwalk `14 spaces (56m — Long Range)` back with a **Designated Marksman Rifle (DMR)** (`Acc 1/3/5/3`, `RoF 1`, `+4 Dmg Bonus`).
* **The Smugglers (GM):**
  * **Underworld Bruiser (Elite, Tier 2):** `Phys 3 | Ment 3`, `20 HP`, `3 AP`, `Protection 2`, armed with a **Trench Shotgun** (`Acc 4/2/-/-`, `DMG +1`) and **Boarding Axe** (`Melee DMG +2`), standing `3 spaces (12m — Short Range)` ahead of Jax behind cargo crates (**Medium Cover `+2`**).
  * **Underworld Enforcer Squad (3 Standard Tier 2 Members sharing 1 space):** `Phys 3 | Ment 3`, `12 HP` each, `3 AP` each, `Protection 1`, `Compact SMGs` (`Acc 4/3/1/-`, `DMG +1`), hunkered behind freight containers (**Medium Cover `+2`**, total **Protection 3** vs outside fire) `7 spaces (28m — Medium Range)` from Tessa.

---

### Round 1 — Player Turn 1 (2 AP Spent: Closing & Melee Cleave)

* **Jax (1 AP — Move):** Jax sprints out to pin the Bruiser before he can flank Tessa. Rolling an **Agility (3)** Movement Success Test (`3d10`), Jax gets `[9, 6, 3]`. His highest die is `9`, granting `4m base + 9m = 13 meters`—on the 4m grid, **1 base space + 3 extra spaces** (`9 ÷ 4`, rounded up) = **4 spaces** available. Jax advances `2 spaces (8m)` to the space adjacent to the Bruiser. *(Jax: 2 AP remaining)*
* **Jax (1 AP — Melee Attack):** Jax swings his **Boarding Axe** using its favored Slashing pair (**Agility 3 + Strength 4**), automatically stepping into the Bruiser's space (entering **CQC** and bypassing the Bruiser's Medium Cover, which only blocks attacks from *outside* the space).
  * **Action Roll:** Rolling higher Attribute **Strength 4** (`4d10`), Jax gets `[9, 8, 5, 3]`—two Hits!
  * **Bruiser (Reaction — 1 AP Parry Contest):** The Bruiser spends `1 AP` to parry with **Phys 3** (`3d10`), rolling `[8, 5, 2]`. One Hit (`8`) removes Jax's `9`, leaving `[8, 5, 3]`. One Hit still stands—Jax's axe breaks past the guard! *(Bruiser: 2 AP remaining)*
  * **Success Roll:** Jax keeps `3` dice from his Action Roll pool (lower Attribute **Agility 3**) and rolls `[8, 6, 4]`, scoring **8 Success Points**.
  * **Damage:** `8 SP` + `3` (Favored Pair bonus: lower Attribute Agility 3) + `2` (Boarding Axe Dmg Bonus) = **13 damage**. The Bruiser's **Protection 2** reduces this to **11 net damage**, dropping him to `9/20 HP`! *(Jax: 1 AP remaining)*

*Having spent 2 AP (Jax 2), control swaps to the GM.*

---

### Round 1 — GM Turn 1 (3 AP Squad Action: Coordinated SMG Volley)

* **Enforcer Squad (1 AP × 3 members = 3 AP total):** Seeing Jax tied up, all three Enforcers fire a **Teamwork Volley** at Tessa from Medium Range (`7 spaces`, where their SMGs have `Acc 3`, rolling `3d10` each):
  * **Enforcer A** rolls `[9, 8, 2]` (two Hits); **Enforcer B** rolls `[6, 5, 3]` (zero Hits); **Enforcer C** rolls `[8, 4, 1]` (one Hit).
  * **Teamwork Swap:** Enforcer A swaps their extra `8` to Enforcer B for `6`, giving all three shooters a Hit (`[9, 6, 2]`, `[8, 5, 3]`, `[8, 4, 1]`).
  * **Tessa (Reaction — 1 AP Evasion Contest):** Benefiting from **Defender's Advantage**, Tessa rolls **Agility 4** (`4d10`) *after* their swap: `[10, 8, 6, 3]`—two Hits! She targets Enforcer A's `9` and Enforcer B's `8`, knocking *both* shooters down to zero `8+` dice so neither can advance to a Success Roll! *(Tessa: 2 AP remaining)*
  * **Enforcer C Success Roll:** Only Enforcer C keeps and rolls `3d10`, getting `[7, 5, 2]` for `7 SP + 1 DMG Bonus =` **8 damage**. Tessa's **Protection 5** (`4` Armor + `1` Light Cover) absorbs 5, leaving her with just **3 Light Wounds** on Physical Track I.

*Because the 3-member squad spent 3 AP collectively (exceeding the 2-AP turn threshold), the GM Turn ends immediately and control returns to the players.*

---

### Round 1 — Player Turn 2 (2 AP Spent: Frag Launch & Marksman Kill)

* **Tessa (1 AP — Area Attack Ordnance):** Loading a **Frag Munition** (`Ordnance 4, Blast 3, 8m Radius`) into her **Grenade Launcher Rig** (*Delivery: Medium Range*), Tessa fires directly into the Enforcer Squad's container nest `7 spaces` away. She rolls a single shared **Ordnance (4) Success Test** (`4d10`): `[10, 9, 8, 4]`—three Hits!
  * **Individual AoE Contests (`1 AP` each):** All three Enforcers spend `1 AP` to dive for cover (`3d10` **Phys 3**) against *their own personal copy* of `[10, 9, 8, 4]`:
    * **Enforcer A** rolls `[9, 8, 8]`—three Hits! All three `8+` dice are wiped from A's copy, so Enforcer A dives behind a steel bulkhead for **0 damage**.
    * **Enforcer B** rolls `[8, 4, 2]`—one Hit, removing `10` from B's copy and leaving `[9, 8, 4]`. Highest die `9` + one **Blast 3** Hit (`+3`) = `12 damage`; minus **Protection 3** (`1` Armor + `2` Medium Cover) = **9 net damage** (`3/12 HP` left).
    * **Enforcer C** rolls `[6, 5, 1]`—zero Hits! Highest die `10` + two **Blast 3** Hits (`+6`) = `16 damage`; minus **Protection 3** = **13 net damage**, dropping Enforcer C (`0/12 HP`) outright! *(Tessa: 1 AP remaining)*
* **Silas (1 AP — Ranged Attack):** From `14 spaces` (**Long Range**), Silas lines up his **DMR** (`Acc 5` at Long Range, `RoF 1`, `+4 Dmg Bonus`) on the staggered **Enforcer B** (`3/12 HP`).
  * **Action Roll:** Pairing **Finesse 5 + Accuracy 5** (`5d10`), Silas rolls `[9, 8, 6, 5, 2]`—two Hits! He spends his extra `8` Hit on an **Upgrade Effect**, stepping one kept die up to a `d12`.
  * **Success Roll:** Keeping all `5` dice (`1d12 + 4d10`), Silas rolls `[11]` on the `d12` and `[8, 6, 4, 3]` on the `d10`s. Highest die `11` + one **Crit Effect** (`+2 SP`, hitting the DMR's `RoF 1` cap) + `+4` DMR Bonus = **17 damage** (`14 net damage` after Protection 3), taking Enforcer B out cleanly! With only **1 surviving member** left, the Enforcer Squad immediately **disbands**. *(Silas: 2 AP remaining)*

*Having spent 2 AP (Tessa 1, Silas 1), control passes to the GM.*

---

### Round 1 — GM Turn 2 (2 AP Spent: Point-Blank CQC Desperation)

* **Underworld Bruiser (1 AP — Melee Strike):** Trapped in **CQC** with Jax at `9/20 HP`, the Bruiser swings back (`3d10`), rolling `[8, 6, 4]`—one Hit.
* **Jax (Reaction — 1 AP Parry Contest):** Jax spends his last `1 AP` to block with **Strength 4** (`4d10`): `[9, 5, 4, 2]`, knocking out the Bruiser's `8` on his Riot Shield! *(Jax: 0 AP remaining)*
* **Underworld Bruiser (1 AP — Firing in CQC):** Out of melee openings, the Bruiser tries to hip-fire his **Trench Shotgun** (`Acc 4` at Short Range) point-blank while still in **CQC**—incurring **3 Downgrades** (`1d10 + 3d8`)! He rolls `[6]` on the `d10` and `[7, 5, 3]` on the `d8`s: zero Hits as Jax's shield knocks the muzzle skyward.

With two smugglers down, Silas covering the deck from high overwatch, and Tessa still holding 1 AP with her carbine leveled, the battered Bruiser and the lone surviving Enforcer drop their weapons onto the deck plates and surrender to the warrant.

---

## Summary: Tactical Combat Reference

| Combat Action / State | Cost / Modifier | Resolution & Key Rules |
| --- | --- | --- |
| **Move** | `1 AP` (Success Test) | `Base Speed (4m / 1 space) + Success Points` (`ceil(SP / 4)` extra spaces on 4m grid). |
| **Difficult Terrain / Climb** | `2m` per `1m` (`2 spaces`) | Applies to rubble, mud, barriers, and `2m` vertical layer climbs. Falling `>2m` deals `3 × m` unmitigated dmg. |
| **Space Occupancy** | Max `4` standard / space | **Large** = `2`; **Huge** = `4`. Spend `1 Hit` on move to climb larger unit or shove equal-sized unit (`+3` dmg if blocked on attack). |
| **Melee Attack** | `1 AP` (Complex Test) | Two separate Physical Attributes vs same/adjacent space. **Outnumbering** grants `Allies − Enemies` **Upgrades**. |
| **Favored Melee Pair** | `+Lower Attribute` Dmg | **Piercing:** `AGI + FIN` · **Slashing:** `AGI + STR` · **Striking:** `STR + FIN`. Dual `1H` adds both flat Dmg Bonuses. |
| **Ranged Attack** | `1 AP` (Complex Test) | **Accuracy + Finesse** at target Range Band (**S:** `0–5` · **M:** `6–12` · **L:** `13–20` · **E:** `20+` spaces). |
| **Rate of Fire (RoF)** | Caps `Crit + Chain` | Combined Crits + Chains cannot exceed **RoF** (`RoF 0` = none). Dual `1H` adds Dmg & RoF, uses worse Accuracy. |
| **Close Quarters (CQC)** | `3` or `2 Downgrades` | Enemy in your space = CQC. **Firing in CQC:** `3 Downgrades`. **Firing into CQC:** `2 Downgrades`. |
| **Area Attack / Ordnance** | `1 AP` (Success Test) | Shared roll vs all in zone (**Blast X** = `+X` dmg/Hit). Targets Contest vs **personal copy**; **APS** contests shared pool. |
| **Cover & Protection** | `+1 / +2 / +3` Prot | Light (`12 HP`), Med (`24 HP`), Heavy (`36 HP`) vs outside fire; stacks with Armor + Shield. Triage (`1 AP`) revives unconscious PCs. |
| **Perilous Terrain** | Contact or Exposure | **Contact:** triggers on entry + once/round at side's Turn start. **Exposure:** start of side's Turn only (safe to sprint through). Rolled `Rating 3–6` Success Test (Contestable `1 AP`), Downgrades (`1–3`), or Sustained Blocker (`1–2`). |
