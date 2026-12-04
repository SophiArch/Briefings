# Git and GitHub Live Demo — Presenter Script

Companion to `git_github_basics.md`. The demo is split into **eight short parts**, each
run straight after the slide marked **🎬 Live demo**, so students see every command
working right after it's explained.

- **Demo time:** about 19 minutes in total; the whole session runs about 70 minutes
- **Where:** VS Code's built-in terminal, with GitHub open in a browser beside it
- **Repo name:** `python-course`, the same name students use on the slides

**Legend:** 🗣️ = say · ⌨️ = type in the VS Code terminal · 👀 = point out on screen

| Demo | Run after slide | Time |
|------|-----------------|------|
| 1. Create and clone | Clone It to Your Computer | 3 min |
| 2. First commit and push | Send It to GitHub | 4 min |
| 3. Diff and log | See What Changed | 2 min |
| 4. Edit on GitHub, then pull | Get Changes from Elsewhere | 3 min |
| 5. Break a file, then restore it | Undo Edits You Haven't Committed | 1 min |
| 6. Hide a secret | Keep Files Out with `.gitignore` | 2 min |
| 7. Colab to GitHub and back | Colab and GitHub | 3 min |
| 8. The Source Control panel | Same Thing, with Buttons | 1 min |

---

## Before class (10 min, once)

- [ ] Git is installed and set up (run in any terminal):
  ```bash
  git --version
  git config --global pull.rebase true
  ```
- [ ] Your GitHub sign-in is saved, so no login prompt appears on the projector:
  in any repo you own, `git push` should finish without asking
- [ ] Your GitHub account has **no** repo called `python-course`
  - if it does, rename it (**Settings → Repository name**) or use a spare demo account
