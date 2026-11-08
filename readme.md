# Snoox Rules

---

## I. Decision & Leadership

### Captain's Final Decision
- The Captain has the responsibility and authority to make final decisions.

### The "Disagree & Commit" Rule
- If agreement cannot be reached after a brief sync meeting, the Captain makes the final decision within 15 minutes.
- Once a decision is finalized, everyone must fully commit to executing it.

### Team Structure
- At least two full-stack engineers must be part of the team.

---

## II. Communication & Psychological Safety

### Constructive Criticism
- All criticism must be directed towards the robot, the design, or the engineering process — never the person.

### Respect Everyone
- Respect everyone's voice and presence.
- Ignoring someone — whether it is a technical idea, a call for help, or a simple daily greeting — is strictly unacceptable. (See the Safe Place Rule.)

### Efficient Communication
- Communicate efficiently and respectfully.
- Do not interrupt others during sync meetings. Raise your hand and wait for your turn to speak.

---

## III. Plans & Execution

### Milestones and Sync Meetings

- Maintain a milestone-level plan for the entire season, organized monthly.
- Maintain a detailed plan for the upcoming two weeks, with clear deliverables.
- No task plan should exceed two weeks. Longer tasks must be broken down into smaller, manageable tasks.

At the beginning of every week, a sync meeting will be held (this can also be directly recorded to the Engineering Notebook).

The meeting must cover:

1. What did we accomplish last week?
2. What are we planning to accomplish over the next two weeks?
3. Is the current plan still applicable?
4. Are there any challenges or blockers?

- Interfering with other tasks is only allowed during a sync meeting or through the Unblock System.

### Task Division and Deadlines

**1. Single Ownership**

- Each team member is strictly responsible for ONE primary task at a time.

**2. Collaborative Deadline Alignment**

- Deadlines must NOT be imposed single-handedly by the Captain, nor freely chosen by the task owner.
- **Process:** The Captain proposes a target date based on the team's overall milestones, while the Task Owner evaluates the actual engineering workload. Both parties must agree on a realistic final deadline.
- **Scope Trade-off:** If a deadline MUST be shortened, the task scope MUST be reduced accordingly. Cut non-core features instead of overworking team members.

**3. Data-Driven Pushback**

- If a Task Owner disagrees with a plan or deadline, they must present technical data or logical constraints.
- Example: "Machining takes 2 days + testing takes 1 day."

### [TWO-WEEK PLAN] Format

Use the following template when assigning a new primary task:

```text
[TWO-WEEK PLAN] Sprint #X (Date: YYYY.MM.DD - YYYY.MM.DD)

1. Task Name:
   [e.g., Autonomous Intake & Scoring Mechanism]

2. Core Objective (Deliverable):
   [e.g., Successfully intake and score at least 3 rings in 15 seconds consistently.]

3. Task Owner:
   Task Owner: [@Member]
   Support: [@Member]

4. Final Checkpoint / Deadline:
   [e.g., Exact date and time, e.g., Oct 30, 7:30 PM]
```

---

## IV. Ownership Replacement

### Transparency First

- Missing a deadline due to unexpected technical problems is ACCEPTABLE, provided a `[BLOCKER]` message was posted beforehand.
- Missing a deadline without any prior communication or `[BLOCKER]` message is UNACCEPTABLE.

### The 2-Strike Replacement Rule

- **Strike 1:** A formal warning and mandatory sync review.
  - What happened?
  - Why was no `[BLOCKER]` posted?
  - How can this be prevented in the future?

- **Strike 2:** The member automatically loses Primary Ownership of that module.

- **Action:** The Captain reassigns the task or takes over directly. The original owner moves into a supporting role (Co-Pilot) until reliability is restored.

### Valid vs. Invalid Excuses

- Personal workload and schoolwork MUST be raised during the sync meeting to reduce the risk of missing deadlines.
- Do NOT wait until after missing a deadline to report foreseeable problems.
- If something unexpected happens, inform the group before the deadline.

---

## V. Unblock System & Kill-Switch Rule

### Unblock System

- Anyone who identifies a serious problem that prevents the team from following the agreed plan must send a `[BLOCKER]` message in the group chat ASAP.
- After discussion, the person who posted the `[BLOCKER]` message must send a `[Resolved] Blocker Update`, including:
  - Chosen Solution
  - Action Items
  - Next Checkpoint

### [BLOCKER] Post Format

Use the following template when reporting a serious issue:

```text
[BLOCKER] Issue Escalation!

1. Problem:
   [Briefly describe what is broken or stuck.]

2. Solutions & Attempts:
   Solution 1 (Tried): [What you tried and why it didn't work.]
   Solution 2 (Proposed): [Potential fix]
      Pros: [...]
      Cons: [...]

   Note: If you're unsure about possible solutions, tag someone to brainstorm with you!

3. Who Needs to Be Involved:
   [@Member / @Sub-team]

4. Expected Resolution Deadline:
   [e.g., Today by 6:00 PM / Before the next sync meeting]
```

### [Resolved] Blocker Update Format

Use the following template after a blocker has been discussed and a solution has been chosen:

```text
[Resolved] Blocker Update:

1. Chosen Solution:
   [Plan A, tested first]
   [Plan B, backup plan]

2. Action Items (Who Does What):
   @A: [Action item with deadline, e.g., Saw the C-Channel to 10 holes (By 4:00 PM)]
   @B: [Action item with deadline, e.g., Re-calibrate the gyro sensors once hardware is ready (By 5:30 PM)]

3. Next Checkpoint:
   [e.g., Test drive at 6:00 PM today]
```

### Kill-Switch Rule

**1. No "Sunk Cost" Extensions**

- We do NOT grant extensions simply because "we have already spent so much time on it."
- Unless there is a clear, data-backed fix that can be implemented within 15 minutes, Plan A is officially DEAD.

**2. Recognize Architectural Dead-Ends**

- If a problem is caused by a fundamental hardware or architectural mistake (e.g., inherent high friction, structural instability, or motor torque limitations), stop tweaking minor components.
- Do NOT attempt Plan B, C, or D on a fundamentally broken structure.

**3. Immediate Architectural Pivot**

- If an entire subsystem fails to meet its core performance metric after one full timebox (two weeks), the team MUST abandon the current mechanism concept entirely (or listen to the decision of an emergency meeting, see below).
- Example: Scrap the linear lift and pivot to a four-bar mechanism.
- Switch immediately to a proven, simpler, and lower-risk alternative architecture.

**4. Captain's Final Call**

- If there is still disagreement about the new architecture, the Captain makes the final decision within 15 minutes.
- No further arguments after the decision is finalized.
- Remember: In VEX, a simple, fully working mechanism ALWAYS beats an over-engineered, unreliable one on the field!

**5. Emergency Meeting Rule**

- If the same issue triggers multiple `[BLOCKER]` posts and the task completion duration reaches twice the original plan, an emergency meeting must be held.
- The purpose is to determine whether the issue is caused by an architectural or design mistake.
- Everyone is allowed to share their opinions, but the Captain has the final decision on whether to pivot.

---

**Snoox — Build Simple. Build Reliable. Build Together.**