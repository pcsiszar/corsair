# Chapter 6: Starships & Space Combat

Out in the Sphere, your ship is more than a ride—it is your home, your life support, and your mobile precinct house. Corsairs do not command massive fleet battleships with crews of hundreds; they fly compact, hard-burning craft—nimble skiffs, living-deck cutters, and armored corvettes small enough for a handful of operatives to run on their own and tough enough to drop straight out of orbit onto a muddy colony pad.

Spaceflight and void combat in *Corsair* follow grounded physics. There is no artificial gravity, no faster-than-light travel, and no energy shields. Every hard burn drains your fuel and pins the crew into their crash couches, and any shot that gets past your defenses punches straight into the hull.

---

## Anatomy of a Starship

Every Corsair starship is defined by core statistics that determine how much punishment it can take, how it handles in vacuum and atmosphere, what gear it carries, and how its crew mans the bridge.

### 1. Hull Size Classes

Corsair vessels are compact, crew-scale ships built to operate across the seam between deep space and planetary surfaces. True capital warships—Flotilla cruisers, fleet carriers, and orbital battleships—sit far above this scale and are never issued to Corsair cells. Player-scale hulls fall into three size tiers:

* **Small Craft (~18–28m):** Cramped salvage skiffs, stealth scouts, and fast interceptors. Agile in a dogfight and small enough to set down on tight rooftops, narrow canyon ledges, or forest clearings.
* **Medium Craft (~30–48m):** Multi-role cutters, patrol boats, and pursuit craft with a shared living deck, bunks, galley, and cargo ramp—the classic home-away-from-home for an independent Corsair cell.
* **Large Craft (~50–75m):** Heavy gunboats and armored corvettes. Multi-deck vessels packing serious armor and heavy keel mounts—the largest starships a 4-to-6-person crew can fly and land on their own without needing a naval crew.

### 2. Hull Rating & Condition Tracks

```
+-------------------------------------------------------------------------------+
|                       PRIMARY HULL INTEGRITY TRACK                            |
|                                                                               |
|  [Track 1: 10 Wounds] -> [Track 2: 10 Wounds] -> [Track 3: 10] -> [Track 4: 10] |
|    (Impaired Attr.)        (Impaired Attr.)       (Impaired Attr.)   (Shutdown) |
+-------------------------------------------------------------------------------+
```

A ship's **Hull Rating** measures the structural toughness of its frame and outer plating. Because spacecraft have no energy shields, any projectile, missile, or laser beam that gets past your defenses strikes the hull directly.

A ship's Hull Condition is divided into **4 sequential Tracks**, each containing a number of segments equal to the ship's **Hull Rating** (always an even number):

* **Small Craft:** 4 tracks of 6 to 10 segments each.
* **Medium Craft:** 4 tracks of 10 to 12 segments each.
* **Large Craft (Corvettes & Gunboats):** 4 tracks of 12 to 16 segments each.

Hull Condition Tracks take **Light Wounds** and **Aggravated Wounds** using the same rules as personal Condition Tracks. Whenever the ship takes damage after subtracting Armor, mark segments starting on Track 1. If a single hit overflows the remaining open segments of a Track, the overflow converts Light Wounds on that filled Track into **Aggravated Wounds** (warped spars, cracked pressure seals, and gutted structural ribs). Once a Track is full, further hits move into the next Track in sequence.

Filling a Hull Track degrades the ship's performance until that Track is repaired:

* **Impaired Ship Attribute (Light Wounds):** Whenever an individual Hull Track becomes completely filled, choose and mark one of the ship's operating Attributes (**Acceleration**, **Maneuverability**, or **Systems**). That Attribute becomes **Impaired**, imposing **1 Downgrade** on all tests using it.
* **Crippled Ship Attribute (Aggravated Wounds):** If an individual Hull Track becomes completely filled with **Aggravated Wounds**, the marked Ship Attribute becomes **Crippled**, imposing **2 Downgrades** instead.
* **System Shutdown:** When all of a ship's Hull Tracks are completely filled with any combination of Light or Aggravated Wounds, main power cuts out. Engines and weapons go dead, leaving the ship drifting helplessly on its last course until at least one segment is repaired.
* **Catastrophic Rupture:** If every segment across all of a ship's Hull Tracks is filled entirely with **Aggravated Wounds**, reactor containment fails and the vessel is destroyed.

