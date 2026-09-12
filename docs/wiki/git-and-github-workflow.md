This guide explains how the SnooX programming team uses **Git and GitHub** to work on the robot code together.

The **Windows Setup Guide** handles installation and initial configuration. This guide is the day-to-day workflow you should follow when working on SnooX.

The important idea is:

```text
main
  ↓
create your branch
  ↓
write and test code
  ↓
commit
  ↓
push
  ↓
Pull Request
  ↓
code review
  ↓
merge into main
```

For a competition robot, `main` should remain stable and usable.

---

# 1. Git, GitHub, and GitHub Desktop

It is important to understand what each tool does.

## Git

**Git** is the version-control system.

It runs on your computer and tracks changes to the SnooX code.

Git lets you:

- create branches
- see changes
- create commits
- switch between versions
- merge changes
- communicate changes with GitHub

## GitHub

**GitHub** hosts the shared SnooX repository online.

The repository is:

```text
eyus00/snoox
```

GitHub is where the team shares branches and Pull Requests.

## GitHub Desktop

GitHub Desktop is a graphical interface for Git.

You can use it to:

- see changed files
- switch branches
- create branches
- commit changes
- pull changes
- push branches
- create Pull Requests

You can use either GitHub Desktop or Git commands.

You should still understand the Git commands because VS Code and other development tools work directly with Git.

---

# 2. Your local repository

After setup, your local repository is:

```text
C:\Users\<your-username>\Documents\GitHub\snoox
```

This is your working copy of the SnooX repository.

A simplified view is:

```text
Your computer
│
└── Documents
    └── GitHub
        └── snoox
             │
             ├── robot code
             ├── project files
             └── .git
```

The `.git` folder contains Git's information about the repository.

**Do not delete `.git`.**

---

# 3. The `main` branch

The shared branch is:

```text
main
```

`main` should represent the stable version of the robot code.

It is the branch that the team ultimately merges approved work into.

Do not normally write experimental or unfinished code directly on `main`.

Instead, create your own branch.

---

# 4. What is a branch?

A branch is your isolated workspace for a particular task.

For example:

```text
main
│
├── feature/drive-control
├── feature/intake
├── feature/autonomous
├── feature/odometry
└── fix/turning-error
```

You can make changes on:

```text
feature/intake
```

without immediately changing:

```text
main
```

This allows multiple programmers to work at the same time.

---

# 5. Branch names

The `/` in a branch name is just a naming convention.

For example:

```text
feature/autonomous
```

is one complete branch name.

The `/` does not mean that `feature` is a folder.

## New features

Use:

```text
feature/drive-control
feature/intake
feature/outtake
feature/autonomous
feature/odometry
feature/pid
feature/controller-layout
```

## Bug fixes

Use:

```text
fix/drive-drift
fix/intake-jam
fix/autonomous-timing
fix/odometry-error
```

## Refactoring

Use:

```text
refactor/drive-system
refactor/subsystems
```

Avoid:

```text
john-branch
test
stuff
new
branch1
my-code
final
final-final
```

The branch name should describe **what is being changed**, not who is doing it.

---

# 6. Starting a new programming task

Before starting a new task, make sure your local `main` is up to date.

First switch to `main`:

```powershell
git switch main
```

Then download the latest changes:

```powershell
git pull
```

Your local `main` now matches the latest version available from GitHub.

Now create your feature branch.

For example, if you're working on autonomous:

```powershell
git switch -c feature/autonomous
```

You are now on:

```text
feature/autonomous
```

Check:

```powershell
git branch
```

You should see:

```text
* feature/autonomous
  main
```

The `*` indicates your current branch.

---

# 7. Why you update `main` first

Imagine that another programmer merged changes yesterday:

```text
main
  ↓
new drivetrain changes
```

If you create your branch from an old version of `main`, your work starts from outdated code.

The normal process is therefore:

```text
Update main
    ↓
Create branch
    ↓
Start work
```

Use:

```powershell
git switch main
git pull
git switch -c feature/my-task
```

at the beginning of each new task.

---

# 8. Work on the robot code

Now work normally in VS Code.

Examples of programming tasks include:

- Drivetrain control
- Intake control
- Outtake control
- Autonomous routines
- PID control
- Odometry
- Sensors
- Controller mappings
- Subsystems
- Match strategy implementation

Keep your changes focused on the task your branch is supposed to address.

For example:

```text
feature/intake
```

should primarily contain intake-related changes.

Do not use one branch for:

