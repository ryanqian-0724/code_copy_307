This guide sets up your Windows computer so you can work on the **SnooX VEX V5 Robotics Competition Override** robot code with the rest of the programming team.

The setup is intentionally standardized. Follow the steps in order so that every programmer has the same repository location, tools, and development environment.

Our programming workflow uses:

- **GitHub** — stores the shared SnooX code
- **Git** — tracks changes to the code
- **GitHub Desktop** — provides a graphical interface for Git
- **VS Code** — our code editor
- **VEX Robotics VS Code Extension** — provides the VEX V5 development tools inside VS Code
- **Python** — the language we use for the robot code and required development tools
- **Scoop** — installs development software without requiring administrator access

The goal is for every programmer to have the same repository structure and a reliable environment for developing and testing the robot code.

> **Important:** This guide is for the SnooX programming team. Follow the repository location and setup described here rather than choosing a different structure.

---

# 1. Before you start

You need:

- A GitHub account
- Access to the SnooX repository
- Git
- GitHub Desktop
- VS Code
- Python
- The VEX Robotics VS Code Extension

You may already have some of these installed.

**Do not reinstall software that you already have working.**

If you are part of the **coder/programming team**, you should have been added as a collaborator to the SnooX GitHub repository.

If you are on the coder team but cannot see the SnooX repository, ask the project administrator to add your GitHub account as a collaborator.

---

# 2. The SnooX repository

The shared repository is:

```text
eyus00/snoox
```

This repository contains the team's robot programming project.

Everyone should work from the same repository rather than creating separate copies of the project.

Your local copy will be stored in:

```text
Documents
└── GitHub
    └── snoox
```

On Windows, this is normally:

```text
C:\Users\<your-username>\Documents\GitHub\snoox
```

The `<your-username>` part is automatically determined by Windows.

GitHub Desktop will create the `snoox` folder when you clone the repository.

---

# 3. Install Scoop

## What is Scoop?

Scoop is a Windows package manager.

It allows you to install development tools into your own user account without requiring administrator access.

This guide uses Scoop to install Git and Python and, if necessary, VS Code.

## Install Scoop

Open **Windows PowerShell**.

Do **not** run PowerShell as Administrator.

Run:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

If PowerShell asks for confirmation, enter:

```text
Y
```

Then run:

```powershell
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
```

Check that Scoop works:

```powershell
scoop --version
```

You should see a version number.

If `scoop` is not recognized immediately after installation, close PowerShell and open it again.

---

# 4. Install Git

First, check whether Git is already installed:

```powershell
git --version
```

If you see something similar to:

```text
git version 2.x.x
```

Git is already installed.

**You do not need to install it again.**

## If Git is not installed

Install it with Scoop:

```powershell
scoop install git
```

Then check:

```powershell
git --version
```

You should now see a Git version.

You can also check where Git is installed/found:

```powershell
where.exe git
```

Scoop normally makes Git available through your user PATH automatically.

---

# 5. Configure Git

Git records the author of every commit.

Set your name:

```powershell
git config --global user.name "Your Name"
```

Set the email associated with your GitHub account:

```powershell
git config --global user.email "your-email@example.com"
```

For example:

```powershell
git config --global user.name "Alex Smith"
git config --global user.email "alex@example.com"
```

Check your settings:

```powershell
git config --global --list
```

You should see your name and email.

Use an email address associated with your GitHub account so that your commits are correctly associated with your GitHub identity.

---

# 6. Install GitHub Desktop

GitHub Desktop provides a graphical interface for Git and is the recommended way to clone the SnooX repository.

Install **GitHub Desktop for Windows**.

After installation, open GitHub Desktop.

---

# 7. Sign into GitHub Desktop

Sign in using **your own GitHub account**.

Make sure this is the same GitHub account that was added as a collaborator to the SnooX repository.

Do not use another programmer's account.

---

# 8. Check that you can see SnooX

In GitHub Desktop, select:

```text
File → Clone repository
```

You should see repositories that your GitHub account has access to.

If you have been added as a SnooX collaborator, **SnooX should appear in the repository list**.

Select:

```text
snoox
```

You should not need to paste the repository URL manually.

If SnooX does not appear, see the troubleshooting section at the end of this guide.

---