### 3. Armor (Protection)

**Armor** represents layered ceramic-titanium plating and micrometeorite shielding bolted over vital compartments. Armor acts as the ship's flat **Protection Rating**: each point of Armor reduces incoming weapon damage by **1 point per hit** before any Wounds are marked on the Hull Condition Tracks.

### 4. Engines (Acceleration & Maneuverability)

A starship's flight performance is split between two ratings:

* **Acceleration:** Raw main-drive power and straight-line speed, used for crossing open space, pulling away from pursuers, and climbing out of heavy planetary gravity wells.
* **Maneuverability:** Attitude thrusters, reaction wheels, and handling agility, used for close-quarters dogfighting, tight docking approaches, and threading rough terrain during landings.

### 5. Systems

The **Systems** attribute measures the quality of the ship's onboard computers, radar and optical sensors, electronic countermeasures, and automated hull-crawler drones. A ship's **Sensor Range** in open space equals **2 kilometers per point of Systems** (for example, Systems 3 gives a 6 km Sensor Range).

### 6. Hardpoints, Internal Modules & Supply Hold

External **Hardpoints** (`Small`, `Medium`, or `Large`) carry the ship's weapons, while **Internal Module Slots** hold interior upgrades like crash couches, medbays, and targeting computers. Hull size also sets the ship's maximum **Supply** capacity for fuel and life support:

* **Small Craft:** 4 Module Slots • Maximum **10 Supplies**
* **Medium Craft:** 8 Module Slots • Maximum **20 Supplies**
* **Large Craft:** 12 Module Slots • Maximum **30 Supplies**

### 7. Bridge Seats (Pilot, Gunner, Engineer)

Every starship bridge or cockpit is built around **4 to 6 crash-strapped command seats** wired directly into the flight sticks, targeting sights, and reactor relays. Any character—regardless of their personal Class—can man any station on the bridge:

* **Pilot Seat:** Controls main engines and attitude thrusters, handling flight maneuvers, docking, landings, and evasive flying.
* **Gunner Seat:** Runs weapon turrets, missile locks, and rapid-fire point-defense cannons.
* **Engineer Seat:** Manages reactor power routing, electronic radar jamming, and automated repair crawlers.

Many ships mount extra Gunner or Engineer seats (such as `Engineer (x2)` or `Gunner (x2)`), letting multiple crew members work weapons, sensors, and damage control at the same time.

---

## Dual-Scale Space Combat

When a pursuit or interdiction turns violent in the void, space combat plays out across two connected scales. When ships are closing distance across open space, combat is tracked on the **Macro-Grid**, where crews plan their flight paths, lock onto targets, and trade long-range fire. Once rival ships close to knife-fighting range, the action shifts into **Dogfight Mode**, tracking the scramble for position on a 1-to-10 scale as Pilots fight for a clean firing angle.

---

## The Macro-Grid & Vacuum Movement

On the Macro-Grid, space is mapped using a hex grid where each hex represents **1 kilometer** across. Ships move across this grid using their **Acceleration** rating.

To move on the Macro-Grid, the Pilot makes a **Success Test** using the ship's **Acceleration**. The ship moves **500 meters for every Success Point** scored—equal to **1 hex space for every 2 Success Points**, rounded down. For example, rolling 5 Success Points moves a ship 2 hexes (2 km), while rolling 8 Success Points moves it 4 hexes (4 km).

### Momentum & Turning Radius

Because there is no air resistance in a vacuum, ships carry their momentum and cannot stop on a dime or instantly flip direction. A ship **cannot move directly back into the hex it just left** during the same movement action.

To reverse course and re-enter a hex it recently left, a ship must first travel through at least **two other adjacent hexes**, firing its thrusters through a wide turn to swing its nose around. Positioning, approach angles, and intercept paths require planning ahead.

