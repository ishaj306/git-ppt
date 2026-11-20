# Git & GitHub Masterclass

## Workshop blueprint, teaching guide, slide specification and hands-on lab

**Audience:** Coding club members, from absolute beginners to students
with some programming experience\
**Level:** Beginner to advanced\
**Format:** Interactive workshop + live demonstrations\
**Presenter identity:** Anonymous / role-based. Do not include personal
names, member names, administrator names, or identifiable personal
details.\
**Primary output:** A polished, editable PowerPoint presentation, plus
this Markdown teaching guide.

------------------------------------------------------------------------

# 1. Creative direction

Create a substantial, high-quality technical workshop presentation---not
a generic classroom deck.

### Visual identity

-   Modern developer-workshop aesthetic inspired by GitHub's interface,
    developer documentation, and polished engineering conference decks.
-   Use a dark graphite / near-black base with restrained
    GitHub-inspired green, blue, and violet accents. Maintain excellent
    contrast.
-   Use real, legible interface captures where useful, supported by
    custom diagrams and carefully recreated UI mockups.
-   Use consistent typography, generous spacing, clear hierarchy, and
    restrained animation.
-   Make terminal commands and code snippets large enough to read from
    the back of a classroom.
-   Use diagrams to explain concepts that screenshots cannot explain.
-   Avoid stock-photo filler, decorative illustrations without teaching
    value, crowded slides, and walls of text.
-   Use a mixture of full-width concept slides, split-screen
    explanation/demo slides, process diagrams, comparison tables,
    checkpoints, and challenge slides.
-   Add section dividers and progress markers so the audience knows
    where they are in the learning journey.

### Accuracy and source policy

-   Research current Git and GitHub features before building the deck.
-   Prioritise official sources: `git-scm.com/docs`, `git-scm.com/book`,
    `docs.github.com`, and `docs.github.com/actions`.
-   Use official documentation screenshots or current public GitHub
    interface references where permitted. If an exact screenshot cannot
    be sourced, create a clearly labelled, accurate illustrative mockup.
    Never pretend a mockup is a live screenshot.
-   Do not use random Google Images as the factual authority for GitHub
    interfaces. Google may help discover sources, but verify the source
    page and current UI.
-   Do not include personal repositories, private account data, real
    access tokens, or identifiable user information.
-   Add small source links on relevant slides and a references slide at
    the end.
-   Check commands and feature names against current official
    documentation. Note platform differences where Windows, macOS, and
    Linux differ.

------------------------------------------------------------------------

# 2. Learning outcomes

By the end, participants should be able to:

1.  Explain version control and why Git exists.
2.  Distinguish Git from GitHub.
3.  Install/configure Git and understand the terminal basics needed for
    the workshop.
4.  Create a repository, track files, commit changes, and inspect
    history.
5.  Understand working directory, staging area, and repository.
6.  Create a GitHub account and understand repositories, profiles,
    README files, and repository visibility.
7.  Connect a local project to a remote GitHub repository.
8.  Push, pull, clone, fetch, and understand when each is used.
9.  Work with branches and merge changes.
10. Open, review, and merge pull requests.
11. Collaborate safely with multiple contributors.
12. Resolve a simple merge conflict.
13. Use `.gitignore`, understand secrets, and protect sensitive
    information.
14. Understand forks, issues, discussions, releases, tags, and
    contributions.
15. Explain GitHub Actions, workflows, events, jobs, steps, runners, and
    YAML.
16. Build a basic automated workflow such as lint/test on every push or
    pull request.
17. Understand CI/CD at a conceptual level and identify next steps for
    advanced practice.

------------------------------------------------------------------------

# 3. Workshop structure and suggested timing

Suggested duration: 2.5--3 hours. If time is shorter, keep the live lab
and reduce optional advanced topics.

  Module   Topic                                          Suggested time
  -------- -------------------------------------------- ----------------
  0        Welcome, outcomes, opening activity                     5 min
  1        Version control and Git fundamentals                   20 min
  2        Local Git workflow and essential commands              25 min
  3        GitHub and remote repositories                         20 min
  4        Branches, pull requests, and collaboration             30 min
  5        Merge conflicts, privacy, and security                 20 min
  6        GitHub ecosystem and advanced concepts                 15 min
  7        GitHub Actions and CI/CD                               25 min
  8        End-to-end team challenge and recap                    20 min

