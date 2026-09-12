**Game Manual:** 2026–2027 Override, Version 2.0

## 1. Robot Size & Construction

- Starting Robot size: **18 × 18 × 18 in**
- Robot must fit within the required starting configuration at the beginning of a Match.
- Robot must pass official inspection before competing.
- Only **one Robot** may be used by a Team.
- Robot must use **one V5 Brain**.
- Robot must use legal V5 components and electronics.
- All mechanisms and configurations must remain legal throughout the Match.

**RED LINE:** Do not design a mechanism that requires the Robot to start outside the allowed 18 × 18 × 18 in volume.

---

## 2. Motor & Power Limits

- Maximum total motor power: **88 W**
- The limit applies to the combined power of the Robot's V5 Smart Motors.
- Motors that are installed but not connected still count toward the limit.
- Only legal V5 Smart Motors connected through Smart Ports may be used with the V5 Brain.

**RED LINE:** Total motor power must never exceed **88 W**.

**Design implication:** Motor allocation should be decided early because additional motors cannot simply be added later without checking the total power limit.

---

## 3. Scoring

| Scoring Action | Points |
|---|---:|
| Autonomous Bonus | **12** |
| Alliance-colored Pin | **5** |
| Owned yellow Pin | **10** |
| Robot ending in Midfield | **8** |

### Scoring considerations

- Autonomous scoring is worth **12 points**, making a reliable Autonomous routine important.
- Yellow Pins are worth more per object than Alliance-colored Pins.
- A Robot finishing in Midfield during the Endgame can earn **8 points**.
- Scoring conditions must be satisfied at the appropriate scoring evaluation.

---

## 4. Possession Limits

### Maximum possession

**1 Pin + 1 Cup**

- A Robot may possess a maximum of:
  - **1 Pin**
  - **1 Cup**
- Possession is based on the Robot having control or support of the object, not simply touching it.
- If a Robot exceeds the possession limit, it must immediately correct the situation.

**RED LINE:** Intake and storage mechanisms must not intentionally control more than **1 Pin + 1 Cup**.

**Design implications:**

- Avoid mechanisms that can unintentionally collect multiple objects.
- Consider how objects move through intakes, conveyors, and scoring mechanisms.
- Make sure the Robot can release an object quickly if necessary.

---

## 5. Alliance Goals & Protected Areas

- Opposing Alliance Goals are protected.
- Do not intentionally interact with an opposing Alliance Goal.
- Do not intentionally manipulate Scoring Objects on an opposing Goal.
- Do not use the Robot to strategically interfere with protected Goals.

**RED LINE:** Robot mechanisms should not rely on contacting or manipulating an opposing Alliance Goal.

**Design implication:** Consider the position and movement of arms, intakes, lifts, and other mechanisms around protected Goals.

---

## 6. Match Loads

- Match Loads are introduced through the Alliance's Loader.
- Legal Match Loads include:
  - One Pin
  - One Cup
  - Nested Cup + Pin
- Match Loads must be introduced according to the Loader rules.
- The appropriate Alliance Robot must remove the Match Load through the permitted opening.
- Match Loading must not interfere with the opposing Alliance.

**RED LINE:** Never intentionally use or interfere with the opposing Alliance's Loader.

---

## 7. Autonomous Period

- Drivers cannot control the Robot during Autonomous.
- The Robot must operate using its programmed instructions.
- Autonomous actions must follow all other game rules.
- Do not intentionally interfere with the opposing Alliance's Autonomous.
- Autonomous routines should be designed to avoid accidental violations.

**Design implication:** Autonomous should be tested for both scoring reliability and unintended interactions with protected areas or opposing Robots.

---

## 8. Driver Control

Drivers must:

- Remain in the Alliance Station.
- Operate only their own Robot.
- Not reach into the Field.
- Not intentionally contact Field Elements or Scoring Objects from outside the permitted areas.
- Follow all game rules during Driver Control.

### Defensive restrictions

- Do not intentionally damage an opposing Robot.
- Do not intentionally entangle another Robot.
- Do not intentionally tip an opposing Robot.
- Do not force another Robot into committing a violation.
- Do not hold an opposing Robot beyond the permitted **three-count**.

**RED LINE:** Defensive strategy must not depend on damaging, trapping, or illegally restricting an opposing Robot.

---

## 9. Endgame

- A Robot can earn **8 points** for ending the Match in the Midfield.
- The Robot must satisfy the requirements for Midfield scoring at the end of the Match.
- Version 2.0 prohibits Robots from placing Scoring Objects on the **Midfield Goal during the Endgame**.

**Design implication:** Endgame mechanisms should prioritize reliable Midfield positioning rather than placing objects on the Midfield Goal.

---

## 10. Safety

- Robot operation must be safe for:
  - Drivers
  - Team members
  - Referees
  - Other Robots
  - Field equipment
- Required safety equipment must be used.
- Mechanisms must not create unnecessary hazards.
- Sharp, loose, or dangerous components should be avoided.

**RED LINE:** A mechanism that is mechanically effective but unsafe is not an acceptable design.

---

## 11. Major Penalty / Disqualification Risks

Pay particular attention to:

- Exceeding the **18 × 18 × 18 in** starting size
- Exceeding the **88 W** motor limit
- Possessing more than **1 Pin + 1 Cup**
- Illegal interaction with protected Goals
- Illegal Match Loading
- Illegal Autonomous interference
- Intentional Robot damage or entanglement
- Holding another Robot beyond the permitted limit
- Forcing another Team into a violation
- Unsafe Robot operation
- Failing Robot inspection
- Repeated or Match-Affecting violations

---

## 12. Design Checklist

Before approving a mechanism or strategy, check:

- [ ] Fits within the starting size requirement
- [ ] Total motor power is ≤ **88 W**
- [ ] Uses only legal components
- [ ] Cannot intentionally exceed **1 Pin + 1 Cup**
- [ ] Does not rely on protected Goal interaction
- [ ] Can be operated legally by the Drivers
- [ ] Does not create an unsafe condition
- [ ] Works within Autonomous restrictions
- [ ] Works within Endgame restrictions
- [ ] Does not depend on an uncertain interpretation of a rule

### Core Principle

**If a design or strategy depends on a questionable interpretation of a rule, stop and verify the rule before building around it.**