### G-Strain

A ship's titanium frame can shrug off violent burns that the flesh-and-blood crew strapped inside cannot. Pushing the engines too hard slams everyone aboard into their harnesses under crushing G-forces, draining blood from the brain and bruising ribs.

Whenever a Pilot spends **more than 6 Success Points** on movement in a single turn, every crew member aboard suffers **G-Strain** for each additional Success Point spent beyond 6:

* **1 Light Wound** from bruised ribs, burst capillaries, and harness strain.
* **1 Light Stress** from tunnel vision, disorientation, and physical shock.

Damage from G-Strain comes from inertia inside your own body and **cannot be reduced by personal Armor or ship Armor**. Pilots who push their drives past safe limits risk knocking out their own bridge crew before firing a shot.

---

## Entering the Dogfight (The Dogfight Scale)

Whenever two or more opposing ships enter the **same 1 km hex** on the Macro-Grid, hex movement pauses for those vessels. The fight shifts into **Dogfight Mode**, tracking close-quarters maneuvering and firing angles on the **Dogfight Scale from 1 to 10**.

The Dogfight Scale is tracked separately for each pair of opposing ships in the hex, always read from the **players' perspective**:

```
[ 1 — 2 — 3 ] ---------> [ 4 — 5 — 6 — 7 ] ---------> [ 8 — 9 — 10 ]
 Disadvantage                  Neutral                    Advantage
(Enemy on your Tail)       (Crossing Passes)        (You are on their Tail)
```

### Dogfight Zones

Each zone on the Dogfight Scale reflects how the two ships are lined up at close range:

* **Disadvantage (Positions 1–3):** The enemy is on your tail, matching your turns and lining up their forward guns and missile pods straight into your vulnerable main engines.
* **Neutral (Positions 4–7):** Crossing passes and broadsides. Both ships whip around on attitude thrusters, trading turreted laser fire, flak bursts, and autocannon sweeps across passing arcs.
* **Advantage (Positions 8–10):** You have the enemy's tail, holding your nose guns on their exposed drive cones while staying out of the firing arc of their fixed forward mounts.

### Dogfight Maneuver Rules

On their turn, a Pilot can fight for better position with a **Combat Maneuver** by making a Complex Test using **Maneuverability + Instinct**:
1. **Action Roll:** Roll d10s equal to the higher Attribute. If at least one die shows `8+` (a Hit), the maneuver succeeds.
2. **Success Roll:** Select dice from your Action Roll pool equal to the lower Attribute (carrying over upgraded dice first) and roll them. The highest single die rolled gives your **Success Points**.
3. **Scale Shift:** Move the Dogfight Scale up or down by **1 position for every Success Point spent**.

Just like on the Macro-Grid, spending **more than 6 Success Points** on dogfight maneuvering in a single turn inflicts **G-Strain** on the crew for every extra Success Point spent beyond 6.

* **Interception Advantage:** Actively closing into an enemy's space gives you the drop on them. A ship that initiates a dogfight by moving into an occupied hex starts at **Position 6 (Attacker Edge)**, while the ship already in that hex starts at **Position 5 (Defender Neutral)**.
* **Breakaway Burns:** A ship pinned on the defensive cannot simply fly away. A Pilot at Disadvantage (Positions 1–3) must push the Dogfight Scale back to **Position 4 or higher** before leaving the hex. Make a Success Test using **Acceleration**, spending Success Points first to climb back to Position 4, and spending any leftover Success Points to move onto the Macro-Grid (`1 hex per 2 Success Points`, rounded down).
* **Contesting Breakaways & Maneuvers:** An opposing Pilot in the same hex can spend **1 AP** to contest these moves, rolling a Simple Test with **Acceleration** against a Breakaway Burn or **Maneuverability** against a Combat Maneuver. Each Hit (`8+`) removes one of the highest dice from the active roll; if no `8+` dice remain, a Breakaway scores **0 Success Points** and a Combat Maneuver fails to shift the scale.

---

## Bridge Seat Actions in Combat