```text
intake + drivetrain + autonomous + controller redesign
```

unless those changes are genuinely part of the same task.

---

# 9. Test your changes

Robot code needs to be tested both as software and on the actual V5 robot.

The basic process is:

```text
Write code
   ↓
Build
   ↓
Check errors
   ↓
Download to V5 Brain
   ↓
Test on robot
```

For changes that control motors, sensors, or other physical hardware, test carefully and use the team's normal robot-testing procedure.

A program compiling successfully does not prove that it behaves correctly on the robot.

---

# 10. Check what changed

Before committing, check Git's view of your working directory:

```powershell
git status
```

This shows:

- which branch you are on
- modified files
- new files
- deleted files
- files that are ready to be committed

Then inspect the actual code changes:

```powershell
git diff
```

Review the changes before committing.

VS Code also provides a graphical Git interface under:

```text
Source Control
```

or:

```text
Ctrl + Shift + G
```

You should know what you are committing before you commit it.

---

# 11. Commit your work

When you have completed a logical piece of work, create a commit.

First stage the changes:

```powershell
git add .
```

Then create the commit:

```powershell
git commit -m "Add autonomous intake routine"
```

A **commit** is a checkpoint in Git history.

For example:

```text
commit 1
    Add drivetrain control

commit 2
    Add intake control

commit 3
    Tune autonomous turning
```

This makes it possible to understand how the project changed over time.

---

# 12. Good commit messages

Good commit messages describe the change.

Examples:

```text
Add intake control
Fix drivetrain turning
Add autonomous scoring routine
Tune drive PID
Add controller intake mapping
Fix odometry reset
Add sensor calibration
```

Bad commit messages:

```text
update
stuff
changes
test
asdf
final
```

Someone reading the Git history should be able to understand what a commit did without opening every file.

---

# 13. Push your branch

After committing, your branch exists on your computer.

For example:

```text
feature/autonomous
```

Push it to GitHub:

```powershell
git push -u origin feature/autonomous
```

The `-u origin feature/autonomous` part connects your local branch to the corresponding remote branch.

After the first push, you can normally use:

```powershell
git push
```

Your branch will now appear on GitHub.

---

# 14. Create a Pull Request

Once your branch has been pushed to GitHub, you need to create a **Pull Request (PR) on the GitHub website**.

**This step is done in your web browser on GitHub, not in PowerShell or the terminal.**

### Step 1 — Open the SnooX repository

Go to the SnooX repository on GitHub:

```text
https://github.com/eyus00/snoox
```

Make sure you are signed into the GitHub account that has access to the repository.

### Step 2 — Open your branch

On the repository page, use the **branch selector** to find your branch.

For example:

```text
feature/autonomous
```

You should see the code and commits you pushed from your computer.

### Step 3 — Create the Pull Request

GitHub will often show a message such as:

```text
feature/autonomous had recent pushes
Compare & pull request
```

Click **Compare & pull request**.

If you do not see this button, open the repository's **Pull requests** tab and select **New pull request**.

### Step 4 — Check the branches

On the Pull Request page, make sure the branches are:

```text
base: main
compare: feature/autonomous
```

This means:

```text
feature/autonomous → main
```

Your feature branch is the branch containing your changes, and `main` is the branch you are asking to merge those changes into.

### Step 5 — Describe your changes

Give the Pull Request a clear title.

For example:

```text
Add autonomous intake routine
```

In the description, briefly explain:

- What you changed
- Why you changed it
- How you tested it
- Anything the reviewer should pay attention to

For example:

```text
Added the intake sequence used during autonomous.

Tested:
- Code builds successfully
- Autonomous routine tested on the V5 robot

Notes:
- Intake timing may need further tuning
```

### Step 6 — Submit the Pull Request

When everything looks correct, click:

```text
Create pull request
```

The Pull Request now exists on GitHub and is ready for the team to review.

> **Important:** Creating a Pull Request is a GitHub website action. You do not type a `git pull request` command into PowerShell.

A Pull Request means:

> I've made these changes and would like the team to review them before they become part of the main robot code.

A Pull Request is the team's review point.

Do not merge significant robot changes into `main` without the team's normal review.

---

# 15. What should be checked in a Pull Request?

Another programmer should review the changes.

For robot code, check:

- Does the code do what it is supposed to?
- Does it affect another subsystem?
- Does it work with the existing controller mappings?
- Could it interfere with autonomous?
- Could it cause motors to behave unexpectedly?
- Are sensor values handled correctly?
- Could it introduce timing problems?
- Does it work on the actual robot?
- Is the code understandable to the rest of the programming team?
- Does the change belong in this branch?
- Are there unrelated changes that should not be included?

For significant robot changes, **test on the actual robot before merging**.

---

# 16. Merging a Pull Request

Once the Pull Request has been reviewed and approved, it can be merged into:

```text
main
```

After the merge, the updated history is:

```text
main
  │
  ├── previous work
  │
  └── approved feature
```

The merged code is now part of the shared stable project.

---

# 17. After your Pull Request is merged

Once your Pull Request has been merged:

```powershell
git switch main
```

Then:

```powershell
git pull
```

Your local `main` now contains the latest version.

Do not continue working on the old feature branch for your next unrelated task.

Start a new branch from the updated `main`:

```powershell
git switch -c feature/next-task
```

---

# 18. The complete normal workflow

## Step 1 — Update `main`

```powershell
git switch main
git pull
```

## Step 2 — Create a branch

```powershell
git switch -c feature/my-task
```

## Step 3 — Write and test the code

Work in VS Code.

Build and test the project.

Test on the robot when appropriate.

## Step 4 — Check your changes

```powershell
git status
git diff
```

## Step 5 — Commit

```powershell
git add .
git commit -m "Describe what you changed"
```

## Step 6 — Push

```powershell
git push
```

## Step 7 — Create a Pull Request on GitHub

**Do this on the GitHub website, not in PowerShell/CMD.**

1. Open the **SnooX repository** on GitHub.
2. Open your pushed branch, for example:
   ```text
   feature/my-task
   ```
3. Click **Compare & pull request**.

   If the button does not appear, go to **Pull requests → New pull request**.
4. Check that:
   ```text
   base: main
   compare: feature/my-task
   ```
5. Add a clear title and description explaining your changes and how you tested them.
6. Click **Create pull request**.

The result should be:

```text
feature/my-task → Pull Request → main
```

## Step 8 — Review

Another programmer reviews the code and tests it when appropriate.

## Step 9 — Merge

Merge the Pull Request after it has been approved.

## Step 10 — Update local `main`

```powershell
git switch main
git pull
```

Then create a new branch for your next task.

---

# 19. GitHub Desktop vs Git commands

You can use **GitHub Desktop** for many Git operations instead of the terminal.

| Task | Git command | GitHub Desktop |
|---|---|---|
| View changes | `git diff` | Changes tab |
| Create branch | `git switch -c ...` | Branch → New Branch |
| Switch branch | `git switch ...` | Current Branch menu |
| Commit | `git commit` | Commit button |
| Push | `git push` | Push origin |
| Pull | `git pull` | Fetch/Pull |
| Create PR | — | Create Pull Request (opens GitHub) |

It is completely fine to use GitHub Desktop.

The important thing is understanding what the operation is doing.

For example:

```text
Pull = get changes from GitHub
Push = send your committed changes to GitHub
Commit = create a local checkpoint
Branch = separate line of development
Merge = combine approved changes
```

---

# 20. Important team rules

## Rule 1 — Don't work directly on `main`

`main` is shared by everyone.

Use a feature or fix branch.

---

## Rule 2 — Update `main` before starting work

Always:

```powershell
git switch main
git pull
```

before creating your next branch.

---

## Rule 3 — One task per branch

For example:

```text
feature/intake
```

should focus on the intake.

Do not put unrelated drivetrain, autonomous, and controller changes into the same branch.

---

## Rule 4 — Test robot code

Code that works in theory is not necessarily code that works on the robot.

Important changes should be tested on the actual V5 robot.

---

## Rule 5 — Don't merge untested robot code

Especially before a competition, avoid putting experimental code into `main` without testing it.

---

## Rule 6 — Don't commit secrets

Never commit:

```text
passwords
API keys
tokens
private keys
```

---

## Rule 7 — Don't force-push shared branches

Avoid:

```powershell
git push --force
```

especially on:

```text
main
```

Force-pushing can rewrite shared Git history.

---

## Rule 8 — Keep commits meaningful

A commit should represent a useful checkpoint.

---

## Rule 9 — Communicate large changes

If you're about to significantly change something like:

- drivetrain architecture
- autonomous framework
- subsystem structure
- controller architecture

tell the other programmers.

Two people independently rewriting the same subsystem can create difficult merge conflicts.

---

# 21. Before competitions

