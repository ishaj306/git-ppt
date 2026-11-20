import os
import requests
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image, ImageDraw, ImageFont

os.makedirs('assets', exist_ok=True)

# 1. Download official logos
headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

# Git official logo
try:
    r = requests.get('https://git-scm.com/images/logos/downloads/Git-Logo-2Color.png', headers=headers, timeout=10)
    if r.status_code == 200:
        with open('assets/git_logo_official.png', 'wb') as f:
            f.write(r.content)
        print("Downloaded official Git logo")
except Exception as e:
    print("Could not download Git logo:", e)

# Git icon
try:
    r = requests.get('https://git-scm.com/images/logos/downloads/Git-Icon-1788C.png', headers=headers, timeout=10)
    if r.status_code == 200:
        with open('assets/git_icon_official.png', 'wb') as f:
            f.write(r.content)
        print("Downloaded official Git icon")
except Exception as e:
    print("Could not download Git icon:", e)

# GitHub mark
try:
    r = requests.get('https://github.githubassets.com/assets/GitHub-Mark-ea2971cee799.png', headers=headers, timeout=10)
    if r.status_code == 200:
        with open('assets/github_mark_official.png', 'wb') as f:
            f.write(r.content)
        print("Downloaded official GitHub mark")
except Exception as e:
    print("Could not download GitHub mark:", e)


# Color palette constants
BG_COLOR = "#0D1117"
CARD_BG = "#161B22"
BORDER_COLOR = "#30363D"
TEXT_COLOR = "#F0F6FC"
MUTED_TEXT = "#8B949E"
BLUE = "#58A6FF"
GREEN = "#3FB950"
PURPLE = "#A371F7"
ORANGE = "#F0883E"
RED = "#F85149"
YELLOW = "#E3B341"

plt.rcParams['font.sans-serif'] = 'Segoe UI'
plt.rcParams['font.family'] = 'sans-serif'

