# SnooX — Setup Guide

 This guide will set up your Windows computer so you can work on the **SnooX VEX V5 Robotics Competition Override** robot code with the rest of the programming team.

 Our programming workflow uses:

 - **GitHub** — stores the shared SnooX code
- **Git** — tracks changes to the code
- **GitHub Desktop** — makes Git easier to use
- **VS Code** — our code editor
- **Python** — required for our development tools/project
- **Scoop** — optional, useful for installing software without administrator access

 The goal is for every programmer to have the same repository structure and a reliable workflow for developing robot code.

---

 # 1\. Before you start

 You need:

 - A GitHub account
- Access to the SnooX repository
- Git
- GitHub Desktop
- VS Code
- Python

 You may already have some of these installed.

 **Do not reinstall software that you already have working.**

 If you are part of the **coder/programming team**, you should have been added as a collaborator to the SnooX GitHub repository.

 If you are on the coder team but **cannot see the SnooX repository**, ask the project administrator to add your GitHub account as a collaborator.

---

 # 2\. The SnooX repository

 The shared repository is:

```
eyus00/snoox
```

 This repository contains the team's robot programming project.

 Everyone should work from the same repository rather than creating separate copies of the project.

 Your local copy will be stored in:

```
Documents
└── GitHub
    └── snoox
```

 On Windows, this is normally:

```
C:\Users\<your-username>\Documents\GitHub\snoox
```

 The `<your-username>` part is automatically determined by Windows.

---

 # 3\. Install Scoop

 ## What is Scoop?

 Scoop is a Windows package manager.

 It allows you to install many development tools into your own user account without requiring administrator access.

 This is particularly useful on school computers.

 **Scoop is optional.** If you already have Git, VS Code, and Python installed and working, you don't need to install Scoop just for the sake of having it.

---

 ## Install Scoop

 Open **Windows PowerShell**.

 Do **not** run PowerShell as Administrator.

 Run:

```
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

 If PowerShell asks for confirmation, enter:

```
Y
```

 Then:

```
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
```

 Check that Scoop works:

```
scoop --version
```

 You should see a version number.

 If `scoop` isn't recognized, close PowerShell and open it again.

 > On school-managed computers, IT policies may prevent Scoop or PowerShell scripts from running. If that happens, use the school's approved installation method.

---

 # 4\. Install Git

 First, check whether Git is already installed.

```
git --version
```

 If you see something like:

```
git version 2.x.x
```

 Git is already installed.

 **You don't need to install it again.**

---

 ## If Git isn't installed

 With Scoop:

```
scoop install git
```

 Then:

```
git --version
```

 You should now see a Git version.

 You can check where Git is installed/found:

```
where.exe git
```

 Scoop normally makes Git available through your user PATH automatically.

---

 # 5\. Configure Git

 Git records the author of every commit.

 Set your name:

```
git config --global user.name "Your Name"
```

 Set the email associated with your GitHub account:

```
git config --global user.email "your-email@example.com"
```

 For example:

```
git config --global user.name "Alex Smith"
git config --global user.email "alex@example.com"
```

 Check your settings:

```
git config --global --list
```

 You should see your name and email.

---

 # 6\. Install GitHub Desktop

 GitHub Desktop provides a graphical interface for Git and is the **recommended way for beginners to clone the SnooX repository**.

 ### Download GitHub Desktop

 Download GitHub Desktop for Windows

 GitHub's official documentation currently supports GitHub Desktop on Windows 10 64-bit and later.  GitHub Docs

 Download the **Windows** version and install it.

 GitHub Desktop's normal Windows installer is designed for a per-user installation, so it is suitable for many computers where users don't have administrator access.  GitHub

---

 # 7\. Sign into GitHub Desktop

 Open GitHub Desktop.

 Sign in using your **own GitHub account**.

 Make sure this is the same GitHub account that was added as a collaborator to the SnooX repository.

 Do not use another programmer's account.

---

 # 8\. Check that you can see SnooX

 In GitHub Desktop, select:

```
File → Clone repository
```

 You should see repositories that your GitHub account has access to.

 If you have been added as a SnooX collaborator, **SnooX should appear in the repository list**.

 Select:

```
snoox
```

 You should **not need to paste the repository URL manually**.

---

 # 9\. Choose where to clone SnooX

 In GitHub Desktop, choose the local path:

```
Documents\GitHub
```

 This means the repository will be created as:

```
Documents
└── GitHub
    └── snoox