Before a competition, `main` should represent the version of the robot code that the team considers **competition-ready**.

Avoid experimenting directly on `main`.

Instead:

```text
main
│
├── feature/new-auton
├── feature/new-intake
└── experiment/new-pid
```

Test experimental changes separately.

Only merge them into `main` once the team agrees that they are ready.

This makes it much easier to return to a known-good version if an experiment does not work.

---

# 22. Useful Git commands

## Check what changed

```powershell
git status
```

## Show current branch

```powershell
git branch --show-current
```

## List branches

```powershell
git branch
```

## Switch branches

```powershell
git switch main
```

## Create a branch

```powershell
git switch -c feature/my-feature
```

## Get the latest version

```powershell
git pull
```

## See changes

```powershell
git diff
```

## Stage changes

```powershell
git add .
```

## Commit

```powershell
git commit -m "Describe the change"
```

## Push

```powershell
git push
```

## View history

```powershell
git log --oneline
```

---

# 23. Troubleshooting

## `git` is not recognized

Close and reopen PowerShell or VS Code.

Then:

```powershell
git --version
```

If it still does not work:

```powershell
where.exe git
```

If Git was installed with Scoop:

```powershell
scoop install git
```

---

## `scoop` is not recognized

Close PowerShell and open it again.

Then:

```powershell
scoop --version
```

---

## `python` is not recognized

Check:

```powershell
python --version
```

If Python is not installed:

```powershell
scoop install python
```

Then restart your terminal and try again.

---

## `code` is not recognized

You can simply open VS Code normally.

Select:

```text
File → Open Folder
```

Then select:

```text
Documents\GitHub\snoox
```

---

## The VEX icon is missing in VS Code

Open:

```text
Ctrl + Shift + X
```

Search:

```text
VEX Robotics
```

Confirm that the official VEX Robotics extension is installed.

Restart VS Code if necessary.

---

## SnooX doesn't appear in GitHub Desktop

Check:

1. You're signed into GitHub Desktop.
2. You're using the correct GitHub account.
3. You're part of the coder/programming team.
4. Your GitHub account has been added as a collaborator.

If you're supposed to have access, ask the project administrator to add your GitHub account as a collaborator.

---

## I accidentally made changes on `main`

**Stop before committing or pushing.**

Don't panic.

Tell another programmer or the team lead.

The important thing is:

**Do not immediately push the changes to `main`.**

The correct way to move the work onto a feature branch depends on whether you have already committed anything, so handle this with the team lead rather than randomly running Git commands.

---

## I have merge conflicts

Don't randomly delete code to make the conflict disappear.

A merge conflict means Git needs you to decide which changes should remain.

Open the conflicted files in VS Code.

Discuss the intended result with the other programmer.

Resolve the conflict.

Then test the robot code.

After the resolution has been tested, commit the result.

---

# 24. Quick Reference

## Start a task

```powershell
git switch main
git pull
git switch -c feature/my-task
```

## Work

Edit and test the robot code.

## Check

```powershell
git status
git diff
```

## Commit

```powershell
git add .
git commit -m "Describe what you changed"
```

## Upload

```powershell
git push
```

## Create Pull Request

**Switch from PowerShell to your web browser for this step.**

On the **GitHub website**:

1. Open the `eyus00/snoox` repository.
2. Open your pushed branch.
3. Click **Compare & pull request**.
4. Make sure the Pull Request is:
   ```text
   feature/my-task → main
   ```
5. Add a title and description.
6. Click **Create pull request**.

## After merging

```powershell
git switch main
git pull
```

Then create a new branch for the next task.

---

# 25. The SnooX programming workflow

```text
                         GITHUB
                            │
                          main
                            │
            ┌───────────────┼───────────────┐
            │               │               │
            ▼               ▼               ▼
     feature/intake   feature/auton   feature/drive
            │               │               │
            ▼               ▼               ▼
       Programmer      Programmer      Programmer
            │               │               │
            └───────────────┼───────────────┘
                            │
                     Pull Requests
                            │
                            ▼
                       Code Review
                            │
                            ▼
                          main
                            │
                            ▼
                    Competition Robot
```

## Remember

**`main` = shared stable code**

**Branch = your isolated workspace**

**Commit = save a checkpoint**

**Push = upload your branch**

**Pull = update your local repository**

**Pull Request = ask the team to review your work**

**Merge = add approved work to `main`**

For a competition robot, the most important rule is:

> **Don't experiment directly on `main`. Branch, test, review, then merge.**