While any crew member at an auxiliary console can trigger basic flight or weapon controls in a pinch, strapping into a **dedicated Bridge Seat** unlocks automatic bonuses and specialized combat actions. During combat, a crew member can spend **1 AP** to unstrap, pull themselves along zero-G handholds, and strap into an empty station.

### Basic Ship Actions (Any Console)

Any crew member at a working bridge terminal can spend **1 AP** to perform these baseline actions:

* **Full Throttle:** Make a Success Test using **Acceleration** to move across the Macro-Grid or execute a Breakaway Burn.
* **Combat Maneuver:** Make a Complex Test using **Maneuverability + Instinct** to shift position on the Dogfight Scale.
* **Weapons Hot:** Fire one operational weapon mounted on the ship, provided that weapon has ammunition and has not reached its **Rate of Fire** limit for the turn or round.

### Dedicated Seat Actions & Bonuses

#### The Pilot Seat
* **Enhanced Controls:** Grants **1 Upgrade** to all *Full Throttle* and *Combat Maneuver* tests.
* **Evasive Maneuvers:** Spend **1 AP** as a reaction to **contest incoming weapon attacks** with a Simple Test using **Instinct** (unavailable while pinned at Disadvantage, Positions 1–3).
* **Stay on Target:** Spend **1 AP** as a reaction to **contest enemy Breakaways and Combat Maneuvers** in your hex using the ship's **Acceleration** (against Breakaways) or **Maneuverability** (against Combat Maneuvers).

#### The Gunner Seat
* **Enhanced Targeting:** Grants **1 Upgrade** to all weapon attack tests (*Accuracy* and *Tracking*).
* **Target Lock:** Spend **1 AP** and make a Simple Test using **Systems** against an enemy ship within Sensor Range. Each Hit (`8+`) establishes **1 level of Target Lock** on that vessel, granting **+1 Upgrade per level** to Guided weapon attacks fired against it.
* **Point Defense:** Spend **1 AP** as a reaction to **contest an incoming Guided weapon attack** by rolling a Simple Test using a Point-Defense Cannon's **Point-Defense Rating**. Linking additional active PDCs on the ship grants **+1 Upgrade per extra PDC**.

#### The Engineer Seat
* **Enhanced Interface:** Grants **1 Upgrade** to all tests made using **Systems**.
* **Power Distribution:** Spend **1 AP** and make a Simple Test using **Systems** to route extra power from the reactor. Each Hit (`8+`) grants **1 Upgrade** to your choice of *Weapons* (Accuracy and Tracking), *Engines* (Acceleration and Maneuverability), or *Systems* (Target Lock, Radar Jammer, and Repair Drones) until the end of the Round, up to a maximum of **3 Upgrades**.
* **Radar Jammer:** Spend **1 AP** and make a Simple Test using **Knowledge + Systems** to flood nearby space with false radar echoes and jamming noise. Each Hit (`8+`) breaks **1 level of Target Lock** currently held on your ship.
* **Repair Drones:** During combat, crew cannot climb onto the outer hull without being thrown clear by thruster burns. Instead, the Engineer spends **1 AP** and makes a Complex Test using **Knowledge + Systems** to send magnetic hull-crawler drones out with arc welders and sealant foam. The ship immediately recovers **1 Light Wound segment for every 2 Success Points** scored, rounded down (clearing any **Impaired** penalty if a filled Track drops below full capacity; cannot repair Aggravated Wounds).

### Crew Readiness & Shorthanded Bridges

Before going into a fight, experienced crews strap into pressure suits and pump their cabin air into armored storage tanks—that way, if a railgun slug punches cleanly through a compartment, there is no explosive decompression or flash fire inside the hull. A skeleton crew can still fly a ship, but an unmanned seat leaves tactical gaps: without someone in a Gunner seat, PDCs cannot fire reaction intercepts, and without an Engineer, nobody can shunt reactor power, jam locks, or run repair drones mid-battle.

### Disengaging from Space Combat