Include optional extension slides for a longer session.

------------------------------------------------------------------------

# 4. Slide-by-slide presentation plan

Build approximately 55--65 slides. Do not force every slide to have the
same layout. Combine closely related concepts only if the explanation
remains clear.

## Section A --- Welcome and mental model

### Slide 1 --- Title

**Git & GitHub: From First Commit to Team Collaboration**\
Subtitle: A practical developer workshop\
Visual: A clean flow from laptop/local code to Git history to GitHub to
automated workflow.

### Slide 2 --- What we will build and learn

Show the journey: local project → commits → remote repository → branch →
pull request → review → merge → automated checks.

### Slide 3 --- Opening question

Ask: "What happens when three people edit the same project?"\
Use an interactive vote or show-of-hands. Reveal common problems:
overwritten work, confusing file copies, missing history, and
integration errors.

### Slide 4 --- The problem before version control

Show a messy folder with `final`, `final-new`, `final-final`,
`final-latest-really-final`. Explain why this fails.

### Slide 5 --- What is version control?

Explain version control as a system that records changes over time and
helps people inspect, restore, and collaborate on project history.

### Slide 6 --- Git vs GitHub

Use a clear comparison: - Git: distributed version control system; runs
locally; tracks project history. - GitHub: online platform for hosting
Git repositories and collaborating around them. Analogy: Git is the
engine/tool; GitHub is a collaboration and hosting platform built around
Git.

### Slide 7 --- Centralised vs distributed version control

Explain the conceptual difference. Show multiple local clones, each with
repository history, communicating with a remote.

### Slide 8 --- The three places in the basic Git workflow

Illustrate: - Working directory - Staging area / index - Local
repository Show arrows and the commands `git add` and `git commit`.

## Section B --- Setup and local Git

### Slide 9 --- What you need

Git installed, terminal, code editor, GitHub account, and a small sample
project. Include official installation links for Windows, macOS, and
Linux.

### Slide 10 --- Terminal survival kit

Explain current directory and basic navigation commands: - `pwd` - `ls`
/ `dir` - `cd` - `mkdir` - `clear` / `cls` Show OS notes where commands
differ.

### Slide 11 --- Verify Git installation

Show:

``` bash
git --version
```

Explain what a successful result looks like.

### Slide 12 --- Configure Git identity

Show:

``` bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global --list
```

Explain that commit author information is metadata, and users should
choose an appropriate email/privacy setting. Do not ask participants to
reveal personal email addresses publicly.

### Slide 13 --- Create your first project

Show:

``` bash
mkdir git-workshop
cd git-workshop
```

Create a sample `README.md` and explain the project folder.

### Slide 14 --- Initialise a repository

Show:

``` bash
git init
```

Explain that Git creates repository metadata in `.git`. Do not tell
beginners to edit `.git` manually.

### Slide 15 --- Check repository status

Show:

``` bash
git status
```

Explain untracked, modified, staged, and clean states.

### Slide 16 --- Stage a change

Show:

``` bash
git add README.md
git status
```

Explain staging as choosing exactly which changes go into the next
commit.

### Slide 17 --- Commit a change

Show:

``` bash
git commit -m "Add project README"
```

Explain a commit as a recorded snapshot with a message and metadata.
Encourage small, meaningful commits.

### Slide 18 --- The full local cycle

Show a clear diagram: Edit → `git status` → `git add` → `git commit` →
repeat.

### Slide 19 --- Inspect history

Show:

``` bash
git log
git log --oneline
```

Explain commit IDs, messages, authors, and chronology.

### Slide 20 --- See what changed

Show:

``` bash
git diff
git diff --staged
```

Explain unstaged vs staged differences.

### Slide 21 --- Essential command map

