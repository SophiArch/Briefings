---
marp: true
author: Jason Lau
size: 16:9
theme: dracula
paginate: true
transition: fade
class:
- lead
header: "VS Code for Python"
footer: "© 2026 SophiArch [lms.sophiarch.com](https://lms.sophiarch.com/courses?utm_source=briefings&utm_medium=referral&utm_campaign=vs-code-for-python)"
style: |
    .columns {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 1rem;
    }
    section.lead h1 {
        text-align: center;
    }
    table {
        width: 100%;
    }
    thead {
        font-size: 0.7em;
        text-align: center;
    }
    tbody {
        font-size: 0.6em;
        text-align: left;
    }
    h1 {
        font-size: 1.35em;
    }
    li > strong {
        color: var(--dracula-orange);
    }
    li {
      font-size: 0.9em;
    }
    strong {
        color: var(--dracula-orange);
    }
    blockquote {
        font-size: 0.8em;
        font-style: italic;
    }
    img[alt~="center"] {
        display: block;
        margin: 0 auto;
    }
    .demo {
        text-align: right;
        font-size: 0.7em;
        color: var(--dracula-cyan);
    }
    .fa-twitter { color: aqua; }
    .fa-mastodon { color: purple; }
    .fa-linkedin { color: blue; }
    .fa-triangle-exclamation
    .fa-window-maximize { color: skyblue; }
    .fa-arrow-alt-circle-right {color: #8be9fd }
    @import 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.3.0/css/all.min.css'
---

# <br><br><br><br>VS Code for Python

![bg right width:50%](https://raw.githubusercontent.com/JasonL888/.claude/refs/heads/main/skills/marp_gen/assets/logo.png)

<!--
⏱️ Slide Timing: 1 min

- Today you'll set up the tool most Python programmers write code in every day
  - no coding experience needed; I'll type everything first
- You'll see each step live right after its slide
- Bring your laptop: by the end you'll have VS Code running Python on your own machine
-->

---

# What You'll Do Today

- Install **VS Code** and the **Python** extension
- Create a project and run your first script
- Find mistakes with the **debugger**
- Open **Jupyter notebooks** without leaving VS Code

> By the end: a Python project on your own computer that runs, debugs and opens notebooks

<!--
⏱️ Slide Timing: 1 min

- Four skills, one after the other; each builds on the last
- You won't need to remember menus
  - one keyboard shortcut finds everything, and I'll show it first
- Common errors and a summary are at the end, for later
-->

---

# Why Not Just Colab?

<div class="columns">
<div>

- **Colab**
  - runs in your browser
  - nothing to install
  - files live in Google Drive
  - great for quick experiments

</div>
<div>

- **VS Code**
  - runs on your computer
  - works offline
  - many files in one project
  - debugger, Git, extensions

</div>
</div>

> Colab is a notebook; VS Code is a **workshop** for whole projects

<!--
⏱️ Slide Timing: 2 min

- Colab is like a rented kitchen: quick to start, but you can't keep your tools there
- VS Code is your own kitchen: setup takes a while, then everything stays where you left it
- You don't have to choose
  - many people sketch in a notebook, then move the code into a project
- VS Code is free, from Microsoft, and works on Windows, Mac and Linux
❓ Ask: "Has anyone lost work because a Colab session timed out?"
-->

---

# Key Words

| Term | Plain-English meaning |
|------|------------------------|
| **Editor** | A program for writing code, like Word but for code |
| **Extension** | An add-on that teaches VS Code a new skill, such as Python |
| **Terminal** | A window where you type commands instead of clicking |
| **Project folder** | One folder that holds everything for one piece of work |
| **Interpreter** | The Python program that actually runs your code |
| **Virtual environment (`.venv`)** | A project's own private copy of Python and its libraries |
| **Breakpoint** | A marker that pauses your program on a chosen line |

<!--
⏱️ Slide Timing: 2 min

- Don't memorise these; each one comes up again in a demo
- The two people mix up most: **editor** and **interpreter**
  - VS Code is where you write; Python is what runs it
  - like a word processor and a printer
- Take a photo if you'd like a glossary for later
-->

---

# <br><br><br>Part 1<br>Set Up VS Code

<!--
⏱️ Slide Timing: 0.5 min

- This part you do **once per computer**
- Install two programs, learn your way around the window, then add Python support
- Put your hand up if an installer misbehaves: nothing later works without this
-->

---

# Install VS Code and Python

- **VS Code**: download from [code.visualstudio.com](https://code.visualstudio.com), run the installer
- **Python**: download from [python.org/downloads](https://www.python.org/downloads/), run the installer
  - Windows: tick **Add python.exe to PATH** on the first screen
  - Mac: click through the installer, keeping the defaults
- Check it worked, in a **new** terminal:
```bash
python --version      # Windows
python3 --version     # Mac
```

> Any version from **3.12** up is fine for this course

<!--
⏱️ Slide Timing: 3 min

- VS Code is the editor; Python is the program that runs your code
  - installing VS Code does **not** install Python, so you need both
- The PATH tick box on Windows is the step people miss most
  - without it, the terminal says Python isn't found
  - if you missed it, run the installer again and tick it
- On a Mac, `python3` is the name to type; plain `python` may not exist
- The version check needs a **new** terminal, opened after installing
-->

---

# Find Your Way Around

![center h:430](./Images/diag_vscode_layout.svg)

> Lost? **Ctrl + Shift + P** (Mac: **Cmd + Shift + P**) opens the **Command Palette**

<div class="demo">🎬 Live demo: tour the window</div>

<!--
⏱️ Slide Timing: 4 min (incl. 🎬 Demo 1, 2 min)

- Activity Bar icons switch what the Side Bar shows
  - click the same icon again to hide the Side Bar and get more room
- The Editor is where you'll spend most of your time
- The Panel at the bottom holds the **terminal**: VS Code has one built in
- The Status Bar is easy to ignore, but it tells you which Python is in use
  - we'll come back to it when something won't import
- The Command Palette searches every command by name
  - if you remember only one shortcut today, make it this one
- 🎬 Demo 1: tour the five areas, then open the Command Palette
-->

---

# Add Python Support

- Click **Extensions** in the Activity Bar (four squares)
- Search and install, publisher **Microsoft** (verified):
  - **Python**: run button, autocomplete, debugger
  - **Jupyter**: opens `.ipynb` notebooks
- Installing Python also adds **Pylance** and **Python Debugger**

> Only install extensions from publishers you trust: lookalikes exist

<div class="demo">🎬 Live demo: install the extensions</div>

<!--
⏱️ Slide Timing: 4 min (incl. 🎬 Demo 2, 3 min)

- Out of the box, VS Code doesn't know Python exists
  - it shows your code as plain text: no colours that mean anything, no run button
- Extensions are like apps on a phone: VS Code is the phone
- Check the publisher name and the blue tick before clicking Install
  - fake extensions with almost the same name have been caught stealing data
- On lab machines, extensions install per user, so each student installs them once
- 🎬 Demo 2: show a `.py` file before and after installing
-->

---

# <br><br><br>Part 2<br>Your First Project

<!--
⏱️ Slide Timing: 0.5 min

- VS Code is ready; now we give it some code to work on
- Golden rule from here on: **one project, one folder**, opened in VS Code
-->

---

# Create a Project

1. **File** → **Open Folder…** → **New Folder** `first-project` → **Open**
   - click **Yes, I trust the authors** if asked
2. Command Palette → **Python: Create Environment** → **Venv** → your Python
3. **Terminal** → **New Terminal**: the prompt starts with **`(.venv)`**
```bash
pip install pandas
```

> Always open the **folder**, not a single file: VS Code needs it to find your `.venv`

<div class="demo">🎬 Live demo: create and open a project</div>

<!--
⏱️ Slide Timing: 5 min (incl. 🎬 Demo 3, 3 min)

- Opening the folder tells VS Code "this is my project"
  - the Explorer shows its files, and every new terminal starts inside it
- **Create Environment** makes `.venv`, the project's private Python
  - VS Code then uses it for this folder automatically
- `(.venv)` at the start of the prompt means `pip` installs into this project only
  - no `(.venv)`? close the terminal and open a new one
- `pip` is Python's own installer: it downloads libraries such as pandas
- 🎬 Demo 3: make the folder, create the environment, install pandas
-->

---

# Pick the Right Python

- Status Bar (bottom right) should show **`.venv`**
- If not: click the Python version → choose the one with **`.venv`**
  - or Command Palette → **Python: Select Interpreter**
- Wrong choice shows up as:
```
ModuleNotFoundError: No module named 'pandas'
```

> One project = one `.venv` = one interpreter choice in VS Code

<!--
⏱️ Slide Timing: 2 min

- Your computer can have several Pythons installed at once
  - VS Code has to know which one belongs to this project
- pandas lives inside `.venv`; another Python can't see it
  - like looking for your notes in a classmate's bag
- VS Code usually picks `.venv` by itself when you open the folder
  - check the Status Bar anyway: it takes two seconds
- This is the number one "it works on my laptop but not here" problem
-->

---

# Write and Run a Script

- Create **`scores.py`**, type, then **save** (`Ctrl/Cmd + S`):
```python
scores = [72, 85, 90, 64]
total = 0
for score in scores:
    total = total + score
average = total / len(scores)
print(f"Average score: {average}")
```
- Run: **▷** at the top right, or in the `(.venv)` terminal: `python scores.py`

<div class="demo">🎬 Live demo: autocomplete, mistakes, run</div>

<!--
⏱️ Slide Timing: 5 min (incl. 🎬 Demo 4, 3 min)

- The program adds up four scores, one at a time, then divides by how many there are
- While you type, VS Code helps
  - suggestions pop up: press **Tab** to accept
  - hover over a word to see what it does
  - a red wavy line means a mistake, before you even run it
- A white dot on the tab means **unsaved**
  - the run uses the saved file, so save first, or turn on **File → Auto Save**
- Both ways of running use the project's `.venv`
  - with `(.venv)` in the prompt, `python` works on Mac too
- 🎬 Demo 4: type it, make a deliberate typo, fix it, run it both ways
-->

---

# <br><br><br>Part 3<br>Debug and Notebooks

<!--
⏱️ Slide Timing: 0.5 min

- You can now write and run code
- Next: what to do when code runs but gives the wrong answer
- Then notebooks, so you can keep using the Colab style inside VS Code
-->

---

# Pause Your Program with the Debugger

1. Click left of a line number: a **red dot** appears
2. Press **F5** → **Python Debugger** → **Python File**
3. Program stops on that line: look at **Variables**
4. **Step Over** (F10) runs one more line; **Continue** (F5) runs on

> Run (▷) ignores red dots: only **F5** stops at them

<div class="demo">🎬 Live demo: watch the total grow</div>

<!--
⏱️ Slide Timing: 6 min (incl. 🎬 Demo 5, 4 min)

- Without a debugger, beginners add `print` everywhere, then forget to remove them
- A breakpoint is a pause button you place in advance
  - like pausing a video to read the small print
- Variables panel shows every value at that moment, with nothing added to your code
- On a Mac laptop, F5 may need the **fn** key held down
- 🎬 Demo 5: breakpoint inside the loop, press Continue, watch `total` change
❓ Ask (during the demo, before the second Continue): "What will `total` be next?"
-->

---

# Notebooks in VS Code

- Notebooks need one extra package, once per project:
```bash
pip install ipykernel
```
- Command Palette → **Create: New Jupyter Notebook**
- **Select Kernel** (top right) → **Python Environments** → `.venv`
- Run a cell with **Shift + Enter**, like Colab

> Same notebook file as Colab, now running on **your** computer

<div class="demo">🎬 Live demo: a notebook in VS Code</div>

<!--
⏱️ Slide Timing: 5 min (incl. 🎬 Demo 6, 3 min)

- `ipykernel` is the bridge that lets a notebook talk to your `.venv`
  - forget it, and VS Code offers to install it when you run the first cell
- The **kernel** is the Python running behind the notebook
  - pick `.venv` and pandas is ready to import
- Notebooks you made in Colab open here too: download the `.ipynb` and open it
- Type `pip` commands in the **terminal**, not in a notebook cell
-->

---

# Handy Shortcuts

| Do this | Windows | Mac |
|---------|---------|-----|
| **Find any command** | `Ctrl + Shift + P` | `Cmd + Shift + P` |
| Open a file by name | `Ctrl + P` | `Cmd + P` |
| Save | `Ctrl + S` | `Cmd + S` |
| Show or hide the terminal | `` Ctrl + ` `` | `` Ctrl + ` `` |
| Comment or uncomment a line | `Ctrl + /` | `Cmd + /` |
| Tidy up spacing (Format Document) | `Shift + Alt + F` | `Shift + Option + F` |
| Start debugging | `F5` | `F5` (or `fn + F5`) |
| Run a notebook cell | `Shift + Enter` | `Shift + Enter` |

<!--
⏱️ Slide Timing: 2 min

- Learn the first one today; the rest will come with use
- Commenting a line is a quick way to switch it off while testing
- Format Document fixes messy spacing in one go
  - turn on **Format On Save** in Settings to have it happen every time
- Every shortcut is also in the Command Palette, so you can look them up there
-->

---

# Common Errors and Fixes

| What you see | What to do |
|--------------|------------|
| No **▷** button; no Python in the Status Bar | Install the **Python** extension, then wait for it to load |
| `ModuleNotFoundError: No module named 'pandas'` | Pick the `.venv` interpreter; or `pip install pandas` in a `(.venv)` terminal |
| `python` not found | Mac: use `python3`. Windows: rerun the installer, tick **Add to PATH** |
| Code changes have no effect | Save the file: a white dot on the tab means unsaved |
| Red dot is ignored | Start with **F5**, not the **▷** Run button |
| Notebook can't find `.venv`, or asks for `ipykernel` | Click **Install**, or `pip install ipykernel`; then **Select Kernel** again |
| Windows: *running scripts is disabled on this system* | In PowerShell: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| Terminal is in the wrong folder | **File → Open Folder** on your project, then open a new terminal |

<!--
⏱️ Slide Timing: 3 min

- Most of these come down to two things
  - VS Code is looking at the wrong Python
  - or the file wasn't saved
- Another classic: `pip install` in a terminal without `(.venv)`
  - pandas lands in the wrong Python; open a new terminal and install again
- The Windows error appears when VS Code tries to switch on `.venv` in PowerShell
  - the command allows scripts you made yourself; you only run it once
- When asking for help, copy the **whole** error message, not just "it broke"
-->

---

# Summary

| Step | How |
|------|-----|
| **Start a project** | **File → Open Folder**, then **Python: Create Environment** |
| Add a library | `pip install <library>` in a `(.venv)` terminal |
| Check the Python | Status Bar shows `.venv` |
| Run a script | **▷** button, or `python <file>.py` |
| Find a bug | Red dot, then **F5**; read the **Variables** panel |
| Use a notebook | `pip install ipykernel`, **Select Kernel** → `.venv` |
| Find anything else | Command Palette: `Ctrl/Cmd + Shift + P` |

<!--
⏱️ Slide Timing: 2 min

- The everyday routine: open folder, check `.venv`, write, save, run
- Most problems are solved by the bottom two rows
  - the debugger shows you what your code is really doing
  - the Command Palette finds any setting you've forgotten
- Next steps: the Git and GitHub briefing puts this project online
-->

---

# Your Turn

1. Install **VS Code** and **Python**; check the Python version
2. Install the **Python** and **Jupyter** extensions
3. Open a `first-project` folder, create `.venv`, `pip install pandas`
4. Write `scores.py`, run it, then debug it with a red dot
5. Create a notebook, select `.venv`, and run `import pandas`

> Stuck? Check Common Errors, then ask with the exact error message

<!--
⏱️ Slide Timing: 1 min

- These are the same steps you watched, now on your own computer
- Step 1 is the slowest: installers and downloads take a few minutes
- Use this project for the next few exercises, so you get used to the routine
-->

---

# References

| Topic | Source |
|-------|--------|
| **Getting started** | Microsoft. (2026). [Getting started with Python in VS Code](https://code.visualstudio.com/docs/python/python-tutorial). VS Code Docs. |
| **User interface** | Microsoft. (2026). [User interface](https://code.visualstudio.com/docs/getstarted/userinterface). VS Code Docs. |
| **Python environments** | Microsoft. (2026). [Python environments in VS Code](https://code.visualstudio.com/docs/python/environments). VS Code Docs. |
| **Debugging** | Microsoft. (2026). [Python debugging in VS Code](https://code.visualstudio.com/docs/python/debugging). VS Code Docs. |
| **Notebooks** | Microsoft. (2026). [Jupyter Notebooks in VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks). VS Code Docs. |
| **Shortcuts** | Microsoft. (2026). [Keyboard shortcuts reference](https://code.visualstudio.com/docs/reference/default-keybindings). VS Code Docs. |
| **Python** | Python Software Foundation. (2026). [Download Python](https://www.python.org/downloads/). |

<!--
⏱️ Slide Timing: 1 min

- Bookmark the Getting Started tutorial first: it repeats today's steps with screenshots
- The keyboard shortcut page has a printable PDF for Windows and Mac
- Later, the uv briefing shows a faster way to manage projects and libraries
-->