To break contact and end a space battle completely, a ship must open a gap of at least **5 hexes (5 km)** from all hostile ships on the Macro-Grid and clear all active enemy Target Locks held on it (such as with *Radar Jammer* or by pushing outside enemy Sensor Range). Once past 5 kilometers with clean sensors, the battle ends.

---

## Combat Walkthrough: The Skirmish off Suncatcher

To see how Macro-Grid movement, Dogfight positioning, Bridge Seats, and contesting rolls fit together in play, follow this clash in the dusty ore-hauling lanes above **Suncatcher**, where a chartered Corsair crew aboard the **RF "Kestrel"** intercepts a pirate crew flying a **VW "Rusty Hook"**.

### The Combatants

* **RF "Kestrel" (Players):** Hull Rating 10 (4 tracks of 10), Armor 1, Acceleration 3, Maneuverability 4, Systems 3 (Sensor Range 6 km). Hardpoints: 1x PA "Sentinel" Rotary PDC (S), 1x VW "Stinger" Light Missile (S), 1x CQV "Solarflare" Laser Array (M). Modules: Injector Seats, Fire-Control Computer.
  * **Crew (3 AP each at start of round):** **Jax** (Pilot Seat: Instinct 3, Agility 3), **Sarah** (Engineer Seat: Knowledge 4, Systems 3), **Miller** (Gunner Seat: Finesse 3, Systems 3).
* **VW "Rusty Hook" (Pirates):** Hull Rating 10 (4 tracks of 10), Armor 2, Acceleration 2, Maneuverability 4, Systems 2 (Sensor Range 4 km). Weapons: PA "Sentinel" Rotary PDC (S), PA "Caltrop" Mine Dispenser (S), KSK "Harpoon" Kinetic Missile (S: Guided, Tracking 4, Damage +1).
  * **Crew (3 AP each at start of round):** Pirate Pilot (Instinct 3, Acceleration 2, Maneuverability 4), Pirate Gunner (Systems 2, Tracking 4), Pirate Engineer (Systems 2).

The fight begins in **Round 1**. Control passes between the players and the GM whenever the active side spends **2 or more Action Points (AP)**.

---

### Player Turn 1 (2 AP Spent — Approach & Interception)

The *Kestrel* spots the pirate *Rusty Hook* cutting through a scattered slag lane 2 hexes (2 km) away on the Macro-Grid.

* **Sarah (1 AP):** From the Engineer seat, Sarah routes extra reactor power to the engines. She makes a Simple Test with **Systems (3)**, gaining **1 Upgrade** from the Engineer seat (`1d12 + 2d10`). She rolls `[9]` on the d12 and `[8, 4]` on the d10s—two Hits (`9` and `8`)! She assigns both Hits as **2 Upgrades** to *Engines* (Acceleration and Maneuverability) until the end of the round. *(Sarah: 2 AP remaining)*
* **Jax (1 AP):** Strapped into the Pilot seat, Jax hits **Full Throttle** to close the gap. He makes a Success Test with **Acceleration (3)** + 1 Upgrade (Pilot Seat) + 2 Upgrades (Power Distribution) = 3 Upgrades (`3d12`). Jax rolls `[11, 8, 7]`, giving `11` Success Points. He spends 4 Success Points to push the *Kestrel* 2 hexes (2,000 meters) straight into the pirate's hex. Because 4 SP is well under the *Kestrel*'s safe G-Strain limit, nobody takes G-Strain. *(Jax: 2 AP remaining)*
* **Entering Dogfight Mode:** Because the *Kestrel* closed into the pirate's hex, Jax claims the **Interception Advantage**! The *Kestrel* starts at **Position 6 (Attacker Edge)**, while the pirate starts at **Position 5 (Defender Neutral)**.

*Having spent 2 AP total (Sarah 1, Jax 1), control passes to the GM.*

---

### GM Turn 1 (2 AP Spent — Guided Missile Salvo)

With both ships now banking inside the same 1 km hex, the pirate gunner fires first.

