# Starship Internal Modules

Internal modules are specialized compartments, computer racks, and structural upgrades installed inside a ship's hull. While external **Hardpoints** carry weapons, internal modules cover everything behind the armor plate: crash couches, magazine elevators, medical bays, jamming transmitters, and automated repair rigs.

A ship's hull size sets its maximum **Module Slots**:

* **Small Craft:** 4 Module Slots
* **Medium Craft:** 8 Module Slots
* **Large Craft (Gunboats & Corvettes):** 12 Module Slots

Each internal module takes up **1 to 3 Slots**. Unless noted otherwise, **a ship cannot install duplicate copies of the same module** (and a ship can only mount one tier of MedBay at a time).

---

## Master Internal Modules Table

| Module Name | Operational Description | Mechanical Effect | Slots | Cost (Credits) |
|:---|:---|:---|:---:|:---:|
| **Injector Seats** | Liquid-cushioned high-G crash cradles. | Raises the safe G-Strain limit from 6 SP to 8 SP. | 1 | 250,000 |
| **Extra Ammo Storage** | Expanded magazine drums and conveyor racks. | Doubles the Ammo capacity of all ammo-fed weapons. | 1 | 350,000 |
| **Basic MedBay** | Single-bunk automated triage station. | Recovery tests aboard ship gain +1 Upgrade. | 1 | 450,000 |
| **Reinforced Bulkheads** | Heavy titanium cross-braces and inner plating. | Increases Hull Rating by +2 across all Hull Tracks. | 1 | 650,000 |
| **Auto-Loaders** | Hydraulic ammunition rams and fast-feed racks. | Increases weapon Rate of Fire (RoF) limits by +1. | 1 | 850,000 |
| **Advanced MedBay** | Multi-bed trauma ward with surgical robotics. | Recovery tests aboard ship gain +2 Upgrades. | 2 | 1,200,000 |
| **Signal Scrambler** | High-output radar and ladar jamming suite. | +2 Upgrades to Radar Jammer tests. | 1 | 1,500,000 |
| **Fire-Control Computer** | Dedicated lead-computing targeting mainframe. | +2 Upgrades to Target Lock tests. | 1 | 1,800,000 |
| **Advanced Repair Drones** | Heavy hull-crawler welders and sealant rigs. | +2 Upgrades to in-combat Repair Drones tests. | 1 | 2,000,000 |
| **Intensive Trauma Suite** | Full surgical bay and tissue-reconstruction ward. | Recovery tests aboard ship gain +3 Upgrades. | 3 | 2,500,000 |
| **Enhanced Sensor Suite** | Cooled wide-aperture radar and infrared arrays. | Increases Sensor Range by +2 km. | 1 | 2,500,000 |
| **Extra Hardpoint** | Keel bracing and power conduits for an extra mount. | Adds 1 Hardpoint of a size already present on ship. | 2 | 5,000,000 |

---

## Detailed Module Profiles

### 1. Injector Seats
*Standard equipment on dedicated interceptors and patrol corvettes. Heavy gimbaled crash cradles lined with pressurized gel cushions and automatic G-suit valves keep blood flowing to the crew's brains during brutal burns.*
* **Mechanical Effect:** Raises the ship's safe movement limit before triggering **G-Strain** from **6 Success Points to 8 Success Points** on both Macro-Grid *Full Throttle* burns and Dogfight *Combat Maneuvers* (crew members only suffer G-Strain for each Success Point spent beyond 8).
* **Slot Cost:** 1 Slot
* **Cost:** 250,000 Credits *(Comes pre-installed at no extra cost on ships that list it in their standard loadout.)*

### 2. Extra Ammo Storage
*Armored magazine drums and belt-fed ammunition hoists tucked into spare hull spaces alongside the keel.*
* **Mechanical Effect:** Doubles the **Ammo** capacity of all finite-ammunition kinetic cannons, railguns, mine dispensers, missiles, and torpedoes mounted on the ship. Has no effect on weapons with `Unlimited` ammunition.
* **Slot Cost:** 1 Slot
* **Cost:** 350,000 Credits

