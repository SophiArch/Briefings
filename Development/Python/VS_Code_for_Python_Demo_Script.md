# VS Code for Python Live Demo — Presenter Script

Companion to `VS_Code_for_Python.md`. The demo is split into **six short parts**, each
run straight after the slide marked **🎬 Live demo**, so students see every step
working right after it's explained.

- **Demo time:** about 18 minutes in total; the whole session runs about 50 minutes
- **Where:** VS Code on your own machine, in a fresh profile with no extensions
- **Project name:** `first-project`, the same name students use on the slides

**Legend:** 🗣️ = say · ⌨️ = type in the VS Code terminal · 👀 = point out on screen

| Demo | Run after slide | Time |
|------|-----------------|------|
| 1. Tour the window | Find Your Way Around | 2 min |
| 2. Install the extensions | Add Python Support | 3 min |
| 3. Create and open a project | Create a Project | 3 min |
| 4. Autocomplete, mistakes, run | Write and Run a Script | 3 min |
| 5. Watch the total grow | Pause Your Program with the Debugger | 4 min |
| 6. A notebook in VS Code | Notebooks in VS Code | 3 min |

---

## Before class (10 min, once)

- [ ] VS Code and Python (from python.org) are installed; in any terminal:
  ```bash
  python3 --version     # Mac; on Windows: python --version
  ```
- [ ] A fresh VS Code **profile**, so students see what they'll see, with no extensions:
  **⚙️ (bottom left) → Profiles → New Profile…** → name it `Demo`, untick everything
  to copy → **Create**. Switch back to it at the start of the demo.
  - if `Demo` already exists from last time, delete it and make it again
- [ ] No leftover folder: `ls ~` shows no `first-project`
- [ ] Text readable from the back row (in the `Demo` profile):
  - zoom in with `Ctrl/Cmd +` two or three times
  - **Settings** → search `terminal font size` → about 18
- [ ] Slack and email closed, Do Not Disturb on, no other VS Code windows open

> ⚠️ A new profile starts with the default theme. That's fine: it's what students see.

---

## Demo 1 — Tour the window (2 min)

*After the slide "Find Your Way Around"*

In the `Demo` profile: **File → New Window**, close the Welcome tab

👀 Point at each area, in the same order as the diagram:
- **Activity Bar**: hover over each icon to show its name. Click **Explorer** twice:
  the Side Bar hides and comes back.
- **Side Bar**: empty, with an **Open Folder** button. 🗣️ "Your project's files will
  show here once we open one."
- **Editor**: `Ctrl/Cmd + N` opens a new tab; close it again
- **Panel**: **Terminal → New Terminal**. 🗣️ "Same terminal as the Terminal or
  PowerShell app, just built in."
- **Status Bar**: no Python shown yet. 🗣️ "Remember this spot. Python will appear here
  in a few minutes."

⌨️ `Ctrl/Cmd + Shift + P`, type `theme` → **Preferences: Color Theme**, arrow through
two or three, press `Esc` to keep the current one

🗣️ "If you forget where something is, don't hunt through menus. Open this and type
what you want."

---

## Demo 2 — Install the extensions (3 min, students follow along)

*After the slide "Add Python Support"*

🗣️ "Do this with me now. It's the only setup step you need inside VS Code."

1. `Ctrl/Cmd + N` for a new tab, type `print("hi")`
2. Click **Plain Text** in the Status Bar → choose **Python**

👀 VS Code colours the text, but there's no Python version in the Status Bar, and
hovering over `print` shows nothing.
VS Code may pop up *"Do you want to install the recommended 'Python' extension?"*:
🗣️ "Clicking Install there also works. I'll show you the long way so you can find it later."

3. Click **Extensions** (four squares) in the Activity Bar
4. Search `Python` → the one by **Microsoft** with the ✔ badge → **Install**

👀 Point at the publisher name and the tick. 🗣️ "Check these every time.
Lookalike extensions exist."

5. Search `Jupyter` → **Microsoft** → **Install**
6. Clear the search box. 👀 Under **Installed**: Python, Jupyter, and also **Pylance**
   and **Python Debugger**, which came along with Python.

7. Click back on the `print("hi")` tab

👀 The Status Bar now shows a Python version, and hovering over `print` explains what it
does. 🗣️ "Same file, same text. The extension is what changed."
(The **▷** button shows up on saved `.py` files, as in Demo 4.)

8. Close the tab, **Don't Save**

---

## Demo 3 — Create and open a project (3 min)

*After the slide "Create a Project"*

**Make the project folder**

1. **File → Open Folder…** → go to your home folder → **New Folder** → `first-project` → **Open**
   - if VS Code asks "Do you trust the authors?", click **Yes, I trust the authors**

👀 Explorer shows `FIRST-PROJECT`, empty. 🗣️ "One project, one folder."

**Create the environment**

2. `Ctrl/Cmd + Shift + P` → **Python: Create Environment** → **Venv** → pick the Python
   you installed (e.g. **Python 3.14**)

👀 A **`.venv`** folder appears in the Explorer after a few seconds.
🗣️ "The project's private Python. VS Code will use it for this folder. Never edit it by hand."

**Install a library**

3. **Terminal → New Terminal**

👀 The prompt starts with **`(.venv)`**. 🗣️ "VS Code switched it on for us. Anything
`pip` installs now goes into this project only."

⌨️
```bash
pip install pandas
```
👀 Downloads pandas and a few helpers it needs. Ends with *Successfully installed…*

🗣️ "We'll see `.venv` in the Status Bar as soon as we open a Python file, which is next.
That's the next slide's point: VS Code found the project's own Python by itself."

