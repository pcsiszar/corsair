# Effects

While succeeding at a test achieves your immediate objective, game mechanics in Corsair invite you to shape the battleground, create tactical openings, and alter the narrative flow of a scene. This is accomplished through **Effects**. Rather than relying solely on standard outcomes, Effects allow you to convert exceptional rolls into dynamic opportunities—turning a single strike into a sweeping attack, driving an opponent backward, or setting up a defensive barrier for an ally.

## Activating Effects

To activate an Effect, you sacrifice **Hits**—dice displaying a result of 8 or higher—rolled during an Action Roll or a Success Roll, depending on the specific Effect's requirements.

Activating an Effect is an exercise in collaborative storytelling between you and the Game Master. The Effect you declare must align logically with your character's action, declared narration, and chosen Attribute Pair. For instance, you cannot use an attack roll with a rifle to push a heavy blast door shut across the room, but you could easily describe forcing an enemy backward into cover or shooting out a control panel. The GM retains final discretion on whether an Effect fits naturally into the unfolding fiction.

## Action Effects

Action Effects are activated during your **Action Roll**. By setting aside Hits before moving on to resolve your Success Roll, you can manipulate the immediate environment or extend the reach of your action:

* **Chain Effect:** When performing an action directed at a single target out of several eligible choices—most commonly during combat—you may spend Hits on a **Chain Effect**. For each Hit you sacrifice from your Action Roll, you select one additional eligible target to include in the action. When chaining a Complex Test, perform a single Success Roll using the lower Attribute; the highest die applies individually to every target caught in the chain. You cannot chain actions that naturally affect multiple targets by default. Furthermore, if the base action requires expending a specific resource (such as ammunition, power cells, or consumable gear), you must pay that resource cost separately for each chained target. When making a ranged attack, you can only chain targets in the same range band, and the combined use of Chain and Crit effects cannot exceed your weapon's Rate of Fire (RoF).
* **Upgrade and Downgrade Effect:** When your action creates a clear situational advantage for yourself or an impending disadvantage for an enemy, you can activate an **Upgrade or Downgrade Effect**. Each Hit spent from your Action Roll allows you to step up or step down a die on subsequent tests related to that altered circumstance. If you are resolving a Complex Test, you may apply this effect immediately to step up dice on your own upcoming Success Roll without needing to specify the situational advantage.
* **Blocker Effect:** If your narration aims to hinder, interrupt, or prevent an enemy from carrying out a specific future action, you can establish a **Blocker Effect**. For every **2 Hits** you sacrifice from your Action Roll, you set aside 1 Hit to create a pool of defensive dice. When an opponent attempts the blocked action, each set-aside Hit negates the single highest die from their test pool before resolving. Once a set-aside Hit negates an opponent's die, that set-aside Hit is expended. The Blocker Effect persists until all set-aside Hits are exhausted. If an opponent attempts to perform an action that normally does not require a test (such as opening a latch or standing up), the Blocker forces them to execute a **Simple Test** first; failing to eliminate all set-aside Hits prevents them from completing the action.

## Success Effects

Success Effects are activated during your **Success Roll**, allowing you to amplify the effectiveness or intensity of an action that has already proven successful:

* **Crit Effect:** The primary Success Effect across all Success Rolls. For every Hit (8+) sacrificed from your Success Roll pool, you add **+2 Success Points** directly to your highest remaining die value.
* **Push Effect:** Leverage raw momentum or physical force to reposition a target. For each Hit sacrificed from your Success Roll, you knock or force the target backward by up to 4 meters. If solid terrain blocks the target's path, it slams into the obstacle, adding a flat **+3 damage** per blocked 4-meter push to an attack's damage total. If you wish to maintain pressure or stay in close proximity, you may move along with the target as they are displaced without spending additional movement. Push Effects can only be activated if **Strength** (or a similar physical power attribute) is included in the test's Attribute Pair; they cannot be activated with tests relying solely on finesse, mental, or social attributes.

## Removing Effects

A character may attempt to cleanse an active effect, such as Blocker or Downgrade effects, given that their attempt makes logical sense within the narrative. To do so, they perform a Simple Test with whatever Attribute Pair the GM deems suitable, and for each hit, they remove one level of an active effect.

## Sustained Effects

Certain Effects can be sustained over time rather than depleting after a single use. An Effect can become a **Sustained Effect** whenever there is an active physical object (such as magnetic restraints, deployed gear, a smoke screen, or specialized equipment) or an ongoing continuous action sustaining it.
When an Effect is sustained, any set-aside Hits or mechanical benefits do not deplete when triggered. Instead, the full pool of set-aside Hits or advantages resets after each affected action or attempt.
Sustained Effects can be applied to any Effect type where continuous operation makes logical narrative sense—most commonly Blocker Effects or ongoing Upgrade/Downgrade Effects.
A Sustained Effect can be removed just like a regular Effect. In addition, simple narrations can also cause the source of the effect to cease its proper function (like an ally simply cutting the restraints you were bound by that were the source of the Blocker effect).
A Sustained Blocker is removed as soon as an action it was meant to block is successfully resolved, despite the Blocker. For example, a guard seeing through a disguise or a prisoner breaking free of their restraints.