- [ ] No leftover folder from last time: `ls ~` shows no `python-course`
- [ ] Signed in to [github.com](https://github.com) and
  [colab.research.google.com](https://colab.research.google.com) in the same browser;
  pop-ups allowed for Colab
- [ ] Screen set up with **two windows** side by side:
  - **Left**: VS Code, empty window (**File → New Window**), terminal open
  - **Right**: browser on your GitHub profile page
- [ ] Text readable from the back row:
  - VS Code: zoom in with `Ctrl/Cmd +`; set **Terminal › Integrated: Font Size** to about 18
  - browser: zoom to 150%
- [ ] Slack and email closed, Do Not Disturb on, no terminals showing other projects

> ⚠️ Don't run `git config --list` on screen: it shows your email address

---

## Demo 1 — Create and clone (3 min)

*After the slide "Clone It to Your Computer"*

**Create the repo on GitHub** (browser)

1. **+** (top right) → **New repository**
2. Name: `python-course` · **Private** · turn on **Add README** · **.gitignore**: **Python**
3. **Create repository**

👀 Two files already: `README.md` and `.gitignore`. GitHub made the first commit for us.

**Clone it** (VS Code)

1. On GitHub: green **Code** button → **HTTPS** → copy icon

⌨️
```bash
cd ~
git clone <paste the link>
cd python-course
ls
```
👀 Same two files as on GitHub. (`.gitignore` starts with a dot, so `ls` hides it;
it shows in VS Code.)

2. **File → Open Folder… → python-course**
   - if VS Code asks "Do you trust the authors?", click **Yes**
3. Open a new terminal (**Terminal → New Terminal**)

⌨️
```bash
pwd
git status
```
👀 `pwd` ends in `python-course`; `git status` says "nothing to commit, working tree clean"

🗣️ "Clone happens once. From now on, this folder is connected to GitHub. And because
I opened the folder in VS Code, every new terminal starts in the right place."

---

## Demo 2 — First commit and push (4 min)

*After the slide "Send It to GitHub"*

1. In the Explorer, create **`hello.py`**:
   ```python
   print("Hello, Git!")
   ```
   Save it (`Ctrl/Cmd + S`).

⌨️
```bash
git status
```
👀 `hello.py` is **red**, under "Untracked files": Git sees it but won't save it yet.
VS Code also shows a green **U** next to it in the Explorer.

⌨️
```bash
git add hello.py
git status
```
👀 Now it's **green**: it's in the basket, ready for the next snapshot

⌨️
```bash
git commit -m "Add hello script"
git log --oneline
```
👀 Two commits: GitHub's first one and ours

2. Switch to the browser.

❓ Ask **before** refreshing: "I've committed. Is `hello.py` on GitHub yet?"

3. Refresh. 👀 It's **not there**. A commit is saved only on this computer.

⌨️
```bash
git push
```
4. Refresh again. 👀 `hello.py` is there.

🗣️ "Back to the diagram: add and commit stayed on my laptop. Only push went up to the
cloud."

🗣️ "At home, a sign-in window opens the first time Git talks to GitHub: when you clone
a private repo, or on your first push. Sign in, click Authorize, and it won't ask
again. Mine's already signed in."

---

## Demo 3 — Diff and log (2 min)

*After the slide "See What Changed"*

1. Add a second line to `hello.py` and save:
   ```python
   print("Git tracks every change")
   ```

⌨️
```bash
git diff
```
👀 The new line has a green `+`. If the screen shows `:` at the bottom, press `q`.

⌨️
```bash
git add .
git commit -m "Add second message"
git push
git log --oneline
```
👀 Three commits, newest at the top

2. Browser → refresh → click the **commits** link (clock icon) → click "Add second message"

👀 GitHub shows the same green `+` line. 🗣️ "This history is kept forever. You can
always see what changed, and when."

---

## Demo 4 — Edit on GitHub, then pull (3 min)

*After the slide "Get Changes from Elsewhere"*

🗣️ "Imagine I worked on another computer. I'll fake that by editing on GitHub directly."

1. Browser → click `README.md` → pencil icon ✏️ → add a line `Edited on GitHub` →
   **Commit changes…** → **Commit changes**

⌨️
```bash
cat README.md
```
👀 The new line **isn't** here. This copy doesn't know about it yet.

⌨️
```bash
git pull
cat README.md
```
👀 Now it is. 🗣️ "Git never downloads anything by itself. Pull at the start of every
session."

**Optional: the "rejected" error (+2 min)**

1. Browser: edit `README.md` on GitHub again and commit
2. VS Code: change `hello.py`, save, then:
   ```bash
   git add .
   git commit -m "Local change"
   git push
   ```
   👀 `! [rejected] ... (fetch first)`. 🗣️ "GitHub has something I don't. Exactly the tip
   at the bottom of the slide."
3. Fix it:
   ```bash
   git pull
   git push
   ```
   👀 No editor popped up and no extra commit appeared: that's the `pull.rebase true`
   line from setup

---

## Demo 5 — Break a file, then restore it (1 min)

*After the slide "Undo Edits You Haven't Committed"*

1. In `hello.py`: select all, delete, save. 🗣️ "Oops."

⌨️
```bash
git status
git restore hello.py
```
👀 `hello.py` is back; the VS Code editor reloads it

🗣️ "It went back to my last commit. Anything I'd typed since then would be gone too,
and there's no undo for this, so be sure first."

---

## Demo 6 — Hide a secret (2 min)

*After the slide "Keep Files Out with `.gitignore`"*

1. In the Explorer, create a file named **`.env`** containing:
   ```
   API_KEY=secret123
   ```
   Save it.

⌨️
```bash
git status
```
👀 `.env` is **not listed**. In the Explorer it's greyed out.

2. Open `.gitignore`, press `Ctrl/Cmd + F`, search `.env`

👀 It's already there. 🗣️ "The Python template we ticked when creating the repo did this
for us."

3. Now a data file. In the Explorer, create folder **`data/raw`**, and inside it a file
   **`sales.csv`** with any text. Save.

⌨️
```bash
git status
```
👀 `data/` shows as untracked. 🗣️ "Say this file is 2 GB. I don't want it on GitHub."

4. At the bottom of `.gitignore`, add the line `data/raw/` and save.

⌨️
```bash
git status
```
👀 `data/` is gone; only `.gitignore` shows as changed

⌨️
```bash
git add .gitignore
git commit -m "Ignore raw data folder"
git push
```
5. Refresh the browser. 👀 `.gitignore` is updated; `.env` and `data/` are not on GitHub.

---

## Demo 7 — Colab to GitHub and back (3 min)

*After the slide "Colab and GitHub"*

1. New browser tab → [colab.research.google.com](https://colab.research.google.com) →
   **New notebook** → run `print("Hello from Colab")`
2. **File → Save a copy in GitHub** → authorize if asked
   - Repository: `<you>/python-course` · Branch: `main`
   - tick **Include private repos** if the repo doesn't appear
   - File path: `hello_colab.ipynb`
   - Commit message: `Add notebook from Colab` → **OK**
3. GitHub tab → refresh. 👀 `hello_colab.ipynb` is there: Colab made the commit
4. Click `hello_colab.ipynb` → click the **Open in Colab** badge at the top of the
   notebook (Colab adds it when saving)
   - for a public repo, changing `github.com` to `githubtocolab.com` in the address bar
     does the same

👀 It opens straight back in Colab

5. Back in VS Code:
   ```bash
   git pull
   ```
   👀 The notebook appears in the Explorer. 🗣️ "Same loop: Colab pushed, I pulled."

---

## Demo 8 — The Source Control panel (1 min)

*After the slide "Same Thing, with Buttons"*

1. Change `hello.py` and save
2. Click the **Source Control** icon in the left sidebar
   - 👀 `hello.py` is listed with an **M** for "modified"
   - click it: a side-by-side view of what changed, like `git diff`
3. Hover over `hello.py` → **+** (that's `git add`)
4. Type `Try the buttons` in the message box → **Commit**
5. **Sync Changes** (that's pull, then push)
   - if VS Code asks to confirm, click **OK**

🗣️ "Every button is one of the commands you've just learned. Use whichever you like.
When a button shows an error, you'll now know what it means."

🗣️ Recap on the Summary slide: **pull → edit → status → add → commit → push**

---

## After class

- [ ] Delete the local folder: `rm -rf ~/python-course`
- [ ] Delete the repo on GitHub (**Settings → Danger Zone → Delete this repository**),
  so the next run starts fresh
- [ ] If you renamed your own `python-course` repo, rename it back