```

 On a normal Windows installation:

```
C:\Users\<your-username>\Documents\GitHub\snoox
```

 ### Important

 Select:

```
Documents\GitHub
```

 as the **local path**, not:

```
Documents\GitHub\snoox
```

 GitHub Desktop will create the `snoox` folder for you.

 Then click:

```
Clone
```

---

 # 10\. If SnooX doesn't appear

 If you are part of the programming/coder team but don't see SnooX in GitHub Desktop:

 ### Check your GitHub account

 Make sure you're signed into the correct account.

 ### Check your collaborator access

 You must have been added as a collaborator.

 If you are on the coder team and don't have access, ask:

 > "Can you add my GitHub account as a collaborator to the SnooX repository?"

 After access has been granted, restart or refresh GitHub Desktop if necessary.

---

 # 11\. Install VS Code

 If you already have VS Code installed and working:

 **Skip this section.**

 Do not install another copy just because this guide mentions VS Code.

---

 ## If you don't have VS Code

 You can install VS Code normally.

 If you don't have administrator access, you can also use Scoop:

```
scoop bucket add extras
```

 Then:

```
scoop install vscode
```

 Check:

```
code --version
```

---

 # 12\. Install Python

 **Python is required for the SnooX development environment.**

 First check whether you already have it:

```
python --version
```

 If you get a Python version, you may already be set up.

 Also check:

```
pip --version
```

 If Python is not installed, you can install it with Scoop:

```
scoop install python
```

 Then verify:

```
python --version
```

 and:

```
pip --version
```

 > If the SnooX project specifies a particular Python version, use that version rather than automatically installing a different version.

---

 # 13\. Open SnooX in VS Code

 After cloning the repository, open the project in VS Code.

 From PowerShell:

```
cd "$HOME\Documents\GitHub\snoox"
```

 Then:

```
code .
```

 Alternatively, in VS Code:

```
File → Open Folder
```

 Select:

```
Documents\GitHub\snoox
```

---

 # 14\. Verify the setup

 Open the VS Code terminal:

```
Terminal → New Terminal
```

 Check Git:

```
git --version
```

 Check Python:

```
python --version
```

 Then check Git:

```
git status
```

 If `git status` displays information about the SnooX repository, Git is correctly connected to the project.

 Your working directory should be similar to:

```
C:\Users\YourName\Documents\GitHub\snoox
```

---

 # 15\. Understanding what you have now

 Your setup should look like:

```
Windows
│
├── GitHub Desktop
│
├── VS Code
│
├── Git
│
├── Python
│
└── Documents
    └── GitHub
        └── snoox
            ├── robot code
            ├── project files
            └── .git
```

 The `snoox` folder is your **local copy** of the team's GitHub repository.

 The `.git` folder contains Git's information about the repository.

 **Do not delete `.git`.**

---

 # 16\. How our team uses Git

 Git allows multiple programmers to work on SnooX without constantly overwriting each other's work.

 The important concept is **branches**.

 We have a shared branch:

```
main
```

 This should represent the stable version of the robot code.

 Instead of everyone modifying `main` directly, programmers create their own branches.

 For example:

```
main
│
├── feature/drive-control
├── feature/intake
├── feature/autonomous
├── feature/odometry
└── fix/turning-error
```

---

 # 17\. What does the `/` mean?

 For example:

```
feature/autonomous
```

 is **one complete branch name**.

 The `/` does not mean that `feature` is a folder.

 Think of it as a naming convention.

 These are all branch names:

```
feature/intake
feature/autonomous
feature/drive-control
fix/odometry
```

 The prefix tells you what kind of work the branch contains.

---

 # 18\. Recommended branch names for SnooX

 Since we're programming a competition robot, branches should describe the **robot functionality being worked on**.

 ### New features

```
feature/drive-control
feature/intake
feature/outtake
feature/autonomous
feature/odometry
feature/pid
feature/controller-layout
```

 ### Bug fixes

```
fix/drive-drift
fix/intake-jam
fix/autonomous-timing
fix/odometry-error
```

 ### Refactoring

```
refactor/drive-system
refactor/subsystems
```

 Avoid:

```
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

 # 19\. Starting a new programming task

 Before starting a new task, make sure your local `main` is up to date.

 Run:

```
git switch main
```

 Then:

```
git pull
```

 Now create your feature branch.

 For example, if you're working on autonomous:

```
git switch -c feature/autonomous
```

 You are now on:

```
feature/autonomous
```

 Check:

```
git branch
```

 You should see:

```
* feature/autonomous
  main
```

 The `*` indicates your current branch.

---

 # 20\. Work on the robot code

 Now work normally in VS Code.

 For example, you might work on:

 - Drivetrain control
- Intake control
- Autonomous routines
- PID control
- Odometry
- Sensors
- Controller mappings
- Subsystems
- Match strategy implementation

 Keep your changes focused on the task your branch is supposed to address.

