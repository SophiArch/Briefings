# Git and GitHub Live Demo — Presenter Script

Companion to `git_github_basics.md` (the "Live Demo — Git in VS Code" slide).
Runs about **15 minutes** in VS Code's built-in terminal on your own machine, with
GitHub open in a browser beside it.

**Legend:** 🗣️ = say · ⌨️ = type in the VS Code terminal · 👀 = point out on screen

---

## Before class (10 min, once)

- [ ] Check Git works and the pull setting is in place (run in any terminal):
  ```bash
  git --version
  git config --global pull.rebase true
  ```
- [ ] Check your GitHub sign-in is saved, so no password prompt appears on the projector:
  in any repo you own, `git push` should finish without asking for credentials
- [ ] On GitHub, create a **public** repo named `git-demo`
  - tick **Add a README file**; leave .gitignore as **None** (you'll add one live)
  - **don't clone it yet**: cloning is part of the demo
- [ ] Sign in to [colab.research.google.com](https://colab.research.google.com) in the
  same browser, and allow pop-ups for colab.research.google.com
- [ ] Arrange the screen with **two windows** side by side:
  - **Left**: VS Code with an empty window (**File → New Window**)
  - **Right**: browser on `github.com/<you>/git-demo`
- [ ] Make text readable from the back row:
  - VS Code: zoom in with `Ctrl/Cmd +` and raise **Terminal › Integrated: Font Size** to about 18
- [ ] Close Slack/email, turn on Do Not Disturb, and close terminals that show other projects

> ⚠️ Avoid running `git config --list` on screen: it shows your email address

---

## 1. Clone the repo (2 min)

1. VS Code → **Terminal → New Terminal** (`` Ctrl + ` ``)

⌨️
```bash
cd ~/Desktop
git clone https://github.com/<you>/git-demo.git
cd git-demo
git status
git log --oneline
```

👀
- Copy the clone URL live from the green **Code** button on GitHub, as on the Clone slide
- `git status` → "nothing to commit, working tree clean"
- `git log` → one commit, "Initial commit", which GitHub made when it created the README

2. Open the folder in VS Code: **File → Open Folder… → Desktop/git-demo**, then open a
   new terminal again (it starts inside `git-demo`)
   - Shortcut, if the `code` command is set up: `code -r .`

🗣️ "Clone happens once. From now on this folder is linked to GitHub."

---

## 2. First commit and push (3 min)

1. In the Explorer, create **`analysis.py`** with:
   ```python
   print("Hello, Git!")
   ```
   Save it (`Ctrl/Cmd + S`).

⌨️
```bash
git status
```
👀 `analysis.py` is **red, untracked**: Git sees it but isn't tracking it yet.
VS Code also marks it with a green **U** in the Explorer.

⌨️
```bash
git add analysis.py
git status
```
👀 Now it's **green**: in the staging area, ready for the next commit

⌨️
```bash
git commit -m "Add hello script"
git log --oneline
```
👀 Two commits now

2. Switch to the browser and refresh.

❓ Ask **before** refreshing: "I've committed. Will `analysis.py` be on GitHub yet?"

👀 It's **not there**: a commit is saved only on this computer

⌨️
```bash
git push
```
3. Refresh the browser. 👀 `analysis.py` appears.

🗣️ Point at the diagram slide: "add → commit stayed on my laptop; push sent it online."

---

## 3. See exactly what changed: `git diff` (2 min)

1. Add a second line to `analysis.py` and save:
   ```python
   print("Git tracks every change")
   ```

⌨️
```bash
git diff
```
👀 The new line is marked with `+` (green). If the output fills the screen, press `q`.

⌨️
```bash
git add .
git commit -m "Add second message"
git push
```

2. Browser → refresh → click the **commits** link (clock icon, "3 Commits") → click
   "Add second message"

👀 GitHub shows the same diff in the browser. This history is kept forever.

---

## 4. Undo a mistake: `git restore` (1 min)

1. In `analysis.py`, select all, delete everything, and save. 🗣️ "Oops."

⌨️
```bash
git status
git restore analysis.py
```
👀 The file contents come back (the VS Code editor reloads it)

🗣️ "This only works for changes since your last commit, which is a good reason to commit
often. And it can't be undone, so be sure before you run it."

---

## 5. Changes made elsewhere: `git pull` (3 min)

🗣️ "Imagine I edited my project on another computer. I'll fake that by editing directly
on GitHub."

1. Browser → click `README.md` → pencil icon ✏️ → add a line
   `Edited on the GitHub website` → **Commit changes…** → **Commit changes**

⌨️
```bash
cat README.md
```
👀 The new line **isn't** here; this copy is out of date

⌨️
```bash
git pull
cat README.md
```
👀 Now it is. That's why we pull at the **start** of every session.

**Optional: show the "rejected" error (+2 min)**
1. Browser: edit `README.md` on the website again and commit
2. VS Code: change `analysis.py`, save, then:
   ```bash
   git commit -am "Local change"
   git push
   ```
   👀 `! [rejected] ... (fetch first)`. Point to that row in the Common Errors slide.
3. Fix it:
   ```bash
   git pull
   git push
   ```

---

## 6. Keep secrets out: `.gitignore` (2 min)

⌨️
```bash
echo "API_KEY=secret123" > .env
git status
```
👀 Git wants to track `.env`, so a password could end up on GitHub

1. In the Explorer, create a file named **`.gitignore`** containing:
   ```
   .env
   ```
   Save it.

⌨️
```bash
git status
```
👀 `.env` has **disappeared** from the list; only `.gitignore` shows.
In the Explorer, `.env` is now greyed out: VS Code's sign that Git ignores it.

⌨️
```bash
git add .gitignore
git commit -m "Ignore .env"
git push
```
Refresh the browser. 👀 `.gitignore` is on GitHub, `.env` is not.

---

## 7. Colab ↔ GitHub (3 min)

1. New browser tab → [colab.research.google.com](https://colab.research.google.com) →
   **New notebook** → in a cell, run `print("Hello from Colab")`
2. **File → Save a copy in GitHub** → authorize if prompted
   - Repository: `<you>/git-demo`, Branch: `main`
   - File path: `hello_colab.ipynb`
   - Commit message: `Add notebook from Colab` → **OK**
3. Refresh the GitHub tab. 👀 `hello_colab.ipynb` is there. Colab committed it directly.
4. Click `hello_colab.ipynb` on GitHub, then in the address bar change
   `github.com` → `githubtocolab.com` and press Enter
   👀 It opens straight back in Colab
5. Back in VS Code:
   ```bash
   git pull
   ```
   👀 The notebook appears in the Explorer: the same push/pull loop

---

## Wrap-up (1 min)

1. Click the **Source Control** icon in VS Code's left sidebar

🗣️ "Everything I typed has a button here too. Learn the commands first, so the buttons
make sense."

🗣️ Recap the loop on the Summary slide: **pull → edit → status → add → commit → push**

🗣️ "Your first `git push` at home will ask you to sign in. That's the Signing In slide."

## After class

- [ ] Delete the local folder: `rm -rf ~/Desktop/git-demo`
- [ ] Delete the `git-demo` repo on GitHub (**Settings → Danger Zone → Delete this
  repository**), so the next run starts fresh with a clone