A readable quick-reference table for: `init`, `status`, `add`, `commit`,
`log`, `diff`, `restore`, `rm`, `mv`, `show`.

### Slide 22 --- Undo carefully

Explain the difference between: - `git restore <file>` --- discard
unstaged working-tree changes. - `git restore --staged <file>` ---
unstage a file. - `git revert <commit>` --- create a new commit that
reverses an earlier commit. - `git reset` --- moves a branch reference;
explain carefully and warn that some forms can discard work. Do not
teach destructive commands as casual shortcuts. Clearly label risk and
explain before running.

## Section C --- GitHub and remote repositories

### Slide 23 --- What is GitHub?

Show the GitHub repository interface and label the major areas:
repository name, tabs, files, README, branch selector, commit history,
and buttons.

### Slide 24 --- Anatomy of a repository

Explain repository name, description, files, folders, README, commits,
branches, issues, pull requests, actions, and settings.

### Slide 25 --- Public vs private repositories

Compare visibility: - Public: visible to everyone; code and history can
be viewed by others. - Private: access limited to authorised
collaborators and configured permissions. Explain that visibility is not
the same as a security guarantee. Never commit secrets to either kind of
repository.

### Slide 26 --- Create a repository on GitHub

Show a sourced interface capture or labelled mockup. Explain repository
name, description, visibility, README, `.gitignore`, and licence
options.

### Slide 27 --- Local repository vs remote repository

Diagram local laptop repository ↔ GitHub remote repository. Explain that
a remote is another copy, not a magical shared folder.

### Slide 28 --- Connect local project to GitHub

Show the safe sequence for an existing local repository:

``` bash
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git remote -v
git branch -M main
git push -u origin main
```

Explain placeholders. Never use a real participant's repository or
credentials in the slide.

### Slide 29 --- Clone a repository

Show:

``` bash
git clone https://github.com/OWNER/REPOSITORY.git
```

Explain clone downloads the repository and its history to a new local
folder.

### Slide 30 --- Push, pull, fetch

Compare: - `git push`: send local commits to a remote. - `git fetch`:
download remote updates and update remote-tracking references, without
integrating them into the current branch. - `git pull`: fetch and then
integrate remote changes; depending on configuration, integration may
use merge or rebase. Show a simple directional diagram. Make clear that
pull is not the same as push.

### Slide 31 --- A normal solo developer loop

Pull latest → edit → status → add → commit → push. Explain why checking
remote updates before starting work is useful.

## Section D --- Branches and collaboration

### Slide 32 --- Why branches?

Explain parallel work without everyone changing the same main line.
Visualise `main` and two feature branches.

### Slide 33 --- Create and switch branches

Show:

``` bash
git branch
git switch -c feature/homepage
git switch main
```

Also mention `git branch <name>` and `git switch <name>`.

### Slide 34 --- Branch workflow

Diagram: branch from main → make changes → commit → push branch → open
pull request → review → merge.

### Slide 35 --- Push a branch

Show:

``` bash
git push -u origin feature/homepage
```

Explain upstream tracking in beginner-friendly language.

### Slide 36 --- What is a pull request?

Explain that a pull request proposes changes for review and integration.
It is not the same command as `git pull`.

### Slide 37 --- Pull request anatomy

Use a GitHub-style screenshot or labelled mockup showing title,
description, base branch, compare branch, changed files, review area,
checks, and merge controls.

### Slide 38 --- Code review

Explain reviewing diffs, asking questions respectfully, leaving line
comments, requesting changes, approving, and checking automated tests.

### Slide 39 --- Merge strategies

Explain merge commit, squash merge, and rebase at a conceptual level.
Show what history looks like. Explain that teams should follow one
agreed policy.

### Slide 40 --- Working with multiple people

Show a three-person example: - Contributor A owns a feature branch. -
Contributor B owns another feature branch. - Reviewer checks pull
requests. - Everyone synchronises with the agreed base branch. Explain
ownership, communication, small PRs, and avoiding direct unreviewed
changes to `main`.

