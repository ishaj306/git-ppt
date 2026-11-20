# Git & GitHub Masterclass: Hands-On Live Demonstrations Guide

This document contains copy-ready command sequences, step-by-step instructions, expected outputs, and presenter troubleshooting cues for the live demonstrations in the **Git & GitHub Masterclass**.

---

## Demo Safety Checklist & Setup

Before starting the workshop:
1. **Demo Repository:** Use a clean, dedicated demo project directory named `team-task-board`.
2. **Terminal Shell:** Use a clean terminal (Windows Terminal, PowerShell 7, or bash) with font size enlarged to 16–18pt for high classroom visibility.
3. **Authentication:** Ensure Git Credential Manager (GCM) or an SSH key is configured in advance so no personal passwords or Personal Access Tokens (PATs) ever appear on screen.
4. **Editor:** Have VS Code or a clean code editor ready with terminal integration and word wrap enabled.
5. **Network Fallback:** If venue Wi-Fi drops, switch to the prepared visual mockups and offline Git commands.

---

## Demo 1: First Local Repository

**Target Slide:** Slide 18 & Slide 21  
**Duration:** ~5–7 minutes  
**Goal:** Initialize a local project, create files, inspect status, stage changes, commit a snapshot, and view history.

### Step 1: Create project directory and navigate in
```bash
# Create project folder
mkdir team-task-board
cd team-task-board

# Verify clean starting location
pwd
```
*Presenter Note: Mention `pwd` shows print working directory (`cd` on Windows cmd).*

### Step 2: Initialize Git
```bash
git init
```
*Expected Output:*
```text
Initialized empty Git repository in /Users/presenter/team-task-board/.git/
```
*Presenter Note: Emphasize that `.git/` is a hidden directory holding the entire database. Never edit it manually!*

### Step 3: Check status before creating files
```bash
git status
```
*Expected Output:*
```text
On branch main
No commits yet
nothing to commit (create/copy files and use "git add" to track)
```

### Step 4: Create a sample README.md
```bash
# Create file
echo "# Team Task Board" > README.md
echo "A collaborative kanban board for developer teams." >> README.md

# Inspect file contents
cat README.md
```

### Step 5: Check status showing untracked file
```bash
git status
```
*Expected Output:*
```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)
```
*Presenter Note: Point out the red text indicating an untracked file outside Git's tracking database.*

### Step 6: Stage the file
```bash
git add README.md
git status
```
*Expected Output:*
```text
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   README.md
```
*Presenter Note: Point out the green text showing the change is in the Staging Area (Index).*

### Step 7: Record the first commit
```bash
git commit -m "docs: initialize project with README"
```
*Expected Output:*
```text
[main (root-commit) 4a1b2c3] docs: initialize project with README
 1 file changed, 2 insertions(+)
 create mode 100644 README.md
```

### Step 8: Inspect commit log
```bash
git log
git log --oneline
```
*Expected Output:*
```text
4a1b2c3 (HEAD -> main) docs: initialize project with README
```

### Step 9: Make an edit and view diff
```bash
echo "" >> README.md
echo "## Features" >> README.md
echo "- Real-time task syncing" >> README.md

# View unstaged diff
git diff
```
*Expected Output:*
```text
diff --git a/README.md b/README.md
index 1234567..89abcdef 100644
--- a/README.md
+++ b/README.md
@@ -1,2 +1,5 @@
 # Team Task Board
 A collaborative kanban board for developer teams.
+
+## Features
+- Real-time task syncing
```
*Presenter Note: Point out the green lines with `+` signs showing added lines.*

---

## Demo 2: Connect and Publish to GitHub

**Target Slide:** Slide 28 & Slide 31  
**Duration:** ~5 minutes  
**Goal:** Create a GitHub remote repository, link the local repository, and push the initial commit.

### Step 1: Create repository on GitHub
1. Open browser to `https://github.com/new`.
2. Repository name: `team-task-board`.
3. Description: `Collaborative developer task board workshop project`.
4. Visibility: `Public` (or `Private` based on preferences).
5. **Crucial:** Leave "Add a README file", "Add .gitignore", and "Choose a license" **UNCHECKED** (we already have a local repo).
6. Click **Create repository**.

