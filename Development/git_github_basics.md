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
footer: "© 2026 SophiArch [lms.sophiarch.com](https://lms.sophiarch.com)"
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

# <br><br><br><br>Git and GitHub Basics

![bg right width:50%](https://raw.githubusercontent.com/JasonL888/.claude/refs/heads/main/skills/marp_gen/assets/logo.png)

<!--
⏱️ Slide Timing: 1 min

- Goal for today: get every student's code safely online
  - by the end, each person has pushed one file to their own GitHub repo
- No prior coding experience assumed
- Commands are typed in a terminal, not in Python
-->

---

# Why Use Git and GitHub?

<div class="columns">
<div>

- **Git** — a program on your computer
  - records snapshots of your code
  - lets you go back if something breaks
  - shows exactly what changed

</div>
<div>

- **GitHub** — a website
  - stores a copy of your Git project online
  - backup + share with others
  - open notebooks directly in Colab

</div>
</div>

> Git works without GitHub, but GitHub needs Git

<!--
⏱️ Slide Timing: 2 min

- Analogy: Git is like "save points" in a video game
  - you can always reload an earlier save
- GitHub is the cloud locker that holds those save points
  - similar to Google Drive, but it keeps every version
- Common confusion: they are two separate things made by different groups
- Employers often look at GitHub profiles as a portfolio
❓ Ask: "Has anyone lost work because a file got overwritten or deleted?"
-->

---

# Key Words

| Term | Plain-English meaning |
|------|------------------------|
| **Repository (repo)** | A project folder that Git is tracking |
| **Commit** | A saved snapshot of your files, with a short message |
| **Staging** | Choosing which changes go into the next commit |
| **Clone** | Download a copy of a GitHub repo to your computer |
| **Push** | Upload your new commits to GitHub |
| **Pull** | Download new commits from GitHub to your computer |

<!--
⏱️ Slide Timing: 2 min

- Don't memorise now; these words come back on every following slide
- "Commit" is the most important idea
  - a commit only exists on your PC until you push it
- Push and pull are mirror images: up vs down
- Suggest students screenshot this table as a glossary
-->

---

# Installing Git

<div class="columns">
<div>

- **Windows**
  1. Go to [git-scm.com/downloads](https://git-scm.com/downloads)
  2. Download the Windows installer
  3. Run it; keep the default options
  4. Open **Git Bash** from the Start Menu

</div>
<div>

- **Mac**
  - Option 1: in **Terminal**, type `git --version`
    - if Git is missing, macOS offers to install it — click **Install**
  - Option 2: with Homebrew
  ```bash
  brew install git
  ```

</div>
</div>

<!--
⏱️ Slide Timing: 3 min

- Windows defaults also install Git Credential Manager
  - this handles GitHub sign-in for us later, so don't untick it
- Mac Option 1 installs Apple's Command Line Tools (a few minutes)
  - easiest route for most students; no Homebrew needed
- Homebrew only if students already use it
- Walk around and check installs before moving on
-->

---

# Check Install and Set Your Identity

- Check Git is installed (Terminal on Mac, Git Bash on Windows)
```bash
git --version
```
- Expect something like `git version 2.47.1`
- Tell Git who you are — do this **once** per computer
```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global pull.rebase true
```

> Use the same email as your GitHub account so commits link to your profile

<!--
⏱️ Slide Timing: 3 min

- Exact version number doesn't matter; any recent version works
- Name and email are stamped on every commit, like signing your work
- `pull.rebase true` tells `git pull` how to combine online and local commits
  - without it, recent Git versions stop with a "divergent branches" error
- Check settings anytime with `git config --list`
-->

---

# Create a GitHub Account and Repository

<div class="columns">
<div>

- **Account**
  - Visit [github.com](https://github.com) → **Sign up**
  - Choose a professional username
  - Verify your email

</div>
<div>

- **New repository**
  - Click **+** (top-right) → **New repository**
  - Enter a name, e.g. `python-course`
  - Choose **Public** or **Private**
  - Tick **Add a README file**
  - Click **Create repository**

</div>
</div>

<!--
⏱️ Slide Timing: 3 min

- Username shows up in every repo URL and on your CV
  - avoid jokes you'd regret in a job interview
- Ticking "Add a README" matters
  - gives the repo a first commit, so cloning works smoothly
- Optional: set "Add .gitignore" to the Python template (covered later)
- Private is fine for coursework; public is good for a portfolio
-->

---

# Clone the Repository to Your Computer

- On GitHub, click the green **Code** button → copy the **HTTPS** URL
- In Terminal / Git Bash, go to where you keep projects, then clone
```bash
cd Documents
git clone https://github.com/your-username/python-course.git
cd python-course
```
- You now have a folder `python-course` linked to GitHub

> Run Git commands **inside** the project folder — otherwise you get `not a git repository`

<!--
⏱️ Slide Timing: 3 min

- `cd` means "change directory", i.e. move into a folder
- Clone only happens once per computer per repo
  - after that, use pull to get updates
- The hidden `.git` folder inside is Git's memory
  - never delete or edit it by hand
- Most common beginner mistake: running git commands from the wrong folder
-->

---

# Signing In to GitHub

- GitHub **no longer accepts your account password** for `git push`
- **Windows** — first push opens a browser window
  - sign in to GitHub and click **Authorize**; done
- **Mac** — when asked for a password, paste a **personal access token**
  - GitHub → **Settings** → **Developer settings** → **Personal access tokens**
  - Generate a token, copy it, paste as the password
  - macOS Keychain remembers it for next time

> Treat a token like a password — never put it in your code or a commit

<!--
⏱️ Slide Timing: 4 min

- Password sign-in was switched off by GitHub in 2021 for security
  - many older tutorials still show it, which confuses students
- Windows: Git Credential Manager from the installer does the browser login
- Mac: "Tokens (classic)" with the `repo` scope is simplest for beginners
  - set an expiry date, e.g. end of course
- When typing a password in the terminal nothing appears on screen; that's normal
-->

---

# How Git Moves Your Changes

![center w:1150](./Images/diag_git_workflow.png)

- **add** picks changes → **commit** saves them locally → **push** sends them online
- **pull** brings other people's (or your other laptop's) changes back down

<!--
⏱️ Slide Timing: 3 min

- Focus on the three boxes on your computer vs one box online
- Staging area is like a shopping basket
  - you choose items (add), then pay at checkout (commit)
- Committing does NOT upload anything; only push does
  - students often think their work is "on GitHub" after commit
- The arrow back from GitHub is pull (or clone the very first time)
-->

---

# Everyday Workflow

1. Edit and **save** your files (e.g. in VS Code or Jupyter)
2. Check what changed
3. Stage, commit, and push
```bash
git status
git add analysis.py            # one file
git add .                      # or: every changed file
git commit -m "Add sales summary function"
git push
```
4. Refresh the repo page on GitHub to see your changes

<!--
⏱️ Slide Timing: 4 min

- `git add .` — the dot means "everything in this folder"
  - convenient, but check `git status` first so junk doesn't sneak in
- Good commit messages say what and why, in present tense
  - "Fix typo in chart title" beats "update" or "asdf"
- Commit small and often, e.g. after each exercise
- Live demo: edit a file, run the four commands, refresh GitHub
-->

---

# Check Status and History

- What has changed? What is staged?
```bash
git status
```
- What exactly did I change (before staging)?
```bash
git diff
```
- What commits have been made?
```bash
git log --oneline
```

<!--
⏱️ Slide Timing: 3 min

- `git status` is the safest command — it never changes anything
  - run it whenever you're unsure what state you're in
- Red files in status = not staged; green = staged
- `git diff` shows removed lines with `-` and added lines with `+`
- If `git log` fills the screen, press `q` to quit
-->

---

# Pull Latest Changes

- Run at the **start** of every session, especially when switching computers
```bash
git pull
```
- Keeps your local copy in step with GitHub
- Pull **before** you start editing, not after

> If `git push` is rejected with `fetch first`, run `git pull` then `git push` again

<!--
⏱️ Slide Timing: 2 min

- Scenario: edit on a lab PC, push, then go home to your laptop
  - the laptop is out of date until you pull
- Also needed if you edited a file directly on the GitHub website
- Pulling first avoids most "rejected" and conflict messages
- Habit to build: pull → work → add → commit → push
-->

---

# Ignore Files with `.gitignore`

- Some files should **never** go to GitHub
  - virtual environments, cache folders, passwords/API keys
- Create a file named `.gitignore` in the project folder
```
.venv/
__pycache__/
.ipynb_checkpoints/
.env
```
- Commit it like any other file

> Set up `.gitignore` early — files already committed are not removed by it

<!--
⏱️ Slide Timing: 3 min

- `.venv` can be thousands of files and is easy to recreate with `uv sync`
- `.ipynb_checkpoints` is Jupyter's autosave folder; clutter only
- `.env` often holds API keys
  - public repos are scanned by bots; a leaked key can be abused within minutes
- Shortcut: GitHub's Python `.gitignore` template when creating the repo
-->

---

# Undo Changes You Haven't Committed

- Throw away edits to a file and go back to the last commit
```bash
git restore analysis.py
```
- Un-stage a file (keeps your edits, just removes it from the next commit)
```bash
git restore --staged analysis.py
```

> `git restore` without `--staged` **deletes** your unsaved edits — no undo

<!--
⏱️ Slide Timing: 2 min

- This is the everyday "undo" a beginner actually needs
- Analogy: reloading your last save point in a game
- Only works for changes made since the last commit
  - another reason to commit often
- Older tutorials show `git checkout -- file`; `git restore` is the modern, clearer form
-->

---

# Common Errors and Fixes

| Message you see | What to do |
|-----------------|------------|
| `fatal: not a git repository` | `cd` into your project folder first |
| `Please tell me who you are` | Run the two `git config --global` commands |
| `Authentication failed` / password rejected | Sign in via the browser (Windows) or use a token (Mac) |
| `! [rejected] ... (fetch first)` | `git pull`, then `git push` again |
| `Need to specify how to reconcile divergent branches` | Run `git config --global pull.rebase true`, then `git pull` |
| `nothing to commit, working tree clean` | Not an error — did you **save** the file in your editor? |
| Stuck in a strange editor after `git commit` | Type `:wq` and press Enter; next time use `-m "message"` |

<!--
⏱️ Slide Timing: 3 min

- These seven cover most of what students hit in the first weeks
- Read error messages fully; Git often suggests the fix itself
- The editor trap is Vim, Git's default editor on many systems
  - it opens when you commit without `-m`
- Encourage pasting the exact error message when asking for help
-->

---

# Open a GitHub Notebook in Colab

- **Option 1** — change the URL of a `.ipynb` file on GitHub
  - `https://github.com/...` → `https://githubtocolab.com/...`
- **Option 2** — in Colab: **File** → **Open notebook** → **GitHub** tab
  - paste the repo URL or search your username
- Save work back with **File** → **Save a copy in GitHub**

> Edits in Colab are **not** on GitHub until you save a copy there

<!--
⏱️ Slide Timing: 3 min

- Option 1 is a one-word URL edit — quickest for public repos
- Option 2 can open private repos after Colab is authorised on GitHub
- Colab works on a copy; closing the tab without saving loses the link back
- Demo: open a course notebook with each option
-->

---

# Live Demo — Git in VS Code

<div class="columns">
<div>

- **VS Code** with its built-in terminal
  - **Terminal** → **New Terminal**
- Same commands work in Terminal / Git Bash
- Watch first, then repeat at home
  - keep GitHub open alongside

</div>
<div>

1. Clone a new repo
2. Commit and push a file
3. See changes with `git diff`
4. Undo with `git restore`
5. Edit on GitHub, then `git pull`
6. Hide a secret with `.gitignore`
7. Notebook from Colab to GitHub

</div>
</div>

<!--
⏱️ Slide Timing: 15 min

- Full step-by-step: git_github_demo_script.md (same folder)
- Browser with the GitHub repo beside VS Code
  - refreshing it after commit vs after push is the key "aha" moment
- Sign-in already saved on the demo machine, so no password prompts
  - remind students their first push will ask them to sign in
❓ Ask (before pushing): "I've committed — will the file be on GitHub yet?"
-->

---

# Summary

| Command | When to use it |
|---------|----------------|
| `git clone <url>` | Once — copy a GitHub repo to your computer |
| `git pull` | Start of every session |
| `git status` | Any time you're unsure what's going on |
| `git add <file>` / `git add .` | Choose changes for the next commit |
| `git commit -m "message"` | Save a snapshot locally |
| `git push` | Upload commits to GitHub |
| `git log --oneline` / `git diff` | Review history and changes |
| `git restore <file>` | Discard uncommitted edits |

<!--
⏱️ Slide Timing: 2 min

- Daily loop in order: pull → edit → status → add → commit → push
- Everything else is occasional
- Next topics once comfortable: branches and merge conflicts
  - useful for team projects; Pro Git book chapter 3 covers both
- Homework: push one exercise file from this course to your own repo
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

- Bookmark first: the Git cheat sheet — one page, printable
- GitHub "Hello World" is a 10-minute guided practice in the browser
- Pro Git is free online; chapters 1–2 match today's content
-->
