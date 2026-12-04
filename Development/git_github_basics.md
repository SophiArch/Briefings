---
marp: true
author: Jason Lau
size: 16:9
theme: dracula
paginate: true
transition: fade
class:
- lead
header: "Git and GitHub Basics"
footer: "© 2026 SophiArch [lms.sophiarch.com](https://lms.sophiarch.com/courses?utm_source=briefings&utm_medium=referral&utm_campaign=git-github-basics)"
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

# <br><br><br><br>Git and GitHub Basics

![bg right width:50%](https://raw.githubusercontent.com/JasonL888/.claude/refs/heads/main/skills/marp_gen/assets/logo.png)

<!--
⏱️ Slide Timing: 1 min

- Today you'll put your own code online, safely backed up
  - no coding or command-line experience needed
- Everything we type today goes into a **terminal**, not into Python
- I'll show each step live right after its slide
  - so you see it working before you try it yourself
-->

---

# What You'll Do Today

- Put your code on **GitHub**, backed up and easy to share
- Learn one **daily loop** of six commands
- Fix the errors beginners hit most often
- Open your notebooks in **Colab** straight from GitHub

> By the end: a file you wrote, on your own GitHub page

<!--
⏱️ Slide Timing: 1 min

- You don't need to remember every command today
  - there's a one-page cheat sheet at the end
- The six-command loop is what you'll use **every single day**
  - everything else is occasional
- Keep the error slide handy: it answers most first-week questions
-->

---

# Sound Familiar?

<div class="columns">
<div>

```
analysis.ipynb
analysis_v2.ipynb
analysis_v2_fixed.ipynb
analysis_FINAL.ipynb
analysis_FINAL_really.ipynb
```

</div>
<div>

- Which one is the latest?
- What changed between them?
- What if your laptop dies?

</div>
</div>

> Git replaces this with **one file** and a full history of every change

<!--
⏱️ Slide Timing: 2 min

- Most of us manage versions by renaming files
  - it works, until you can't remember which copy is the good one
- With Git you keep **one** `analysis.ipynb`
  - every saved version still sits in its history
  - and you can see exactly which lines changed, and when
❓ Ask: "Who has a folder that looks like this right now?"
-->

---

# Git vs GitHub

<div class="columns">
<div>

- **Git** — a program on your computer
  - takes snapshots of your files
  - lets you go back to any snapshot
  - works offline

</div>
<div>

- **GitHub** — a website
  - keeps an online copy of your snapshots
  - backup if your laptop dies
  - share code; build a portfolio

</div>
</div>

> Git is the **save button**; GitHub is the **cloud drive** for your saves

<!--
⏱️ Slide Timing: 2 min

- Think of save points in a video game
  - Git makes the save points
  - GitHub keeps a copy of them in the cloud
- They're two separate things, made by different people
  - Git works fine without GitHub
  - GitHub needs Git to send it anything
- Employers often ask for a GitHub link, so this becomes your portfolio
-->

---

# How Git Moves Your Work

![center h:420](./Images/diag_git_workflow.png)

> **commit** saves on your computer; only **push** puts it on GitHub

<!--
⏱️ Slide Timing: 3 min

- The three boxes on the left are on **your computer**
  - only the pink box is online
- The staging area is like a shopping basket
  - `add` puts changes in the basket
  - `commit` is paying at the checkout: now it's a saved snapshot
- Here's the mistake almost everyone makes:
  - after `commit`, your work is still **only on your laptop**
  - only `push` sends it to GitHub
- We'll come back to this picture during every demo
-->

---

# Key Words

| Term | Plain-English meaning |
|------|------------------------|
| **Terminal** | A window where you type commands instead of clicking |
| **Repository (repo)** | A project folder that Git is tracking |
| **Commit** | A saved snapshot of your files, with a short message |
| **Staging** | Picking which changes go into the next commit |
| **Clone** | Download a GitHub repo to your computer, the first time |
| **Push** | Upload your new commits to GitHub |
| **Pull** | Download new commits from GitHub |

<!--
⏱️ Slide Timing: 2 min

- Don't try to memorise these now
  - you'll hear each word many times in the next hour
- **Commit** is the one to really understand
  - if you only remember one word today, make it this one
- Push and pull are mirror images: up to GitHub, down from GitHub
- Take a photo of this slide if you'd like a glossary
-->

---

# <br><br><br>Part 1<br>One-Time Setup

<!--
⏱️ Slide Timing: 0.5 min

- This part you do **once per computer**, then never again
- We'll install Git, tell it your name, and connect a GitHub repo
- If you get stuck here, put your hand up
  - nothing after this works until setup is done
-->

---

# Install Git and VS Code

<div class="columns">
<div>

- **Windows**
  1. Go to [git-scm.com/downloads](https://git-scm.com/downloads)
  2. Download and run the installer
  3. Editor screen: pick **Visual Studio Code**
  4. Keep every other default

</div>
<div>

- **Mac**
  1. Open the **Terminal** app
  2. Type `git --version`, press Enter
  3. If asked, click **Install**
  4. Wait a few minutes

</div>
</div>

> No VS Code yet? Get it from [code.visualstudio.com](https://code.visualstudio.com)

<!--
⏱️ Slide Timing: 3 min

- On Windows, the defaults also install a sign-in helper
  - it handles your GitHub login later, so don't untick anything
- Picking VS Code as the editor saves you from a confusing screen later
  - otherwise Git opens an old editor called Vim
- On a Mac, the Install button adds Apple's developer tools, which include Git
  - it can take 5–10 minutes on slow Wi-Fi
- If you've already got Git, that's fine: you can skip this slide
-->

---

# Open a Terminal in VS Code

- In VS Code: **Terminal** → **New Terminal**
- Type a command, press **Enter**, read the reply
- Four commands to move around:
```bash
pwd                # where am I?
ls                 # what's in this folder?
cd python-course   # go into a folder
cd ..              # go back up one folder
```

> Git commands go in the **terminal**, not in Python or a notebook cell

<!--
⏱️ Slide Timing: 3 min

- A terminal is just another way to tell the computer what to do
  - instead of double-clicking a folder, you type `cd` and its name
- On Windows the terminal is called PowerShell; on Mac it's zsh
  - all four commands work the same on both
- Use **VS Code's** terminal for Git
  - that's what makes signing in to GitHub easy later
- Tip: type the first few letters of a folder name and press **Tab** to finish it
-->

---

# Tell Git Who You Are

- Check Git is installed:
```bash
git --version
```
- Then run these three lines, with **your** name and email:
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global pull.rebase true
```

> Use the same email as your GitHub account, so commits link to your profile

<!--
⏱️ Slide Timing: 3 min

- Any version number is fine, for example `git version 2.47.1`
- Your name and email are stamped on every commit
  - like signing your name at the bottom of your work
- The third line sets how `git pull` combines GitHub's changes with yours
  - it puts your new commits on top of GitHub's, in one straight line
  - without it, newer Git versions stop with a confusing error
- You only ever run these once on each computer
-->

---

# Create Your GitHub Repository

<div class="columns">
<div>

- **Account** (skip if you have one)
  - [github.com](https://github.com) → **Sign up**
  - pick a professional username
  - verify your email

</div>
<div>

- **Repository**
  - **+** (top right) → **New repository**
  - name: `python-course`
  - **Private** is fine for coursework
  - turn on **Add README**
  - **.gitignore** template: **Python**
  - **Create repository**

</div>
</div>

<!--
⏱️ Slide Timing: 2 min

- Your username appears in every link you share
  - so pick one you'd be happy to put on a CV
- Adding a README gives the repo its first commit
  - that makes the next step, cloning, work smoothly
- The Python .gitignore stops junk files and secrets going online
  - we'll see what's inside it later
- I'll do these steps live right after the next slide
-->

---

# Clone It to Your Computer

- On GitHub: green **Code** button → copy the **HTTPS** link
- In a terminal: VS Code's, Mac **Terminal**, or Windows **PowerShell**
  - Mac with a **private** repo: use VS Code's terminal
```bash
cd ~
git clone https://github.com/your-username/python-course.git
```
- **File** → **Open Folder…** → choose `python-course`

> Clone **once** per computer; after that, use `git pull`

<div class="demo">🎬 Live demo: create and clone</div>

<!--
⏱️ Slide Timing: 5 min (incl. 🎬 Demo 1, 3 min)

- Any terminal works for Git; they all run the same commands
- A private repo asks you to sign in before it lets you clone
  - on Windows, a browser window opens, whichever terminal you use
  - on a Mac, only VS Code's terminal sends you to the browser
  - the Mac Terminal app asks for a password, and your GitHub password won't work there
- `cd ~` takes you to your home folder
  - keep projects out of OneDrive or iCloud folders: they fight with Git
- Clone makes a new folder with your files and a hidden `.git` folder
  - `.git` is Git's memory; never delete or edit it by hand
- Opening the folder in VS Code means every new terminal starts inside it
  - the most common error is running Git from the wrong folder
- 🎬 Demo 1: create the repo on GitHub, then clone and open it
-->

---

# <br><br><br>Part 2<br>The Daily Loop

<!--
⏱️ Slide Timing: 0.5 min

- Setup is done; from now on it's the same six commands every day
- Once you've done this loop three or four times, it sticks
-->

---

# The Daily Loop

1. **pull** — get the latest from GitHub
2. **edit** — work on your files and **save**
3. **status** — see what changed
4. **add** — pick the changes for your snapshot
5. **commit** — save the snapshot
6. **push** — send it to GitHub

> Start of a session: **pull**. After each exercise: **add**, **commit**, **push**

<!--
⏱️ Slide Timing: 2 min

- Steps 3 to 6 are the "save my work online" routine
  - they take about ten seconds once you know them
- Commit small and often
  - after each exercise is a good habit
  - small commits are easy to understand and easy to undo
- Step 2 says **save**: Git can't see changes you haven't saved in your editor
-->

---

# Save a Snapshot

```bash
git status                          # what changed?
git add hello.py                    # pick one file
git add .                           # ...or pick every changed file
git commit -m "Add hello script"    # save the snapshot
```

- In `git status`: **red** = not picked yet, **green** = picked
- Good message says **what** you did: "Add sales chart", not "update"

<!--
⏱️ Slide Timing: 3 min

- `git status` never changes anything, so it's always safe to run
  - when in doubt, run `git status`; it often tells you what to do next
- The dot in `git add .` means "everything in this folder"
  - handy, but check `git status` first so nothing unwanted sneaks in
- The `-m` is your message
  - in six months, "Fix chart title" will help you; "asdf" won't
-->

---

# Send It to GitHub

```bash
git push
```

- Refresh your repo page on GitHub to see the change
- **First time only:** a sign-in window opens
  - when you clone a private repo, or on your first push
  - sign in to GitHub → **Authorize**

> Committed but not pushed = still **only on your computer**

<div class="demo">🎬 Live demo: first commit and push</div>

<!--
⏱️ Slide Timing: 6 min (incl. 🎬 Demo 2, 4 min)

- If your repo is private, you already signed in when you cloned
  - then this push just works, with no window
- GitHub stopped accepting your account password in the terminal in 2021
  - many older tutorials still show it, which causes confusion
  - the browser sign-in replaces it
- After this first time you won't be asked again on that computer
- 🎬 Demo 2: create a file, add, commit, check GitHub, then push
❓ Ask (in the demo, before pushing): "I've committed. Is my file on GitHub yet?"
-->

---

# See What Changed

```bash
git status          # which files changed?
git diff            # which lines changed?
git log --oneline   # what commits have I made?
```

- In `git diff`: **+** lines were added, **-** lines were removed
- Screen stuck with `:` at the bottom? Press **q** to get out

<div class="demo">🎬 Live demo: diff and log</div>

<!--
⏱️ Slide Timing: 4 min (incl. 🎬 Demo 3, 2 min)

- These three commands only **look**; none of them change anything
- `git diff` shows changes you **haven't added yet**
  - run it just before `git add` to double-check your work
- Long output opens in a scrolling viewer
  - arrow keys to scroll, **q** to quit; nothing is broken
- 🎬 Demo 3: edit a line, diff it, commit and push, then see the history on GitHub
-->

---

# Get Changes from Elsewhere

```bash
git pull
```

- Run at the **start** of every session
- You need it after changes made:
  - on another computer, on the GitHub website, or in Colab

> Push rejected with `fetch first`? Run `git pull`, then `git push` again

<div class="demo">🎬 Live demo: edit on GitHub, then pull</div>

<!--
⏱️ Slide Timing: 5 min (incl. 🎬 Demo 4, 3 min)

- Picture this: you work on a lab PC, push, then go home
  - your laptop doesn't know about that work until you pull
- Git never downloads anything by itself
  - pull is how you ask for it
- Pulling **before** you start editing avoids most errors
  - including the "rejected" one at the bottom of the slide
- 🎬 Demo 4: edit the README on GitHub, then pull it down
-->

---

# Undo Edits You Haven't Committed

```bash
git restore hello.py
```

- Puts the file back exactly as it was at your last commit
- Works only for changes **since** that commit, so commit often

> There's no undo for this: your uncommitted edits are gone for good

<div class="demo">🎬 Live demo: break a file, then restore it</div>

<!--
⏱️ Slide Timing: 3 min (incl. 🎬 Demo 5, 1 min)

- This is the undo you'll actually need as a beginner
  - you broke something and want the working version back
- It's like reloading your last save point in a game
  - anything since that save is lost, so be sure first
- Older tutorials show `git checkout -- file`; `git restore` is the newer, clearer way
- 🎬 Demo 5: delete everything in a file, then bring it back
-->

---

# Keep Files Out with `.gitignore`

- Some files should **never** go to GitHub
  - `.env` files with passwords and API keys
  - `.venv/` and `__pycache__/`: easy to recreate
  - large data files: GitHub blocks files over 100 MB
- Your Python template already lists most of these
- Add your own, one file or folder per line:
```
data/raw/
scratch.ipynb
```

> `.gitignore` only stops **new** files; anything already committed stays

<div class="demo">🎬 Live demo: hide a secret</div>

<!--
⏱️ Slide Timing: 4 min (incl. 🎬 Demo 6, 2 min)

- Public repos are scanned by bots looking for leaked keys
  - a leaked key can be abused within minutes
- `.venv` can hold thousands of files, and `uv sync` rebuilds it anyway
- For big datasets, ignore the file
  - and write in your README where to download it
- If a secret does get committed, deleting the file isn't enough
  - it's still in the history: change the password or key right away
- 🎬 Demo 6: create a `.env`, watch Git ignore it, then ignore a file of your own
-->

---

# <br><br><br>Part 3<br>Notebooks and Getting Unstuck

<!--
⏱️ Slide Timing: 0.5 min

- You now know the whole daily loop
- This last part covers Jupyter notebooks and Colab
  - plus what to do when Git shows you an error
-->

---

# Notebooks and Git

- Commit `.ipynb` files like any other file
- A notebook is stored as text (JSON), so `git diff` looks messy
  - for a readable view, click it in VS Code's **Source Control** panel
- Outputs like charts make notebooks large
  - **Clear All Outputs** before committing if a file gets big
- Keep data files small, or ignore them

<!--
⏱️ Slide Timing: 2 min

- Open a notebook in a plain text editor and you'll see the JSON
  - your code and outputs are inside, wrapped in a lot of brackets
- That's why the terminal diff is hard to read
  - VS Code shows the same change cell by cell instead
- You don't have to clear outputs every time
  - just when a notebook is several megabytes and growing
-->

---

# Colab and GitHub

- **Open** a notebook from GitHub
  - Colab: **File** → **Open notebook** → **GitHub** tab
  - or change `github.com` to `githubtocolab.com` in the link
- **Save** a notebook to GitHub
  - Colab: **File** → **Save a copy in GitHub**
- Then run `git pull` on your computer to get it

> Edits in Colab are **not** on GitHub until you save a copy there

<div class="demo">🎬 Live demo: Colab to GitHub and back</div>

<!--
⏱️ Slide Timing: 5 min (incl. 🎬 Demo 7, 3 min)

- Colab works on its own copy of the notebook
  - close the tab without saving to GitHub, and those changes stay only in Colab
- Private repos need one extra step
  - tick **Include private repos** and let Colab access GitHub
- "Save a copy in GitHub" makes a commit for you
  - that's why your laptop then needs a pull
- 🎬 Demo 7: make a notebook in Colab, save it to GitHub, pull it in VS Code
-->

---

# Common Errors and Fixes

| Message you see | What to do |
|-----------------|------------|
| `fatal: not a git repository` | You're in the wrong folder: `cd` into your project folder |
| `Please tell me who you are` | Run the `git config --global` lines from setup |
| Asked for a password, or `Authentication failed` | Use VS Code's terminal; or paste a GitHub token as the password |
| `! [rejected] ... (fetch first)` | `git pull`, then `git push` again |
| `Need to specify how to reconcile divergent branches` | Run `git config --global pull.rebase true`, then `git pull` |
| `CONFLICT` after `git pull` | Run `git rebase --abort` to go back, then ask for help |
| `nothing to commit, working tree clean` | Not an error. Did you **save** the file in your editor? |
| Strange screen after `git commit` | Type `:q!` and press Enter; commit again with `-m "message"` |

<!--
⏱️ Slide Timing: 4 min

- Read the whole message: Git often tells you the fix in its last lines
- A token is a long password made just for Git
  - GitHub → Settings → Developer settings → Personal access tokens
  - treat it like a password; never put it in your code
- A conflict means the same lines changed in two places
  - Git can't guess which version you want, so it stops and asks
  - `git rebase --abort` takes you back to how things were before the pull
- When you ask for help, copy the **exact** error message, not "Git broke"
-->

---

# Same Thing, with Buttons

- VS Code's **Source Control** panel (left sidebar)
  - **+** next to a file = `git add`
  - type a message, click **Commit** = `git commit`
  - **Sync Changes** = `git pull` then `git push`
- Use whichever you prefer once the commands make sense

> Learn the commands first: they work everywhere, and the buttons are built on them

<div class="demo">🎬 Live demo: the Source Control panel</div>

<!--
⏱️ Slide Timing: 2 min (incl. 🎬 Demo 8, 1 min)

- Every button runs one of the commands you've just learned
- When a button shows an error, you'll now understand what it means
- Online guides and AI assistants mostly give you commands
  - so typing them stays useful even if you prefer buttons
-->

---

# Summary

| Command | When to use it |
|---------|----------------|
| `git clone <link>` | Once: copy a GitHub repo to your computer |
| `git pull` | Start of every session |
| `git status` | Any time you're unsure what's going on |
| `git add <file>` / `git add .` | Pick changes for the next commit |
| `git commit -m "message"` | Save a snapshot on your computer |
| `git push` | Send your commits to GitHub |
| `git diff` / `git log --oneline` | See what changed, and the history |
| `git restore <file>` | Throw away edits since the last commit |

<!--
⏱️ Slide Timing: 2 min

- The daily loop again: pull, edit, status, add, commit, push
- If you remember only one command, make it `git status`
  - it tells you where you are and often what to do next
- Branches and teamwork come next, once this loop feels natural
-->

---

# Your Turn

1. Install Git, then run the three `git config` lines
2. Create `python-course` on GitHub, with **README** and **Python .gitignore**
3. Clone it, open it in VS Code, and copy in one exercise file
4. **add** → **commit** → **push**, then find the file on GitHub
5. Open a notebook from your repo in Colab

> Stuck? Check Common Errors, then ask with the exact error message

<!--
⏱️ Slide Timing: 1 min

- This is the same thing you watched me do, now on your own computer
- Expect your first push to ask you to sign in; that's normal
- Once this works, push every exercise you finish in this course
  - by the end you'll have a portfolio without extra effort
-->

---

# References

| Topic | Source |
|-------|--------|
| **Pro Git book** | Chacon, S., & Straub, B. (2014). [*Pro Git* (2nd ed.)](https://git-scm.com/book/en/v2). Apress. |
| **Installing Git** | Git Project. (2026). [Downloads](https://git-scm.com/downloads). |
| **GitHub quickstart** | GitHub. (2026). [Hello World](https://docs.github.com/en/get-started/start-your-journey/hello-world). GitHub Docs. |
| **Access tokens** | GitHub. (2026). [Managing your personal access tokens](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens). GitHub Docs. |
| **.gitignore templates** | GitHub. (2026). [github/gitignore](https://github.com/github/gitignore). GitHub repository. |
| **VS Code + Git** | Microsoft. (2026). [Source control in VS Code](https://code.visualstudio.com/docs/sourcecontrol/overview). VS Code Docs. |
| **Cheat sheet** | GitHub Education. (2026). [Git cheat sheet](https://education.github.com/git-cheat-sheet-education.pdf). |
| **Colab + GitHub** | Google. (2026). [Using Google Colab with GitHub](https://colab.research.google.com/github/googlecolab/colabtools/blob/main/notebooks/colab-github-demo.ipynb). |

<!--
⏱️ Slide Timing: 1 min

- Bookmark the cheat sheet first: one printable page
- GitHub's Hello World is a 10-minute practice run in your browser
- Pro Git is free online; chapters 1 and 2 match today's session
-->