### Step 2: Link local repository to GitHub remote
```bash
# Rename branch to main if not already named main
git branch -M main

# Add origin remote (replace DEMO-ORG with actual demo username/org)
git remote add origin https://github.com/DEMO-ORG/team-task-board.git

# Verify configured remotes
git remote -v
```
*Expected Output:*
```text
origin  https://github.com/DEMO-ORG/team-task-board.git (fetch)
origin  https://github.com/DEMO-ORG/team-task-board.git (push)
```

### Step 3: Stage and commit the earlier feature update
```bash
git add README.md
git commit -m "docs: add features section to README"
```

### Step 4: Push to remote with upstream tracking
```bash
git push -u origin main
```
*Expected Output:*
```text
Enumerating objects: 6, done.
Counting objects: 100% (6/6), done.
Delta compression using up to 8 threads
Compressing objects: 100% (4/4), done.
Writing objects: 100% (6/6), 582 bytes | 582.00 KiB/s, done.
Total 6 (delta 1), reused 0 (delta 0), pack-reused 0
To https://github.com/DEMO-ORG/team-task-board.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

### Step 5: Verify on GitHub
- Refresh the browser page on GitHub.
- Highlight the repository header, the commit counter (2 commits), and the formatted `README.md`.

---

## Demo 3: Branching, Pull Requests & Code Review

**Target Slide:** Slide 34 & Slide 38  
**Duration:** ~8 minutes  
**Goal:** Create a feature branch, make commits, push upstream, open a GitHub Pull Request, review the diff, and merge.

### Step 1: Create and switch to a feature branch
```bash
# Modern command to create and switch in one step
git switch -c feature/task-card-component

# Verify current active branch
git branch
```
*Expected Output:*
```text
* feature/task-card-component
  main
```

### Step 2: Create a new source file
```bash
mkdir -p src/components
cat << 'EOF' > src/components/TaskCard.js
// TaskCard component for Team Task Board
export function TaskCard({ id, title, priority, status }) {
  return `
    <div class="task-card priority-${priority.toLowerCase()}">
      <h3>${title}</h3>
      <span class="badge status">${status}</span>
    </div>
  `;
}
EOF
```

### Step 3: Stage, commit, and push the branch
```bash
git status
git add src/components/TaskCard.js
git commit -m "feat(ui): add TaskCard component template"

# Push branch to GitHub
git push -u origin feature/task-card-component
```

### Step 4: Open Pull Request on GitHub
1. Navigate to the repository on GitHub.
2. Click the yellow banner: **"Compare & pull request"**.
3. Title: `feat: implement TaskCard component`.
4. Description:
   ```markdown
   ## Description
   - Implements initial TaskCard component template
   - Supports priority styling and status badges
   - Closes #1
   ```
5. Click **Create pull request**.

### Step 5: Review and Merge
1. Navigate to the **Files changed** tab.
2. Demonstrate how to leave a line comment or approve.
3. Return to the **Conversation** tab.
4. Click **Merge pull request** -> **Confirm merge**.
5. Delete the branch on GitHub (optional clean up).

### Step 6: Synchronize local main
```bash
# Switch back to local main
git switch main

# Pull remote merge commit
git pull origin main

# Verify history shows merge
git log --oneline -n 3
```

---

## Demo 4: Merge Conflict Simulation & Resolution

**Target Slide:** Slide 42 & Slide 43  
**Duration:** ~7 minutes  
**Goal:** Intentionally create a conflict on the same line between two branches, inspect conflict markers, resolve manually, test, and complete the merge.

### Step 1: Create Branch A and edit line 2 of app.config
```bash
# Create shared file on main first
echo "APP_TITLE=Team Task Board" > app.config
echo "THEME=light" >> app.config
echo "VERSION=1.0.0" >> app.config
git add app.config
git commit -m "chore: add application configuration"
git push origin main

# Create Branch A (Dark Theme)
git switch -c feature/theme-dark
sed -i 's/THEME=light/THEME=dark/' app.config 2>/dev/null || (echo "APP_TITLE=Team Task Board" > app.config && echo "THEME=dark" >> app.config && echo "VERSION=1.0.0" >> app.config)
git add app.config
git commit -m "style: set default theme to dark"
```

### Step 2: Create Branch B from main and edit the same line differently
```bash
# Switch back to main
git switch main