### 3. MedBay Installations (Basic, Advanced, Intensive)
*Dedicated shipboard medical rooms ranging from a cramped single-bunk auto-doc alcove to a full surgical ward stocked with diagnostic scanners, blood synthesizers, and sterile recovery beds. Only one MedBay tier can be installed on a ship at a time.*
* **Basic MedBay (1 Slot • 450,000 CR):** A compact triage berth. All **Short Rest** and **Long Rest** recovery tests made aboard the ship gain **+1 Upgrade**.
* **Advanced MedBay (2 Slots • 1,200,000 CR):** A multi-bed trauma room with automated surgical arms. All **Short Rest** and **Long Rest** recovery tests made aboard gain **+2 Upgrades**.
* **Intensive Trauma Suite (3 Slots • 2,500,000 CR):** A full hospital ward capable of deep trauma reconstruction in deep space. All **Short Rest** and **Long Rest** recovery tests made aboard gain **+3 Upgrades**.

### 4. Reinforced Bulkheads
*Welded titanium cross-beams, shock-absorbing honeycombs, and internal spall liners bolted directly along the ship's structural ribs.*
* **Mechanical Effect:** Permanently increases the ship's **Hull Rating by +2**, adding 2 segments to every individual Track on the ship's Hull Condition Track (for example, 4 tracks of 10 segments become 4 tracks of 12).
* **Slot Cost:** 1 Slot
* **Cost:** 650,000 Credits

### 5. Auto-Loaders
*High-speed hydraulic loading rams and rotary feed carousels that slam fresh shells and missiles into the breech in seconds.*
* **Mechanical Effect:** Increases the **Rate of Fire (RoF)** limit of all ammo-fed Unguided and Guided ship weapons by **+1** (for example, `1 / turn` becomes `2 / turn`, and `1 / round` becomes `2 / round`). Has no effect on weapons that already have an `Unlimited` RoF.
* **Slot Cost:** 1 Slot
* **Cost:** 850,000 Credits

### 6. Signal Scrambler
*Banks of high-powered noise emitters and decoy transponders wired along the outer hull to blind enemy targeting radars.*
* **Mechanical Effect:** Grants **+2 Upgrades** to all **Radar Jammer** tests (`Knowledge + Systems`) made by the crew to break enemy Target Locks.
* **Slot Cost:** 1 Slot
* **Cost:** 1,500,000 Credits

### 7. Fire-Control Computer
*An auxiliary targeting computer running fast optical tracking and lead-prediction software for the gunnery stations.*
* **Mechanical Effect:** Grants **+2 Upgrades** to all **Target Lock** tests (`Systems`) made by the Gunner.
* **Slot Cost:** 1 Slot
* **Cost:** 1,800,000 Credits

### 8. Advanced Repair Drones
*Expanded external bays housing magnetic hull-crawler drones fitted with heavy arc welders, patch plates, and rapid-curing sealant foam.*
* **Mechanical Effect:** Grants **+2 Upgrades** to all in-combat **Repair Drones** tests (`Knowledge + Systems`) made by the Engineer.
* **Slot Cost:** 1 Slot
* **Cost:** 2,000,000 Credits

### 9. Enhanced Sensor Suite
*Liquid-cooled infrared telescopes and wide-baseline radar dishes recessed behind protective hull shutters.*
* **Mechanical Effect:** Increases the ship's **Sensor Range by +2 km** above its normal base (`(Systems × 2) + 2 km`).
* **Slot Cost:** 1 Slot
* **Cost:** 2,500,000 Credits

### 10. Extra Hardpoint
*Heavy structural framing, recoil bracing, and high-voltage power trunks cut into the outer hull to support an additional weapon mount.*
* **Mechanical Effect:** Adds **1 Hardpoint** of a size (`Small`, `Medium`, or `Large`) that the ship already possesses on its base frame.
* **Slot Cost:** 2 Slots
* **Cost:** 5,000,000 Credits

---

## Shipyard Retrofitting

Installing, swapping, or removing internal modules requires berthing at a civilized spaceport, orbital drydock, or industrial shipyard. Yard crews charge a standard installation fee equal to **10% of the module's purchase price** (removing an old module to free up slots is included in the work). Bolting in a 1-slot module takes **1 to 2 days (1–2 Day-to-Day rounds)**, while major structural work—such as cutting in an **Intensive Trauma Suite** or **Extra Hardpoint**—takes **1 to 2 weeks** in drydock.
