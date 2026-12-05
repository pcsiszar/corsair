# Starship Weapons & Hardpoints

Starship weapon systems consist of reinforced external mounting collars called **Hardpoints** and the kinetic, laser, or guided ordnance bolted into them. Unlike personal firearms, shipboard weapons have to contend with heavy recoil in zero gravity, massive power draws from the reactor, and the challenge of hitting a moving hull across kilometers of open space.

---

## Hardpoint Classifications

Hardpoints are structural weapon bays wired straight into a ship's power relays, cooling loops, and targeting computers. Every ship mount falls into one of three sizes:

* **Small Hardpoints:** Fast-turning gimbal mounts built for rotary point-defense cannons (PDCs), light missiles, seeker drones, pulse lasers, and mine dispensers.
* **Medium Hardpoints:** Heavy turret rings and recessed bays built for multi-missile pods, flak cannons, heavy PDCs, laser arrays, particle beams, and twin railgun turrets.
* **Large Hardpoints:** Massive structural mounts and keel-length frames reserved for siege railguns, spinal coilguns, and nuclear torpedo tubes. Spinal weapons run the length of the hull, meaning the Pilot has to point the entire ship at the target to line up a shot.

---

## Guided vs. Unguided Weapons

Starship weapons split into two categories based on how they hit their mark:

* **Unguided Weapons:** Rotary cannons, flak guns, railguns, and lasers. Gunners aim them by leading the target's flight path with a Complex Test using **Finesse + Accuracy** (using the weapon's Accuracy rating at the current Dogfight position or Macro-Grid range). Unguided weapons can fire at any target in range without needing a sensor lock.
* **Guided Weapons:** Missiles, torpedoes, and seeker drones carrying their own rocket motors and onboard guidance eyes. Guided weapons **require at least 1 level of active Target Lock** on the enemy ship before they can launch. Guided attacks use a Complex Test of **Tracking + Tracking**, gaining **+1 Upgrade per level of Target Lock** held on the target.

---

## Weapon Statistics & Special Rules

### Starship Rate of Fire (RoF)
Unlike personal firearms—where Rate of Fire caps Crit and Chain Effects—a starship weapon's **Rate of Fire** limits **how many times that specific hardpoint can be fired** before its heavy feed mechanisms cycle, its launch tubes reload, or its capacitor banks cool down:

* **`1 / turn`:** Heavy cannons, standard missile pods, and spinal railguns. Once fired during a Turn, that hardpoint cannot fire again until the next Turn (even if another crew member spends AP).
* **`2 / turn` or `4 / turn`:** Rapid-cycling batteries and multi-tube missile racks. Crew members can fire that hardpoint up to 2 (or 4) times in a single Turn, spending **1 AP** for each shot.
* **`1 / round`:** Heavy nuclear and siege torpedoes whose armored launch tubes take an entire combat Round to reload and pressurize. Once fired, that tube cannot fire again until the start of the next Round.
* **`Unlimited`:** High-speed rotary PDCs and continuous reactor-fed lasers. They can be fired as many times per Turn or Round as crew members have AP to spend—including firing on your Turn and still reacting with **Point Defense** against enemy missiles later in the Round.

### Special Weapon Properties
* **Long-Range Ballistics (Railguns & Coilguns):** Electromagnetic accelerators fire tungsten slugs fast enough to cross tens of kilometers in seconds. Their Macro-Grid Accuracy bands are measured in **10 km (10 hex) increments** (`10 / 20 / 30 / 40 / 50+ km`) instead of standard 1 km increments.
* **Spinal Mount:** Built straight down the ship's main keel. In a Dogfight, a spinal weapon can only fire when your ship holds **Advantage (Positions 8–10)**.
* **Point-Defense (Rating):** Fast-tracking turrets slaved to automated radar sights. When an enemy fires a Guided weapon at your ship, a Gunner can spend **1 AP** to contest the incoming attack with a Simple Test using the cannon's **Point-Defense Rating** (plus `+1 Upgrade` from the Gunner Seat, and `+1 Upgrade` for each additional active PDC on the ship).

