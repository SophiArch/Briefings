---
marp: true
author: Jason Lau
size: 16:9
theme: dracula
paginate: true
transition: fade
class:
- lead
header: "Python Virtual Environments"
footer: "© 2026 SophiArch [lms.sophiarch.com](https://lms.sophiarch.com/courses?utm_source=briefings&utm_medium=referral&utm_campaign=python-virtual-environments)"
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
    .fa-twitter { color: aqua; }
    .fa-mastodon { color: purple; }
    .fa-linkedin { color: blue; }
    .fa-triangle-exclamation
    .fa-window-maximize { color: skyblue; }
    .fa-arrow-alt-circle-right {color: #8be9fd }
    @import 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.3.0/css/all.min.css'
---

# <br><br><br><br>Python Virtual Environments

![bg right width:50%](https://raw.githubusercontent.com/JasonL888/.claude/refs/heads/main/skills/marp_gen/assets/logo.png)

<!--
⏱️ Slide Timing: 1 min

- Every Python project needs its own private space for libraries
  - that space is called a virtual environment, or "venv"
- By the end you'll have created, used and deleted one yourself
- We start with the problem it solves, then the commands
-->

---

# Problem: One Python, Many Projects

- Your computer starts with **one** Python and one shared set of libraries
- Every `pip install` adds to that same shared set
- Two projects often need **different versions** of the same library
- Symptom: code that worked last week now fails with `ImportError` or odd errors

<!--
⏱️ Slide Timing: 3 min

- This isn't a mistake on your part: plain Python has no separation between projects by default
- Think of one shared kitchen fridge: someone swaps your milk for oat milk and your recipe fails
- The failure shows up later, in a project you didn't touch, which is why it's so confusing
❓ Ask: "Has your code ever broken after installing something for a totally different project?"
-->

---

# Without vs. With Virtual Environments

![center width:950](Images/diag_venv_dependency_conflict.png)

<!--
⏱️ Slide Timing: 4 min

- Left: both projects install into the same shared folder
  - only one version of `requests` can live there, so the last install wins
  - pip may print a warning, but most people scroll past it
- Right: each project has its own folder of libraries
  - two versions can exist on the same computer, one per project
- Come back to this picture whenever "why bother?" comes up
-->

---

# What a Virtual Environment Is

- A **folder inside your project**, usually named `.venv`
- Holds that project's own `python`, `pip` and installed libraries
- Reuses your installed Python, so it's quick to create and small
- **Activating** it makes `python` and `pip` in your terminal point to that folder
- Delete the folder and the environment is gone; nothing else changes

<!--
⏱️ Slide Timing: 3 min

- Analogy: a lunchbox per project instead of one shared fridge
- It doesn't download or install a new Python
  - it points back to the Python already on your computer
- Libraries are copied into it, which is why it can grow to hundreds of MB
- Because it's only a folder, it's safe to throw away and rebuild
-->

---

# Inside a `.venv` Folder

![center width:1100](Images/diag_venv_structure.png)

<!--
⏱️ Slide Timing: 3 min

- Read left to right: one command builds the `.venv` folder from your installed Python
- `bin/` (Windows: `Scripts\`) holds the project's own `python` and `pip`
- `site-packages` is where `pip install` puts libraries while the venv is active
- `pyvenv.cfg` is a small text file noting which Python it came from
  - if you uninstall or upgrade that Python, the venv may stop working: just rebuild it
- Activating only changes the current terminal window; a new window starts outside the venv
-->

---

# Tools That Do This

- **`venv`**: built into Python, nothing extra to install; today's demo
- **`uv`**: much faster, also installs Python versions; see the **uv** briefing
  - a project with `pyproject.toml` and `uv.lock` uses `uv`
- **`conda`**: common in data science; handles non-Python libraries too
- **`poetry`**: adds dependency management and packaging on top
- All of them give each project its own separate set of libraries

<!--
⏱️ Slide Timing: 2 min

- Aim here is recognition, not learning four tools
- Clue to spot: `environment.yml` means conda; `poetry.lock` means poetry
- Learn `venv` first: once the idea clicks, the others are just faster or fancier versions
-->

---

# Demo: Create and Activate

```bash
# 1. In your project folder, create the venv
python3 -m venv .venv            # macOS / Linux
py -m venv .venv                 # Windows

# 2. Activate it
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\activate           # Windows (PowerShell or Command Prompt)

# 3. Check: prompt now starts with (.venv), and this prints a path inside .venv
python -c "import sys; print(sys.prefix)"
```

<!--
⏱️ Slide Timing: 4 min

- Type it live; have students follow on their own machines
- macOS: `python` may not exist outside a venv, so use `python3` to create it
  - once activated, plain `python` works on every OS
- The `(.venv)` prefix in the prompt is the quick visual check
- `sys.prefix` is the sure check: it should end in `.venv`
- Windows PowerShell may refuse to run the script: see Common Pitfalls
-->

---

# Demo: Install, Save, Deactivate

```bash
# 4. Install a library: it goes into .venv only
pip install requests

# 5. Save the exact versions to a file
pip freeze > requirements.txt

# 6. Leave the venv
deactivate
```

<!--
⏱️ Slide Timing: 4 min

- Open `requirements.txt`: it lists `requests` plus the libraries it depends on, each with a version
  - that file is the recipe; the `.venv` folder is the cooked meal
- After `deactivate`, the `(.venv)` prefix disappears
- Proof of separation: run `python3 -c "import requests"` now
  - it fails if `requests` was never installed outside the venv
-->

---

# Demo: Rebuild an Environment

```bash
# On another computer, or a fresh copy of the project:
python3 -m venv .venv                # Windows: py -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

- Anyone can rebuild the **same** set of libraries from `requirements.txt`
- Share the file, not the folder: that's what makes a project easy to run elsewhere

<!--
⏱️ Slide Timing: 3 min

- This answers the opening problem: a written recipe instead of "it works on my machine"
- Teammates, graders and automated test servers all do exactly these three steps
- Python itself isn't in the file: note which Python version you used in your README
-->

---

# Common Pitfalls

- **Installing before activating**: library lands in the shared Python instead
- **Committing `.venv/` to Git**: add it to `.gitignore`; commit `requirements.txt`
- **PowerShell blocks `activate`**: run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once
- **Editor uses the wrong Python**: VS Code → **Python: Select Interpreter** → `.venv`
- **Venv broken?** Delete the folder and rebuild it from `requirements.txt`

<!--
⏱️ Slide Timing: 3 min

- Forgetting to activate is the most common mistake: check for `(.venv)` before every `pip install`
- `.venv/` can be hundreds of MB and only works on the computer that made it, so it never belongs in Git
- PowerShell error mentions "running scripts is disabled": the command fixes it for your user only
- Ubuntu/Debian: if `venv` is missing, install it with `sudo apt install python3-venv`
- Nothing you wrote lives in `.venv`, so deleting it is always safe
-->

---

# Cheat Sheet

| Action | macOS / Linux | Windows |
|---|---|---|
| Create | `python3 -m venv .venv` | `py -m venv .venv` |
| Activate | `source .venv/bin/activate` | `.venv\Scripts\activate` |
| Install a library | `pip install <name>` | same |
| Save exact versions | `pip freeze > requirements.txt` | same |
| Rebuild from file | `pip install -r requirements.txt` | same |
| Deactivate | `deactivate` | same |
| Delete | delete the `.venv` folder | same |

<!--
⏱️ Slide Timing: 2 min

- Worth a screenshot: you'll use these in every project
- Only the first two rows differ by operating system; everything after activation is identical
-->

---

# References

| Topic | Source |
|-------|--------|
| **`venv` docs** | Python Software Foundation. (2026). [`venv` — Creation of virtual environments](https://docs.python.org/3/library/venv.html). Python 3 Documentation. |
| **PEP 405** | Meyer, C. (2011). [PEP 405 – Python Virtual Environments](https://peps.python.org/pep-0405/). Python Enhancement Proposals. |
| **pip and venv guide** | Python Packaging Authority. (2026). [Install packages in a virtual environment using pip and venv](https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments/). Python Packaging User Guide. |
| **VS Code environments** | Microsoft. (2026). [Python environments in VS Code](https://code.visualstudio.com/docs/python/environments). Visual Studio Code Docs. |
| **`uv` docs** | Astral. (2026). [uv — An extremely fast Python package and project manager](https://docs.astral.sh/uv/). Astral Docs. |

<!--
⏱️ Slide Timing: 1 min

- Bookmark first: the Python Packaging guide; it walks through these steps for every operating system
- The `venv` docs are the place to look up activation commands for other shells
-->

---

# <br><br>Recap & Practice

- A venv is a disposable folder holding one project's libraries
- Create → activate → install → freeze → deactivate
- **Starting your next project? Create its venv first**

<!--
⏱️ Slide Timing: 2 min

- Back to the shared fridge: each project now has its own lunchbox
- Practice now: make a folder, create a venv, install `requests`, freeze, deactivate
- Then delete `.venv` and rebuild it from `requirements.txt`: proof the recipe works
-->