---

 # 21\. Check your changes

 Before committing:

```
git status
```

 Then:

```
git diff
```

 VS Code also provides a graphical view under:

```
Source Control
```

 or:

```
Ctrl + Shift + G
```

 Review your changes before committing them.

 This is especially important for robot code because a small change can affect other systems.

---

 # 22\. Commit your work

 When you've completed a logical piece of work:

```
git add .
```

 Then:

```
git commit -m "Add autonomous intake routine"
```

 A commit is a checkpoint in the project's history.

 ### Good commit messages

```
Add intake control
Fix drivetrain turning
Add autonomous scoring routine
Tune drive PID
Add controller intake mapping
Fix odometry reset
```

 ### Bad commit messages

```
update
stuff
changes
test
asdf
final
```

---

 # 23\. Push your branch

 Your branch currently only exists on your computer.

 Upload it to GitHub:

```
git push -u origin feature/autonomous
```

 After the first push, you can normally use:

```
git push
```

 Your branch will now appear on GitHub.

---

 # 24\. Create a Pull Request

 Once your branch is pushed, create a Pull Request:

```
feature/autonomous → main
```

 A Pull Request means:

 > "I've made these changes and would like the team to review them before they become part of the main robot code."

---

 # 25\. Code review matters for robot code

 For a competition robot, don't just merge code because it compiles.

 Another programmer should review the change.

 Check:

 - Does the code do what it is supposed to?
- Does it affect other subsystems?
- Does it work with the existing controller mappings?
- Could it interfere with autonomous?
- Could it cause motors to behave unexpectedly?
- Are sensor values handled correctly?
- Does it introduce timing issues?
- Does it work on the actual robot?
- Is the code understandable to the rest of the programming team?

 For significant robot changes, **test on the actual robot before merging**.

---

 # 26\. After your Pull Request is merged

 Once the Pull Request has been merged into `main`:

```
git switch main
```

 Then:

```
git pull
```

 Your local `main` now contains the latest version.

 For your next task:

```
git switch -c feature/next-task
```

---

 # 27\. The normal SnooX workflow

 This is the workflow to remember.

 ### 1\. Start from updated `main`

```
git switch main
git pull
```

 ### 2\. Create a branch

```
git switch -c feature/my-task
```

 ### 3\. Write/test the code

 Work in VS Code and test on the robot as appropriate.

 ### 4\. Check your changes

```
git status
git diff
```

 ### 5\. Commit

```
git add .
git commit -m "Describe what you changed"
```

 ### 6\. Push

```
git push
```

 ### 7\. Create a Pull Request

```
feature/my-task → main
```

 ### 8\. Get it reviewed

 Another programmer reviews and tests the changes.

 ### 9\. Merge

 Merge the Pull Request when it is approved.

 ### 10\. Update your local `main`

```
git switch main
git pull
```

 Then start the next task.

---

 # 28\. GitHub Desktop vs Git commands

 You can use **GitHub Desktop** for many Git operations instead of the terminal.

 For example:

 | Task | Git command | GitHub Desktop |
| --- | --- | --- |
| View changes | `git diff` | Changes tab |
| Create branch | `git switch -c ...` | Branch → New Branch |
| Commit | `git commit` | Commit button |
| Push | `git push` | Push origin |
| Pull | `git pull` | Fetch/Pull |
| Create PR | — | Create Pull Request |

 It's completely fine to use GitHub Desktop.

 However, you should understand the basic Git commands because the VS Code terminal and development tools often use Git directly.

---

 # 29\. Important team rules

 ## Rule 1 — Don't work directly on `main`

 `main` is shared by everyone.

 Use a feature/fix branch.

---

 ## Rule 2 — Update `main` before starting work

 Always:

```
git switch main
git pull
```

 before creating your next branch.

---

 ## Rule 3 — One task per branch

 For example:

```
feature/intake
```

 should focus on the intake.

 Don't put unrelated drivetrain, autonomous, and controller changes into the same branch.

---

 ## Rule 4 — Test robot code

 Code that works in theory isn't necessarily code that works on the robot.

 Test important changes on the actual V5 robot.

---

 ## Rule 5 — Don't merge untested robot code

 Especially before a competition, avoid putting experimental code into `main` without testing it.

---

 ## Rule 6 — Don't commit secrets

 Never commit:

```
passwords
API keys
tokens
private keys
```

---

 ## Rule 7 — Don't force-push shared branches

 Avoid:

```
git push --force
```

 especially on `main`.

---

 ## Rule 8 — Keep commits meaningful

 A commit should represent a useful checkpoint.