### Slide 41 --- Forks and open-source contributions

Explain fork → clone → branch → commit → push → pull request to the
original project. Distinguish fork from clone.

### Slide 42 --- Merge conflicts

Show a simple conflict where two branches edit the same line. Explain
why Git cannot automatically decide which version is correct.

### Slide 43 --- Resolve a merge conflict

Show conflict markers:

``` text
<<<<<<< HEAD
Current branch version
=======
Incoming branch version
>>>>>>> feature-branch
```

Explain choosing/editing the correct final content, removing markers,
testing, staging, and completing the merge. Use a safe toy example.

### Slide 44 --- Team collaboration rules

Present practical conventions: - Agree on branch naming. - Keep commits
focused. - Pull/fetch regularly. - Avoid committing generated files
unnecessarily. - Use pull requests and reviews. - Write useful
descriptions. - Communicate before changing shared interfaces. - Never
force-push shared branches without agreement.

## Section E --- Repository hygiene, privacy, and security

### Slide 45 --- README.md

Explain the README as the front door of a project. Show a good
structure: project name, purpose, features, setup, usage, screenshots,
contribution instructions, and licence.

### Slide 46 --- `.gitignore`

Explain why build outputs, dependencies, environment files, editor
files, and local secrets may need to be excluded. Show an illustrative
`.gitignore`:

``` gitignore
node_modules/
.env
.env.local
dist/
build/
.DS_Store
```

Explain that `.gitignore` does not remove a file already tracked by Git.

### Slide 47 --- Never commit secrets

Show examples of sensitive material: API keys, passwords, private keys,
database credentials, tokens. Explain environment variables and secret
managers. If a secret is committed, deleting the line in a later commit
is not enough: rotate/revoke the exposed secret immediately and follow
incident guidance.

### Slide 48 --- Repository permissions and access

Explain owner, collaborator, organisation/team access, least privilege,
and reviewing who can access a repository. Clarify that exact roles and
settings may differ by account/plan.

### Slide 49 --- Issues, Projects, Discussions, Releases

Explain: - Issues: bugs, tasks, feature requests. - Projects: planning
and tracking work. - Discussions: community conversations. -
Releases/tags: marking versions and distributing software. Show how
these support work beyond storing code.

### Slide 50 --- Tags and releases

Show:

``` bash
git tag
git tag v1.0.0
git push origin v1.0.0
```

Explain lightweight vs annotated tags at a high level and how releases
communicate stable versions. Avoid implying a tag alone automatically
publishes a release.

## Section F --- GitHub Actions and automation

### Slide 51 --- What is GitHub Actions?

Explain automation built into GitHub for building, testing, linting,
packaging, and deployment. Use an event → workflow → job → steps
diagram.

### Slide 52 --- The anatomy of a workflow

Explain: - Workflow: automation definition in a YAML file. -
Event/trigger: what starts it. - Job: group of work on a runner. -
Runner: machine/environment executing the job. - Step: individual action
or shell command. - Action: reusable unit of automation. - Artifact:
stored output from a workflow, where relevant.

### Slide 53 --- Where workflows live

Show: `.github/workflows/` Explain that workflow files are YAML and
committed to the repository.

### Slide 54 --- Read a simple workflow

Use this valid illustrative workflow and explain it line by line:

``` yaml
name: Basic CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - name: Check out repository
        uses: actions/checkout@v4

      - name: Show a message
        run: echo "Workflow is running"
```

Verify current recommended action versions before finalising the deck.
Explain that this is a demonstration workflow, not a complete
language-specific test pipeline.

### Slide 55 --- Build a real test workflow

Show an example suited to the chosen sample project (for example,
Node.js). If using Node.js, include setup-node, dependency installation,
and test commands only if the sample project actually has the
corresponding package scripts. Otherwise use a language-neutral
demonstration and explain what must be adapted.

### Slide 56 --- Watch a workflow run

Show a GitHub Actions interface capture or accurate labelled mockup:
workflow list, run status, jobs, logs, and rerun controls. Explain green
check, in-progress, and failed states.