### Space Gunnery Fundamentals
* **Dodging Across Distance:** Light-speed lasers hit almost instantly at close range, whereas unguided slugs and flak bursts take several seconds to cross thousands of meters—giving an alert Pilot in the Pilot Seat just enough warning to kick the attitude thrusters and slip aside with *Evasive Maneuvers*.
* **Electronic Warfare & Countermeasures:** Guided missiles steer themselves with infrared cameras and radar seekers, weaving on approach to throw off defensive fire. Breaking an enemy's *Target Lock* with your *Radar Jammer* blinds their launcher racks before they can pull the trigger, while overlapping *Point Defense* curtains chew up whatever gets into the air.
* **Recoil & Blowout Magazines:** Firing a heavy cannon in zero gravity shoves the whole ship backward unless attitude thrusters automatically counter-pulse on discharge. Live missile and torpedo magazines sit behind armored internal bulkheads with outward blowout panels, venting accidental cook-offs into vacuum instead of gutting the crew deck.

### Ammunition Resupply
Reloading spent missile racks, railgun magazines, and mine canisters requires berthing at a civilized port, L1 cargo hub, or fleet tender. Refilling a weapon mount's full ammunition reserve costs a flat fee based on hardpoint size:
* **Small Weapons:** 2,000 Credits
* **Medium Weapons:** 4,000 Credits
* **Large Weapons:** 8,000 Credits

*(Rotary PDCs carry deep bulk flechette drums treated as Unlimited during a battle, and reactor-fed energy weapons require no ammunition resupply.)*

---

## Master Starship Weapons Catalog

