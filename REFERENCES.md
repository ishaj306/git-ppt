# Git & GitHub Masterclass: References and Attributions

This document catalogs the official documentation, authoritative literature, technical specifications, and visual asset attributions referenced throughout the **Git & GitHub Masterclass** workshop and presentation deck.

---

## 1. Official Git Documentation & Literature

- **Official Git Documentation Portal:**  
  [https://git-scm.com/doc](https://git-scm.com/doc)  
  *Authoritative manual pages, command references, and release notes maintained by the Git project.*

- **Pro Git Book (Second Edition) by Scott Chacon & Ben Straub:**  
  [https://git-scm.com/book/en/v2](https://git-scm.com/book/en/v2)  
  *The comprehensive, open-source guide to Git internals, branching, distributed workflows, and administration under the Creative Commons Attribution-NonCommercial-ShareAlike 3.0 license.*
  - Chapter 1: Getting Started — About Version Control & Git Basics
  - Chapter 2: Git Basics — Recording Changes, Undoing Things, Remotes
  - Chapter 3: Git Branching — Branches in a Nutshell, Branching Workflows, Rebasing
  - Chapter 5: Distributed Git — Distributed Workflows, Contributing to a Project
  - Chapter 7: Git Tools — Interactive Staging, Stashing, History Rewriting, Reset Demystified
  - Chapter 10: Git Internals — Plumbing and Porcelain, The Object Model, Transfer Protocols

- **Git Command-Line Reference Manual:**  
  [https://git-scm.com/docs](https://git-scm.com/docs)  
  *Direct documentation for `git-init`, `git-status`, `git-add`, `git-commit`, `git-diff`, `git-log`, `git-branch`, `git-switch`, `git-remote`, `git-fetch`, `git-pull`, `git-push`, `git-merge`, `git-restore`, `git-revert`, `git-reset`, and `git-tag`.*

---

## 2. Official GitHub Documentation

- **GitHub Documentation Hub:**  
  [https://docs.github.com/](https://docs.github.com/)  
  *Official guides, REST API documentation, and platform capabilities.*

- **Managing Repositories & Collaboration:**  
  - About Repositories: [https://docs.github.com/en/repositories](https://docs.github.com/en/repositories)
  - About Pull Requests: [https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests)
  - Reviewing Proposed Changes in Pull Requests: [https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews)
  - About Branches & Protected Branch Rulesets: [https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets)
  - Managing Remote Repositories: [https://docs.github.com/en/get-started/getting-started-with-git/managing-remote-repositories](https://docs.github.com/en/get-started/getting-started-with-git/managing-remote-repositories)
  - About Forks: [https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/about-forks)

- **GitHub Actions & CI/CD Automation:**  
  - GitHub Actions Documentation: [https://docs.github.com/en/actions](https://docs.github.com/en/actions)
  - Workflow Syntax for GitHub Actions: [https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions](https://docs.github.com/en/actions/writing-workflows/workflow-syntax-for-github-actions)
  - Official Actions Checkout repository: [https://github.com/actions/checkout](https://github.com/actions/checkout)
  - Security Hardening for GitHub Actions: [https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)

- **GitHub Security & Secret Management:**  
  - About Secret Scanning: [https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning](https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning)
  - Dependabot Alerts & Security Updates: [https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts](https://docs.github.com/en/code-security/dependabot/dependabot-alerts/about-dependabot-alerts)
  - Best Practices for Preventing Leaked Secrets: [https://docs.github.com/en/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/push-protection-for-repositories-and-organizations](https://docs.github.com/en/code-security/secret-scanning/working-with-secret-scanning-and-push-protection/push-protection-for-repositories-and-organizations)

---

## 3. Visual Assets & Diagram Attribution

All diagrams and mockups in this workshop were created specifically for this curriculum using high-fidelity vector/raster engines following GitHub's official Primer Design System guidelines (`#0D1117` dark graphite canvas, `#161B22` container surface, `#30363D` borders, `#58A6FF` blue, `#2EA043` green, and `#A371F7` purple).

| Asset File | Description / Content | Source / Attribution |
| :--- | :--- | :--- |
| `assets/git_logo_official.png` | Official 2-color Git Logo | Git Project / Jason Long ([git-scm.com/downloads/logos](https://git-scm.com/downloads/logos)), licensed under CC BY 3.0 |
| `assets/git_icon_official.png` | Official Git Branch Icon Badge | Git Project / Jason Long ([git-scm.com/downloads/logos](https://git-scm.com/downloads/logos)), licensed under CC BY 3.0 |
| `assets/github_mark_official.png` | Official GitHub Invertocat Mark | GitHub Inc. Brand Assets ([github.com/logos](https://github.com/logos)), fair use for non-commercial educational instruction |
| `assets/git_three_stages.png` | Architecture of Working Tree, Staging Area, and Local Repo | Custom vector diagram modeled after Pro Git Book Section 1.3 |
| `assets/cvcs_vs_dvcs.png` | Centralized vs Distributed Architecture Comparison | Custom vector diagram modeled after Pro Git Book Section 1.1 |
| `assets/git_remote_flow.png` | Lifecycle of push, fetch, pull, and clone | Custom diagram detailing remote-tracking synchronization |
| `assets/branching_model.png` | Feature Branching, Divergence, and Pull Request Merge | Custom Git DAG (Directed Acyclic Graph) visualization |
| `assets/pull_request_anatomy.png` | Annotated GitHub Pull Request Interface Mockup | Sourced from official GitHub PR UI layout specifications (Primer Design System) |
| `assets/merge_conflict_anatomy.png` | Annotated Conflict Markers (`<<<<<<< HEAD`, `=======`, `>>>>>>>`) | Authentic terminal syntax rendering of conflict state |
| `assets/cicd_pipeline.png` | Commit → Build → Test → Delivery → Deployment Pipeline | Custom engineering automation workflow diagram |
| `assets/team_collaboration_topology.png` | Multi-developer branch and review topology | Custom team collaboration architecture diagram |
| `assets/terminal_status_mockup.png` | Terminal render of `git status` with staged & unstaged files | Authentic developer shell simulation with ANSI color coding |
| `assets/github_repo_mockup.png` | GitHub Repository Overview (`team-task-board`) | Accurate UI mockup based on GitHub Web UI (Primer Design) |
| `assets/github_actions_run_mockup.png` | GitHub Actions Execution Log & Status Interface | Accurate UI mockup based on GitHub Actions run dashboard |

---

## 4. Privacy & Anonymity Compliance

As required by the Master Specification:
- **No Personal Identifiers:** All slide demonstrations, code snippets, user configs, and mockups use anonymous role-based handles (`developer-club`, `contributor`, `lead-dev`, `DEMO-ORG`, `user@example.com`).
- **No Real Secrets:** All sample `.env` examples and workflow tokens use synthetic demonstration placeholders (`ghp_xxxxxxxxxxxx`, `API_KEY=YOUR_KEY_HERE`).
- **Educational Fictional Project:** The entire workshop consistently references the open-source sample project `team-task-board`.