* **Pirate Gunner (1 AP):** The pirate gunner rolls a **Target Lock** against the *Kestrel* using a Simple Test with **Systems (2)** (`2d10`): `[8, 3]`. That `8` is a Hit, giving the pirates **1 level of Target Lock** on the *Kestrel*. *(Pirate Gunner: 2 AP remaining)*
* **Pirate Gunner (1 AP):** The pirate gunner fires their **KSK "Harpoon" Kinetic Missile** (Guided, Tracking 4, Damage +1, RoF 1/turn). Guided attacks are a Complex Test using **Tracking + Tracking (4 dice)**, plus **1 Upgrade** from the Target Lock (`1d12 + 3d10`).
  * **Action Roll:** The pirate rolls `[10]` on the d12 and `[8, 5, 2]` on the d10s. Two Hits (`10` and `8`)—the missile streaks toward the *Kestrel*!
* **Miller (Reaction — 1 AP):** Watching the launch warning flash on his console, Miller reacts with **Point Defense**, spending 1 AP to fire the **PA "Sentinel" Rotary PDC** (`Point-Defense 5`). Sitting in the Gunner seat grants **1 Upgrade**. Miller rolls a Simple Test of 5 dice (`1d12 + 4d10`): `[9]` on the d12 and `[8, 7, 6, 2]` on the d10s. Two Hits (`9` and `8`)!
* **Contest Resolution:** Each Hit on the contest removes one of the highest dice from the incoming attack roll. Miller's two Hits knock out the pirate's `10` and `8`. With zero `8+` dice left, the missile attack misses—the Sentinel's burst chews the incoming dart to scrap 200 meters off the bow. *(Miller: 2 AP remaining)*

*Having spent 2 AP on their turn (Gunner 2), control passes back to the players.*

---

### Player Turn 2 (2 AP Spent — Tail Position & Laser Strike)

With the missile cleared, the Corsairs press their opening.

* **Jax (1 AP):** Jax calls a **Combat Maneuver** to swing onto the pirate's tail, rolling a Complex Test with **Maneuverability (4) + Instinct (3)** (higher 4, lower 3) with 1 Upgrade (Pilot Seat) + 2 Upgrades (Power Distribution) = 3 Upgrades (`3d12 + 1d10`).
  * **Action Roll:** Jax rolls `[11, 9, 8]` on the d12s and `[6]` on the d10—three Hits!
* **Pirate Pilot (Reaction — 1 AP):** The pirate pilot spends 1 AP to contest with **Maneuverability (4)** (`4d10`), rolling `[8, 5, 3, 2]`. One Hit (`8`).
* **Contest Resolution:** The pirate's Hit removes Jax's highest die (`11`), leaving `[9, 8, 6]`. Two Hits remain, so Jax's maneuver still succeeds!
  * **Success Roll:** Jax selects 3 dice from his Action Roll pool (matching lower attribute Instinct 3, carrying over all 3 upgraded `d12`s) and rolls `[9, 7, 4]`. The highest die is **9**. Jax spends 3 Success Points to climb from Position 6 to **Position 9 (Advantage: On their Tail!)**, taking zero G-Strain. *(Jax: 1 AP remaining, Pirate Pilot: 2 AP remaining)*
* **Miller (1 AP):** From Position 9 (Advantage), Miller fires the **CQV "Solarflare" Laser Array** (Damage +2). At Advantage, the Solarflare has Accuracy 2, making this an Unguided Complex Test of **Finesse (3) + Accuracy (2)** (higher 3, lower 2) with **1 Upgrade** from the Gunner seat (`1d12 + 2d10`).
  * **Action Roll:** Miller rolls `[10]` on the d12 and `[8, 5]` on the d10s—two Hits! Pinned at Disadvantage (Position 2 from their side), the pirate pilot cannot contest with Evasive Maneuvers.
  * **Success Roll:** Miller selects 2 dice from his Action Roll pool (lower attribute Accuracy 2, carrying over the upgraded `d12` and `1d10`) and rolls `[10]` on the d12 and `[6]` on the d10, scoring **10 Success Points**.
  * **Damage & Hull Track:** Total Damage is `10 + 2 =` **12 damage**. The *Rusty Hook*'s **Armor 2** reduces that to **10 damage**, filling its **First Hull Track** (`10/10 Light Wounds`). The GM marks the pirate ship's **Systems** as **Impaired** (`1 Downgrade`) as warning klaxons wail across its smoky bridge! *(Miller: 1 AP remaining)*