| Weapon Name | Size | Type | Acc (Dogfight)* | Acc (Macro)* | Trk | Dmg | RoF | Ammo | Special Properties | Cost (CR) |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---|:---:|
| **VW "Buzzer" Seeker Drone** | Small | Guided | — | — | 1 | +2 | 1 / turn | 6 | — | 200,000 |
| **PA "Sentinel" Rotary PDC** | Small | Unguided | 2 / 3 / 3 | 1 / 0 / — / — / — | — | +1 | Unlimited | Unlim | Point-Defense (5) | 250,000 |
| **VW "Stinger" Light Missile** | Small | Guided | — | — | 2 | +3 | 1 / turn | 4 | — | 300,000 |
| **PA "Caltrop" Proximity Mine Dispenser** | Small | Unguided | 3 / — / — | — | — | +6 | 1 / turn | 4 | Rear Mine Dispenser | 350,000 |
| **CQV "Wasp" Pulse Laser** | Small | Unguided | — / 2 / 3 | 1 / — / — / — / — | — | +1 | Unlimited | Unlim | Reactor-Fed | 450,000 |
| **PA "Guardian" Heavy PDC** | Medium | Unguided | 1 / 2 / 2 | 2 / 1 / — / — / — | — | +2 | Unlimited | Unlim | Point-Defense (4) | 600,000 |
| **KSK "Harpoon" Kinetic Missile** | Small | Guided | — | — | 4 | +1 | 1 / turn | 6 | Kinetic Penetrator | 650,000 |
| **CF "Sledgehammer" Flak Cannon** | Medium | Unguided | — / 1 / 2 | 1 / — / — / — / — | — | +3 | 2 / turn | 12 | Point-Defense (3) | 750,000 |
| **CQV "Solarflare" Laser Array** | Medium | Unguided | — / 1 / 2 | 2 / 1 / 0 / — / — | — | +2 | Unlimited | Unlim | Continuous Thermal Laser | 850,000 |
| **VW "Javelin" Guided Missile Pod** | Medium | Guided | — | — | 2 | +4 | 1 / turn | 4 | Quad Modular Pod | 950,000 |
| **KSK "Lance" Kinetic Torpedo** | Medium | Guided | — | — | 3 | +3 | 1 / turn | 8 | Solid-Fuel Kinetic | 1,100,000 |
| **CF "Anvil" Railgun Battery** | Medium | Unguided | — / 1 / 2 | 2 / 1 / — / — / — | — | +5 | 2 / turn | 20 | Railgun (10km increments) | 1,200,000 |
| **VW "Breacher" Thermal Lance** | Medium | Unguided | — / 1 / 3 | 1 / — / — / — / — | — | +8 | 1 / turn | Unlim | Industrial Cutting Laser | 1,350,000 |
| **VW "Hydra" Multi-Missile Rack** | Medium | Guided | — | — | 1 | +2 | 4 / turn | 8 | Rapid Salvo Rack | 1,500,000 |
| **CF "Bulwark" Point-Defense Battery** | Large | Unguided | 0 / 1 / 1 | 3 / 2 / 1 / — / — | — | +3 | Unlimited | Unlim | Point-Defense (5) | 1,800,000 |
| **CQV "Eclipse" Particle Beam** | Medium | Unguided | — / 0 / 2 | 3 / 2 / 1 / 0 / — | — | +4 | 1 / turn | Unlim | Reactor-Fed Beam | 2,200,000 |
| **KSK "Voidlance" Fusion Torpedo Tube** | Large | Guided | — | — | 1 | +12 | 1 / round | 2 | Nuclear Warhead | 3,200,000 |
| **VW "Cataclysm" Siege Torpedo** | Large | Guided | — | — | 0 | +20 | 1 / round | 1 | Station Demolition | 3,800,000 |
| **KSK "Specter" Stealth Missile** | Medium | Guided | — | — | 5 | +4 | 1 / turn | 2 | Radar-Absorbent Stealth | 4,200,000 |
| **CF "Mjolnir" Spinal Coilgun** | Large | Unguided | — / — / 2 | 3 / 2 / 1 / 0 / — | — | +10 | 1 / turn | 6 | Spinal Mount, Railgun | 4,500,000 |
| **CQV "Prometheus" Heavy Laser Array** | Large | Unguided | — / 0 / 1 | 3 / 2 / 1 / 0 / — | — | +6 | Unlimited | Unlim | Continuous Heavy Laser | 5,000,000 |
| **CF "Gigant" Heavy Railgun** | Large | Unguided | — / — / 1 | 4 / 3 / 2 / 1 / 0 | — | +15 | 1 / turn | 4 | Spinal Mount, Railgun | 6,500,000 |

*\* Acc (Dogfight) covers Disadvantage / Neutral / Advantage positions. Acc (Macro) covers 1 / 2 / 3 / 4 / 5+ km (Railguns and Spinal Coilguns measure Macro-Grid accuracy in 10 km increments: 10 / 20 / 30 / 40 / 50+ km).*

---

## Detailed Weapon Profiles

### 1. VW "Buzzer" Seeker Drone
*A cheap, disposable drone cobbled together by Vandal's Workshop with cold-gas steering jets and a shaped demolition charge. Seasoned pilots can outfly it, but it costs little enough to hurl in swarms.*
* **Mechanism:** Cold-gas steering thrusters, short-burn rocket motor, and nose-mounted impact fuse.
* **Size:** Small | **Type:** Guided | **Tracking:** 1 | **Damage Bonus:** +2 | **Rate of Fire:** 1 / turn | **Ammo:** 6 | **Cost:** 200,000 CR
* **Tactical Role:** Fired ahead of heavier ordnance to force enemy gunners to burn AP on Point Defense before real missiles arrive.