---

## Demo 4 — Autocomplete, mistakes, run (3 min)

*After the slide "Write and Run a Script"*

1. In the Explorer, hover over `first-project` → **New File** icon → `scores.py`
2. Type the code slowly; don't paste it:

```python
scores = [72, 85, 90, 64]
total = 0
for score in scores:
    total = total + score
average = total / len(scores)
print(f"Average score: {average}")
```

👀 While typing:
- typing `len(` shows a pop-up describing `len`
- type `ave` on the `print` line: a suggestion for `average` appears. Press **Tab**.
- the tab shows a **white dot**: unsaved. `Ctrl/Cmd + S` and it goes away.

**Make a mistake on purpose**

3. On the last line, change `average` to `averag` and save

👀 Red wavy line under `averag`. Hover over it: *"averag" is not defined*.
The Status Bar shows **1 error**; click it to open the **Problems** tab.

🗣️ "VS Code spotted this before I even ran it."

4. Fix it back to `average` and save. 👀 The red line and the error count go.

**Run it two ways**

5. Click **▷** at the top right

👀 Terminal shows `Average score: 77.75`

👀 Status Bar, bottom right: Python with **`.venv`**. If it shows a different Python:
click it → pick the entry with `.venv`.

⌨️ In the `(.venv)` terminal:
```bash
python scores.py
```
👀 Same output. 🗣️ "Both use the project's `.venv`. With `(.venv)` in the prompt,
`python` works on Mac too."

---

## Demo 5 — Watch the total grow (4 min)

*After the slide "Pause Your Program with the Debugger"*

1. Click in the gutter left of the line number for `total = total + score`
   👀 a **red dot**
2. Press **F5** → **Python Debugger** → **Python File**
   - Mac laptops may need `fn + F5`; or use the **▷** dropdown → **Python Debugger: Debug Python File**

👀
- That line is highlighted in yellow: the program is **paused** before running it
- The Side Bar switched to **Run and Debug**. Under **Variables → Locals**:
  `scores`, `total = 0`, `score = 72`
- The debug toolbar has appeared at the top

3. Hover over `total` in the editor. 👀 Its value appears in a tooltip.

4. Press **Continue** (▷ in the toolbar, or F5)

👀 Paused on the same line again, one trip round the loop later: `total = 72`, `score = 85`

❓ Ask **before** the next Continue: "What will `total` be next?"
(Answer: 72 + 85 = 157)

5. Continue again. 👀 `total = 157`, `score = 90`.

6. Click the red dot to remove it, then press **Step Over** (F10) a few times

👀 The highlight moves one line at a time. `average` appears in Variables once its line runs.

7. While paused, open the **Debug Console** tab in the Panel, type:
   ```python
   total / 2
   ```
   👀 Python answers using the paused program's values.

8. **Stop** (⏹ in the toolbar)

🗣️ "Instead of guessing what your code does, pause it and look."

---

## Demo 6 — A notebook in VS Code (3 min)

*After the slide "Notebooks in VS Code"*

⌨️ In the `(.venv)` terminal:
```bash
pip install ipykernel
```

1. `Ctrl/Cmd + Shift + P` → **Create: New Jupyter Notebook**
2. `Ctrl/Cmd + S` → save as `explore.ipynb` in `first-project`
3. **Select Kernel** (top right) → **Python Environments** → the one with `.venv`
4. First cell:
   ```python
   import pandas as pd

   df = pd.DataFrame({"student": ["A", "B", "C", "D"], "score": [72, 85, 90, 64]})
   df
   ```
   **Shift + Enter**

👀 A table appears under the cell, just like Colab, and a new empty cell below

5. In the new cell:
   ```python
   df["score"].mean()
   ```
   **Shift + Enter**. 👀 `77.75`: same answer as the script.

6. Click **Jupyter Variables** in the notebook toolbar (may be under **…**)
   👀 `df` listed with its type and size. 🗣️ "Same idea as Colab's Variables panel."

🗣️ "Colab for a quick start; VS Code when the work grows into a project."

🗣️ Recap on the Summary slide: **open folder → check `.venv` → write → save → run → debug**

---

## Common gotchas (if they happen live)

| Symptom | Fix |
|---|---|
| No **▷** after installing Python | Wait 10 seconds for it to load, or reopen the file |
| Status Bar shows a Python without `.venv` | Click it → pick the `.venv` entry |
| F5 opens a "select debugger" list that has no Python | Python Debugger extension missing: install it from Extensions |
| **Select Kernel** list has no `.venv` | Run `pip install ipykernel` in a `(.venv)` terminal, then **Select Kernel → Select Another Kernel…** and look again |
| Notebook pops up *"requires the ipykernel package"* | Click **Install** |
| **Python: Create Environment** isn't in the Command Palette | Click the 🐍 **Python** icon in the Activity Bar → **+** (create environment); or in the terminal: `python3 -m venv .venv` (Windows: `python -m venv .venv`) |
| Terminal prompt doesn't show `(.venv)` | Close the terminal (🗑️) and open a new one, after `.venv` exists |
| Windows: *running scripts is disabled on this system* | In PowerShell: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then a new terminal |
| `pip install` worked but the import still fails | It went into another Python: check for `(.venv)`, then install again |

---

## After class

- [ ] Delete the project: `rm -rf ~/first-project`
- [ ] Switch back to your usual profile: **⚙️ → Profiles → Default**
- [ ] Delete the `Demo` profile (**⚙️ → Profiles**, right-click `Demo` → **Delete**),
  so the next run starts with no extensions