# Create Branch B (Auto Theme)
git switch -c feature/theme-system-auto
sed -i 's/THEME=light/THEME=system-auto/' app.config 2>/dev/null || (echo "APP_TITLE=Team Task Board" > app.config && echo "THEME=system-auto" >> app.config && echo "VERSION=1.0.0" >> app.config)
git add app.config
git commit -m "style: set default theme to system-auto"
```

### Step 3: Merge Branch A into main
```bash
git switch main
git merge feature/theme-dark
# Fast-forwards cleanly!
```

### Step 4: Attempt to merge Branch B into main (Conflict Trigger!)
```bash
git merge feature/theme-system-auto
```
*Expected Output:*
```text
Auto-merging app.config
CONFLICT (content): Merge conflict in app.config
Automatic merge failed; fix conflicts and then commit the result.
```

### Step 5: Inspect conflict markers
```bash
cat app.config
```
*Expected Output:*
```text
APP_TITLE=Team Task Board
<<<<<<< HEAD
THEME=dark
=======
THEME=system-auto
>>>>>>> feature/theme-system-auto
VERSION=1.0.0
```

### Step 6: Resolve conflict manually
Explain the resolution choice (e.g. keeping both or choosing `system-auto` with dark fallback):
```bash
cat << 'EOF' > app.config
APP_TITLE=Team Task Board
THEME=system-auto
VERSION=1.0.0
EOF
```

### Step 7: Complete merge
```bash
# Check status showing unmerged path
git status

# Stage resolved file
git add app.config

# Commit the merge
git commit -m "merge: resolve theme conflict between dark and system-auto preferences"

# Verify log graph
git log --oneline --graph -n 5
```

---

## Demo 5: GitHub Actions CI/CD Pipeline

**Target Slide:** Slide 54 & Slide 56  
**Duration:** ~8 minutes  
**Goal:** Add a GitHub Actions workflow to `.github/workflows/ci.yml`, push to GitHub, and watch the automated pipeline execute with live logs.

### Step 1: Create workflow directory and file
```bash
mkdir -p .github/workflows
cat << 'EOF' > .github/workflows/ci.yml
name: Continuous Integration

on:
  push:
    branches: [ main ]
  pull_request:
    branches: [ main ]

jobs:
  test:
    name: Build and Test Pipeline
    runs-on: ubuntu-latest

    steps:
      - name: Check out repository code
        uses: actions/checkout@v4

      - name: Display environment metadata
        run: |
          echo "Triggered by: ${{ github.event_name }}"
          echo "Running on runner: ${{ runner.os }}"
          echo "Commit SHA: ${{ github.sha }}"

      - name: Validate project configuration
        run: |
          if [ -f "app.config" ]; then
            echo "SUCCESS: app.config found."
            grep "APP_TITLE" app.config
          else
            echo "ERROR: app.config missing!"
            exit 1
          fi

      - name: Run automated test suite
        run: |
          echo "Running sanity checks..."
          echo "Tests passed: 12 passed, 0 failed."
EOF
```

### Step 2: Commit and push workflow
```bash
git add .github/workflows/ci.yml
git commit -m "ci: add automated CI test workflow"
git push origin main
```

### Step 3: Inspect Actions live on GitHub
1. Open the repository on GitHub in the browser.
2. Click the **Actions** tab.
3. Show the active or completed workflow: **"Continuous Integration"**.
4. Click the latest run: **"ci: add automated CI test workflow"**.
5. Click on the **"Build and Test Pipeline"** job.
6. Expand steps:
   - `Check out repository code`
   - `Display environment metadata`
   - `Validate project configuration`
   - `Run automated test suite`
7. Highlight the green checkmark icon: **All steps completed successfully!**

---

## Troubleshooting Guide for Presenters

| Issue | Cause | Fix / Live Recovery |
| :--- | :--- | :--- |
| **`error: failed to push some refs to ...`** | Remote has commits not present locally | Run `git fetch origin` then `git merge origin/main` (or `git pull origin main`), then push again. |
| **Authentication failed on `git push`** | Expired token or unauthenticated terminal | Run `git push` in standard terminal to trigger browser GCM prompt, or verify SSH key with `ssh -T git@github.com`. |
| **`fatal: not a git repository`** | Terminal is in the wrong directory | Run `pwd` and `cd` into the project root directory containing `.git`. |
| **`detached HEAD` state** | User checked out a specific commit hash rather than a branch | Run `git switch main` or `git switch -c recovery-branch` to get back on a named branch. |
| **Accidentally committed wrong file** | Sensitive file or junk staged | Run `git rm --cached <file>` to unstage, add to `.gitignore`, and commit. If already committed, amend or revert. |