### 2. PA "Sentinel" Rotary PDC
*Panthera Aerospace's ubiquitous close-in defense turret. Six spinning barrels on a fast-tracking mount throw dense clouds of tungsten darts into the path of incoming ordnance.*
* **Mechanism:** Six-barrel motorized rotary autocannon with liquid-cooled jacket and linkless belt feed.
* **Size:** Small | **Type:** Unguided | **Dogfight Acc:** 2 / 3 / 3 | **Macro Acc:** 1 / 0 / — / — / — | **Special:** Point-Defense (5) | **Damage Bonus:** +1 | **Rate of Fire:** Unlimited | **Ammo:** Unlimited | **Cost:** 250,000 CR
* **Tactical Role:** Essential missile defense for almost every hull in the Sphere; gunners save AP to swat incoming warheads out of the void.

### 3. VW "Stinger" Light Missile
*A compact, fast-burning dogfight missile built for corvettes and interceptors. Trades warhead weight for responsive steering fins and dual optical/radar seekers.*
* **Mechanism:** Solid-fuel rocket motor with gimbaled thrust nozzle and combined optical/radar seeker head.
* **Size:** Small | **Type:** Guided | **Tracking:** 2 | **Damage Bonus:** +3 | **Rate of Fire:** 1 / turn | **Ammo:** 4 | **Cost:** 300,000 CR
* **Tactical Role:** Dependable all-purpose strike missile for Corsair corvettes chasing down light and medium targets.

### 4. PA "Caltrop" Proximity Mine Dispenser
*A rear-facing chute that kicks out magnetized proximity mines into your ship's wake. Useless when chasing a target, but brutal when an enemy sits glued to your tail.*
* **Mechanism:** Pneumatic stern launcher ejecting shaped-charge canisters armed with proximity sensors and remote safe-clear codes.
* **Size:** Small | **Type:** Unguided | **Dogfight Acc:** 3 / — / — | **Macro Acc:** — | **Damage Bonus:** +6 | **Rate of Fire:** 1 / turn | **Ammo:** 4 | **Cost:** 350,000 CR
* **Tactical Role:** The classic courier's insurance policy; punishes aggressive interceptors riding in your Disadvantage zone (Positions 1–3).

### 5. CQV "Wasp" Pulse Laser
*A sleek dogfighting laser firing rapid ultraviolet bursts off fast-tilting mirrors. Light against thick armor, but nimble enough to stay on quick targets without ever running dry.*
* **Mechanism:** Solid-state diode laser array aimed through high-speed motorized focusing mirrors.
* **Size:** Small | **Type:** Unguided | **Dogfight Acc:** — / 2 / 3 | **Macro Acc:** 1 / — / — / — / — | **Damage Bonus:** +1 | **Rate of Fire:** Unlimited | **Ammo:** Unlimited (Reactor) | **Cost:** 450,000 CR
* **Tactical Role:** Draws straight from the ship's reactor, making it ideal for long frontier patrols far from ammunition depots.

### 6. PA "Guardian" Heavy PDC
*A scaled-up 30mm cousin of the Sentinel. Heavier barrels and radar sights push its defensive umbrella out to two kilometers while giving it enough punch to chew up light hulls.*
* **Mechanism:** Twin-barrel 30mm autocannon paired with dedicated radar tracking and heavy recoil dampers.
* **Size:** Medium | **Type:** Unguided | **Dogfight Acc:** 1 / 2 / 2 | **Macro Acc:** 2 / 1 / — / — / — | **Special:** Point-Defense (4) | **Damage Bonus:** +2 | **Rate of Fire:** Unlimited | **Ammo:** Unlimited | **Cost:** 600,000 CR
* **Tactical Role:** Splits duty cleanly between missile defense and steady hull damage during close-in passes.