# 9. Choose where to clone SnooX

In GitHub Desktop, choose the local path:

```text
Documents\GitHub
```

This means the repository will be created as:

```text
Documents
└── GitHub
    └── snoox
```

On a normal Windows installation:

```text
C:\Users\<your-username>\Documents\GitHub\snoox
```

## Important

Select:

```text
Documents\GitHub
```

as the **Local path**, not:

```text
Documents\GitHub\snoox
```

GitHub Desktop will create the `snoox` folder for you.

Then click:

```text
Clone
```

---

# 10. Install VS Code

If you already have VS Code installed and working:

**Skip this section.**

Do not install another copy just because this guide mentions VS Code.

## If you don't have VS Code

You can install VS Code normally.

If you are using Scoop:

```powershell
scoop bucket add extras
```

Then:

```powershell
scoop install vscode
```

Check:

```powershell
code --version
```

You should see the installed VS Code version.

---

# 11. Install Python

**Python is required for the SnooX development environment.**

First check whether you already have it:

```powershell
python --version
```

If you get a Python version, Python is already installed.

Also check:

```powershell
pip --version
```

If Python is not installed, install it with Scoop:

```powershell
scoop install python
```

Then verify:

```powershell
python --version
```

and:

```powershell
pip --version
```

You should get a Python version and a pip version.

The SnooX project uses **Python for the robot code**, so Python must be available from the terminal.

---

# 12. Install the VEX Robotics VS Code Extension

The VEX Robotics VS Code Extension provides the VEX-specific tools we need for V5 development inside VS Code.

## Open the Extensions view

Open VS Code.

Press:

```text
Ctrl + Shift + X
```

This opens the Extensions view.

Search for:

```text
VEX Robotics
```

Install the extension published by:

```text
VEX Robotics
```

Make sure you are installing the official VEX Robotics extension.

After installation, a **VEX icon** should appear in the VS Code Activity Bar.

---

# 13. Install the Python extension for VS Code

Because SnooX uses Python, install the Microsoft Python extension as well.

In the VS Code Extensions view, search:

```text
Python
```

Install:

```text
Python
```

from:

```text
Microsoft
```

This provides Python language support and development features inside VS Code.

We do **not** need the C/C++ extension for the SnooX programming environment because our robot code will be written in Python.

---

# 14. Verify the VEX extension

After installing the VEX extension, look at the VS Code Activity Bar.

You should see a VEX icon.

Click it.

The VEX extension provides the VEX-specific project and hardware tools.

If the VEX icon is not visible:

1. Open the Extensions view.
2. Search for `VEX Robotics`.
3. Confirm that the official VEX Robotics extension is installed.
4. Restart VS Code.

The VEX extension also installs the **VEX Robotics Feedback** extension automatically.

---

# 15. Open SnooX in VS Code

After cloning the repository, open the project in VS Code.

From PowerShell:

```powershell
cd "$HOME\Documents\GitHub\snoox"
```

Then:

```powershell
code .
```

This opens the `snoox` folder as the VS Code workspace.

Alternatively, in VS Code:

```text
File → Open Folder
```

Select:

```text
Documents\GitHub\snoox
```

Make sure you open the **SnooX repository folder itself**, not a parent folder such as `Documents` or `Documents\GitHub`.

---

# 16. Verify the project location

Inside VS Code, the Explorer should show the SnooX project files.

The project should be located at:

```text
C:\Users\<your-username>\Documents\GitHub\snoox
```

The repository contains a hidden `.git` folder.

The structure should generally look like:

```text
Documents
└── GitHub
    └── snoox
        ├── robot code
        ├── project files
        └── .git
```

The exact robot-code files may change as the project develops.

**Do not delete `.git`.**

The `.git` folder contains the Git information that connects your local project to the repository.

---

# 17. Verify the development environment

Open the VS Code terminal:

```text
Terminal → New Terminal
```

Check Git:

```powershell
git --version
```

Check Python:

```powershell
python --version
```

Then check the repository:

```powershell
git status
```

If `git status` displays information about the SnooX repository, Git is correctly connected to the project.

Your working directory should be similar to:

```text
C:\Users\YourName\Documents\GitHub\snoox
```

---

# 18. Verify Python in VS Code

VS Code may detect multiple Python installations.