# -------------------------------------------------------------
# Diagram 1: Git Three Stages (Working Directory -> Staging -> Repository)
# -------------------------------------------------------------
def create_git_three_stages():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # Three containers
    boxes = [
        ("Working Directory", "Your local sandbox\nUnmodified & Modified files\nActual files on disk", 1.5, ORANGE),
        ("Staging Area (Index)", "The commit preparation area\nSelect what changes to include\n`git add` prepares snapshot", 5.0, BLUE),
        ("Local Repository", "Permanent history (.git)\nCryptographically hashed commits\n`git commit` saves forever", 8.5, GREEN),
    ]

    for title, desc, cx, color in boxes:
        # Box background
        rect = patches.FancyBboxPatch((cx - 1.25, 1.2), 2.5, 3.0,
                                      boxstyle="round,pad=0.1,rounding_size=0.15",
                                      facecolor=CARD_BG, edgecolor=color, linewidth=2)
        ax.add_patch(rect)
        # Header box
        hdr = patches.FancyBboxPatch((cx - 1.25, 3.5), 2.5, 0.7,
                                     boxstyle="round,pad=0.05,rounding_size=0.15",
                                     facecolor=color, edgecolor=color)
        ax.add_patch(hdr)
        ax.text(cx, 3.85, title, ha='center', va='center', color='#FFFFFF', fontsize=11, fontweight='bold')
        ax.text(cx, 2.3, desc, ha='center', va='center', color=TEXT_COLOR, fontsize=8.5, linespacing=1.6)

    # Arrows between stages
    # git add (WD -> Staging)
    ax.annotate('', xy=(3.65, 3.0), xytext=(2.85, 3.0),
                arrowprops=dict(facecolor=BLUE, edgecolor=BLUE, arrowstyle='-|>', lw=2, mutation_scale=15))
    ax.text(3.25, 3.25, 'git add <file>', ha='center', va='bottom', color=BLUE, fontsize=9, fontweight='bold', fontfamily='Consolas')

    # git commit (Staging -> Repo)
    ax.annotate('', xy=(7.15, 3.0), xytext=(6.35, 3.0),
                arrowprops=dict(facecolor=GREEN, edgecolor=GREEN, arrowstyle='-|>', lw=2, mutation_scale=15))
    ax.text(6.75, 3.25, 'git commit -m "..."', ha='center', va='bottom', color=GREEN, fontsize=9, fontweight='bold', fontfamily='Consolas')

    # git restore --staged (Staging -> WD unstage)
    ax.annotate('', xy=(2.85, 1.8), xytext=(3.65, 1.8),
                arrowprops=dict(facecolor=MUTED_TEXT, edgecolor=MUTED_TEXT, arrowstyle='-|>', lw=1.5, mutation_scale=12))
    ax.text(3.25, 1.5, 'git restore --staged', ha='center', va='top', color=MUTED_TEXT, fontsize=8, fontfamily='Consolas')

    # git checkout / restore (Repo -> WD)
    ax.annotate('', xy=(2.2, 0.9), xytext=(7.8, 0.9),
                arrowprops=dict(facecolor=PURPLE, edgecolor=PURPLE, arrowstyle='-|>', lw=1.5, mutation_scale=12,
                                connectionstyle="arc3,rad=-0.15"))
    ax.text(5.0, 0.35, 'git restore / checkout (inspect history / restore files)', ha='center', va='center',
            color=PURPLE, fontsize=8.5, fontweight='bold', fontfamily='Consolas')

    # Title
    ax.text(5.0, 4.65, "The Three States of Git", ha='center', va='center', color=TEXT_COLOR, fontsize=14, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/git_three_stages.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated git_three_stages.png")

# -------------------------------------------------------------
# Diagram 2: CVCS vs DVCS
# -------------------------------------------------------------
def create_cvcs_vs_dvcs():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5), dpi=200, facecolor=BG_COLOR)
    
    for ax in (ax1, ax2):
        ax.set_facecolor(BG_COLOR)
        ax.set_xlim(0, 6)
        ax.set_ylim(0, 5)
        ax.axis('off')

    # Left: Centralized VCS (e.g., SVN)
    ax1.text(3, 4.6, "Centralized VCS (e.g. SVN)", ha='center', color=RED, fontsize=12, fontweight='bold')
    
    # Central Server Box
    srv = patches.FancyBboxPatch((1.8, 2.7), 2.4, 1.4, boxstyle="round,pad=0.08", facecolor=CARD_BG, edgecolor=RED, lw=2)
    ax1.add_patch(srv)
    ax1.text(3, 3.7, "Central Server", ha='center', color='#FFFFFF', fontsize=10, fontweight='bold')
    ax1.text(3, 3.1, "Versions 1, 2, 3...\nOnly server holds history\nSingle Point of Failure!", ha='center', color=MUTED_TEXT, fontsize=7.5)

    # Workstation 1 & 2
    for x_pos, name in [(1.0, "Dev A"), (4.0, "Dev B")]:
        cli = patches.FancyBboxPatch((x_pos - 0.7, 0.5), 1.6, 1.0, boxstyle="round,pad=0.05", facecolor=CARD_BG, edgecolor=BORDER_COLOR, lw=1.5)
        ax1.add_patch(cli)
        ax1.text(x_pos + 0.1, 1.2, name, ha='center', color=TEXT_COLOR, fontsize=9, fontweight='bold')
        ax1.text(x_pos + 0.1, 0.8, "Working file only\nNo local history", ha='center', color=MUTED_TEXT, fontsize=7)
        # Arrow
        ax1.annotate('', xy=(2.4 if x_pos < 3 else 3.6, 2.7), xytext=(x_pos + 0.1, 1.6),
                     arrowprops=dict(facecolor=MUTED_TEXT, edgecolor=MUTED_TEXT, arrowstyle='<|-|>', lw=1.2))

    # Right: Distributed VCS (Git)
    ax2.text(3, 4.6, "Distributed VCS (Git)", ha='center', color=GREEN, fontsize=12, fontweight='bold')
    
    # Remote Hub (GitHub)
    hub = patches.FancyBboxPatch((1.8, 3.1), 2.4, 1.1, boxstyle="round,pad=0.08", facecolor=CARD_BG, edgecolor=BLUE, lw=2)
    ax2.add_patch(hub)
    ax2.text(3, 3.8, "Remote Hub (GitHub)", ha='center', color='#FFFFFF', fontsize=10, fontweight='bold')
    ax2.text(3, 3.35, "Full repo history clone\nShared collaboration mirror", ha='center', color=MUTED_TEXT, fontsize=7.5)

    # Workstation 1 & 2 with full history
    for x_pos, name in [(1.0, "Dev A (Local)"), (4.0, "Dev B (Local)")]:
        cli = patches.FancyBboxPatch((x_pos - 0.8, 0.4), 1.8, 1.5, boxstyle="round,pad=0.05", facecolor=CARD_BG, edgecolor=GREEN, lw=1.8)
        ax2.add_patch(cli)
        ax2.text(x_pos + 0.1, 1.6, name, ha='center', color=GREEN, fontsize=8.5, fontweight='bold')
        ax2.text(x_pos + 0.1, 1.05, "Working Tree\n+ FULL History (.git)\nWorks 100% Offline!", ha='center', color=TEXT_COLOR, fontsize=7)
        # Arrow
        ax2.annotate('', xy=(2.4 if x_pos < 3 else 3.6, 3.1), xytext=(x_pos + 0.1, 2.0),
                     arrowprops=dict(facecolor=GREEN, edgecolor=GREEN, arrowstyle='<|-|>', lw=1.5))
        ax2.text(1.3 if x_pos < 3 else 4.2, 2.5, "push / pull", color=BLUE, fontsize=7, fontfamily='Consolas')

    # Peer-to-peer sync arrow
    ax2.annotate('', xy=(3.1, 1.15), xytext=(1.9, 1.15),
                 arrowprops=dict(facecolor=PURPLE, edgecolor=PURPLE, arrowstyle='<|-|>', lw=1.2, linestyle='dashed'))
    ax2.text(2.5, 0.8, "Can sync peer-to-peer", ha='center', color=PURPLE, fontsize=7)

    plt.tight_layout()
    plt.savefig('assets/cvcs_vs_dvcs.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated cvcs_vs_dvcs.png")

# -------------------------------------------------------------
# Diagram 3: Git Remote Architecture Flow
# -------------------------------------------------------------
def create_git_remote_flow():
    fig, ax = plt.subplots(figsize=(11, 5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # 4 columns: Working Directory, Staging, Local Repo, Remote Repo
    cols = [
        ("Working Tree", 1.2, ORANGE),
        ("Staging Area", 3.8, BLUE),
        ("Local Repository", 6.4, GREEN),
        ("Remote (GitHub)", 9.3, PURPLE)
    ]

    for title, cx, col in cols:
        box = patches.FancyBboxPatch((cx - 1.0, 0.8), 2.0, 3.4, boxstyle="round,pad=0.08",
                                     facecolor=CARD_BG, edgecolor=col, lw=2)
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch((cx - 1.0, 3.6), 2.0, 0.6, boxstyle="round,pad=0.05",
                                     facecolor=col, edgecolor=col)
        ax.add_patch(hdr)
        ax.text(cx, 3.9, title, ha='center', va='center', color='#FFFFFF', fontsize=9.5, fontweight='bold')

    # Arrows
    # git add
    ax.annotate('', xy=(2.8, 3.2), xytext=(2.2, 3.2),
                arrowprops=dict(facecolor=BLUE, edgecolor=BLUE, arrowstyle='-|>', lw=1.8))
    ax.text(2.5, 3.35, "git add", ha='center', color=BLUE, fontsize=8, fontfamily='Consolas', fontweight='bold')

    # git commit
    ax.annotate('', xy=(5.4, 3.2), xytext=(4.8, 3.2),
                arrowprops=dict(facecolor=GREEN, edgecolor=GREEN, arrowstyle='-|>', lw=1.8))
    ax.text(5.1, 3.35, "git commit", ha='center', color=GREEN, fontsize=8, fontfamily='Consolas', fontweight='bold')

    # git push (Local -> Remote)
    ax.annotate('', xy=(8.3, 3.2), xytext=(7.4, 3.2),
                arrowprops=dict(facecolor=PURPLE, edgecolor=PURPLE, arrowstyle='-|>', lw=2))
    ax.text(7.85, 3.35, "git push", ha='center', color=PURPLE, fontsize=8.5, fontfamily='Consolas', fontweight='bold')

    # git fetch (Remote -> Local Repo remote-tracking refs)
    ax.annotate('', xy=(7.4, 2.3), xytext=(8.3, 2.3),
                arrowprops=dict(facecolor=BLUE, edgecolor=BLUE, arrowstyle='-|>', lw=2))
    ax.text(7.85, 2.5, "git fetch", ha='center', color=BLUE, fontsize=8.5, fontfamily='Consolas', fontweight='bold')
    ax.text(7.85, 2.05, "(downloads commits\nwithout merging)", ha='center', color=MUTED_TEXT, fontsize=6.5)

    # git pull (Remote -> Working Tree directly via fetch+merge)
    ax.annotate('', xy=(2.2, 1.4), xytext=(8.3, 1.4),
                arrowprops=dict(facecolor=GREEN, edgecolor=GREEN, arrowstyle='-|>', lw=2, linestyle='dashed'))
    ax.text(5.25, 1.6, "git pull  (fetch + merge into active branch)", ha='center', color=GREEN, fontsize=8.5, fontfamily='Consolas', fontweight='bold')

    # git clone
    ax.annotate('', xy=(7.4, 0.4), xytext=(8.5, 0.4),
                arrowprops=dict(facecolor=YELLOW, edgecolor=YELLOW, arrowstyle='-|>', lw=1.5))
    ax.text(5.5, 0.4, "git clone (creates full local repository copy from remote)", ha='center', color=YELLOW, fontsize=8, fontfamily='Consolas')

    ax.text(5.5, 4.6, "Remote Architecture & Synchronization Lifecycle", ha='center', color=TEXT_COLOR, fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/git_remote_flow.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated git_remote_flow.png")

# -------------------------------------------------------------
# Diagram 4: Branching Model (main & feature branch & merge)
# -------------------------------------------------------------
def create_branching_model():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # Main branch line
    ax.plot([1.0, 9.0], [2.0, 2.0], color=BLUE, lw=3, zorder=1)
    ax.text(0.5, 2.0, "main", ha='right', va='center', color=BLUE, fontsize=11, fontweight='bold', fontfamily='Consolas')

    # Feature branch line
    ax.plot([3.0, 4.5, 7.0], [2.0, 3.5, 3.5], color=PURPLE, lw=3, zorder=1)
    ax.plot([7.0, 8.0], [3.5, 2.0], color=PURPLE, lw=3, linestyle='dashed', zorder=1)
    ax.text(3.7, 3.8, "feature/task-board-ui", ha='left', va='bottom', color=PURPLE, fontsize=10, fontweight='bold', fontfamily='Consolas')

    # Commits on main
    main_commits = [
        (1.5, "c1", "Initial"),
        (3.0, "c2", "Setup"),
        (5.5, "c5", "Hotfix on main"),
        (8.0, "c6", "Merge PR #1")
    ]
    for x, cid, label in main_commits:
        color = GREEN if cid == "c6" else BLUE
        circle = plt.Circle((x, 2.0), 0.28, facecolor=CARD_BG, edgecolor=color, lw=2.5, zorder=2)
        ax.add_patch(circle)
        ax.text(x, 2.0, cid, ha='center', va='center', color=TEXT_COLOR, fontsize=8, fontweight='bold')
        ax.text(x, 1.45, label, ha='center', va='top', color=MUTED_TEXT, fontsize=7.5)

    # Commits on feature
    feat_commits = [
        (4.5, "c3", "Add UI layout"),
        (6.5, "c4", "Add drag & drop")
    ]
    for x, cid, label in feat_commits:
        circle = plt.Circle((x, 3.5), 0.28, facecolor=CARD_BG, edgecolor=PURPLE, lw=2.5, zorder=2)
        ax.add_patch(circle)
        ax.text(x, 3.5, cid, ha='center', va='center', color=TEXT_COLOR, fontsize=8, fontweight='bold')
        ax.text(x, 4.1, label, ha='center', va='bottom', color=MUTED_TEXT, fontsize=7.5)

    # Pull Request annotation box
    pr_box = patches.FancyBboxPatch((6.0, 0.4), 3.5, 0.8, boxstyle="round,pad=0.08",
                                    facecolor=CARD_BG, edgecolor=GREEN, lw=1.5)
    ax.add_patch(pr_box)
    ax.text(7.75, 0.8, "Pull Request Reviewed & Merged\nFast-forward / 3-way Merge Commit",
            ha='center', va='center', color=GREEN, fontsize=8, fontweight='bold')

    ax.text(5.0, 4.7, "Branching & Feature Isolation Workflow", ha='center', color=TEXT_COLOR, fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/branching_model.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated branching_model.png")

# -------------------------------------------------------------
# Diagram 5: Pull Request Anatomy
# -------------------------------------------------------------
def create_pull_request_anatomy():
    fig, ax = plt.subplots(figsize=(11, 5.5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 6)
    ax.axis('off')

    # GitHub PR container mockup
    pr_frame = patches.FancyBboxPatch((0.5, 0.5), 10.0, 4.8, boxstyle="round,pad=0.1",
                                      facecolor=CARD_BG, edgecolor=BORDER_COLOR, lw=2)
    ax.add_patch(pr_frame)

    # PR Header
    ax.text(0.9, 4.8, "feat: implement responsive task card component  #14", color=TEXT_COLOR, fontsize=13, fontweight='bold')
    
    # State badge: Open
    open_badge = patches.FancyBboxPatch((0.9, 4.15), 1.0, 0.35, boxstyle="round,pad=0.04", facecolor="#238636", edgecolor="#238636")
    ax.add_patch(open_badge)
    ax.text(1.4, 4.32, "Open", ha='center', va='center', color='#FFFFFF', fontsize=8.5, fontweight='bold')

    # Branch base & head info
    ax.text(2.1, 4.32, "contributor wants to merge 3 commits into", color=MUTED_TEXT, fontsize=8)
    base_badge = patches.FancyBboxPatch((4.7, 4.17), 0.7, 0.3, boxstyle="round,pad=0.03", facecolor="#21262D", edgecolor=BORDER_COLOR)
    ax.add_patch(base_badge)
    ax.text(5.05, 4.32, "main", ha='center', va='center', color=BLUE, fontsize=7.5, fontfamily='Consolas')

    ax.text(5.6, 4.32, "from", color=MUTED_TEXT, fontsize=8)
    head_badge = patches.FancyBboxPatch((6.0, 4.17), 1.6, 0.3, boxstyle="round,pad=0.03", facecolor="#21262D", edgecolor=BORDER_COLOR)
    ax.add_patch(head_badge)
    ax.text(6.8, 4.32, "feature/task-card", ha='center', va='center', color=BLUE, fontsize=7.5, fontfamily='Consolas')

    # Tabs bar
    tabs = [("Conversation (3)", 1.2, True), ("Commits (3)", 3.0, False), ("Checks (1)", 4.5, False), ("Files changed (4)", 6.2, False)]
    for name, tx, active in tabs:
        tcol = TEXT_COLOR if active else MUTED_TEXT
        ax.text(tx, 3.75, name, color=tcol, fontsize=9, fontweight='bold' if active else 'normal')
        if active:
            ax.plot([tx - 0.2, tx + 1.2], [3.6, 3.6], color="#F78166", lw=2.5)

    ax.plot([0.5, 10.5], [3.55, 3.55], color=BORDER_COLOR, lw=1)

    # Conversation thread
    box_desc = patches.FancyBboxPatch((0.9, 2.2), 6.5, 1.15, boxstyle="round,pad=0.05", facecolor="#0D1117", edgecolor=BORDER_COLOR)
    ax.add_patch(box_desc)
    ax.text(1.1, 3.1, "PR Description", color=MUTED_TEXT, fontsize=7.5, fontweight='bold')
    ax.text(1.1, 2.8, "- Adds interactive task cards with status indicators\n- Implements keyboard accessible controls\n- Closes #12",
            color=TEXT_COLOR, fontsize=8, linespacing=1.4)

    # Reviewers & Status Checks on Right
    side_box = patches.FancyBboxPatch((7.8, 1.8), 2.4, 1.55, boxstyle="round,pad=0.05", facecolor="#0D1117", edgecolor=BORDER_COLOR)
    ax.add_patch(side_box)
    ax.text(8.0, 3.15, "Reviewers", color=MUTED_TEXT, fontsize=7.5, fontweight='bold')
    ax.text(8.0, 2.85, "approved by lead-dev", color=GREEN, fontsize=8)
    ax.text(8.0, 2.45, "Status Checks", color=MUTED_TEXT, fontsize=7.5, fontweight='bold')
    ax.text(8.0, 2.15, "ci/test: Passed (1m 12s)", color=GREEN, fontsize=8)

    # Merge Button Box
    merge_banner = patches.FancyBboxPatch((0.9, 0.8), 9.2, 0.85, boxstyle="round,pad=0.05", facecolor="#0D1117", edgecolor=GREEN, lw=1.5)
    ax.add_patch(merge_banner)
    merge_btn = patches.FancyBboxPatch((1.2, 0.95), 2.2, 0.55, boxstyle="round,pad=0.04", facecolor="#238636", edgecolor="#2EA043")
    ax.add_patch(merge_btn)
    ax.text(2.3, 1.22, "Merge pull request", ha='center', va='center', color='#FFFFFF', fontsize=9, fontweight='bold')
    ax.text(3.7, 1.22, "This branch has no conflicts with the base branch", color=MUTED_TEXT, fontsize=8)

    # Callout labels
    callouts = [
        ((0.9, 4.95), (2.0, 5.6), "1. Title & Number", BLUE),
        ((5.0, 4.5), (5.0, 5.6), "2. Base & Compare Branches", PURPLE),
        ((8.5, 3.4), (8.5, 5.6), "3. Approvals & CI Checks", GREEN),
        ((2.3, 0.7), (2.3, 0.2), "4. Merge Control (Protected by rules)", ORANGE)
    ]
    for pt, txt_pt, label, col in callouts:
        ax.annotate(label, xy=pt, xytext=txt_pt, ha='center',
                    arrowprops=dict(facecolor=col, edgecolor=col, arrowstyle='->', lw=1.5),
                    color=col, fontsize=8.5, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/pull_request_anatomy.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated pull_request_anatomy.png")

# -------------------------------------------------------------
# Diagram 6: Merge Conflict Anatomy
# -------------------------------------------------------------
def create_merge_conflict_anatomy():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # Code container
    code_box = patches.FancyBboxPatch((1.0, 0.6), 8.0, 3.8, boxstyle="round,pad=0.08",
                                      facecolor="#090D13", edgecolor=BORDER_COLOR, lw=2)
    ax.add_patch(code_box)

    # Window title bar
    title_bar = patches.FancyBboxPatch((1.0, 4.0), 8.0, 0.4, boxstyle="round,pad=0.03",
                                       facecolor="#161B22", edgecolor=BORDER_COLOR)
    ax.add_patch(title_bar)
    # Window dots
    for i, col in enumerate([RED, YELLOW, GREEN]):
        dot = plt.Circle((1.3 + i*0.25, 4.2), 0.08, facecolor=col, edgecolor=col)
        ax.add_patch(dot)
    ax.text(5.0, 4.2, "app.js (Merge Conflict in progress)", ha='center', va='center', color=MUTED_TEXT, fontsize=8, fontfamily='Consolas')

    # Conflict lines
    lines = [
        (3.6, "function renderHeader() {", TEXT_COLOR, False),
        (3.1, "<<<<<<< HEAD (Current Change: your local branch)", BLUE, True),
        (2.6, '  return `<header class="theme-dark">Dark Mode</header>`;', BLUE, False),
        (2.1, "=======", MUTED_TEXT, True),
        (1.6, '  return `<header class="theme-auto">System Preference</header>`;', GREEN, False),
        (1.1, ">>>>>>> feature-auto-theme (Incoming Change: remote/PR)", GREEN, True),
        (0.7, "}", TEXT_COLOR, False),
    ]

    for y, text, col, is_marker in lines:
        if is_marker:
            bg_rect = patches.Rectangle((1.05, y - 0.18), 7.9, 0.35, facecolor="#21262D", edgecolor='none')
            ax.add_patch(bg_rect)
        ax.text(1.3, y, text, color=col, fontsize=8.5, fontfamily='Consolas', fontweight='bold' if is_marker else 'normal')

    # Side callouts
    ax.annotate("HEAD: Current active branch\n(what you already had)",
                xy=(7.5, 2.7), xytext=(8.8, 3.2),
                arrowprops=dict(facecolor=BLUE, edgecolor=BLUE, arrowstyle='->', lw=1.5),
                color=BLUE, fontsize=8, fontweight='bold', ha='left')

    ax.annotate("Divider: separates the\ntwo competing versions",
                xy=(3.5, 2.1), xytext=(8.8, 2.1),
                arrowprops=dict(facecolor=MUTED_TEXT, edgecolor=MUTED_TEXT, arrowstyle='->', lw=1.2),
                color=MUTED_TEXT, fontsize=8, ha='left')

    ax.annotate("Incoming: changes from\nthe branch being merged",
                xy=(7.5, 1.5), xytext=(8.8, 1.1),
                arrowprops=dict(facecolor=GREEN, edgecolor=GREEN, arrowstyle='->', lw=1.5),
                color=GREEN, fontsize=8, fontweight='bold', ha='left')

    ax.text(5.0, 4.7, "Anatomy of Git Merge Conflict Markers", ha='center', color=TEXT_COLOR, fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/merge_conflict_anatomy.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated merge_conflict_anatomy.png")

# -------------------------------------------------------------
# Diagram 7: CI/CD Pipeline Flow
# -------------------------------------------------------------
def create_cicd_pipeline():
    fig, ax = plt.subplots(figsize=(11, 4.5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 11)
    ax.set_ylim(0, 4.5)
    ax.axis('off')

    stages = [
        ("1. Commit / PR", "Developer pushes code\nor opens pull request\nTriggers workflow", 1.2, BLUE),
        ("2. Automated Build", "actions/checkout@v4\nInstall dependencies\nCompile / Bundle", 3.4, PURPLE),
        ("3. Automated Test", "Unit & E2E tests\nStatic code linter\nSecurity dependency scan", 5.6, GREEN),
        ("4. Continuous Delivery", "Build production artifact\nStage release package\nManual / automated gate", 7.8, ORANGE),
        ("5. Deployment", "Deploy to cloud/server\nHealth check monitor\nLive to users", 10.0, YELLOW),
    ]

    for title, desc, cx, col in stages:
        box = patches.FancyBboxPatch((cx - 0.95, 0.8), 1.9, 2.6, boxstyle="round,pad=0.06",
                                     facecolor=CARD_BG, edgecolor=col, lw=2)
        ax.add_patch(box)
        hdr = patches.FancyBboxPatch((cx - 0.95, 2.9), 1.9, 0.5, boxstyle="round,pad=0.04",
                                     facecolor=col, edgecolor=col)
        ax.add_patch(hdr)
        ax.text(cx, 3.15, title, ha='center', va='center', color='#FFFFFF', fontsize=8.5, fontweight='bold')
        ax.text(cx, 1.8, desc, ha='center', va='center', color=TEXT_COLOR, fontsize=7.5, linespacing=1.5)

    # Connectors
    for i in range(len(stages) - 1):
        x_start = stages[i][2] + 1.0
        x_end = stages[i+1][2] - 1.0
        ax.annotate('', xy=(x_end, 2.1), xytext=(x_start, 2.1),
                    arrowprops=dict(facecolor=MUTED_TEXT, edgecolor=MUTED_TEXT, arrowstyle='-|>', lw=2))

    # CI vs CD brackets
    ci_box = patches.FancyBboxPatch((0.2, 0.35), 6.4, 0.35, boxstyle="round,pad=0.03", facecolor="#1F6FEB", edgecolor="none")
    ax.add_patch(ci_box)
    ax.text(3.4, 0.52, "Continuous Integration (CI): Fast feedback on every commit", ha='center', va='center', color='#FFFFFF', fontsize=8, fontweight='bold')

    cd_box = patches.FancyBboxPatch((6.8, 0.35), 4.2, 0.35, boxstyle="round,pad=0.03", facecolor="#238636", edgecolor="none")
    ax.add_patch(cd_box)
    ax.text(8.9, 0.52, "Continuous Delivery / Deployment (CD)", ha='center', va='center', color='#FFFFFF', fontsize=8, fontweight='bold')

    ax.text(5.5, 4.0, "Modern CI/CD Engineering Pipeline", ha='center', color=TEXT_COLOR, fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/cicd_pipeline.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated cicd_pipeline.png")

# -------------------------------------------------------------
# Diagram 8: Team Collaboration Topology
# -------------------------------------------------------------
def create_team_topology():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # Central Remote: GitHub (Shared Source of Truth)
    hub = patches.FancyBboxPatch((3.5, 2.7), 3.0, 1.5, boxstyle="round,pad=0.08",
                                 facecolor=CARD_BG, edgecolor=BLUE, lw=2.5)
    ax.add_patch(hub)
    ax.text(5.0, 3.8, "GitHub Remote Hub", ha='center', color='#FFFFFF', fontsize=11, fontweight='bold')
    ax.text(5.0, 3.4, "repository: team-task-board", ha='center', color=BLUE, fontsize=8.5, fontfamily='Consolas')
    ax.text(5.0, 3.0, "main branch (Protected)\nRequires PR + passing CI", ha='center', color=MUTED_TEXT, fontsize=7.5)

    # Contributor A
    box_a = patches.FancyBboxPatch((0.5, 0.6), 2.5, 1.4, boxstyle="round,pad=0.06",
                                   facecolor=CARD_BG, edgecolor=GREEN, lw=1.8)
    ax.add_patch(box_a)
    ax.text(1.75, 1.6, "Contributor A", ha='center', color=GREEN, fontsize=9.5, fontweight='bold')
    ax.text(1.75, 1.1, "Branch: feature/ui-cards\n`git push origin feature/ui`\nOpens PR #10", ha='center', color=TEXT_COLOR, fontsize=7.5)

    # Contributor B
    box_b = patches.FancyBboxPatch((7.0, 0.6), 2.5, 1.4, boxstyle="round,pad=0.06",
                                   facecolor=CARD_BG, edgecolor=PURPLE, lw=1.8)
    ax.add_patch(box_b)
    ax.text(8.25, 1.6, "Contributor B", ha='center', color=PURPLE, fontsize=9.5, fontweight='bold')
    ax.text(8.25, 1.1, "Branch: feature/api-routes\n`git push origin feature/api`\nOpens PR #11", ha='center', color=TEXT_COLOR, fontsize=7.5)

    # Lead / Reviewer
    box_r = patches.FancyBboxPatch((3.8, 0.4), 2.4, 1.2, boxstyle="round,pad=0.06",
                                   facecolor=CARD_BG, edgecolor=YELLOW, lw=1.8)
    ax.add_patch(box_r)
    ax.text(5.0, 1.2, "Reviewer / Lead", ha='center', color=YELLOW, fontsize=9.5, fontweight='bold')
    ax.text(5.0, 0.75, "Reviews diffs & tests\nApproves & Merges PRs", ha='center', color=TEXT_COLOR, fontsize=7.5)

    # Connectors
    ax.annotate('', xy=(4.0, 2.7), xytext=(2.5, 2.0),
                arrowprops=dict(facecolor=GREEN, edgecolor=GREEN, arrowstyle='<|-|>', lw=1.8))
    ax.text(2.8, 2.4, "push / PR", color=GREEN, fontsize=7.5, fontfamily='Consolas')

    ax.annotate('', xy=(6.0, 2.7), xytext=(7.5, 2.0),
                arrowprops=dict(facecolor=PURPLE, edgecolor=PURPLE, arrowstyle='<|-|>', lw=1.8))
    ax.text(7.2, 2.4, "push / PR", color=PURPLE, fontsize=7.5, fontfamily='Consolas')

    ax.annotate('', xy=(5.0, 2.7), xytext=(5.0, 1.6),
                arrowprops=dict(facecolor=YELLOW, edgecolor=YELLOW, arrowstyle='<|-|>', lw=1.8))
    ax.text(5.2, 2.1, "review & merge", color=YELLOW, fontsize=7.5, fontfamily='Consolas')

    ax.text(5.0, 4.6, "Team Collaboration & Branch Topology", ha='center', color=TEXT_COLOR, fontsize=13, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/team_collaboration_topology.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated team_collaboration_topology.png")

# -------------------------------------------------------------
# Diagram 9: Terminal Status Mockup (Authentic Terminal Look)
# -------------------------------------------------------------
def create_terminal_status():
    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 9)
    ax.set_ylim(0, 4.8)
    ax.axis('off')

    # Window container
    win = patches.FancyBboxPatch((0.4, 0.4), 8.2, 4.0, boxstyle="round,pad=0.08",
                                 facecolor="#090D13", edgecolor=BORDER_COLOR, lw=2)
    ax.add_patch(win)

    # Title bar
    tbar = patches.FancyBboxPatch((0.4, 4.0), 8.2, 0.4, boxstyle="round,pad=0.03",
                                  facecolor="#161B22", edgecolor=BORDER_COLOR)
    ax.add_patch(tbar)
    for i, col in enumerate([RED, YELLOW, GREEN]):
        dot = plt.Circle((0.7 + i*0.22, 4.2), 0.07, facecolor=col, edgecolor=col)
        ax.add_patch(dot)
    ax.text(4.5, 4.2, "bash - user@workstation: ~/team-task-board", ha='center', va='center', color=MUTED_TEXT, fontsize=8, fontfamily='Consolas')

    # Terminal text
    term_lines = [
        ("$ git status", TEXT_COLOR, True),
        ("On branch main", TEXT_COLOR, False),
        ("Your branch is up to date with 'origin/main'.", TEXT_COLOR, False),
        ("", TEXT_COLOR, False),
        ("Changes to be committed:", GREEN, True),
        ('  (use "git restore --staged <file>..." to unstage)', MUTED_TEXT, False),
        ("        new file:   src/components/TaskCard.js", GREEN, False),
        ("", TEXT_COLOR, False),
        ("Changes not staged for commit:", RED, True),
        ('  (use "git add <file>..." to update what will be committed)', MUTED_TEXT, False),
        ("        modified:   README.md", RED, False),
        ("", TEXT_COLOR, False),
        ("Untracked files:", RED, True),
        ('  (use "git add <file>..." to include in what will be committed)', MUTED_TEXT, False),
        ("        notes.txt", RED, False),
    ]

    y_pos = 3.65
    for text, col, is_bold in term_lines:
        if text.startswith("$"):
            ax.text(0.7, y_pos, "$ ", color=BLUE, fontsize=8.5, fontfamily='Consolas', fontweight='bold')
            ax.text(1.0, y_pos, text[2:], color=TEXT_COLOR, fontsize=8.5, fontfamily='Consolas', fontweight='bold')
        else:
            ax.text(0.7, y_pos, text, color=col, fontsize=8, fontfamily='Consolas', fontweight='bold' if is_bold else 'normal')
        y_pos -= 0.22

    plt.tight_layout()
    plt.savefig('assets/terminal_status_mockup.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated terminal_status_mockup.png")

# -------------------------------------------------------------
# Diagram 10: GitHub Repo Mockup
# -------------------------------------------------------------
def create_github_repo_mockup():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    # Top nav / repo header
    frame = patches.FancyBboxPatch((0.5, 0.5), 9.0, 4.0, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=BORDER_COLOR, lw=2)
    ax.add_patch(frame)

    # Breadcrumb
    ax.text(0.8, 4.15, "developer-club / team-task-board", color=BLUE, fontsize=11, fontweight='bold', fontfamily='Segoe UI')
    pub_badge = patches.FancyBboxPatch((4.5, 4.0), 0.7, 0.25, boxstyle="round,pad=0.03", facecolor="#21262D", edgecolor=BORDER_COLOR)
    ax.add_patch(pub_badge)
    ax.text(4.85, 4.12, "Public", ha='center', va='center', color=MUTED_TEXT, fontsize=7)

    # Sub-tabs
    tabs = ["<> Code", "Issues 2", "Pull requests 1", "Actions", "Projects", "Security", "Insights", "Settings"]
    for i, t in enumerate(tabs):
        active = (i == 0)
        ax.text(0.8 + i*1.05, 3.65, t, color=TEXT_COLOR if active else MUTED_TEXT, fontsize=7.5, fontweight='bold' if active else 'normal')
        if active:
            ax.plot([0.8, 1.4], [3.5, 3.5], color="#F78166", lw=2)

    ax.plot([0.5, 9.5], [3.45, 3.45], color=BORDER_COLOR, lw=1)

    # Branch button & stats
    b_btn = patches.FancyBboxPatch((0.8, 3.0), 1.1, 0.3, boxstyle="round,pad=0.03", facecolor="#21262D", edgecolor=BORDER_COLOR)
    ax.add_patch(b_btn)
    ax.text(1.35, 3.15, "main (branch)", ha='center', va='center', color=TEXT_COLOR, fontsize=7, fontfamily='Consolas')
    ax.text(2.3, 3.15, "1 Branch   |   1 Tag   |   12 Commits", color=MUTED_TEXT, fontsize=7)

    # Latest commit bar
    c_bar = patches.FancyBboxPatch((0.8, 2.45), 8.4, 0.45, boxstyle="round,pad=0.03", facecolor="#21262D", edgecolor=BORDER_COLOR)
    ax.add_patch(c_bar)
    ax.text(1.0, 2.68, "contributor: Add responsive task board cards (#14)", color=TEXT_COLOR, fontsize=7.5, fontweight='bold')
    ax.text(7.6, 2.68, "a3f9c2d  3 hours ago", color=MUTED_TEXT, fontsize=7, fontfamily='Consolas')

    # Files table
    files = [
        (".github/workflows", "Add CI automated test workflow", "3 days ago"),
        ("src/components", "Add task board card component", "3 hours ago"),
        (".gitignore", "Ignore node_modules and .env secrets", "5 days ago"),
        ("package.json", "Configure npm scripts and test runner", "4 days ago"),
        ("README.md", "Update setup guide and contribution docs", "3 hours ago"),
    ]

    y_f = 2.1
    for name, commit_msg, age in files:
        ax.plot([0.8, 9.2], [y_f + 0.28, y_f + 0.28], color=BORDER_COLOR, lw=0.6)
        ax.text(1.0, y_f, name, color=BLUE if "." not in name or name.startswith(".") else TEXT_COLOR, fontsize=7.5, fontfamily='Consolas')
        ax.text(4.0, y_f, commit_msg, color=MUTED_TEXT, fontsize=7)
        ax.text(8.5, y_f, age, color=MUTED_TEXT, fontsize=6.8, ha='right')
        y_f -= 0.3

    ax.text(5.0, 4.65, "GitHub Repository Interface Architecture", ha='center', color=TEXT_COLOR, fontsize=12, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/github_repo_mockup.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated github_repo_mockup.png")

# -------------------------------------------------------------
# Diagram 11: GitHub Actions Run Mockup
# -------------------------------------------------------------
def create_actions_run_mockup():
    fig, ax = plt.subplots(figsize=(10, 5), dpi=200, facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 5)
    ax.axis('off')

    frame = patches.FancyBboxPatch((0.5, 0.5), 9.0, 4.0, boxstyle="round,pad=0.08",
                                   facecolor=CARD_BG, edgecolor=BORDER_COLOR, lw=2)
    ax.add_patch(frame)

    # Workflow title
    ax.text(0.9, 4.15, "Continuous Integration #24: Commit a3f9c2d", color=TEXT_COLOR, fontsize=11, fontweight='bold')
    
    # Passing pill
    pill = patches.FancyBboxPatch((0.9, 3.65), 1.8, 0.35, boxstyle="round,pad=0.04", facecolor="#238636", edgecolor="#2EA043")
    ax.add_patch(pill)
    ax.text(1.8, 3.82, "All checks passed", ha='center', va='center', color='#FFFFFF', fontsize=7.5, fontweight='bold')

    ax.text(3.0, 3.82, "workflow: ci.yml  |  triggered via push to main  |  Duration: 1m 24s", color=MUTED_TEXT, fontsize=7.5)

    ax.plot([0.5, 9.5], [3.5, 3.5], color=BORDER_COLOR, lw=1)

    # Job Box on left
    job_box = patches.FancyBboxPatch((0.9, 1.0), 2.5, 2.2, boxstyle="round,pad=0.05", facecolor="#090D13", edgecolor=GREEN, lw=1.5)
    ax.add_patch(job_box)
    ax.text(1.2, 2.9, "Jobs", color=MUTED_TEXT, fontsize=8, fontweight='bold')
    ax.text(1.2, 2.5, "build-and-test", color=GREEN, fontsize=8.5, fontweight='bold', fontfamily='Consolas')
    ax.text(1.2, 2.15, "Runner: ubuntu-latest\nStatus: Success (0)\nArtifacts: 1 created", color=TEXT_COLOR, fontsize=7.5, linespacing=1.4)

    # Step Execution logs on right
    log_box = patches.FancyBboxPatch((3.7, 1.0), 5.5, 2.2, boxstyle="round,pad=0.05", facecolor="#090D13", edgecolor=BORDER_COLOR, lw=1.2)
    ax.add_patch(log_box)
    ax.text(4.0, 2.9, "Step Log Output", color=MUTED_TEXT, fontsize=8, fontweight='bold')

    steps = [
        ("Set up job", "2s", GREEN),
        ("Run actions/checkout@v4", "4s", GREEN),
        ("Set up Node.js v20", "8s", GREEN),
        ("Run npm ci (install dependencies)", "22s", GREEN),
        ("Run npm run lint (check syntax)", "11s", GREEN),
        ("Run npm test (Jest unit tests)", "34s", GREEN),
        ("Post Run actions/checkout@v4", "1s", GREEN),
    ]

    y_s = 2.6
    for step_title, dur, scol in steps:
        ax.text(4.0, y_s, "[PASSED]", color=scol, fontsize=7, fontfamily='Consolas', fontweight='bold')
        ax.text(4.7, y_s, step_title, color=TEXT_COLOR, fontsize=7, fontfamily='Consolas')
        ax.text(8.8, y_s, dur, color=MUTED_TEXT, fontsize=7, fontfamily='Consolas', ha='right')
        y_s -= 0.22

    ax.text(5.0, 4.65, "GitHub Actions Live Workflow Execution", ha='center', color=TEXT_COLOR, fontsize=12, fontweight='bold')

    plt.tight_layout()
    plt.savefig('assets/github_actions_run_mockup.png', dpi=200, facecolor=BG_COLOR)
    plt.close()
    print("Generated github_actions_run_mockup.png")


if __name__ == "__main__":
    create_git_three_stages()
    create_cvcs_vs_dvcs()
    create_git_remote_flow()
    create_branching_model()
    create_pull_request_anatomy()
    create_merge_conflict_anatomy()
    create_cicd_pipeline()
    create_team_topology()
    create_terminal_status()
    create_github_repo_mockup()
    create_actions_run_mockup()
    print("All assets successfully generated!")