### 7. KSK "Harpoon" Kinetic Missile
*Instead of an explosive warhead, the Harpoon drives a solid depleted-uranium dart straight through armor plate at blistering speed.*
* **Mechanism:** Heavy depleted-uranium penetrator rod backed by a two-stage solid rocket booster and gyro guidance.
* **Size:** Small | **Type:** Guided | **Tracking:** 4 | **Damage Bonus:** +1 | **Rate of Fire:** 1 / turn | **Ammo:** 6 | **Cost:** 650,000 CR
* **Tactical Role:** High base Tracking 4 gives reliable hits against nimble scouts and ships running heavy jamming.

### 8. CF "Sledgehammer" Flak Cannon
*A heavy naval gun firing timed-fuse canisters that burst into clouds of jagged titanium shrapnel, stripping external antennas and shredding missile salvos.*
* **Mechanism:** Rifled turret cannon firing pre-scored titanium fragmentation shells with programmable proximity fuses.
* **Size:** Medium | **Type:** Unguided | **Dogfight Acc:** — / 1 / 2 | **Macro Acc:** 1 / — / — / — / — | **Special:** Point-Defense (3) | **Damage Bonus:** +3 | **Rate of Fire:** 2 / turn | **Ammo:** 12 | **Cost:** 750,000 CR
* **Tactical Role:** Versatile brawler weapon that can fire twice a turn at enemy hulls or fall back on emergency flak defense.

### 9. CQV "Solarflare" Laser Array
*A continuous high-output laser focused through synthetic sapphire lenses, melting hull seams and boiling off armor plating the instant the beam connects.*
* **Mechanism:** Continuous-beam chemical-pumped laser array cooled by closed-loop radiator panels.
* **Size:** Medium | **Type:** Unguided | **Dogfight Acc:** — / 1 / 2 | **Macro Acc:** 2 / 1 / 0 / — / — | **Damage Bonus:** +2 | **Rate of Fire:** Unlimited | **Ammo:** Unlimited (Reactor) | **Cost:** 850,000 CR
* **Tactical Role:** Reliable mid-range and dogfight workhorse that never runs out of rounds during drawn-out pursuits.

### 10. VW "Javelin" Guided Missile Pod
*A rugged four-tube box launcher bolted together for hard frontier service, lobbing heavy armor-cracking missiles onto locked targets.*
* **Mechanism:** Armored four-cell launch box with compressed-gas cold launch tubes and ruggedized optical seekers.
* **Size:** Medium | **Type:** Guided | **Tracking:** 2 | **Damage Bonus:** +4 | **Rate of Fire:** 1 / turn | **Ammo:** 4 | **Cost:** 950,000 CR
* **Tactical Role:** Punches cleanly through patrol-boat armor once enemy PDCs are busy or stripped away.

### 11. KSK "Lance" Kinetic Torpedo
*An armored pursuit torpedo built around a solid tungsten-carbide ram, relying on sheer impact mass and high-burn engines to smash engine mounts.*
* **Mechanism:** Tungsten-carbide battering core wrapped in heat-resistant shielding over a high-thrust solid rocket motor.
* **Size:** Medium | **Type:** Guided | **Tracking:** 3 | **Damage Bonus:** +3 | **Rate of Fire:** 1 / turn | **Ammo:** 8 | **Cost:** 1,100,000 CR
* **Tactical Role:** Deep magazine and strong Tracking 3 make it a favorite for interdictors hunting down fleeing hulls.

### 12. CF "Anvil" Railgun Battery
*Twin magnetic rails flinging tungsten slugs across twenty kilometers of void. Delivers serious long-range punch from a rotating turret without needing to aim the whole ship.*
* **Mechanism:** Twin-rail electromagnetic launcher accelerating solid tungsten slugs to hypervelocity.
* **Size:** Medium | **Type:** Unguided | **Dogfight Acc:** — / 1 / 2 | **Macro Acc (10km):** 2 / 1 / — / — / — | **Special:** Railgun | **Damage Bonus:** +5 | **Rate of Fire:** 2 / turn | **Ammo:** 20 | **Cost:** 1,200,000 CR
* **Tactical Role:** Softens up enemy hulls from 10 to 20 km out on the Macro-Grid long before dogfighting begins.