If the Python extension asks you to choose an interpreter:

1. Open the Command Palette:

```text
Ctrl + Shift + P
```

2. Search:

```text
Python: Select Interpreter
```

3. Select the Python installation that you installed for SnooX.

Then open the VS Code terminal and run:

```powershell
python --version
```

The terminal should use the same Python environment.

---

# 19. VEX project basics

The VEX extension can create new VEX projects and work with existing VEX projects.

For SnooX:

**Do not create a second project just because the VEX extension has a New Project option.**

The SnooX repository is the team's shared project.

Open the existing SnooX project in VS Code and work with its existing project structure.

If the programming team changes the project structure, use the structure agreed upon by the team rather than creating a separate VEX project.

---

# 20. Connecting the V5 Brain

When you need to work with the physical robot:

1. Turn on the V5 Brain.
2. Connect the Brain to the computer using the appropriate USB cable.
3. Open the SnooX project in VS Code.
4. Open the VEX extension tools.
5. Confirm that the V5 Brain is detected.
6. Use the VEX tools to build and download the Python project as required.

The VEX extension provides the V5 hardware and project tools needed for development. citeturn0search0

Before testing code that can move the robot, make sure the robot is positioned safely and follow the team's normal testing procedure.

---

# 21. Build and download workflow

The exact controls shown by the VEX extension can depend on the project and connected hardware.

The general workflow is:

```text
Edit Python code
      ↓
Build the project
      ↓
Check for errors
      ↓
Connect V5 Brain
      ↓
Download the program
      ↓
Run/test on the robot
```

Do not assume that code working in the editor means it has been tested on the actual robot.

Robot code should be tested on the V5 hardware before being considered ready.

---

# 22. Final setup checklist

Before you start programming, you should have:

```text
✓ GitHub account
✓ SnooX collaborator access
✓ Scoop installed
✓ Git installed
✓ Git works in PowerShell
✓ Git configured with your name/email
✓ GitHub Desktop installed
✓ GitHub Desktop signed into your GitHub account
✓ SnooX visible in GitHub Desktop
✓ SnooX cloned
✓ SnooX located in Documents\GitHub\snoox
✓ VS Code installed
✓ VEX Robotics VS Code extension installed
✓ VEX Robotics Feedback extension installed
✓ Microsoft Python extension installed
✓ SnooX opened in VS Code
✓ Python installed
✓ Python works
✓ VEX icon visible in VS Code
✓ V5 development tools available
✓ git status works inside SnooX
```

Your final project location should be:

```text
C:\Users\<your-username>\Documents\GitHub\snoox
```

---

# Quick Reference — First-Time Setup

## Install Scoop

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

```powershell
Invoke-RestMethod -Uri https://get.scoop.sh | Invoke-Expression
```

Check:

```powershell
scoop --version
```

## Install Git

```powershell
scoop install git
```

Check:

```powershell
git --version
```

## Configure Git

```powershell
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

## Install Python

```powershell
scoop install python
```

Check:

```powershell
python --version
pip --version
```

## Install VS Code

```powershell
scoop bucket add extras
scoop install vscode
```

Check:

```powershell
code --version
```

## Clone SnooX

Use GitHub Desktop:

```text
File → Clone repository → snoox
```

Local path:

```text
Documents\GitHub
```

Final path:

```text
Documents\GitHub\snoox
```

## Install VS Code extensions

Install:

```text
VEX Robotics → VEX Robotics
Python       → Microsoft
```

The VEX Robotics Feedback extension is installed automatically with the VEX extension.

## Open SnooX

```powershell
cd "$HOME\Documents\GitHub\snoox"
code .
```

## Verify

```powershell
git --version
python --version
git status
```

---

# Setup complete

At this point, your computer is configured for the SnooX programming workflow.

You should have:

```text
Windows
│
├── GitHub Desktop
├── VS Code
│   ├── VEX Robotics Extension
│   ├── VEX Robotics Feedback
│   └── Python
│
├── Git
├── Python
│
└── Documents
    └── GitHub
        └── snoox
            ├── robot code
            ├── project files
            └── .git
```

The next guide, **SnooX Git & GitHub Workflow**, explains how to create branches, make changes, commit, push, create Pull Requests, review code, and merge changes.