*Having spent 2 AP (Jax 1, Miller 1), control passes back to the GM.*

---

### GM Turn 2 (2 AP Spent — Failed Breakaway & Surrender)

With a full Hull Track scarred open and their sensors sparking, the pirates try to bolt.

* **Pirate Pilot (1 AP):** Trapped at Position 2 from their view, the pirate pilot slams the throttles for a **Breakaway Burn**, rolling a Success Test with **Acceleration (2)** (`2d10`): `[9, 5]`, for 9 potential Success Points.
* **Jax (Reaction — 1 AP):** Using **Stay on Target** from the Pilot seat, Jax spends his last 1 AP to contest the Breakaway with **Acceleration (3)** + 1 Upgrade (Pilot Seat) + 2 Upgrades (Power Distribution) = 3 Upgrades (`3d12`), rolling `[10, 8, 4]`—two Hits!
* **Contest Resolution:** Jax's two Hits knock out both the `9` and the `5` from the pirate's roll. With all `8+` dice eliminated, the Breakaway scores **0 Success Points**—the *Kestrel* matches their burn beat for beat and stays glued to their drive cones. *(Jax: 0 AP remaining, Pirate Pilot: 1 AP remaining)*
* **Pirate Pilot (1 AP):** Out of room to run and staring down the *Kestrel*'s laser optics, the pirate captain spends their last AP to cut main drive power and hail on open comms: *"Hold your fire, Kestrel! Drives are cold—we're shutting down!"*

---

## Flight Operations, Docking & Landing

Most of a Corsair crew's career happens outside of ship-to-ship gunfights: burning between moons, clearing station customs, dropping down into rough frontier country, and patching up the hull for the flight home.

### Orbital Transit & Fuel (Supplies)

Spacecraft burn reaction mass to accelerate halfway to their destination, flip end-over-end, and burn again to slow into orbit. Rather than tracking fuel pellets, thruster gas, life-support filters, and rations separately, routine shipboard consumption is bundled into **Supplies** (detailed in Chapter 7: Downtime & Crew Operations):

* **Daily Operations:** Every 24 hours of active operations consumes **1 Supply** to keep life support, water recyclers, and crew quarters running.
* **Interplanetary Burns:** Moving between sibling moons in a shared binary pair costs **1 Supply** (~1 to 3 hours); crossing to a Trojan pair around the same gas giant costs **2 Supplies** (~8 hours); and making a multi-day crossing between neighboring gas giant clusters costs **4 Supplies** (~2 to 3 days).

### Orbital Docking & Spaceport Berthing

Approaching a civilized orbital station, L1 transfer hub, or municipal spaceport requires no dice roll under normal conditions. On approach, the Pilot broadcasts the ship's transponder code and Corsair charter, files environmental quarantine manifests, and follows traffic-control beacons into an assigned magnetic collar or landing pad.

Civilized ports and orbital hubs charge standard daily berthing fees, typically paid from the crew's **Ship Fund**:

* **Small Craft:** 500 Credits / day
* **Medium Craft:** 1,500 Credits / day
* **Large Craft:** 5,000 Credits / day

If a crew needs to dock under dangerous conditions—such as latching onto a spinning, unpowered derelict, slipping into an unlit smuggler berth with sensors dark, or outrunning closing blast doors—the GM calls for the Pilot to make a **Maneuverability + Instinct** Simple Test (or Complex Test if speed and precision both matter), applying Upgrades or Downgrades for debris, visibility, or hull damage.

### Planetary Landings & Atmospheric Flight