---

 ## Rule 9 — Communicate large changes

 If you're about to significantly change something like the drivetrain architecture, autonomous framework, or subsystem structure, tell the other programmers.

 Two people independently rewriting the same subsystem is a good way to create merge conflicts.

---

 # 30\. Before competitions

 Before a competition, `main` should represent the version of the robot code that the team considers **competition-ready**.

 Avoid experimenting directly on `main`.

 Instead:

```
main
│
├── feature/new-auton
├── feature/new-intake
└── experiment/new-pid
```

 Test experimental changes separately.

 Only merge them into `main` once the team agrees that they're ready.

 This makes it much easier to return to a known-good version if an experiment doesn't work.

---

 # 31\. Useful Git commands

 ### Check what changed

```
git status
```

 ### Show current branch

```
git branch --show-current
```

 ### List branches

```
git branch
```

 ### Switch branches

```
git switch main
```

 ### Create a branch

```
git switch -c feature/my-feature
```

 ### Get the latest version

```
git pull
```

 ### See changes

```
git diff
```

 ### Stage changes

```
git add .
```

 ### Commit

```
git commit -m "Describe the change"
```

 ### Push

```
git push
```

 ### View history

```
git log --oneline
```

---

 # 32\. Troubleshooting

 ## `git` is not recognized

 Close and reopen PowerShell/VS Code.

 Then:

```
git --version
```

 If it still doesn't work:

```
where.exe git
```

 If Git was installed with Scoop:

```
scoop install git
```

---

 ## `scoop` is not recognized

 Close PowerShell and open it again.

 Then:

```
scoop --version
```

---

 ## `python` is not recognized

 Check:

```
python --version
```

 If Python isn't installed:

```
scoop install python
```

 Then restart your terminal and try again.

---

 ## `code` is not recognized

 You can simply open VS Code normally and select:

```
File → Open Folder
```

 Then select:

```
Documents\GitHub\snoox
```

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

 Tell another programmer/team lead and we can move the changes onto the correct branch.

 The important thing is **don't immediately push the changes to `main`**.

---

 ## I have merge conflicts

 Don't randomly delete code to make the conflict disappear.

 A merge conflict means Git needs you to decide which changes should remain.

 Open the conflicted files in VS Code, discuss the intended result with the other programmer, resolve the conflict, test the robot code, and then commit the resolution.

---

 # 33\. Final setup checklist

 Before you start programming, you should have:

```
✓ GitHub account
✓ SnooX collaborator access
✓ Scoop (if needed)
✓ Git installed
✓ Git works in PowerShell
✓ Git configured with your name/email
✓ GitHub Desktop installed
✓ GitHub Desktop signed into your GitHub account
✓ SnooX visible in GitHub Desktop
✓ SnooX cloned
✓ SnooX located in Documents\GitHub\snoox
✓ VS Code installed
✓ SnooX opened in VS Code
✓ Python installed
✓ Python works
✓ git status works inside SnooX
```

 Your final project location should be:

```
C:\Users\<your-username>\Documents\GitHub\snoox
```

---

 # Quick Reference

 ## First-time setup

```
# Install Scoop if needed
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression

# Install Git if needed
scoop install git

# Check Git
git --version

# Configure Git
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

# Install Python if needed
scoop install python

# Create GitHub folder
mkdir "$HOME\Documents\GitHub" -Force
```

 Then install/sign into GitHub Desktop and clone **SnooX** from the repository list into:

```
Documents\GitHub
```

---

 ## Start a task

```
git switch main
git pull
git switch -c feature/my-task
```

---

 ## Work

 Edit and test your robot code.

---

 ## Commit

```
git status
git diff
git add .
git commit -m "Describe what you changed"
```

---

 ## Upload

```
git push
```

 Create a Pull Request:

```
feature/my-task → main
```

---

 ## After merging

```
git switch main
git pull
```

 Then create a new branch for your next task.

---

 # The SnooX programming workflow

```
                    GITHUB
                       │
                       │
                     main
                       │
          ┌────────────┼────────────┐
          │            │            │
          ▼            ▼            ▼
    feature/intake  feature/auton  feature/drive
          │            │            │
          ▼            ▼            ▼
      Programmer   Programmer   Programmer
          │            │            │
          └────────────┼────────────┘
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

 ### Remember:

 **`main` = shared stable code**

 **Branch = your isolated workspace**

 **Commit = save a checkpoint**

 **Push = upload your branch**

 **Pull Request = ask the team to review your work**

 **Merge = add approved work to `main`**

 For a competition robot, the most important rule is:

 > **Don't experiment directly on `main`. Branch, test, review, then merge.**
