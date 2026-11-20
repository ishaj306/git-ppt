# Workshop Visual Assets Catalog

This directory contains official brand assets, custom architectural diagrams, terminal mockups, and UI interface captures used in the **Git & GitHub Masterclass** PowerPoint presentation (`Git_GitHub_Masterclass.pptx`).

---

## Asset Inventory

### Official Logos
- **`git_logo_official.png`**: Official two-color Git logo from [git-scm.com](https://git-scm.com/downloads/logos) (CC BY 3.0, Jason Long).
- **`git_icon_official.png`**: Official Git icon badge (CC BY 3.0, Jason Long).
- **`github_mark_official.png`**: Official GitHub Invertocat logo mark from GitHub Brand Assets.

### Architectural Diagrams (High DPI Developer Dark Theme)
- **`git_three_stages.png`**: High-resolution illustration of Git's three fundamental states:
  - Working Directory (Sandbox)
  - Staging Area / Index (`git add`)
  - Local Repository (`git commit`)
  - Restore / Checkout paths
- **`cvcs_vs_dvcs.png`**: Side-by-side comparison of Centralized Version Control (single central server failure point) vs Distributed Version Control (each client clone has complete repository history).
- **`git_remote_flow.png`**: Complete data flow diagram between Working Tree, Staging Area, Local Repository, and Remote Repository (`git push`, `git fetch`, `git pull`, `git clone`).
- **`branching_model.png`**: Visual timeline showing the `main` branch, a feature branch (`feature/task-board-ui`) diverging with isolated commits, and converging via Pull Request merge.
- **`pull_request_anatomy.png`**: Detailed annotated mockup of a GitHub Pull Request interface highlighting title, branch selectors, review approval status, automated CI check badges, and merge controls.
- **`merge_conflict_anatomy.png`**: Visual code editor simulation highlighting Git merge conflict markers:
  - `<<<<<<< HEAD` (current branch changes)
  - `=======` (separator)
  - `>>>>>>> [branch-name]` (incoming branch changes)
- **`cicd_pipeline.png`**: Modern engineering CI/CD pipeline spanning Commit → Automated Build → Automated Test → Continuous Delivery → Live Deployment.
- **`team_collaboration_topology.png`**: Multi-developer team topology showing Contributor A, Contributor B, and Code Reviewer interacting through GitHub remote with protected branch policies.

### Terminal & Web Interface Mockups
- **`terminal_status_mockup.png`**: Authentic terminal capture showing the output of `git status` with staged changes in green, unstaged modified files in red, and untracked files.
- **`github_repo_mockup.png`**: GitHub web interface mockup for `team-task-board`, showing branch selector, commit SHA, file explorer, commit messages, and tab navigation.
- **`github_actions_run_mockup.png`**: Live GitHub Actions workflow run screen showing runner environment (`ubuntu-latest`), execution duration, passing steps, and job status.

---

## Design System & Theme Alignment
All custom graphics are generated at 200 DPI using GitHub's **Primer Dark** color scheme:
- **Base Canvas:** `#0D1117`
- **Surface Cards:** `#161B22`
- **Borders & Dividers:** `#30363D`
- **Primary Text:** `#F0F6FC`
- **Muted Text:** `#8B949E`
- **Green Accent:** `#2EA043` / `#3FB950`
- **Blue Accent:** `#1F6FEB` / `#58A6FF`
- **Purple Accent:** `#8957E5` / `#A371F7`
- **Warning Gold:** `#D29922` / `#E3B341`
- **Danger Red:** `#DA3633` / `#F85149`