Under the Skyline Accords, massive Flotilla fleet warships stay in high orbit while local police stay beneath the clouds. Corsair ships are built specifically to bridge that gap. Every Corsair starship—**Small**, **Medium**, and **Large**—is engineered with atmospheric heat shielding, ventral landing thrusters, and heavy hydraulic landing struts so it can drop straight from orbit and land practically anywhere. A Small skiff can set down on a reinforced city rooftop or narrow canyon ledge on Karmine; a Medium cutter or Large corvette can touch down in a paved Crossroads berth, a muddy riverbank on Homestead, or a windswept ice shelf on Rime.

* **Routine Landings:** Setting down on a spaceport pad, colony strip, or flat open ground requires no test. The Pilot rides the landing thrusters down, extends the struts, and vents excess drive heat before dropping the cargo ramp.
* **Rough-Field & Hot Landings:** Setting a ship down in treacherous conditions—such as threading the fog-choked chasms of Nimbus, touching down inside a tight crater during a dust storm on Suncatcher, squeezing a Large corvette into a cramped clearing, or landing under ground fire—requires the Pilot to make a **Maneuverability + Instinct** Simple Test (or **Acceleration + Instinct** when fighting violent downdrafts or heavy gravity surges).
  * **On a Success:** The Pilot sets the ship down cleanly where intended, ready for a fast takeoff if trouble starts.
  * **On a Failure:** The ship still gets down, but at a cost chosen by the GM to fit the scene—slamming down hard enough to inflict **1d10 Light Hull Wounds** (ignoring Armor), bogging a landing strut in mud or loose scree (requiring field work or winching before liftoff), or setting down well short of the target zone.

---

## Starship Maintenance & Repairs

Rough landings, micrometeorite strikes, and weapon hits inevitably chew through a starship's hull. While an Engineer's *Repair Drones* can slap quick patches onto Light Wounds in the middle of a dogfight, keeping a vessel space-worthy between jobs takes hands-on field work and shipyard overhauls.

### 1. Field Maintenance & Restarting a Dead Ship

When parked in a frontier canyon or drifting between moons far from civilized drydocks, the crew can break out welding torches, hull patches, and spare parts to repair damage by hand (synced with the downtime maintenance rules in Chapter 7):

* **Cost & Requirements:** Requires **1 Day-to-Day AP** (one 8-hour work shift) and consumes **1 Supply** of structural patch plates, sealant resins, and coolant fluids. The crew member leading the work must carry a **Mechanic's Kit** (**Tinkering 2**).
* **Test & Restoration:** Make a **Knowledge + Tinkering** (or **Finesse + Tinkering**) Simple Test. Each **Hit (`8+`)** restores **1 Light Wound segment** on the ship's Hull Tracks. Clearing enough Light Wounds to bring a filled Hull Track below full capacity immediately removes any **Impaired** penalty tied to that Track. Multiple crew members with toolkits can cooperate via **Teamwork**.
* **Restarting a Dead Ship (System Shutdown):** If a ship suffered **System Shutdown** because all of its Hull Tracks filled up, clearing even **1 Light Wound segment** through Field Maintenance restores main reactor power and brings engines and weapons back online. If the crew has **0 Supplies** left, a character with a Mechanic's Kit can spend roughly an hour of Place-to-Place time making a **Knowledge + Tinkering** Simple Test (`2 Downgrades` for improvised scrap parts) to hot-wire emergency power and clear **1 Light Wound segment**—just enough to limp to the nearest port.
* **Limitations:** Hand tools and hull patches **cannot clear Aggravated Wounds**. Twisted keels, cracked bulkhead frames, and slagged armor ribs require heavy shipyard machinery.

### 2. Professional Drydock Overhauls

To fully rebuild a battered ship, the crew must berth at a civilized spaceport, L1 anchorage, or industrial shipyard equipped with heavy gantry cranes:

* **Time & Cost:** **1 Day-to-Day round** (24 hours in drydock) and **25,000 Credits** per Hull Track repaired, paid from the crew's **Ship Fund**.
* **Full Restoration:** Completely clears **1 entire Hull Track** of both **Light Wounds** and **Aggravated Wounds**, removing any **Impaired** or **Crippled** Ship Attribute penalty attached to that Track.