### Slide 57 --- CI vs CD

Explain: - Continuous Integration: frequently integrating changes and
running automated checks. - Continuous Delivery: keeping software ready
for release. - Continuous Deployment: automatically deploying qualifying
changes. Use a simple pipeline diagram. Explain that automation does not
replace code review or testing strategy.

### Slide 58 --- Workflow security basics

Explain permissions, least privilege, secrets, untrusted pull-request
code, pinning third-party actions where appropriate, and not printing
secrets in logs. Keep advice aligned with current GitHub security
documentation.

## Section G --- Practice, recap, and next steps

### Slide 59 --- Live end-to-end demonstration

Show the entire journey: 1. Create local project. 2. Initialise Git. 3.
Add and commit a README. 4. Create GitHub repository. 5. Connect remote
and push. 6. Create feature branch. 7. Change a file and commit. 8. Push
branch. 9. Open pull request. 10. Review and merge. 11. Pull latest main
locally. 12. Trigger and inspect a GitHub Actions workflow.

### Slide 60 --- Team challenge

Participants work in pairs or small groups: - One person creates the
repository. - Each contributor clones it. - Each contributor creates a
separate feature branch. - Each makes a small, non-conflicting change. -
Contributors push and open pull requests. - A reviewer reviews and
merges. - Group checks the resulting history and Actions run. Add
optional challenge: intentionally create and resolve a conflict in a toy
file.

### Slide 61 --- Quick knowledge check

Use 6--8 questions, reveal answers after discussion: 1. Is Git the same
as GitHub? 2. What does `git add` do? 3. What is a commit? 4. What is
the difference between push and pull? 5. Why use a branch? 6. Is a pull
request the same as `git pull`? 7. Does `.gitignore` remove
already-tracked files? 8. What triggers a GitHub Actions workflow?

### Slide 62 --- Command cheat sheet

A clean, readable reference for: `git init`, `git clone`, `git status`,
`git add`, `git commit`, `git log`, `git diff`, `git branch`,
`git switch`, `git remote -v`, `git fetch`, `git pull`, `git push`,
`git merge`, `git restore`, `git revert`.

### Slide 63 --- What to learn next

Suggest a path: - Interactive rebase and history cleanup - Cherry-pick -
Stashing - Tags and releases - Protected branches and rulesets -
CODEOWNERS - Dependabot and security alerts - Advanced GitHub Actions,
reusable workflows, environments, deployment - Open-source contribution
practice

### Slide 64 --- Closing

Message: "Git records how your code changes. GitHub helps people build
together. Automation helps teams deliver with confidence."\
Finish with a practical next action: create a small repository and make
a reviewed pull request.

------------------------------------------------------------------------

# 5. Required hands-on demonstrations

The presentation must not pretend that screenshots replace practice.
Include clear "LIVE DEMO" markers and presenter cues. Prepare a clean
demo repository in advance, but also show the essential commands live.

## Demo 1 --- First local repository

-   Create a folder.
-   Run `git init`.
-   Create `README.md`.
-   Run `git status`.
-   Stage and commit.
-   Run `git log --oneline`.
-   Edit the file and show `git diff`.

## Demo 2 --- Publish to GitHub

-   Create a new empty GitHub repository in a demo account.
-   Show public/private visibility without exposing personal
    information.
-   Add the remote.
-   Push `main`.
-   Refresh the repository page and explain the files and commit
    history.

Important: Do not create or show a real access token. Prefer HTTPS with
Git Credential Manager/browser authentication or SSH configured in
advance. Explain authentication conceptually without displaying
credentials.

## Demo 3 --- Branch and pull request

-   Create `feature/add-intro`.
-   Make a small change.
-   Commit and push the branch.
-   Open a pull request on GitHub.
-   Show the diff, description, review, and merge.
-   Return to local terminal and synchronise `main`.

## Demo 4 --- Conflict

-   Create two branches from the same base.
-   Edit the same line differently.
-   Demonstrate the conflict.
-   Explain the conflict markers and resolve the file.
-   Test, stage, and complete the merge.