### 13. VW "Breacher" Thermal Lance
*An industrial asteroid-cutting laser cranked far past factory safety limits for close-range shipbreaking. Useless at long distance, but carves through thick hull plate like sheet tin up close.*
* **Mechanism:** Overclocked industrial salvage laser drawing heavy capacitor surges through reinforced sapphire lenses.
* **Size:** Medium | **Type:** Unguided | **Dogfight Acc:** — / 1 / 3 | **Macro Acc:** 1 / — / — / — / — | **Damage Bonus:** +8 | **Rate of Fire:** 1 / turn | **Ammo:** Unlimited (Reactor) | **Cost:** 1,350,000 CR
* **Tactical Role:** Brutal finisher from Advantage (Positions 8–10), slicing open heavily armored hulls in a single pass.

### 14. VW "Hydra" Multi-Missile Rack
*Trades warhead size for sheer volume. Its rapid-feed rotary rack can spit up to four micro-missiles in a single turn, swamping lone PDC gunners with too many tracks at once.*
* **Mechanism:** Compressed-air rotary rack loaded with eight compact micro-missiles wired for rapid ripple fire.
* **Size:** Medium | **Type:** Guided | **Tracking:** 1 | **Damage Bonus:** +2 | **Rate of Fire:** 4 / turn | **Ammo:** 8 | **Cost:** 1,500,000 CR
* **Tactical Role:** Multi-Gunner crews can dump up to four missiles in one turn to overwhelm a target's reaction AP.

### 15. CF "Bulwark" Point-Defense Battery
*A heavy quad-barrel 40mm defense turret built for armored gunboats and heavy corvettes, throwing up a wall of tungsten three kilometers wide.*
* **Mechanism:** Quad-barrel 40mm rotary battery slaved directly to mainframe radar trackers and heavy cooling pumps.
* **Size:** Large | **Type:** Unguided | **Dogfight Acc:** 0 / 1 / 1 | **Macro Acc:** 3 / 2 / 1 / — / — | **Special:** Point-Defense (5) | **Damage Bonus:** +3 | **Rate of Fire:** Unlimited | **Ammo:** Unlimited | **Cost:** 1,800,000 CR
* **Tactical Role:** Heavy-corvette missile shield that doubles as a dangerous medium-range autocannon against lighter craft.

### 16. CQV "Eclipse" Particle Beam
*Uses superconducting magnets to hurl a tight stream of accelerated ions across the void, pairing kinetic shock with searing heat out to four kilometers.*
* **Mechanism:** Compact linear ion accelerator focused by chilled superconducting magnetic rings.
* **Size:** Medium | **Type:** Unguided | **Dogfight Acc:** — / 0 / 2 | **Macro Acc:** 3 / 2 / 1 / 0 / — | **Damage Bonus:** +4 | **Rate of Fire:** 1 / turn | **Ammo:** Unlimited (Reactor) | **Cost:** 2,200,000 CR
* **Tactical Role:** Precision Macro-Grid sniper for medium hulls that want long reach without worrying about ammunition.

### 17. KSK "Voidlance" Fusion Torpedo Tube
*A heavy keel-mounted tube firing an armored nuclear torpedo. Slow to reload and easy for fresh PDC crews to spot, but a single hit can gut a heavily armored hull.*
* **Mechanism:** Heavy launch tube firing an armored nuclear-tipped torpedo with terminal steering thrusters.
* **Size:** Large | **Type:** Guided | **Tracking:** 1 | **Damage Bonus:** +12 | **Rate of Fire:** 1 / round | **Ammo:** 2 | **Cost:** 3,200,000 CR
* **Tactical Role:** Heavy-armor killer; best launched only after flak or smaller missiles have drained the target's Point Defense.