## Example

> Jax finds himself cornered in the wilderness by a pack of three local predators closing in on him with nasty claws and even nastier teeth.
> 
> The Corsair draws a Piercing **Stiletto** (+0 Damage Bonus, favored pair **Agility + Finesse**) and strikes first with **Agility (3) + Finesse (5)**, rolling `[3, 5, 8, 8, 9]` on his Action Roll. One Hit succeeds on the attack, and he spends his two extra Hits on a **Chain Effect** to include two additional targets—meaning all three beasts get a taste of his blade.
> 
> Selecting 3 dice from his Action Roll pool for his **Success Roll** (matching his lower Attribute, **Agility 3**), Jax rolls `[6, 9, 10]`. His highest result is a `10`, which he could bank for a **Gambit**, but decides to keep on the attack instead. He sacrifices the `9` Hit to activate a **Crit Effect**, adding +2 Success Points. Adding his `+3` Favored Pair Damage Bonus (equal to his lower Attribute, **Agility 3**), Jax deals `10 + 2 + 3 = 15` damage to each predator, for 45 damage across the pack.

## Summary: Tests & Dice Modifiers

| Mechanic | Dice Pool / Limit | Resolution & Key Rule |
| --- | --- | --- |
| **Simple Test** | Higher Attribute in `d10`s | Binary outcome: at least one `8+` (a **Hit**) succeeds; otherwise fails. |
| **Success Test** | Higher Attribute in `d10`s | Automatic success; highest single die rolled equals your **Success Points**. |
| **Complex Test** | Action: Higher Att; Success: Lower Att | Two-step roll: `8+` on Action Roll succeeds, then highest die of Success Roll sets quality. |
| **Upgrade** | Step `d10` → `d12` (cap 6 net) | Improves Hit odds; once all dice are `d12`, each further Upgrade adds `+1d10`. |
| **Downgrade** | Step `d10` → `d8` (cap 6 net) | Cancels Upgrades 1-to-1; once all are `d8`, removes `1d8` (floor: roll `2d8`, keep lower). |
| **Gambit** | Bank max die (cap 4; start at 0) | Spend anytime to add die to pool; **either spend or gain Gambit on a test, never both**. |
| **Contest** | Defender rolls Simple Test (`1 AP`) | Each `8+` Hit eliminates the highest die from the contested roll; eliminating all `8+` resists. |
| **Teamwork** | Shared goal & proximity (`1 AP` each) | Roll simultaneously and freely swap dice between pools; defenders get **Defender's Advantage**. |

## Summary: Scene Pacing & Action Economy

| Scope / Rule | Timeframe & Cost | Operational Flow |
| --- | --- | --- |
| **Day to Day** | Days to weeks (`3 AP` / round) | Broadest zoom for interplanetary transit, ship repairs, and extended downtime. |
| **Place to Place** | Minutes to hours (`3 AP` / round) | Mid-level zoom for exploring stations, asteroid fields, or crime scenes. |
| **Moment to Moment** | ~10–20 seconds (`3 AP` / round) | Tactical zoom for firefights, frantic chases, and tense negotiations. |
| **Action Points (AP)** | `3 AP` / round; swap after `2+ AP` | Every Test, Contest, or Teamwork contribution costs `1 AP`; players always act first. |
| **Delayed Action** | `1 AP` on setup (`0 AP` on trigger) | Declare Trigger, Planned Action (`1 AP`), and Timing (Before or After); expires at round end. |
| **Zooming In / Out** | Narrative transition by GM | Zooming in refills narrow AP to `3` (keeps broad Effects); zooming out drops narrow Effects. |

## Summary: Tactical Effects

| Effect | Roll Stage | Hit Cost | Mechanical Result |
| --- | --- | --- | --- |
| **Chain** | Action Roll | `1 Hit` per extra target | Adds 1 eligible target in range band (combined Chain + Crit cannot exceed weapon RoF). |
| **Upgrade / Downgrade** | Action Roll | `1 Hit` per step | Steps a die up/down on a related test (or immediately steps up your own Success Roll). |
| **Blocker** | Action Roll | `2 Hits` per Blocker die | Sets aside `1 Hit` to cancel an opponent's Hit; forces Simple Test on normally free actions. |
| **Crit** | Success Roll | `1 Hit` (`8+`) per trigger | Adds `+2 Success Points` directly to your highest remaining die value. |
| **Push** | Success Roll | `1 Hit` per 4 meters | Knocks target back up to `4 m` (requires Strength or physical power Attribute in pair). |
| **Sustained** | Any Effect | Standard Effect cost | Set-aside Hits or modifiers reset after each trigger until source is broken or cleansed. |