## Demo 5 --- GitHub Actions

-   Add a workflow under `.github/workflows/`.
-   Commit and push it.
-   Open the Actions tab.
-   Show the run, job, steps, and logs.
-   Make a small change and trigger it again.

### Demo safety checklist

-   Use a dedicated demo repository with no private information.
-   Check account login and permissions before the session.
-   Pre-install Git and the editor.
-   Verify internet connectivity.
-   Keep a working backup branch or copy of the demo project.
-   Never display tokens, passwords, private keys, or private student
    data.
-   Have screenshots/recorded fallback captures ready if the network
    fails.
-   Keep a short command sheet open for the presenter.

------------------------------------------------------------------------

# 6. Interaction design

Include at least 10 audience interactions distributed through the deck:

1.  Opening vote: "How do you currently share code?"
2.  Spot the problem in the `final-final` folder.
3.  Predict what `git status` will show.
4.  Ask which files should be staged.
5.  Choose whether a scenario needs push, pull, fetch, clone, or commit.
6.  Branch diagram: ask where a feature should be developed.
7.  Pull-request review: identify what a reviewer should inspect.
8.  Merge-conflict exercise: choose the correct final content.
9.  Privacy quiz: public vs private and what must never be committed.
10. Workflow prediction: which event triggers the automation?
11. Troubleshooting scenario: a push is rejected because the remote has
    new commits.
12. End-of-session team challenge.

Use short questions and reveal answers on the next click or next slide.
Do not make the deck dependent on an internet connection or live polling
service. A show-of-hands or pair discussion must work as a fallback.

------------------------------------------------------------------------

# 7. Speaker notes and teaching style

Every instructional slide should have concise presenter notes
containing: - What to explain in plain language. - One analogy or
example where useful. - A question to ask the audience. - A transition
to the next idea. - A live-demo cue when applicable. - Any common
misconception to correct.

Teaching style: - Assume the audience has never used Git. - Introduce
vocabulary before using it repeatedly. - Explain not just what a command
does, but when and why to use it. - Show command → expected result →
interpretation. - Do not rush through branches, remotes, pull requests,
conflicts, or Actions. - Distinguish `git pull` from a GitHub pull
request very explicitly. - Avoid presenting destructive commands without
warning. - Use one consistent fictional sample project throughout the
workshop.

------------------------------------------------------------------------

# 8. Visual assets to source or create

Antigravity should independently source and place appropriate visual
material. Do not ask the presenter to provide screenshots.

### Priority official sources

-   Git documentation: https://git-scm.com/doc
-   Pro Git book: https://git-scm.com/book/en/v2
-   Git reference: https://git-scm.com/docs
-   GitHub Docs: https://docs.github.com/
-   About repositories: https://docs.github.com/en/repositories
-   About branches:
    https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-branches
-   About pull requests: https://docs.github.com/en/pull-requests
-   GitHub Actions: https://docs.github.com/en/actions
-   Workflow syntax:
    https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions
-   GitHub security: https://docs.github.com/en/code-security

### Visual asset list

-   Git logo and GitHub mark, used appropriately.
-   A local project folder / terminal view.
-   Git working-tree → staging → repository diagram.
-   Local repository ↔ remote repository diagram.
-   Branch and merge history diagram.
-   Pull request screen with labels.
-   Merge conflict example.
-   Repository visibility/settings screen.
-   `.gitignore` and environment-variable illustration.
-   GitHub Actions workflow file and Actions run screen.
-   CI/CD pipeline diagram.

For each real interface screenshot, include a source URL in speaker
notes or a small source note. Prefer current official documentation
images. If sourcing is blocked or the interface changes, build a
faithful labelled mockup and identify it as illustrative. Do not use
screenshots containing personal names, real emails, private
repositories, or tokens.

------------------------------------------------------------------------

# 9. Technical accuracy checklist

Before exporting the presentation, verify:

-   Git is described as a distributed version control system.
-   Git and GitHub are not described as the same thing.
-   Working directory, staging area, and repository are distinguished.
-   `git add` stages; `git commit` records a local commit.
-   `git push` sends commits to a remote.
-   `git fetch` downloads remote information without integrating it into
    the current branch.
-   `git pull` fetches and integrates remote changes; merge/rebase
    behaviour can depend on configuration.
-   A GitHub pull request is a collaboration/review proposal, not the
    `git pull` command.
-   Clone, fork, branch, and remote are clearly distinguished.
-   `.gitignore` does not untrack files already tracked.
-   Public/private visibility is explained accurately and does not imply
    secrets are safe.
-   A leaked secret must be revoked/rotated; deleting it from the latest
    version is insufficient.
-   Merge conflicts are resolved by editing the final file, removing
    conflict markers, testing, staging, and completing the merge.
-   GitHub Actions terminology is accurate: workflow, event, job,
    runner, step, action.
-   YAML indentation is valid.
-   Example workflow action versions and syntax are checked against
    current documentation.
-   CI, continuous delivery, and continuous deployment are
    distinguished.
-   No fabricated GitHub interface elements or outdated screenshots are
    used.

------------------------------------------------------------------------

# 10. Deliverables

Create a dedicated project folder containing:

1.  `Git_GitHub_Masterclass.pptx` --- editable PowerPoint, approximately
    55--65 slides, with presenter notes.
2.  `WORKSHOP_GUIDE.md` --- this guide, refined with any final source
    notes and presenter instructions.
3.  `DEMO_COMMANDS.md` --- copy-ready commands and the exact demo
    sequence.
4.  `REFERENCES.md` --- official source links and image/interface
    attribution.
5.  `assets/` --- sourced or generated diagrams and approved visual
    assets, with source/attribution notes.
6.  Optional PDF export for easy sharing, while preserving the editable
    PPTX as the main deliverable.

Use a consistent fictional sample project such as `team-task-board`
throughout the slides and demos. Ensure every command sequence is
internally consistent and can be followed from a clean starting point.

------------------------------------------------------------------------

# 11. Final quality bar

The final presentation should feel like a carefully designed developer
bootcamp or engineering workshop, not a generic AI-generated school
presentation.

It must: - Be technically accurate and beginner-friendly without being
shallow. - Include enough depth to reach intermediate and advanced
concepts. - Use real or accurately labelled illustrative GitHub-like
screens. - Have diagrams that explain workflows, not merely decorate. -
Include practical examples, terminal commands, presenter notes,
questions, and live-demo cues. - Be readable on a projector. - Avoid
personal names and personal account data. - Be fully editable. - Include
a final source/reference section. - Be proofread for command
correctness, spelling, consistency, and visual alignment.

------------------------------------------------------------------------

# 12. Implementation & Delivery Record

All required deliverables have been fully generated, validated, and placed in the project folder:

1. **`Git_GitHub_Masterclass.pptx`**:
   - Complete 65-slide widescreen (16:9) presentation in GitHub Primer Dark theme (`#0D1117`).
   - Comprehensive 6-part presenter notes embedded on every instructional slide.
   - High-contrast visual hierarchy, custom architecture diagrams, terminal mockups, and GitHub interface models.
   - 12 distributed audience interactions and 5 dedicated live demonstration cues.
2. **`Git_GitHub_Masterclass.pdf`**:
   - High-fidelity export rendered via PowerPoint COM automation for direct distribution and projection.
3. **`DEMO_COMMANDS.md`**:
   - Copy-ready command sequences for all 5 live demos (First Local Repo, Publish to GitHub, Feature Branch & PR, Conflict Resolution, GitHub Actions CI Pipeline), safety checklist, and presenter troubleshooting matrix.
4. **`REFERENCES.md`**:
   - Authoritative official documentation citations (`git-scm.com`, `docs.github.com`, Pro Git Book, Actions syntax) and complete visual asset attributions.
5. **`assets/`**:
   - 11 high-DPI custom architectural and UI diagram files, official Git logo/icon, official GitHub mark, and an index README (`assets/README.md`).