### 18. VW "Cataclysm" Siege Torpedo
*Less a torpedo than a strapped-down asteroid mining charge bolted to a freight booster. Clumsy in flight, yet powerful enough to crack a fortified bunker or station airlock open.*
* **Mechanism:** Oversized demolition warhead welded onto a heavy solid-fuel cargo booster with basic nose thrusters.
* **Size:** Large | **Type:** Guided | **Tracking:** 0 | **Damage Bonus:** +20 | **Rate of Fire:** 1 / round | **Ammo:** 1 | **Cost:** 3,800,000 CR
* **Tactical Role:** Built for cracking stations, fortified asteroid hideouts, and crippled heavy hulls; needs strong Target Locks to compensate for Tracking 0.

### 19. KSK "Specter" Stealth Missile
*Coated in radar-absorbing composites and steered by cold nitrogen puffs rather than a bright rocket plume, slipping past sensors until the last second.*
* **Mechanism:** Faceted radar-absorbent airframe coasting in cold on compressed-nitrogen steering jets before terminal ignition.
* **Size:** Medium | **Type:** Guided | **Tracking:** 5 | **Damage Bonus:** +4 | **Rate of Fire:** 1 / turn | **Ammo:** 2 | **Cost:** 4,200,000 CR
* **Tactical Role:** Premier ambush and assassination weapon; Tracking 5 forces enemy PDC crews to roll hot just to stop it.

### 20. CF "Mjolnir" Spinal Coilgun
*An electromagnetic mass driver running the entire length of a corvette's spine, hurling a hundred-kilo depleted-uranium slug across forty kilometers.*
* **Mechanism:** Keel-length series of magnetic induction coils accelerating heavy armor-piercing slugs along the ship's centerline.
* **Size:** Large | **Type:** Unguided | **Dogfight Acc:** — / — / 2 | **Macro Acc (10km):** 3 / 2 / 1 / 0 / — | **Special:** Spinal Mount, Railgun | **Damage Bonus:** +10 | **Rate of Fire:** 1 / turn | **Ammo:** 6 | **Cost:** 4,500,000 CR
* **Tactical Role:** Long-range spinal sniper; hits hard from 10 to 40 km away, though useless in a dogfight unless the Pilot holds the enemy's tail.

### 21. CQV "Prometheus" Heavy Laser Array
*A massive dorsal laser bank fed directly by a heavy corvette's reactor, burning through thick armor plate at distances where unguided shells drift wide.*
* **Mechanism:** Multi-core high-output chemical-and-reactor laser housed in a stabilized heavy turret with unfolding radiator wings.
* **Size:** Large | **Type:** Unguided | **Dogfight Acc:** — / 0 / 1 | **Macro Acc:** 3 / 2 / 1 / 0 / — | **Damage Bonus:** +6 | **Rate of Fire:** Unlimited | **Ammo:** Unlimited (Reactor) | **Cost:** 5,000,000 CR
* **Tactical Role:** Sustained heavy beam weapon that can fire multiple times a round across wide turret arcs.

### 22. CF "Gigant" Heavy Railgun
*The heaviest conventional gun fitted to a Corsair hull. Its heavy tungsten penetrators can snap an armored gunboat's keel from fifty kilometers out, kicking the firing ship hard enough to rattle every bolt aboard.*
* **Mechanism:** Super-heavy keel-mounted magnetic rail barrel cooled by liquid-helium jackets, firing heavy penetrator rods.
* **Size:** Large | **Type:** Unguided | **Dogfight Acc:** — / — / 1 | **Macro Acc (10km):** 4 / 3 / 2 / 1 / 0 | **Special:** Spinal Mount, Railgun | **Damage Bonus:** +15 | **Rate of Fire:** 1 / turn | **Ammo:** 4 | **Cost:** 6,500,000 CR
* **Tactical Role:** Long-range rail artillery reaching out to 50 km on the Macro-Grid, forcing approaching opponents to scatter or burn hard.
