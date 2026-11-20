import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Theme colors
    BG = RGBColor(13, 17, 23)          # #0D1117
    CARD = RGBColor(22, 27, 34)        # #161B22
    SURFACE = RGBColor(33, 38, 45)     # #21262D
    BORDER = RGBColor(48, 54, 61)      # #30363D
    TEXT = RGBColor(240, 246, 252)     # #F0F6FC
    MUTED = RGBColor(139, 148, 158)    # #8B949E
    BLUE = RGBColor(88, 166, 255)      # #58A6FF
    BLUE_BG = RGBColor(31, 111, 235)   # #1F6FEB
    GREEN = RGBColor(63, 185, 80)      # #3FB950
    GREEN_BG = RGBColor(35, 134, 54)   # #238636
    PURPLE = RGBColor(163, 113, 247)   # #A371F7
    ORANGE = RGBColor(240, 136, 62)    # #F0883E
    YELLOW = RGBColor(227, 179, 65)    # #E3B341
    RED = RGBColor(248, 81, 73)        # #F85149
    TERM_BG = RGBColor(9, 13, 19)      # #090D13

    FONT_H = "Segoe UI"
    FONT_B = "Segoe UI"
    FONT_C = "Consolas"

    def base_slide(badge_text, title, subtitle=None):
        slide = prs.slides.add_slide(blank_layout)
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG
        bg.line.color.rgb = BG

        if badge_text:
            badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.45), Inches(3.6), Inches(0.32))
            badge.fill.solid()
            badge.fill.fore_color.rgb = SURFACE
            badge.line.color.rgb = BORDER
            badge.line.width = Pt(1)
            tf = badge.text_frame
            tf.word_wrap = False
            tf.margin_top = Inches(0.04)
            p = tf.paragraphs[0]
            p.text = badge_text.upper()
            p.font.name = FONT_H
            p.font.size = Pt(9.5)
            p.font.bold = True
            p.font.color.rgb = BLUE

        if title:
            tb = slide.shapes.add_textbox(Inches(0.8), Inches(0.82), Inches(11.7), Inches(0.6))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title
            p.font.name = FONT_H
            p.font.size = Pt(23)
            p.font.bold = True
            p.font.color.rgb = TEXT

        if subtitle:
            tb_s = slide.shapes.add_textbox(Inches(0.8), Inches(1.45), Inches(11.7), Inches(0.35))
            tf_s = tb_s.text_frame
            tf_s.word_wrap = True
            tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
            p_s = tf_s.paragraphs[0]
            p_s.text = subtitle
            p_s.font.name = FONT_B
            p_s.font.size = Pt(11.5)
            p_s.font.color.rgb = MUTED

        return slide

    def add_notes(slide, exp, ana, q, trans, cue=None, misc=None):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        txt = f"1. PLAIN LANGUAGE EXPLANATION:\n{exp}\n\n2. ANALOGY / REAL-WORLD EXAMPLE:\n{ana}\n\n3. ENGAGEMENT QUESTION FOR THE ROOM:\n\"{q}\"\n\n4. SEAMLESS TRANSITION TO NEXT TOPIC:\n{trans}\n\n5. LIVE DEMO CUE:\n{cue if cue else 'N/A (Conceptual / Discussion Slide)'}\n\n6. COMMON MISCONCEPTION TO CORRECT:\n{misc if misc else 'None noted for this slide.'}"
        tf.text = txt.strip()

    def add_terminal(slide, left, top, width, height, lines, title="bash - team-task-board"):
        win = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        win.fill.solid()
        win.fill.fore_color.rgb = TERM_BG
        win.line.color.rgb = BORDER
        win.line.width = Pt(1.2)

        tbar = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, Inches(0.35))
        tbar.fill.solid()
        tbar.fill.fore_color.rgb = SURFACE
        tbar.line.color.rgb = BORDER
        tbar.line.width = Pt(1)

        for i, col in enumerate([RED, YELLOW, GREEN]):
            dot = slide.shapes.add_shape(MSO_SHAPE.OVAL, left + Inches(0.15 + i*0.2), top + Inches(0.1), Inches(0.12), Inches(0.12))
            dot.fill.solid()
            dot.fill.fore_color.rgb = col
            dot.line.color.rgb = col

        tb_t = slide.shapes.add_textbox(left + Inches(0.85), top + Inches(0.04), width - Inches(1.0), Inches(0.28))
        tf_t = tb_t.text_frame
        tf_t.margin_top = tf_t.margin_bottom = tf_t.margin_left = tf_t.margin_right = 0
        p_t = tf_t.paragraphs[0]
        p_t.text = title
        p_t.font.name = FONT_C
        p_t.font.size = Pt(8.5)
        p_t.font.color.rgb = MUTED

        tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.45), width - Inches(0.5), height - Inches(0.55))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0

        for i, item in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            if isinstance(item, tuple):
                t, c, b = item
            else:
                t, c, b = item, TEXT, False
            p.text = t
            p.font.name = FONT_C
            p.font.size = Pt(9.5)
            p.font.color.rgb = c
            p.font.bold = b
            p.space_after = Pt(2)

    def add_card_box(slide, left, top, width, height, title=None, border=BORDER, fill=CARD, title_col=TEXT):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = fill
        card.line.color.rgb = border
        card.line.width = Pt(1.2)
        if title:
            tb = slide.shapes.add_textbox(left + Inches(0.25), top + Inches(0.18), width - Inches(0.5), Inches(0.35))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            p.text = title
            p.font.name = FONT_H
            p.font.size = Pt(12)
            p.font.bold = True
            p.font.color.rgb = title_col
        return card

    print("Building slides...")

    # =========================================================================
    # SECTION A: Welcome and Mental Model (Slides 1 to 8)
    # =========================================================================

    # SLIDE 1: Title
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = BG
    bg1.line.color.rgb = BG

    # Title badges
    tb_b = s1.shapes.add_textbox(Inches(1.2), Inches(1.3), Inches(10.0), Inches(0.4))
    tf_b = tb_b.text_frame
    p_b = tf_b.paragraphs[0]
    p_b.text = "HANDS-ON DEVELOPER MASTERCLASS  •  BEGINNER TO ADVANCED"
    p_b.font.name = FONT_H
    p_b.font.size = Pt(11)
    p_b.font.bold = True
    p_b.font.color.rgb = BLUE

    # Main Title
    tb_t = s1.shapes.add_textbox(Inches(1.2), Inches(1.8), Inches(10.5), Inches(1.6))
    tf_t = tb_t.text_frame
    tf_t.word_wrap = True
    p_t = tf_t.paragraphs[0]
    p_t.text = "Git & GitHub Masterclass"
    p_t.font.name = FONT_H
    p_t.font.size = Pt(40)
    p_t.font.bold = True
    p_t.font.color.rgb = TEXT

    p_sub = tf_t.add_paragraph()
    p_sub.text = "From First Commit to High-Performance Team Collaboration"
    p_sub.font.name = FONT_H
    p_sub.font.size = Pt(20)
    p_sub.font.color.rgb = GREEN

    # Bottom cards showing workshop pillars
    pillars = [
        ("01. Git Engine", "Local version control, staging index, commit hashing, and fearless undoing.", BLUE),
        ("02. GitHub Cloud", "Remote repositories, branching strategies, pull requests, and peer reviews.", PURPLE),
        ("03. Automation & CI/CD", "GitHub Actions, automated test pipelines, and repository security.", GREEN),
    ]
    for i, (p_title, p_desc, p_col) in enumerate(pillars):
        c = add_card_box(s1, Inches(1.2 + i*3.8), Inches(4.2), Inches(3.5), Inches(2.2), p_title, p_col, CARD, p_col)
        tb_c = s1.shapes.add_textbox(Inches(1.4 + i*3.8), Inches(4.8), Inches(3.1), Inches(1.4))
        tf_c = tb_c.text_frame
        tf_c.word_wrap = True
        p_cd = tf_c.paragraphs[0]
        p_cd.text = p_desc
        p_cd.font.name = FONT_B
        p_cd.font.size = Pt(11)
        p_cd.font.color.rgb = TEXT

    # Logos on top right if present
    if os.path.exists('assets/git_logo_official.png'):
        s1.shapes.add_picture('assets/git_logo_official.png', Inches(9.8), Inches(1.2), width=Inches(1.8))
    if os.path.exists('assets/github_mark_official.png'):
        s1.shapes.add_picture('assets/github_mark_official.png', Inches(11.8), Inches(1.2), width=Inches(0.9))

    add_notes(s1,
              "Welcome everyone to the Git & GitHub Masterclass. Today we move beyond treating Git as an arbitrary set of magical incantations and build an intuitive, rock-solid mental model of version control, collaborative workflows, and automated continuous integration.",
              "Think of Git not as a chore or extra step, but as a flight recorder and time machine for your codebase.",
              "By a quick show of hands: who has ever lost code, had a teammate accidentally overwrite their work, or ended up with a folder full of 'final_v2_real' files?",
              "Let's look at the complete roadmap of what we are building together today.",
              None,
              "Many beginners assume Git and GitHub are the same thing; today we will clearly separate the offline tool from the cloud collaboration platform.")

    # SLIDE 2: What We Will Build & Learn
    s2 = base_slide("Curriculum Journey", "What We Will Build and Learn Today", "From zero setup to an automated multi-developer delivery pipeline")
    steps = [
        ("1. Local Sandbox", "Initialize Git in team-task-board\nTrack files & build project core\nInspect status & stage snapshots", BLUE),
        ("2. Git History", "Record atomic commits\nNavigate commit hashes & logs\nCompare changes with git diff", BLUE),
        ("3. Remote Sync", "Link local repo to GitHub\nPush, pull & fetch upstream\nMaster tracking branches", PURPLE),
        ("4. Team Branching", "Isolate features on branches\nSwitch contexts seamlessly\nPrevent direct edits to main", PURPLE),
        ("5. Pull Requests", "Collaborative code reviews\nResolve merge conflicts live\nEnforce merge strategies", GREEN),
        ("6. CI/CD Pipeline", "GitHub Actions workflows\nAutomated tests & linting\nSecurity & secret protection", GREEN),
    ]
    for i, (st, sd, sc) in enumerate(steps):
        col = i % 3
        row = i // 3
        cx = Inches(0.8 + col * 4.0)
        cy = Inches(2.0 + row * 2.5)
        add_card_box(s2, cx, cy, Inches(3.7), Inches(2.2), st, sc, CARD, sc)
        tb = s2.shapes.add_textbox(cx + Inches(0.25), cy + Inches(0.65), Inches(3.2), Inches(1.3))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = sd
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.3

    add_notes(s2,
              "This slide sets expectations for the entire workshop. We will progress through six sequential stages, moving from individual file management on your laptop to full cloud automation.",
              "Imagine learning to drive: first you master the steering wheel and pedals in an empty lot (local Git), then you merge onto the highway with other drivers (GitHub PRs), and finally you install autonomous safety sensors (GitHub Actions).",
              "Which of these 6 stages feels most intimidating right now: local branching, resolving merge conflicts, or CI/CD automation?",
              "Before we touch any commands, let's explore why software engineering required this entire ecosystem in the first place.",
              None,
              "Students often assume CI/CD is an advanced topic reserved for senior DevOps engineers. We will show that basic automated checks can be built in under 15 lines of YAML.")

    # SLIDE 3: Opening Question (Interaction #1)
    s3 = base_slide("Interactive Discussion", "Interactive Opening: How Do You Share Code?", "Audience interaction #1 • Let's identify the pain points of collaboration")
    add_card_box(s3, Inches(0.8), Inches(2.0), Inches(6.0), Inches(4.8), "What happens when 3 people edit the same file without Git?", BLUE, CARD, BLUE)
    tb_q = s3.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.4), Inches(3.8))
    tf_q = tb_q.text_frame
    tf_q.word_wrap = True
    q_opts = [
        "A) Someone's code gets accidentally overwritten over chat",
        "B) We create messy files: index_john.js, index_mary.js",
        "C) The app breaks on demo day and nobody knows who changed what",
        "D) All of the above (Total chaos!)"
    ]
    for i, opt in enumerate(q_opts):
        p = tf_q.paragraphs[0] if i == 0 else tf_q.add_paragraph()
        p.text = opt
        p.font.name = FONT_B
        p.font.size = Pt(12)
        p.font.color.rgb = YELLOW if i == 3 else TEXT
        p.font.bold = (i == 3)
        p.space_after = Pt(14)

    # Reveal Card on Right
    add_card_box(s3, Inches(7.1), Inches(2.0), Inches(5.4), Inches(4.8), "The Professional Reality", GREEN, CARD, GREEN)
    tb_r = s3.shapes.add_textbox(Inches(7.4), Inches(2.7), Inches(4.8), Inches(3.8))
    tf_r = tb_r.text_frame
    tf_r.word_wrap = True
    reveals = [
        "• Code is written once, but edited and combined thousands of times.",
        "• Without a deterministic system, teams lose hours re-fixing bugs and un-deleting deleted lines.",
        "• Version control gives us complete attribution: Who wrote every line, when, and WHY.",
        "• It provides a safety net: You can never permanently destroy working code when Git is tracking it."
    ]
    for i, r in enumerate(reveals):
        p = tf_r.paragraphs[0] if i == 0 else tf_r.add_paragraph()
        p.text = r
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s3,
              "Engage the audience immediately by polling their lived experiences. Almost every student who has done a group project has suffered from manual file copying or Google Drive zip sharing.",
              "Think of collaborating on code like three people trying to edit the same paper essay simultaneously with physical scissors and tape.",
              "How many of you have ever had a teammate replace your working function with an older broken version over Discord or email?",
              "Let's look at what file systems look like when teams don't have version control.",
              None,
              "Beginners often think version control is just a backup system like Dropbox. In reality, it is a collaborative reconciliation engine.")

    # SLIDE 4: The Problem Before Version Control (Interaction #2)
    s4 = base_slide("The Anti-Pattern", "The 'Final-Final' Dilemma: Why Manual Copies Fail", "Audience interaction #2 • Spot the catastrophic failure modes")
    # Left: Folder mockup
    add_terminal(s4, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), [
        ("Directory of C:\\Projects\\TeamTaskBoard", MUTED, False),
        ("", TEXT, False),
        ("task-board-project.zip", TEXT, False),
        ("task-board-project_FINAL.zip", YELLOW, False),
        ("task-board-project_FINAL_v2.zip", YELLOW, False),
        ("task-board-project_FINAL_for_demo.zip", ORANGE, False),
        ("task-board-project_FINAL_really_final.zip", RED, False),
        ("task-board-project_FINAL_FINAL_USE_THIS.zip", RED, True),
        ("", TEXT, False),
        ("Date modified: Today 3:42 AM  |  Size: 142 MB", MUTED, False),
    ], "Explorer - C:\\Projects\\TeamTaskBoard")

    # Right: Analysis
    add_card_box(s4, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "Why This Fails In Practice", RED, CARD, RED)
    tb_f = s4.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_f = tb_f.text_frame
    tf_f.word_wrap = True
    fails = [
        "1. No Delta History: You cannot tell what 3 lines changed between 'v2' and 'really_final'.",
        "2. Wasted Storage: Every zip file duplicates thousands of unchanged libraries and assets.",
        "3. Zero Accountability: Who introduced the crashing syntax bug at 2:00 AM? Nobody knows.",
        "4. Impossible Branching: How can two people work on separate features without creating a 3-way manual copy mess?",
        "5. No Atomic Rollbacks: Reverting one bad feature requires throwing away all good progress."
    ]
    for i, item in enumerate(fails):
        p = tf_f.paragraphs[0] if i == 0 else tf_f.add_paragraph()
        p.text = item
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s4,
              "This slide humorously highlights the universal anti-pattern of timestamped zip folders and shows why professional software engineering completely abandoned it decades ago.",
              "Creating zip copies is like saving a whole new video file every time you edit one second of audio.",
              "Look at that list on the left: which zip file would you be brave enough to deploy to production at 9:00 AM?",
              "Now let's formally define what Version Control actually does to eliminate this problem forever.",
              None,
              "Students often think Git stores complete duplicate copies of all files in every commit. Git actually stores snapshots using cryptographically deduplicated blobs.")

    # SLIDE 5: What is Version Control?
    s5 = base_slide("Core Foundations", "What is Version Control? (The Mental Model)", "A time machine and flight recorder for your software project")
    vcs_pillars = [
        ("The Snapshot Model", "Git does not think of your project as a series of file copies. It records a directed acyclic graph (DAG) of snapshots representing the exact state of your entire project at specific points in time.", BLUE),
        ("The Cryptographic Audit", "Every single change is hashed with SHA-1/SHA-256. If a single character or byte in a file changes, the hash changes completely. History cannot be altered silently.", PURPLE),
        ("Fearless Branching", "You can branch off the main project in 2 milliseconds, experiment freely or break things completely, and delete the branch without touching the working production code.", GREEN),
    ]
    for i, (vp_t, vp_d, vp_c) in enumerate(vcs_pillars):
        cx = Inches(0.8 + i*3.9)
        add_card_box(s5, cx, Inches(2.0), Inches(3.6), Inches(4.8), vp_t, vp_c, CARD, vp_c)
        tb = s5.shapes.add_textbox(cx + Inches(0.25), Inches(2.7), Inches(3.1), Inches(3.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = vp_d
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.35

    add_notes(s5,
              "Explain version control at a high level before introducing commands. Emphasize that Git tracks project state holistically.",
              "Think of a video game checkpoint system: before you enter a dangerous boss battle, you save your state. If you defeat the boss, you keep going. If you fail, you reload the exact checkpoint in one second.",
              "If you could travel back to any version of your project last week, what would you use that ability for?",
              "Now let's address the single most common confusion in modern programming: Git versus GitHub.",
              None,
              "Some believe version control is only useful when working in large teams. Solo developers benefit just as much through safe rollbacks and experiments.")

    # SLIDE 6: Git vs GitHub
    s6 = base_slide("Vital Distinction", "Git vs GitHub: The Engine vs The Platform", "They are related, but they are NOT the same thing")
    # Left Card: Git
    add_card_box(s6, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), "Git (The Engine / Tool)", BLUE, CARD, BLUE)
    tb_git = s6.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_git = tb_git.text_frame
    tf_git.word_wrap = True
    git_points = [
        "• Distributed Version Control System (DVCS)",
        "• Created by Linus Torvalds in 2005 for the Linux kernel",
        "• Runs 100% locally on your computer (laptop, server)",
        "• Operates completely offline without internet connection",
        "• Command-line tool executed in the terminal (`git ...`)",
        "• Responsible for tracking files, staging, commits, and branches"
    ]
    for i, pnt in enumerate(git_points):
        p = tf_git.paragraphs[0] if i == 0 else tf_git.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(8)

    # Right Card: GitHub
    add_card_box(s6, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "GitHub (The Collaboration Cloud)", PURPLE, CARD, PURPLE)
    tb_gh = s6.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_gh = tb_gh.text_frame
    tf_gh.word_wrap = True
    gh_points = [
        "• Cloud hosting platform for remote Git repositories",
        "• Founded in 2008, acquired by Microsoft in 2018",
        "• Requires internet connection to synchronize",
        "• Provides web GUI, social coding, and team access controls",
        "• Collaborative tools: Pull Requests, Code Reviews, Discussions",
        "• Automation & Ecosystem: GitHub Actions, Issues, Security Alerts"
    ]
    for i, pnt in enumerate(gh_points):
        p = tf_gh.paragraphs[0] if i == 0 else tf_gh.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(8)

    add_notes(s6,
              "Hammer home this distinction: Git is the software engine that runs on your local machine; GitHub is a cloud web service built around Git. You can use Git without ever touching GitHub (e.g. GitLab, Bitbucket, or pure local use).",
              "Git is like the combustion engine in your car; GitHub is the global highway network, gas stations, and navigation infrastructure that connects cars together.",
              "If your home internet router stops working, can you still make Git commits on your laptop? (Answer: YES, 100% yes!)",
              "Let's see how Git's distributed architecture differs from older centralized tools.",
              None,
              "Many beginners think they cannot commit code unless they have Wi-Fi because they confuse local committing with pushing to GitHub.")

    # SLIDE 7: Centralised vs Distributed Version Control
    s7 = base_slide("Architecture", "Centralized (SVN) vs Distributed (Git)", "Why modern software engineering standardizes on distributed version control")
    if os.path.exists('assets/cvcs_vs_dvcs.png'):
        s7.shapes.add_picture('assets/cvcs_vs_dvcs.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s7, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "The Distributed Advantage", GREEN, CARD, GREEN)
    tb_d = s7.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_d = tb_d.text_frame
    tf_d.word_wrap = True
    d_points = [
        "1. Every Clone is a Full Backup:\nEvery developer has 100% of the repository history on their disk. If the server crashes, any developer's laptop can restore the entire project.",
        "2. Lightning Fast Local Operations:\nViewing logs, diffing files, creating branches, and committing take milliseconds because no network round-trips occur.",
        "3. True Offline Capability:\nYou can develop, branch, commit, and inspect history while on an airplane without Wi-Fi."
    ]
    for i, pnt in enumerate(d_points):
        p = tf_d.paragraphs[0] if i == 0 else tf_d.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s7,
              "Contrast Centralized VCS (Subversion, CVS, Perforce) with Distributed VCS (Git, Mercurial). Point out the single point of failure in centralized systems.",
              "Centralized VCS is like an old library where only the head librarian has the card catalog, and you must wait in line for every single book. Distributed Git is like every reader instantly receiving their own complete copy of the entire library.",
              "If GitHub were to go offline for 3 hours, can your team continue coding and committing? (Yes!)",
              "Now let's examine the three core zones inside Git that every developer must understand.",
              None,
              "People sometimes think 'distributed' means complex peer-to-peer networking setup. In practice, teams still use a central GitHub hub, but every local repository is a fully functional peer.")

    # SLIDE 8: The Three States of Git
    s8 = base_slide("Core Workflow", "The Three States of Git: Working Tree, Staging, Repository", "The mental framework that explains every local Git command")
    if os.path.exists('assets/git_three_stages.png'):
        s8.shapes.add_picture('assets/git_three_stages.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s8, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "Why The Staging Area Exists", BLUE, CARD, BLUE)
    tb_st = s8.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_st = tb_st.text_frame
    tf_st.word_wrap = True
    st_points = [
        "• Working Directory: Your active workspace on disk. Files you edit in VS Code.",
        "• Staging Area (Index): The curation zone. Allows you to choose EXACTLY which lines and files belong in the next commit.",
        "• Local Repository (.git): The permanent database holding all completed snapshots.",
        "• Key Takeaway: You don't have to commit everything you touched. Staging gives you precise control over your history."
    ]
    for i, pnt in enumerate(st_points):
        p = tf_st.paragraphs[0] if i == 0 else tf_st.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s8,
              "This is the most important concept in beginner Git. Spend quality time here. Explain the difference between working files on disk, the index preparation area, and the permanent database in .git.",
              "Think of staging like packing a box to ship. Your working directory is your room with items strewn about. Staging is carefully placing three specific items into the box and checking them. Committing is sealing the box, stamping the tracking label, and placing it on the shelf.",
              "Why wouldn't we want a command that just commits every changed file automatically without staging? (Answer: Because you might have temporary debug logs or unfinished files you don't want in that commit!)",
              "Let's move into Section B and get our hands dirty with setup and local commands.",
              None,
              "Beginners often ask 'Why do I have to add and then commit? Why not just one command?' Explain that atomic staging creates readable, bisectable commit history.")

    # =========================================================================
    # SECTION B: Setup & Local Git Workflow (Slides 9 to 22)
    # =========================================================================

    # SLIDE 9: What You Need
    s9 = base_slide("Module 1 • Setup", "Prerequisites: What You Need to Get Started", "Setting up your local developer environment across Windows, macOS, and Linux")
    prereqs = [
        ("Git CLI Installed", "• Windows: git-scm.com or winget install Git.Git\n• macOS: brew install git or xcode-select --install\n• Linux: sudo apt install git", BLUE),
        ("Modern Terminal Shell", "• Windows: Windows Terminal with PowerShell / Git Bash\n• macOS: Terminal.app or iTerm2 (Zsh)\n• Linux: Default terminal (Bash / Zsh)", PURPLE),
        ("Code Editor & Accounts", "• Visual Studio Code (code.visualstudio.com)\n• Free GitHub Account (github.com/signup)\n• Consistent sample project: team-task-board", GREEN),
    ]
    for i, (pt, pd, pc) in enumerate(prereqs):
        cx = Inches(0.8 + i*3.9)
        add_card_box(s9, cx, Inches(2.0), Inches(3.6), Inches(4.8), pt, pc, CARD, pc)
        tb = s9.shapes.add_textbox(cx + Inches(0.25), Inches(2.7), Inches(3.1), Inches(3.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = pd
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.35

    add_notes(s9,
              "Walk through the setup requirements. Highlight that Git runs identically across all major operating systems.",
              "Your terminal and editor are like your carpenter's workbench and chisel; Git is your precision measuring tape.",
              "Does everyone in the room have a terminal open and a text editor ready?",
              "Let's review the fundamental terminal navigation commands you will need today.",
              None,
              "Some Windows users accidentally install Git without Git Bash or Windows Terminal, leading to confusing cmd.exe quirks. We will highlight the cross-platform command equivalents.")

    # SLIDE 10: Terminal Survival Kit
    s10 = base_slide("Terminal Basics", "Terminal Survival Kit: Essential Navigation Commands", "Everything you need to navigate folders from the command line")
    # Table of commands
    add_card_box(s10, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "Cross-Platform Navigation Matrix", BLUE, CARD, BLUE)
    nav_lines = [
        ("Action", "macOS / Linux / Git Bash", "Windows Command Prompt", "PowerShell"),
        ("Print Working Directory", "pwd", "cd", "pwd  or  Get-Location"),
        ("List Files & Details", "ls -la", "dir", "ls  or  dir"),
        ("Change Directory", "cd <folder_name>", "cd <folder_name>", "cd <folder_name>"),
        ("Go Up One Level", "cd ..", "cd ..", "cd .."),
        ("Create Directory", "mkdir <name>", "mkdir <name>", "mkdir <name>"),
        ("Clear Terminal Screen", "clear  (or Ctrl+L)", "cls", "clear  or  cls"),
    ]
    # We can create a formatted layout
    tb_nav = s10.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_nav = tb_nav.text_frame
    tf_nav.word_wrap = True
    for i, row in enumerate(nav_lines):
        p = tf_nav.paragraphs[0] if i == 0 else tf_nav.add_paragraph()
        if i == 0:
            p.text = f"{row[0]:<25} | {row[1]:<28} | {row[2]:<25} | {row[3]}"
            p.font.name = FONT_C
            p.font.size = Pt(11)
            p.font.bold = True
            p.font.color.rgb = YELLOW
            p.space_after = Pt(8)
        else:
            p.text = f"{row[0]:<25} | {row[1]:<28} | {row[2]:<25} | {row[3]}"
            p.font.name = FONT_C
            p.font.size = Pt(10)
            p.font.color.rgb = TEXT
            p.space_after = Pt(6)

    add_notes(s10,
              "Demystify the terminal for complete beginners. Explain current directory navigation, moving up with 'cd ..', and using Tab for auto-completion.",
              "Think of the terminal like telling an assistant where to walk in a house: 'cd ..' is stepping out of a room into the hallway.",
              "What is the single most useful key in the terminal? (Answer: Tab key for auto-completion!)",
              "Now let's check that Git is properly installed and recognized on your system.",
              None,
              "Beginners often panic when they get lost in folders. Teach them that 'pwd' is their GPS compass.")

    # SLIDE 11: Verify Git Installation
    s11 = base_slide("Verification", "Verify Your Git Installation", "Confirming Git is registered in your system PATH")
    add_terminal(s11, Inches(0.8), Inches(2.0), Inches(6.0), Inches(4.8), [
        ("# Run the version check flag", MUTED, False),
        ("$ git --version", TEXT, True),
        ("git version 2.44.0.windows.1", GREEN, False),
        ("", TEXT, False),
        ("# Check Git executable location", MUTED, False),
        ("$ which git", TEXT, True),
        ("/usr/bin/git", TEXT, False),
    ], "bash - terminal check")
    add_card_box(s11, Inches(7.1), Inches(2.0), Inches(5.4), Inches(4.8), "What This Confirms", GREEN, CARD, GREEN)
    tb_v = s11.shapes.add_textbox(Inches(7.4), Inches(2.7), Inches(4.8), Inches(3.8))
    tf_v = tb_v.text_frame
    tf_v.word_wrap = True
    v_points = [
        "• Git binary is installed and executable.",
        "• PATH environment variable correctly points to the Git directory.",
        "• Minimum recommended version for modern commands (such as `git switch` and `git restore`) is Git 2.23+.",
        "• If you see 'command not found': restart your terminal, or verify your PATH configuration in system settings."
    ]
    for i, pnt in enumerate(v_points):
        p = tf_v.paragraphs[0] if i == 0 else tf_v.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s11,
              "Explain what the version string output indicates. Make sure every participant sees a valid Git version before proceeding.",
              "Running git --version is like turning the ignition key in a car to verify the battery and engine start up.",
              "Did anyone get an error saying 'git: command not found'? (If so, assist with PATH or terminal restart).",
              "Now we configure your developer identity.",
              None,
              "Users sometimes think reinstalling Git is necessary if the command isn't found immediately; usually closing and reopening the terminal window is all that's required.")

    # SLIDE 12: Configure Git Identity
    s12 = base_slide("Identity & Config", "Configure Git Identity and Global Preferences", "Setting your author metadata and privacy considerations")
    add_terminal(s12, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# Set your author display name", MUTED, False),
        ('$ git config --global user.name "Developer"', TEXT, True),
        ("", TEXT, False),
        ("# Set your commit email address", MUTED, False),
        ('$ git config --global user.email "dev@example.com"', TEXT, True),
        ("", TEXT, False),
        ("# Set modern default branch name to 'main'", MUTED, False),
        ('$ git config --global init.defaultBranch main', TEXT, True),
        ("", TEXT, False),
        ("# Line-ending normalization (true on Win, input on Mac/Linux)", MUTED, False),
        ('$ git config --global core.autocrlf true', TEXT, True),
        ("", TEXT, False),
        ("# List all configured global settings", MUTED, False),
        ('$ git config --global --list', TEXT, True),
        ("user.name=Developer", GREEN, False),
        ("user.email=dev@example.com", GREEN, False),
    ], "bash - git configuration")
    add_card_box(s12, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "Privacy & Best Practice Alert", YELLOW, CARD, YELLOW)
    tb_c = s12.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_c = tb_c.text_frame
    tf_c.word_wrap = True
    c_points = [
        "• Commit Metadata is Public: The email you configure here is permanently written into every commit you make.",
        "• Privacy Protection: If you do not want your personal email address visible on public GitHub repositories, use GitHub's private noreply email (`ID+username@users.noreply.github.com`).",
        "• Not an Account Password: `git config` sets attribution labels, not authentication credentials!"
    ]
    for i, pnt in enumerate(c_points):
        p = tf_c.paragraphs[0] if i == 0 else tf_c.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s12,
              "Explain what user.name and user.email do. Emphasize that this is metadata embedded in commit logs, not a password login to GitHub.",
              "Think of git config like engraving your name and signature on a wooden craft you've built.",
              "Why shouldn't you use your private university or work email for personal open-source projects? (Answer: Because commit history is public and forever!)",
              "Let's create our sample project folder.",
              None,
              "A frequent mistake is thinking running git config user.name logs you into your GitHub account. It does not touch the network or verify credentials.")

    # SLIDE 13: Create Your First Project
    s13 = base_slide("Local Project", "Create Your Project Directory: team-task-board", "Setting up our fictional sample project for the masterclass")
    add_terminal(s13, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# 1. Create a clean project folder", MUTED, False),
        ("$ mkdir team-task-board", TEXT, True),
        ("", TEXT, False),
        ("# 2. Navigate into the new directory", MUTED, False),
        ("$ cd team-task-board", TEXT, True),
        ("", TEXT, False),
        ("# 3. Verify current working location", MUTED, False),
        ("$ pwd", TEXT, True),
        ("/home/developer/team-task-board", GREEN, False),
        ("", TEXT, False),
        ("# 4. Create initial README.md file", MUTED, False),
        ('$ echo "# Team Task Board" > README.md', TEXT, True),
        ("", TEXT, False),
        ("# 5. View file content", MUTED, False),
        ("$ cat README.md", TEXT, True),
        ("# Team Task Board", TEXT, False),
    ], "bash - project creation")
    add_card_box(s13, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "Project Context: team-task-board", BLUE, CARD, BLUE)
    tb_ctx = s13.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_ctx = tb_ctx.text_frame
    tf_ctx.word_wrap = True
    ctx_points = [
        "• Consistent Fictional Project: Throughout this masterclass, we will build and manage 'team-task-board'—a collaborative kanban board.",
        "• Realistic Evolution: We will add components, configure build workflows, simulate branch merges, and resolve real-world conflicts.",
        "• At this moment, this folder is just a regular directory on your computer. Git does NOT know about it yet!"
    ]
    for i, pnt in enumerate(ctx_points):
        p = tf_ctx.paragraphs[0] if i == 0 else tf_ctx.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s13,
              "Guide participants through creating the project folder and adding an initial README.md file. Point out that right now, this is just an ordinary OS folder.",
              "Creating a folder is like setting up a cardboard box in your office. It's just a container until you install the tracking barcode system.",
              "Can Git track changes in this folder right now? (Answer: No, because we haven't initialized it yet!)",
              "Let's initialize Git and see what happens behind the scenes.",
              None,
              "Beginners sometimes initialize Git in their root user directory or Desktop folder by mistake. Always emphasize checking 'pwd' first!")

    # SLIDE 14: Initialise a Repository (git init)
    s14 = base_slide("Repository Init", "Initialize a Repository: git init", "Breathing version control intelligence into your project folder")
    add_terminal(s14, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# Initialize a new Git repository", MUTED, False),
        ("$ git init", TEXT, True),
        ("Initialized empty Git repository in /home/developer/team-task-board/.git/", GREEN, False),
        ("", TEXT, False),
        ("# Inspect hidden files (notice the .git directory)", MUTED, False),
        ("$ ls -la", TEXT, True),
        ("drwxr-xr-x  .git", BLUE, True),
        ("-rw-r--r--  README.md", TEXT, False),
        ("", TEXT, False),
        ("# What lives inside .git/ ?", MUTED, False),
        ("$ ls .git", TEXT, True),
        ("HEAD  config  description  hooks  info  objects  refs", MUTED, False),
    ], "bash - git init")
    add_card_box(s14, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "Inside The Secret .git Directory", RED, CARD, RED)
    tb_gi = s14.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_gi = tb_gi.text_frame
    tf_gi.word_wrap = True
    gi_points = [
        "• The Whole Database Lives Here: All your commits, branches, tags, and configuration are inside `.git/`.",
        "• Golden Rule: NEVER manually edit, rename, or delete files inside `.git/` unless you are a Git internals engineer!",
        "• Portable & Self-Contained: If you copy the project folder, the entire history travels with it because `.git/` is self-contained.",
        "• If you delete `.git/`, you permanently delete the entire history of the project!"
    ]
    for i, pnt in enumerate(gi_points):
        p = tf_gi.paragraphs[0] if i == 0 else tf_gi.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s14,
              "Demonstrate git init. Explain that this single command creates the hidden .git directory which holds the object database, refs, and HEAD.",
              "Running git init is like installing a security camera and black box flight recorder into your room.",
              "What happens if you accidentally delete the .git folder? (Answer: Your current files stay on disk, but your entire version history is wiped out!)",
              "Now let's check our compass: git status.",
              None,
              "Students sometimes try to commit .git to another git repo or nest repos accidentally. Teach them to look for the .git directory.")

    # SLIDE 15: Check Status (Interaction #3)
    s15 = base_slide("Inspection", "Check Repository Status: git status", "Audience interaction #3 • Reading your developer compass")
    add_terminal(s15, Inches(0.8), Inches(2.0), Inches(6.0), Inches(4.8), [
        ("$ git status", TEXT, True),
        ("On branch main", TEXT, False),
        ("", TEXT, False),
        ("No commits yet", MUTED, False),
        ("", TEXT, False),
        ("Untracked files:", RED, True),
        ('  (use "git add <file>..." to include in what will be committed)', MUTED, False),
        ("        README.md", RED, False),
        ("", TEXT, False),
        ("nothing added to commit but untracked files present", MUTED, False),
    ], "bash - git status")
    add_card_box(s15, Inches(7.1), Inches(2.0), Inches(5.4), Inches(4.8), "Interactive Checkpoint: What Does Untracked Mean?", YELLOW, CARD, YELLOW)
    tb_stat = s15.shapes.add_textbox(Inches(7.4), Inches(2.7), Inches(4.8), Inches(3.8))
    tf_stat = tb_stat.text_frame
    tf_stat.word_wrap = True
    stat_points = [
        "1. Active Branch: Git tells us we are currently on branch 'main'.",
        "2. No Commits: This repository has no snapshots in its history yet.",
        "3. Untracked in Red: README.md exists on disk in your working tree, but Git has never recorded it in a snapshot.",
        "4. Helpful Hints: Notice Git explicitly tells you the next command to run: `git add <file>...`!",
        "Rule of Thumb: Run `git status` before and after every single action!"
    ]
    for i, pnt in enumerate(stat_points):
        p = tf_stat.paragraphs[0] if i == 0 else tf_stat.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s15,
              "Teach students to treat git status as their compass. Emphasize that Git's CLI output is exceptionally friendly and literally tells you what to do next.",
              "Git status is like glancing down at your car's dashboard: speedometer, fuel gauge, and engine warnings all in one view.",
              "Look at the red README.md. If we closed our laptop right now, is this file saved in Git? (No, it's only on disk!)",
              "Now let's stage this file using git add.",
              None,
              "Beginners often fear seeing red text in git status. Red doesn't mean an error occurred—it just means there are unstaged changes.")

    # SLIDE 16: Stage a Change (Interaction #4)
    s16 = base_slide("Staging Index", "Stage a Change: git add", "Audience interaction #4 • Curating the snapshot")
    add_terminal(s16, Inches(0.8), Inches(2.0), Inches(6.0), Inches(4.8), [
        ("# Stage specific file to the index", MUTED, False),
        ("$ git add README.md", TEXT, True),
        ("", TEXT, False),
        ("# Re-check status: notice color changed to GREEN!", MUTED, False),
        ("$ git status", TEXT, True),
        ("On branch main", TEXT, False),
        ("No commits yet", MUTED, False),
        ("", TEXT, False),
        ("Changes to be committed:", GREEN, True),
        ('  (use "git rm --cached <file>..." to unstage)', MUTED, False),
        ("        new file:   README.md", GREEN, False),
    ], "bash - git add")
    add_card_box(s16, Inches(7.1), Inches(2.0), Inches(5.4), Inches(4.8), "Staging Variations & Best Practice", BLUE, CARD, BLUE)
    tb_add = s16.shapes.add_textbox(Inches(7.4), Inches(2.7), Inches(4.8), Inches(3.8))
    tf_add = tb_add.text_frame
    tf_add.word_wrap = True
    add_points = [
        "• `git add README.md`: Stages this specific file.",
        "• `git add src/`: Stages all changes inside the src directory.",
        "• `git add .`: Stages all changes in the current directory and subdirectories.",
        "Audience Question: If you edited 5 files (3 features, 1 bugfix, 1 scratch note), should you run `git add .`? Why not?",
        "Answer: NO! Stage the bugfix alone for an atomic commit, then stage the features separately. Never commit random scratch notes!"
    ]
    for i, pnt in enumerate(add_points):
        p = tf_add.paragraphs[0] if i == 0 else tf_add.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if "Audience Question" in pnt else TEXT
        p.space_after = Pt(10)

    add_notes(s16,
              "Explain staging as an intentional curation step. Point out that green in git status signifies changes ready to be committed.",
              "Think of staging like a photographer posing a group of people before snapping the camera shutter. You decide who steps into the frame before taking the picture.",
              "If you stage a file and then make another edit in VS Code, what will git status show? (Answer: The file will appear in BOTH staged and unstaged lists!)",
              "Now let's snap the shutter and record the commit.",
              None,
              "Students frequently assume git add commits the file. Reinforce that git add only prepares the staging area.")

    # SLIDE 17: Commit a Change
    s17 = base_slide("Snapshots", "Record a Permanent Snapshot: git commit", "Sealing the package with an atomic commit message")
    add_terminal(s17, Inches(0.8), Inches(2.0), Inches(6.0), Inches(4.8), [
        ("# Commit staged changes with descriptive message", MUTED, False),
        ('$ git commit -m "docs: initialize team-task-board with README"', TEXT, True),
        ("", TEXT, False),
        ("[main (root-commit) 4a1b2c3] docs: initialize team-task-board with README", GREEN, False),
        (" 1 file changed, 1 insertion(+)", TEXT, False),
        (" create mode 100644 README.md", TEXT, False),
        ("", TEXT, False),
        ("# Re-check status: clean working tree!", MUTED, False),
        ("$ git status", TEXT, True),
        ("On branch main", TEXT, False),
        ("nothing to commit, working tree clean", GREEN, True),
    ], "bash - git commit")
    add_card_box(s17, Inches(7.1), Inches(2.0), Inches(5.4), Inches(4.8), "Anatomy of an Atomic Commit", PURPLE, CARD, PURPLE)
    tb_com = s17.shapes.add_textbox(Inches(7.4), Inches(2.7), Inches(4.8), Inches(3.8))
    tf_com = tb_com.text_frame
    tf_com.word_wrap = True
    com_points = [
        "1. SHA-1 Hash: `4a1b2c3` is the first 7 characters of a 40-character unique cryptographic hash.",
        "2. Conventional Commit Prefix: Using `docs:`, `feat:`, `fix:`, `refactor:`, `chore:` keeps history readable.",
        "3. Imperative Mood: Write 'add feature', NOT 'added feature' or 'adds feature'. Follow Git's own convention.",
        "4. Clean Working Tree: Everything in your directory matches the repository database perfectly!"
    ]
    for i, pnt in enumerate(com_points):
        p = tf_com.paragraphs[0] if i == 0 else tf_com.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s17,
              "Demonstrate git commit -m. Explain why commit messages matter for future debugging and teamwork.",
              "A commit message is like the subject line of an email to your future self when debugging a production outage at 2:00 AM.",
              "What makes a bad commit message? (Examples: 'stuff', 'fixed it', 'asdfghjkl', 'final working code').",
              "Let's see the complete local developer loop in action with our first live demonstration.",
              None,
              "Beginners often forget the -m flag and get trapped in Vim. Remind them how to exit Vim (:wq) or configure an editor like VS Code.")

    # SLIDE 18: The Full Local Cycle (Live Demo #1 Cue)
    s18 = base_slide("Daily Cycle", "The Full Local Development Cycle", "Edit → Status → Add → Commit → Repeat • LIVE DEMO #1")
    # Diagram on Left
    add_card_box(s18, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "The 4-Step Local Cadence", BLUE, CARD, BLUE)
    tb_cyc = s18.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_cyc = tb_cyc.text_frame
    tf_cyc.word_wrap = True
    cyc_steps = [
        "1. EDIT: Write code, modify files, create assets in your editor.",
        "2. STATUS: Run `git status` to inspect modified and untracked files.",
        "3. STAGE: Run `git add <files>` to curate your next logical snapshot.",
        "4. COMMIT: Run `git commit -m \"...\"` to record the snapshot permanently.",
        "5. REPEAT: Small, frequent commits are vastly easier to review and debug than massive weekly dumps!"
    ]
    for i, pnt in enumerate(cyc_steps):
        p = tf_cyc.paragraphs[0] if i == 0 else tf_cyc.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    # Live Demo Cue Box on Right
    add_card_box(s18, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "LIVE DEMONSTRATION #1", GREEN, CARD, GREEN)
    tb_cue1 = s18.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_cue1 = tb_cue1.text_frame
    tf_cue1.word_wrap = True
    cue1_steps = [
        "PRESENTER LIVE DEMO CHECKLIST:",
        "✓ Open terminal in clean directory",
        "✓ Run `git init` and inspect `.git`",
        "✓ Create `README.md` and check `git status`",
        "✓ Stage with `git add README.md`",
        "✓ Commit with `git commit -m \"docs: initialize\"`",
        "✓ Inspect log with `git log --oneline`",
        "✓ Edit file and show `git diff`",
        "(Reference: DEMO_COMMANDS.md -> Demo 1)"
    ]
    for i, pnt in enumerate(cue1_steps):
        p = tf_cue1.paragraphs[0] if i == 0 else tf_cue1.add_paragraph()
        p.text = pnt
        p.font.name = FONT_C if "git" in pnt or "✓" in pnt else FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if i == 0 else TEXT
        p.font.bold = (i == 0)
        p.space_after = Pt(6)

    add_notes(s18,
              "Execute Live Demo #1 right now! Switch to the enlarged terminal and execute the sequence from DEMO_COMMANDS.md Demo 1.",
              "This cycle is the muscle memory of software development: edit, check, stage, commit.",
              "Notice how quickly Git performs these actions locally—zero network latency.",
              "Now let's explore how to inspect and search past history.",
              "SWITCH TO TERMINAL FOR DEMO 1: Initialize, add, commit, inspect log.",
              "Don't worry about memorizing flags right now; the core pattern is always the same.")

    # SLIDE 19: Inspect History (git log)
    s19 = base_slide("History", "Inspect Repository History: git log", "Reading the timeline of your project")
    add_terminal(s19, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# Detailed full commit log", MUTED, False),
        ("$ git log", TEXT, True),
        ("commit 4a1b2c3d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b", YELLOW, False),
        ("Author: Developer <dev@example.com>", TEXT, False),
        ("Date:   Fri Nov 20 22:30:00 2026 +0530", MUTED, False),
        ("", TEXT, False),
        ("    docs: initialize team-task-board with README", TEXT, True),
        ("", TEXT, False),
        ("# Compact single-line summary", MUTED, False),
        ("$ git log --oneline", TEXT, True),
        ("4a1b2c3 (HEAD -> main) docs: initialize team-task-board with README", GREEN, False),
        ("", TEXT, False),
        ("# Visual ASCII graph with branch lines", MUTED, False),
        ("$ git log --oneline --graph --decorate --all", TEXT, True),
        ("* 4a1b2c3 (HEAD -> main) docs: initialize team-task-board with README", BLUE, False),
    ], "bash - git log")
    add_card_box(s19, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "Deconstructing the Log", PURPLE, CARD, PURPLE)
    tb_log = s19.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_log = tb_log.text_frame
    tf_log.word_wrap = True
    log_points = [
        "• HEAD Pointer: `HEAD` is a special pointer indicating where you currently are in the history graph.",
        "• Branch Label: `-> main` shows that the `main` branch pointer is currently pointing at commit `4a1b2c3`.",
        "• Chronology: Git logs are displayed in reverse chronological order (newest commit on top).",
        "• Exiting `git log`: Git uses a pager (less). Press `q` to quit and return to the terminal prompt!"
    ]
    for i, pnt in enumerate(log_points):
        p = tf_log.paragraphs[0] if i == 0 else tf_log.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if "Press `q`" in pnt else TEXT
        p.space_after = Pt(12)

    add_notes(s19,
              "Explain how to read commit logs. Be sure to tell students how to exit the pager (press 'q')—this is a classic beginner panic moment!",
              "Git log is your project's captain's logbook or medical chart.",
              "If a terminal seems frozen after running git log, what key do you press? (Answer: 'q' for quit!)",
              "Now let's see how to view exact line-by-line differences before committing.",
              None,
              "Students frequently think their terminal crashed when git log opens in a pager. Teach the 'q' key command early.")

    # SLIDE 20: See What Changed (git diff)
    s20 = base_slide("Differences", "See Exactly What Changed: git diff", "Line-by-line inspection of modifications")
    add_terminal(s20, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("$ git diff", TEXT, True),
        ("diff --git a/README.md b/README.md", MUTED, False),
        ("index 1234567..89abcdef 100644", MUTED, False),
        ("--- a/README.md", RED, False),
        ("+++ b/README.md", GREEN, False),
        ("@@ -1,2 +1,5 @@", BLUE, False),
        (" # Team Task Board", TEXT, False),
        (" A collaborative kanban board for developer teams.", TEXT, False),
        ("+", GREEN, False),
        ("+## Key Features", GREEN, True),
        ("+- Real-time task syncing", GREEN, True),
        ("+- Automated status workflow", GREEN, True),
    ], "bash - git diff")
    add_card_box(s20, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "Diff Inspection Commands", BLUE, CARD, BLUE)
    tb_diff = s20.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_diff = tb_diff.text_frame
    tf_diff.word_wrap = True
    diff_points = [
        "• `git diff`: Compares your Working Directory against the Staging Area (shows what is modified but NOT yet staged).",
        "• `git diff --staged`: Compares your Staging Area against your last commit (shows what WILL be committed).",
        "• Green `+` lines: Newly added lines.",
        "• Red `-` lines: Deleted or replaced lines.",
        "Best Practice: Always run `git diff` before running `git add` to review your own code!"
    ]
    for i, pnt in enumerate(diff_points):
        p = tf_diff.paragraphs[0] if i == 0 else tf_diff.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s20,
              "Explain how git diff works. Distinguish unstaged differences (git diff) from staged differences (git diff --staged).",
              "Git diff is like comparing two transparent overhead slides to spot every tiny discrepancy between two drafts.",
              "If you staged a file with git add, why does running git diff show nothing? (Answer: Because git diff only checks unstaged changes! You need git diff --staged).",
              "Let's review the essential local commands in a quick-reference matrix.",
              None,
              "People often forget to check git diff --staged and commit unintended changes. Make diff-checking a pre-commit habit.")

    # SLIDE 21: Essential Command Map
    s21 = base_slide("Reference", "Essential Local Git Command Map", "Your quick reference matrix for daily local development")
    add_card_box(s21, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "Daily Command Reference", BLUE, CARD, BLUE)
    cmd_table = [
        ("Command", "Primary Action", "When to Execute"),
        ("git init", "Initializes a new Git repository in current folder", "Once at project creation"),
        ("git status", "Shows working tree & staging state (clean, modified, staged)", "Constantly between edits"),
        ("git add <path>", "Moves modified or new files to the staging index", "When changes are ready for snapshot"),
        ("git commit -m \"...\"", "Records staged changes permanently into repo history", "When an atomic task is complete"),
        ("git log --oneline", "Displays compact single-line commit history", "To review recent milestones"),
        ("git diff", "Shows line-by-line differences in unstaged files", "Before staging code"),
        ("git diff --staged", "Shows line-by-line differences in staged files", "Before committing snapshot"),
        ("git restore <file>", "Discards unstaged changes in working tree", "When an experimental edit fails"),
    ]
    tb_tab = s21.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_tab = tb_tab.text_frame
    tf_tab.word_wrap = True
    for i, row in enumerate(cmd_table):
        p = tf_tab.paragraphs[0] if i == 0 else tf_tab.add_paragraph()
        if i == 0:
            p.text = f"{row[0]:<24} | {row[1]:<56} | {row[2]}"
            p.font.name = FONT_C
            p.font.size = Pt(10.5)
            p.font.bold = True
            p.font.color.rgb = YELLOW
            p.space_after = Pt(6)
        else:
            p.text = f"{row[0]:<24} | {row[1]:<56} | {row[2]}"
            p.font.name = FONT_C
            p.font.size = Pt(9.5)
            p.font.color.rgb = TEXT
            p.space_after = Pt(4)

    add_notes(s21,
              "Provide a consolidated summary of the local commands learned so far. Encourage students to bookmark this slide.",
              "This table is your developer tool belt. You will use these 8 commands thousands of times throughout your engineering career.",
              "Notice how each command maps to a specific stage in the 3-state architecture.",
              "Now, what happens when you make a mistake? Let's learn how to undo changes safely.",
              None,
              "Students often try to memorize flags. Teach them to understand the core verbs: init, status, add, commit, log, diff.")

    # SLIDE 22: Undo Carefully (Safety First)
    s22 = base_slide("Safe Recovery", "Undoing Changes Carefully: Safe vs Dangerous Commands", "How to undo mistakes without accidentally destroying your work")
    add_card_box(s22, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), "Safe Recovery Tools (Use Freely)", GREEN, CARD, GREEN)
    tb_safe = s22.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_safe = tb_safe.text_frame
    tf_safe.word_wrap = True
    safe_cmds = [
        "• `git restore <file>`:\nDiscards unstaged edits in your working directory. Reverts file back to last committed state.",
        "• `git restore --staged <file>`:\nUnstages a file from the index. Your working code is 100% PRESERVED in your editor!",
        "• `git revert <commit-hash>`:\nCreates a brand-new commit that inverts the changes of an earlier commit. Safe for public history!"
    ]
    for i, pnt in enumerate(safe_cmds):
        p = tf_safe.paragraphs[0] if i == 0 else tf_safe.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_card_box(s22, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "High-Risk Commands (Caution!)", RED, CARD, RED)
    tb_risk = s22.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_risk = tb_risk.text_frame
    tf_risk.word_wrap = True
    risk_cmds = [
        "• `git reset --hard <commit>`:\nWARNING: Moves your branch pointer and PERMANENTLY DESTROYS uncommitted working tree changes. There is no undo for uncommitted work!",
        "• `git clean -fd`:\nForcefully deletes all untracked files and folders from disk.",
        "• Core Golden Rule: Never copy-paste `git reset --hard` from Stack Overflow without understanding what will be discarded!"
    ]
    for i, pnt in enumerate(risk_cmds):
        p = tf_risk.paragraphs[0] if i == 0 else tf_risk.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s22,
              "Teach safe undo mechanisms first. Modern Git (2.23+) introduced 'git restore' specifically to replace the confusing overload of 'git checkout'. Warn students about the dangers of 'git reset --hard'.",
              "Git restore is like an eraser on a pencil; git reset --hard is like throwing the notebook into a shredder.",
              "If you haven't committed a file yet and you delete it with git reset --hard, can Git restore it? (NO, because Git never took a snapshot of it!)",
              "Now that we master local Git, let's step onto the global stage: Section C, GitHub and Remote Repositories.",
              None,
              "Many online tutorials still teach 'git checkout -- <file>' for undoing. Point out that 'git restore' is the modern official command designed to avoid accidental branch switching.")

    # =========================================================================
    # SECTION C: GitHub and Remote Repositories (Slides 23 to 31)
    # =========================================================================

    # SLIDE 23: What is GitHub?
    s23 = base_slide("Module 2 • Remote Git", "What is GitHub? (The Collaboration Platform)", "Connecting your local repository to the global developer cloud")
    if os.path.exists('assets/github_repo_mockup.png'):
        s23.shapes.add_picture('assets/github_repo_mockup.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s23, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "The Developer Collaboration Hub", PURPLE, CARD, PURPLE)
    tb_ghc = s23.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_ghc = tb_ghc.text_frame
    tf_ghc.word_wrap = True
    ghc_points = [
        "• Over 100 million developers worldwide.",
        "• Remote Hosting: Back up your code securely in the cloud.",
        "• Team Collaboration: Multiple developers work on branches and review code via Pull Requests.",
        "• Project Tracking: Integrated Issues, Kanban Boards, and Discussions.",
        "• Automated CI/CD: Run test suites and deployments automatically with GitHub Actions."
    ]
    for i, pnt in enumerate(ghc_points):
        p = tf_ghc.paragraphs[0] if i == 0 else tf_ghc.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s23,
              "Transition to GitHub. Explain that GitHub hosts our remote repository and provides social coding and governance features.",
              "If local Git is your personal notebook in your backpack, GitHub is the shared public library where you and your team publish and review books.",
              "How many of you already have a GitHub account?",
              "Let's look at the anatomy of a GitHub repository page.",
              None,
              "Some assume GitHub is only for open-source code. Millions of private companies host proprietary codebases on private GitHub repositories.")

    # SLIDE 24: Anatomy of a Repository
    s24 = base_slide("Repository Anatomy", "Anatomy of a GitHub Repository", "Deconstructing the interface elements you interact with daily")
    features = [
        ("1. Header & Navigation", "Repository owner/name, Public/Private badge, Stars, Forks, and the main tabs: Code, Issues, Pull Requests, Actions, Projects, Security, Settings.", BLUE),
        ("2. Branch Selector & Tree", "Switch between branches (`main`, `feature/...`), browse folders and files, view the latest commit message, author, and commit hash.", PURPLE),
        ("3. Formatted README", "The front door of your project. Markdown rendered beautifully right on the front page to guide visitors and developers.", GREEN),
    ]
    for i, (ft, fd, fc) in enumerate(features):
        cx = Inches(0.8 + i*3.9)
        add_card_box(s24, cx, Inches(2.0), Inches(3.6), Inches(4.8), ft, fc, CARD, fc)
        tb = s24.shapes.add_textbox(cx + Inches(0.25), Inches(2.7), Inches(3.1), Inches(3.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = fd
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.35

    add_notes(s24,
              "Walk through the GitHub repository page layout. Point out how the Code tab displays the files of whichever branch is currently selected in the branch dropdown.",
              "The GitHub repo page is like a store front window: the README is the billboard, the file tree is the product shelf, and the tabs are the customer service desks.",
              "Where do you think you click to see the history of past commits on GitHub? (Answer: The commit counter link right above the file list!)",
              "Let's explore the critical difference between Public and Private repositories.",
              None,
              "Beginners sometimes think changing branches in the GitHub UI changes their local branch. Reinforce that the web UI is independent of their laptop's working tree.")

    # SLIDE 25: Public vs Private Repositories (Interaction #9)
    s25 = base_slide("Visibility & Security", "Public vs Private Repositories: The Security Myth", "Audience interaction #9 • Visibility is NOT a security guarantee")
    add_card_box(s25, Inches(0.8), Inches(2.0), Inches(5.6), Inches(4.8), "Public Repositories", BLUE, CARD, BLUE)
    tb_pub = s25.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_pub = tb_pub.text_frame
    tf_pub.word_wrap = True
    pub_points = [
        "• Visible to everyone on the internet.",
        "• Anyone can clone, inspect history, and fork the repository.",
        "• Great for open source, portfolios, developer club showcases.",
        "• Indexed by search engines and code scanning engines."
    ]
    for i, pnt in enumerate(pub_points):
        p = tf_pub.paragraphs[0] if i == 0 else tf_pub.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_card_box(s25, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "Private Repositories & THE GOLDEN RULE", RED, CARD, RED)
    tb_priv = s25.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_priv = tb_priv.text_frame
    tf_priv.word_wrap = True
    priv_points = [
        "• Only authorized collaborators and team members can view.",
        "• CRITICAL SECURITY WARNING: Private does NOT mean safe for passwords, database keys, or API tokens!",
        "• Why? Teammates clone history, private repos can be made public later, and compromised tokens remain in git history.",
        "• RULE: Never commit secrets to ANY repository, public or private!"
    ]
    for i, pnt in enumerate(priv_points):
        p = tf_priv.paragraphs[0] if i == 0 else tf_priv.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if "CRITICAL" in pnt or "RULE" in pnt else TEXT
        p.font.bold = ("CRITICAL" in pnt or "RULE" in pnt)
        p.space_after = Pt(10)

    add_notes(s25,
              "Dispel the dangerous myth that private repositories are safe places to store passwords, API keys, or database credentials.",
              "Storing an API key in a private repo is like writing your credit card PIN on a sticky note on your fridge. Your friends might not steal it, but if you invite a stranger over or move house, it's exposed.",
              "If you make a private repository public tomorrow, what happens to all the commits you made last month? (Answer: ALL past commits and files become instantly visible to the entire world!)",
              "Let's see how to create a repository cleanly on GitHub.",
              None,
              "Students frequently think deleted commits disappear when a repository is made public. Every commit in history is published.")

    # SLIDE 26: Create a Repository on GitHub
    s26 = base_slide("Remote Setup", "Create a New Repository on GitHub", "Step-by-step setup without accidental initialization conflicts")
    add_card_box(s26, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "GitHub Web Form Checklist", BLUE, CARD, BLUE)
    tb_form = s26.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_form = tb_form.text_frame
    tf_form.word_wrap = True
    form_steps = [
        "1. Repository Name: `team-task-board`",
        "2. Description: Short summary of the project.",
        "3. Visibility: Choose Public or Private.",
        "4. CRUCIAL STEP FOR EXISTING LOCAL REPOS:\nLeave 'Add a README file' UNCHECKED!\nLeave 'Add .gitignore' UNCHECKED!\nLeave 'Choose a license' UNCHECKED!",
        "5. Click 'Create repository'."
    ]
    for i, pnt in enumerate(form_steps):
        p = tf_form.paragraphs[0] if i == 0 else tf_form.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = YELLOW if "CRUCIAL" in pnt else TEXT
        p.font.bold = ("CRUCIAL" in pnt)
        p.space_after = Pt(10)

    add_card_box(s26, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "Why Leave Checkboxes Unchecked?", YELLOW, CARD, YELLOW)
    tb_why = s26.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_why = tb_why.text_frame
    tf_why.word_wrap = True
    why_points = [
        "• The #1 Beginner Pitfall:\nIf GitHub creates a README commit, and your laptop ALSO has a local README commit, the two repos have 'unrelated histories'.",
        "• When you try to push, Git rejects the command with `[rejected - non-fast-forward]`!",
        "• By keeping the remote empty, your local commits push cleanly without merge friction."
    ]
    for i, pnt in enumerate(why_points):
        p = tf_why.paragraphs[0] if i == 0 else tf_why.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s26,
              "Explain why creating an empty remote repo is critical when you already have local commits. This avoids the dreaded 'refusing to merge unrelated histories' error.",
              "Trying to push an existing local project into a remote that already has a README is like trying to merge two separate photo albums with different covers.",
              "Has anyone ever gotten the error 'failed to push some refs' on their very first push? This checkbox is why!",
              "Now let's examine the architecture connecting local and remote repositories.",
              None,
              "Beginners instinctively check 'Add README' on GitHub, causing instant push errors. Teach them the empty-remote pattern.")

    # SLIDE 27: Local Repository vs Remote Repository
    s27 = base_slide("Architecture", "Local Repository vs Remote Repository", "Synchronizing two independent Git databases")
    if os.path.exists('assets/git_remote_flow.png'):
        s27.shapes.add_picture('assets/git_remote_flow.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s27, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "Remote Tracking Mechanics", BLUE, CARD, BLUE)
    tb_rm = s27.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_rm = tb_rm.text_frame
    tf_rm.word_wrap = True
    rm_points = [
        "• Remote Name: Conventionally called `origin`.",
        "• Remote-Tracking References: Git maintains local bookmarks like `origin/main` representing where the remote branch was during last contact.",
        "• Autonomous Databases: Your local repo works offline; synchronization happens only when you run explicit network commands (`push`, `pull`, `fetch`)."
    ]
    for i, pnt in enumerate(rm_points):
        p = tf_rm.paragraphs[0] if i == 0 else tf_rm.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s27,
              "Explain how Git tracks remotes using remote-tracking branches like origin/main.",
              "A remote repository is like an offsite company server. Your laptop has its local files; origin is the agreed-upon central synchronization mirror.",
              "Does Git automatically upload your commits in real-time in the background like Google Docs? (Answer: NO! Git only talks to the network when you explicitly execute push or pull).",
              "Let's connect our local project to GitHub right now with Live Demo #2.",
              None,
              "Students often think Git has a background sync daemon. Clarify that Git is strictly on-demand command-line execution.")

    # SLIDE 28: Connect Local Project to GitHub (Live Demo #2 Cue)
    s28 = base_slide("Remote Connection", "Connect Local Project to GitHub", "Linking origin and your first push • LIVE DEMO #2")
    add_terminal(s28, Inches(0.8), Inches(2.0), Inches(6.2), Inches(4.8), [
        ("# 1. Ensure primary branch is named main", MUTED, False),
        ("$ git branch -M main", TEXT, True),
        ("", TEXT, False),
        ("# 2. Add remote origin URL", MUTED, False),
        ("$ git remote add origin https://github.com/DEMO-ORG/team-task-board.git", TEXT, True),
        ("", TEXT, False),
        ("# 3. Verify configured remotes", MUTED, False),
        ("$ git remote -v", TEXT, True),
        ("origin  https://github.com/DEMO-ORG/team-task-board.git (fetch)", MUTED, False),
        ("origin  https://github.com/DEMO-ORG/team-task-board.git (push)", MUTED, False),
        ("", TEXT, False),
        ("# 4. Push local commits and set upstream tracking (-u)", MUTED, False),
        ("$ git push -u origin main", TEXT, True),
        ("Enumerating objects: 3, done.", GREEN, False),
        ("To https://github.com/DEMO-ORG/team-task-board.git", GREEN, False),
        (" * [new branch]      main -> main", GREEN, False),
        ("branch 'main' set up to track 'origin/main'.", GREEN, True),
    ], "bash - connect remote")
    add_card_box(s28, Inches(7.3), Inches(2.0), Inches(5.2), Inches(4.8), "LIVE DEMONSTRATION #2", GREEN, CARD, GREEN)
    tb_cue2 = s28.shapes.add_textbox(Inches(7.55), Inches(2.7), Inches(4.7), Inches(3.8))
    tf_cue2 = tb_cue2.text_frame
    tf_cue2.word_wrap = True
    cue2_steps = [
        "PRESENTER LIVE DEMO CHECKLIST:",
        "✓ Create empty repo on GitHub (`team-task-board`)",
        "✓ Do NOT initialize with README",
        "✓ Copy HTTPS URL",
        "✓ Run `git remote add origin <url>`",
        "✓ Explain the `-u` upstream flag",
        "✓ Push commits with `git push -u origin main`",
        "✓ Refresh GitHub page and show files live!",
        "(Reference: DEMO_COMMANDS.md -> Demo 2)"
    ]
    for i, pnt in enumerate(cue2_steps):
        p = tf_cue2.paragraphs[0] if i == 0 else tf_cue2.add_paragraph()
        p.text = pnt
        p.font.name = FONT_C if "git" in pnt or "✓" in pnt else FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if i == 0 else TEXT
        p.font.bold = (i == 0)
        p.space_after = Pt(6)

    add_notes(s28,
              "Execute Live Demo #2 now! Link the local repository to GitHub and push the main branch. Explain the -u flag setting the default upstream branch.",
              "Setting upstream tracking (-u) is like setting speed-dial for your remote branch so future calls only need 'git push'.",
              "What does the word 'origin' mean? (Answer: It's simply the standard shorthand alias for the primary remote URL).",
              "Now what if you want to join an existing project that's already on GitHub? You use clone.",
              "SWITCH TO TERMINAL & BROWSER FOR DEMO 2: Create remote, link, push, refresh.",
              "Explain Git Credential Manager authentication without exposing tokens.")

    # SLIDE 29: Clone a Repository
    s29 = base_slide("Onboarding", "Clone an Existing Repository: git clone", "Downloading a complete project with full history in one step")
    add_terminal(s29, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# Clone remote repository into new local folder", MUTED, False),
        ("$ git clone https://github.com/DEMO-ORG/team-task-board.git", TEXT, True),
        ("Cloning into 'team-task-board'...", TEXT, False),
        ("remote: Enumerating objects: 12, done.", TEXT, False),
        ("remote: Total 12 (delta 2), reused 10 (delta 1)", TEXT, False),
        ("Receiving objects: 100% (12/12), done.", GREEN, False),
        ("", TEXT, False),
        ("# Navigate into newly created directory", MUTED, False),
        ("$ cd team-task-board", TEXT, True),
        ("", TEXT, False),
        ("# Remote origin is ALREADY configured automatically!", MUTED, False),
        ("$ git remote -v", TEXT, True),
        ("origin  https://github.com/DEMO-ORG/team-task-board.git (fetch)", MUTED, False),
    ], "bash - git clone")
    add_card_box(s29, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "What git clone Automatically Does", BLUE, CARD, BLUE)
    tb_cl = s29.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_cl = tb_cl.text_frame
    tf_cl.word_wrap = True
    cl_points = [
        "1. Creates the target directory on your machine.",
        "2. Initializes a brand-new `.git` repository inside it.",
        "3. Adds the remote URL under the alias `origin`.",
        "4. Downloads ALL commits, branches, and historical snapshots.",
        "5. Checks out the default branch (`main`) into your working directory ready to code!"
    ]
    for i, pnt in enumerate(cl_points):
        p = tf_cl.paragraphs[0] if i == 0 else tf_cl.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s29,
              "Explain git clone. Emphasize that cloning is done ONCE when joining a project; you do NOT clone repeatedly to get updates (you use pull).",
              "Cloning is like moving into a fully furnished apartment on day one. You only sign the lease and move in once; after that, you just check your mailbox (git pull).",
              "If your teammate pushes a new feature tomorrow, do you run git clone again? (Answer: NO! You run git pull).",
              "Let's compare push, pull, and fetch to keep their purposes crystal clear.",
              None,
              "Beginners sometimes clone a new copy of a project every single time they want updates, cluttering their hard drive. Teach pull vs clone.")

    # SLIDE 30: Push, Pull, Fetch (Interaction #5)
    s30 = base_slide("Synchronization", "Push, Pull, and Fetch: The Traffic Rules", "Audience interaction #5 • Mastering remote data direction")
    sync_boxes = [
        ("git push", "• Direction: Local → Remote\n• Uploads your committed snapshots to GitHub.\n• Requires write permissions on repository.\n• Updates remote branch pointer.", PURPLE),
        ("git fetch", "• Direction: Remote → Local (.git)\n• Downloads new commits & branches from GitHub.\n• DOES NOT modify your working directory!\n• 100% safe to run anytime without breaking code.", BLUE),
        ("git pull", "• Direction: Remote → Working Tree\n• Combination: `fetch` + `merge`\n• Downloads new commits AND immediately merges them into your active working branch.", GREEN),
    ]
    for i, (sb_t, sb_d, sb_c) in enumerate(sync_boxes):
        cx = Inches(0.8 + i*3.9)
        add_card_box(s30, cx, Inches(2.0), Inches(3.6), Inches(4.8), sb_t, sb_c, CARD, sb_c)
        tb = s30.shapes.add_textbox(cx + Inches(0.25), Inches(2.7), Inches(3.1), Inches(3.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = sb_d
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.35

    add_notes(s30,
              "Contrast fetch and pull carefully. Many developers never learn what fetch does because they rely solely on pull.",
              "Fetch is like checking your email inbox to see what letters arrived without opening them; pull is opening every letter immediately and reading them aloud.",
              "Interactive Question: You want to inspect what your teammate committed without altering your current local code. Which command do you run? (Answer: git fetch!)",
              "Let's see the standard solo developer loop combining everything so far.",
              None,
              "Students frequently confuse push and pull directions. Use clear physical metaphors: push uploads out, pull downloads in.")

    # SLIDE 31: A Normal Solo Developer Loop
    s31 = base_slide("Daily Routine", "The Standard Solo Developer Loop", "A rock-solid routine for daily software development")
    add_card_box(s31, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "The 6-Step Daily Development Cadence", BLUE, CARD, BLUE)
    routine = [
        ("1. START SESSION: Synchronize latest remote updates", "git pull origin main", "Always start your workday by pulling any remote changes"),
        ("2. WRITE CODE: Edit, create, and refine project files", "code .  (or your favorite editor)", "Develop features, write tests, update documentation"),
        ("3. INSPECT: Review modified and untracked files", "git status   &   git diff", "Check your compass and verify line changes before staging"),
        ("4. STAGE: Curate atomic changes for the snapshot", "git add <files>", "Stage logical units of work"),
        ("5. COMMIT: Seal snapshot with meaningful message", "git commit -m \"feat: add task card\"", "Write concise imperative commit messages"),
        ("6. BACKUP & SHARE: Push commits upstream to GitHub", "git push origin main", "Back up your work to GitHub at the end of every work session"),
    ]
    tb_rt = s31.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_rt = tb_rt.text_frame
    tf_rt.word_wrap = True
    for i, (step_t, step_c, step_d) in enumerate(routine):
        p = tf_rt.paragraphs[0] if i == 0 else tf_rt.add_paragraph()
        p.text = f"{step_t:<55} |  {step_c:<35} |  {step_d}"
        p.font.name = FONT_C
        p.font.size = Pt(9.5)
        p.font.color.rgb = YELLOW if i == 0 or i == 5 else TEXT
        p.space_after = Pt(6)

    add_notes(s31,
              "Summarize the daily solo workflow. Emphasize pulling before starting work and pushing before finishing work.",
              "This cadence is like brushing your teeth morning and night: pull when you wake up, push before you go to sleep.",
              "What problem do you prevent if you always git pull before you start writing code? (Answer: You avoid out-of-sync merge conflicts with your teammates).",
              "Now what happens when multiple developers collaborate simultaneously? We need Section D: Branches and Pull Requests.",
              None,
              "Solo developers sometimes push directly to main forever. Explain that while acceptable for solo toy projects, professional engineering requires branches.")

    # =========================================================================
    # SECTION D: Branches, Pull Requests & Collaboration (Slides 32 to 44)
    # =========================================================================

    # SLIDE 32: Why Branches? (Interaction #6)
    s32 = base_slide("Module 3 • Collaboration", "Why Branches? Parallel Feature Development", "Audience interaction #6 • Isolating work safely from the main line")
    add_card_box(s32, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "The Problem with Developing on Main", RED, CARD, RED)
    tb_bm = s32.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_bm = tb_bm.text_frame
    tf_bm.word_wrap = True
    bm_points = [
        "• If everyone commits directly to `main`:",
        "  - Half-finished, broken features break the build for everyone.",
        "  - You cannot test or deploy production hotfixes safely.",
        "  - Experimental ideas risk ruining working software.",
        "• The Golden Rule of Modern Git:\n`main` is production-ready code at all times!",
        "• Features, bugfixes, and experiments live on isolated branches until reviewed and tested."
    ]
    for i, pnt in enumerate(bm_points):
        p = tf_bm.paragraphs[0] if i == 0 else tf_bm.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if "Golden Rule" in pnt else TEXT
        p.space_after = Pt(10)

    add_card_box(s32, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "What is a Branch in Git Under the Hood?", PURPLE, CARD, PURPLE)
    tb_und = s32.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_und = tb_und.text_frame
    tf_und.word_wrap = True
    und_points = [
        "• In other VCS tools, a branch is an expensive directory copy.",
        "• IN GIT: A branch is literally a tiny 41-byte text file holding a single commit hash!",
        "• Creating, switching, or deleting a branch takes less than 2 milliseconds.",
        "• Moving along a branch simply updates this pointer to the latest commit hash.",
        "• Branch freely and fearlessly!"
    ]
    for i, pnt in enumerate(und_points):
        p = tf_und.paragraphs[0] if i == 0 else tf_und.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s32,
              "Introduce branching. Demystify the concept: a branch in Git is just a lightweight pointer to a commit hash.",
              "A branch is like a parallel alternate timeline in a sci-fi movie. You travel to an alternate reality, experiment freely, and if it works, you merge the timelines back together. If it's a disaster, you delete that timeline in one click.",
              "Why is creating a branch in Git instant, while copying a folder takes seconds or minutes? (Answer: Git only creates a 41-byte pointer; it doesn't copy files!).",
              "Let's learn the modern commands to create and switch branches.",
              None,
              "Students often think creating a branch duplicates their files on disk. Explain pointer mechanics.")

    # SLIDE 33: Create and Switch Branches
    s33 = base_slide("Branch Commands", "Create and Switch Branches: git switch", "Modern branch management syntax (Git 2.23+)")
    add_terminal(s33, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# 1. List all local branches (* shows active branch)", MUTED, False),
        ("$ git branch", TEXT, True),
        ("* main", GREEN, True),
        ("", TEXT, False),
        ("# 2. Create AND switch to a new feature branch", MUTED, False),
        ("$ git switch -c feature/task-cards", TEXT, True),
        ("Switched to a new branch 'feature/task-cards'", GREEN, False),
        ("", TEXT, False),
        ("# 3. Verify active branch pointer moved", MUTED, False),
        ("$ git branch", TEXT, True),
        ("* feature/task-cards", BLUE, True),
        ("  main", TEXT, False),
        ("", TEXT, False),
        ("# 4. Switch back to main anytime", MUTED, False),
        ("$ git switch main", TEXT, True),
        ("Switched to branch 'main'", TEXT, False),
    ], "bash - git switch")
    add_card_box(s33, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "Modern Syntax vs Legacy Syntax", BLUE, CARD, BLUE)
    tb_syn = s33.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_syn = tb_syn.text_frame
    tf_syn.word_wrap = True
    syn_points = [
        "• Modern Syntax (Git 2.23+):\n`git switch -c <name>` -> Dedicated exclusively to switching branches.\n`git restore <file>` -> Dedicated exclusively to undoing files.",
        "• Legacy Syntax:\nOlder tutorials use `git checkout -b <name>`. It still works, but `checkout` was confusing because it handled both branches and files.",
        "• Branch Naming Convention:\nUse `feature/...`, `fix/...`, `docs/...`, `refactor/...`."
    ]
    for i, pnt in enumerate(syn_points):
        p = tf_syn.paragraphs[0] if i == 0 else tf_syn.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s33,
              "Teach git switch. Contrast it with the legacy git checkout command so students understand both when reading documentation.",
              "Git switch is like flipping a rail switch on a train track: you guide the train onto a dedicated siding to build a new station.",
              "If you switch branches while having uncommitted conflicting edits, what will Git do? (Answer: Git protects you! It halts and tells you to commit or stash first).",
              "Now let's view the complete feature branch lifecycle.",
              None,
              "Students often get confused by older tutorials using checkout. Clarify that switch is the modern, unambiguous replacement.")

    # SLIDE 34: Branch Workflow (Live Demo #3 Cue)
    s34 = base_slide("Branch Lifecycle", "The Feature Branch Workflow", "Branch → Commit → Push → Pull Request → Review → Merge • LIVE DEMO #3")
    if os.path.exists('assets/branching_model.png'):
        s34.shapes.add_picture('assets/branching_model.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s34, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "LIVE DEMONSTRATION #3", GREEN, CARD, GREEN)
    tb_cue3 = s34.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_cue3 = tb_cue3.text_frame
    tf_cue3.word_wrap = True
    cue3_steps = [
        "PRESENTER LIVE DEMO CHECKLIST:",
        "✓ `git switch -c feature/add-intro`",
        "✓ Add intro section to `README.md`",
        "✓ Commit change on feature branch",
        "✓ Push branch: `git push -u origin feature/add-intro`",
        "✓ Open Pull Request on GitHub",
        "✓ Review diff & merge into `main`",
        "✓ Switch local back to `main` and pull!",
        "(Reference: DEMO_COMMANDS.md -> Demo 3)"
    ]
    for i, pnt in enumerate(cue3_steps):
        p = tf_cue3.paragraphs[0] if i == 0 else tf_cue3.add_paragraph()
        p.text = pnt
        p.font.name = FONT_C if "git" in pnt or "✓" in pnt else FONT_B
        p.font.size = Pt(10.5)
        p.font.color.rgb = YELLOW if i == 0 else TEXT
        p.font.bold = (i == 0)
        p.space_after = Pt(6)

    add_notes(s34,
              "Execute Live Demo #3 right now! Create a feature branch, commit an addition, push it upstream, and navigate to GitHub to prepare a Pull Request.",
              "This workflow is the heartbeat of open-source and professional software development.",
              "Notice how the main branch remains completely clean and unaffected while we experiment on our feature branch.",
              "Let's see how upstream tracking works when pushing branches.",
              "SWITCH TO TERMINAL FOR DEMO 3: Create branch, commit, push with -u.",
              "Demonstrate that switching back to main instantly reverts the files in VS Code back to main's state.")

    # SLIDE 35: Push a Branch
    s35 = base_slide("Remote Branch", "Push a Feature Branch Upstream", "Publishing your branch to GitHub for team visibility")
    add_terminal(s35, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# Push branch and set upstream tracking link", MUTED, False),
        ("$ git push -u origin feature/task-cards", TEXT, True),
        ("Total 3 (delta 1), reused 0 (delta 0)", TEXT, False),
        ("remote: Resolving deltas: 100% (1/1), done.", TEXT, False),
        ("remote: ", TEXT, False),
        ("remote: Create a pull request for 'feature/task-cards' on GitHub by visiting:", BLUE, False),
        ("remote:   https://github.com/DEMO-ORG/team-task-board/pull/new/feature/task-cards", BLUE, True),
        ("remote: ", TEXT, False),
        ("To https://github.com/DEMO-ORG/team-task-board.git", GREEN, False),
        (" * [new branch]      feature/task-cards -> feature/task-cards", GREEN, True),
        ("branch 'feature/task-cards' set up to track 'origin/feature/task-cards'.", GREEN, False),
    ], "bash - git push branch")
    add_card_box(s35, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "What Happens on GitHub", PURPLE, CARD, PURPLE)
    tb_up = s35.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_up = tb_up.text_frame
    tf_up.word_wrap = True
    up_points = [
        "• Remote Branch Created: GitHub now has an exact mirror named `origin/feature/task-cards`.",
        "• Yellow Banner Appears: GitHub immediately detects the new branch and displays a yellow 'Compare & pull request' banner.",
        "• Direct Link: Notice Git's terminal output even gives you a clickable URL to open the Pull Request instantly!",
        "• Team Visibility: Your teammates can now inspect, test, and contribute to your branch."
    ]
    for i, pnt in enumerate(up_points):
        p = tf_up.paragraphs[0] if i == 0 else tf_up.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s35,
              "Explain pushing branches. Point out the handy URL output provided by GitHub's server hooks.",
              "Pushing a branch to GitHub is like placing your proposal folder on the conference room table for the team to review.",
              "If you make another commit on this branch tomorrow, do you need to type the branch name again? (No! Because -u set upstream tracking, you just type 'git push').",
              "Now what exactly is a Pull Request?",
              None,
              "Students sometimes confuse pushing a branch with merging it into main. Pushing just uploads the isolated branch to the cloud.")

    # SLIDE 36: What is a Pull Request?
    s36 = base_slide("Pull Requests", "What is a Pull Request (PR)?", "The cornerstone of collaborative engineering and peer review")
    add_card_box(s36, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Definition & Core Purpose", BLUE, CARD, BLUE)
    tb_pr = s36.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_pr = tb_pr.text_frame
    tf_pr.word_wrap = True
    pr_points = [
        "• A Pull Request is a GitHub collaboration feature where a developer asks teammates to review and merge their branch into a base branch.",
        "• It is called a 'Pull Request' because you are requesting that the repository maintainer PULL your changes into `main`.",
        "• Core Pillars of a PR:",
        "  1. Discussion: Explain the problem and the proposed solution.",
        "  2. Code Review: Teammates inspect line-by-line diffs and suggest improvements.",
        "  3. Quality Gates: Automated CI tests verify the code doesn't break existing functionality."
    ]
    for i, pnt in enumerate(pr_points):
        p = tf_pr.paragraphs[0] if i == 0 else tf_pr.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_card_box(s36, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "CRITICAL CLARIFICATION: PR vs git pull", RED, CARD, RED)
    tb_vs = s36.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_vs = tb_vs.text_frame
    tf_vs.word_wrap = True
    vs_points = [
        "• DO NOT CONFUSE THESE TWO:\n",
        "• `git pull`: A command-line Git command that downloads commits from a remote and merges them into your local branch.",
        "• Pull Request (PR): A GitHub web-based discussion, review, and governance mechanism for merging branches.",
        "• You do NOT type 'git pull request' in the terminal! PRs are managed on GitHub."
    ]
    for i, pnt in enumerate(vs_points):
        p = tf_vs.paragraphs[0] if i == 0 else tf_vs.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = YELLOW if "DO NOT" in pnt or "NOT type" in pnt else TEXT
        p.font.bold = ("DO NOT" in pnt or "NOT type" in pnt)
        p.space_after = Pt(12)

    add_notes(s36,
              "Explicitly distinguish 'git pull' from a GitHub Pull Request. This is one of the most common beginner misunderstandings.",
              "A Pull Request is like submitting an architectural blueprint to a city planning board. They inspect the drawings, leave notes, and stamp approval before construction begins.",
              "Is there any command in Git called 'git pull-request'? (Answer: No! PRs are a GitHub collaboration platform feature).",
              "Let's look at the anatomy of a GitHub Pull Request interface.",
              None,
              "Many beginners try typing 'git pull-request' or think 'git pull' creates a PR. Clarify the linguistic overlap.")

    # SLIDE 37: Pull Request Anatomy
    s37 = base_slide("PR Anatomy", "Anatomy of a GitHub Pull Request", "Understanding the interface components of a professional review")
    if os.path.exists('assets/pull_request_anatomy.png'):
        s37.shapes.add_picture('assets/pull_request_anatomy.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s37, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "The 4 Critical PR Zones", GREEN, CARD, GREEN)
    tb_anz = s37.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_anz = tb_anz.text_frame
    tf_anz.word_wrap = True
    anz_points = [
        "1. Base & Compare:\nMerging `feature/...` into `base: main`.",
        "2. Description & Checklist:\nExplains context, screenshots, and links issues (e.g. `Closes #12`).",
        "3. Reviewers & Status Checks:\nPeer approvals and automated CI test results.",
        "4. Merge Button:\nProtected by repository rules; merges branch when criteria pass."
    ]
    for i, pnt in enumerate(anz_points):
        p = tf_anz.paragraphs[0] if i == 0 else tf_anz.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s37,
              "Walk through the PR anatomy mockup. Show how base branch and compare branch work, and how linking issues automatically closes them upon merge.",
              "The PR interface is like a court trial: evidence is presented (commits and diffs), witnesses speak (comments), and the judge bangs the gavel (Merge pull request).",
              "Where do you click to view the line-by-line code changes in a PR? (Answer: The 'Files changed' tab!).",
              "Now let's talk about Code Review culture and best practices.",
              None,
              "Beginners often reverse base and compare branches, accidentally trying to merge main into their feature branch. Teach: 'into base FROM compare'.")

    # SLIDE 38: Code Review (Interaction #7)
    s38 = base_slide("Peer Review", "Code Review Culture and Best Practices", "Audience interaction #7 • How high-performing teams review software")
    add_card_box(s38, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Reviewing Code Constructively", BLUE, CARD, BLUE)
    tb_rev = s38.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_rev = tb_rev.text_frame
    tf_rev.word_wrap = True
    rev_points = [
        "• Review the code, never the person.",
        "• Be specific and actionable: Explain WHY a change is recommended, not just 'change this'.",
        "• Praise good ideas: If a teammate wrote an elegant algorithm or clean test, leave a comment praising it!",
        "• The 3 GitHub Review Decisions:\n  1. Comment: General feedback without blocking.\n  2. Approve: Ready to merge.\n  3. Request Changes: Must be updated before merging."
    ]
    for i, pnt in enumerate(rev_points):
        p = tf_rev.paragraphs[0] if i == 0 else tf_rev.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_card_box(s38, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "Interactive Review: Spot the Pitfalls", YELLOW, CARD, YELLOW)
    tb_sp = s38.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_sp = tb_sp.text_frame
    tf_sp.word_wrap = True
    sp_points = [
        "What should a reviewer check in 'Files Changed'?",
        "✓ Are there temporary debug statements left in? (e.g. `console.log`, `print`)",
        "✓ Are there accidental secret keys or hardcoded passwords?",
        "✓ Are there proper unit tests covering edge cases?",
        "✓ Is the PR too large? (PRs with >300 lines get rushed, low-quality reviews!)."
    ]
    for i, pnt in enumerate(sp_points):
        p = tf_sp.paragraphs[0] if i == 0 else tf_sp.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s38,
              "Discuss code review etiquette. Emphasize that code reviews are learning conversations, not interrogations.",
              "A code review is like having a co-pilot double-check your pre-flight instrument checklist before takeoff.",
              "Have you ever reviewed someone else's code? What makes a helpful code review comment versus an unhelpful one?",
              "Once a PR is approved, how does it get merged? Let's compare merge strategies.",
              None,
              "Some engineers fear code review as criticism. Frame it as the highest form of team mentorship and collective code quality.")

    # SLIDE 39: Merge Strategies
    s39 = base_slide("Merge Strategies", "Merge Strategies: Merge Commit vs Squash vs Rebase", "How branch histories integrate into the main line")
    strategies = [
        ("1. Merge Commit", "• Preserves complete branch history.\n• Creates a new merge commit with two parents.\n• Shows exact historical branching curve.\n• Best when every intermediate commit on the branch has standalone value.", BLUE),
        ("2. Squash and Merge", "• Combines all branch commits into ONE single commit on `main`.\n• Produces a clean, linear history on `main`.\n• Erases messy intermediate 'wip' or 'fix typo' commits.\n• Most popular choice for feature branches!", GREEN),
        ("3. Rebase and Merge", "• Replays individual feature commits on top of `main`.\n• Linear history without merge commits.\n• Requires clean commit history on the branch before merging.", PURPLE),
    ]
    for i, (st_t, st_d, st_c) in enumerate(strategies):
        cx = Inches(0.8 + i*3.9)
        add_card_box(s39, cx, Inches(2.0), Inches(3.6), Inches(4.8), st_t, st_c, CARD, st_c)
        tb = s39.shapes.add_textbox(cx + Inches(0.25), Inches(2.7), Inches(3.1), Inches(3.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = st_d
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.35

    add_notes(s39,
              "Compare the three GitHub merge options. Explain why many engineering organizations enforce 'Squash and Merge' to keep main's history clean.",
              "Squash and merge is like taking your rough drafts, messy scratch notes, and crossed-out paragraphs, and publishing only the clean final chapter in the book.",
              "If a teammate made 15 commits saying 'fixed bug', 'tried again', 'really fixed it', which merge strategy would you choose? (Answer: Squash and Merge!).",
              "Let's see how a team of developers collaborates simultaneously.",
              None,
              "Developers sometimes argue over rebase vs merge. Emphasize that team consistency is more important than theoretical purity.")

    # SLIDE 40: Working with Multiple People: Team Topology
    s40 = base_slide("Team Topology", "Working with Multiple People: Team Topology", "How professional engineering squads synchronize in parallel")
    if os.path.exists('assets/team_collaboration_topology.png'):
        s40.shapes.add_picture('assets/team_collaboration_topology.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s40, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "The Core Collaboration Rules", BLUE, CARD, BLUE)
    tb_top = s40.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_top = tb_top.text_frame
    tf_top.word_wrap = True
    top_points = [
        "1. Single Source of Truth:\nGitHub `origin/main` is the team's shared source of truth.",
        "2. Isolated Ownership:\nDev A owns `feature/ui`; Dev B owns `feature/api`. Neither edits each other's branch without coordination.",
        "3. Synchronize Regularly:\nRegularly pull `main` into your local branch to stay up to date and minimize future conflicts."
    ]
    for i, pnt in enumerate(top_points):
        p = tf_top.paragraphs[0] if i == 0 else tf_top.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s40,
              "Explain the multi-developer topology. Point out that everyone synchronizes through remote pull requests rather than pushing directly to main.",
              "Think of air traffic control: airplanes (feature branches) fly in their own airspace and only land on the runway (main) after clearance from the tower (reviewers).",
              "Notice how Contributor A and Contributor B can work for days without ever blocking each other.",
              "Now what if you want to contribute to an open-source project where you aren't an official team member? You use Forks.",
              None,
              "Beginners sometimes think everyone on a team works on the same branch. Emphasize branch isolation.")

    # SLIDE 41: Forks and Open-Source Contributions
    s41 = base_slide("Open Source", "Forks and Open-Source Contributions", "Contributing to projects when you don't have direct write access")
    add_card_box(s41, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Fork vs Clone: The Distinction", PURPLE, CARD, PURPLE)
    tb_fk = s41.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_fk = tb_fk.text_frame
    tf_fk.word_wrap = True
    fk_points = [
        "• Clone: Downloads a repository to your local computer.",
        "• Fork: Creates your own server-side copy of someone else's repository under your personal GitHub account.",
        "• Why Fork? In open source (e.g. React, Python, VS Code), you do not have permission to push branches directly to the official repo.",
        "• You fork their repo -> clone YOUR fork locally -> create branch -> push to YOUR fork -> open PR to the ORIGINAL upstream repository!"
    ]
    for i, pnt in enumerate(fk_points):
        p = tf_fk.paragraphs[0] if i == 0 else tf_fk.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_card_box(s41, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "The 5-Step Open Source Flow", GREEN, CARD, GREEN)
    tb_os = s41.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_os = tb_os.text_frame
    tf_os.word_wrap = True
    os_steps = [
        "1. Fork on GitHub (click 'Fork' button on upstream repo).",
        "2. `git clone https://github.com/YOU/repo.git`",
        "3. `git switch -c fix/issue-123`",
        "4. Edit, commit, and `git push -u origin fix/issue-123`",
        "5. Open Pull Request on GitHub across repositories (from your fork into the original maintainer's project)!"
    ]
    for i, pnt in enumerate(os_steps):
        p = tf_os.paragraphs[0] if i == 0 else tf_os.add_paragraph()
        p.text = pnt
        p.font.name = FONT_C if "git" in pnt or "http" in pnt else FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s41,
              "Explain forks. This is how millions of developers contribute to open-source software worldwide without security risks for maintainers.",
              "A fork is like photocopying a recipe from a famous chef's cookbook into your own kitchen binder. You can tweak the ingredients however you like, and if it's delicious, you send a letter suggesting they update their official cookbook.",
              "Can you push directly to the official Linux or React repositories? (No, you must fork and open a PR).",
              "Now let's tackle the elephant in the room: Merge Conflicts.",
              None,
              "Students often confuse cloning with forking. A clone lives on your local laptop; a fork lives in your cloud GitHub account.")

    # SLIDE 42: What Causes a Merge Conflict?
    s42 = base_slide("Conflicts", "What Causes a Merge Conflict?", "Why Git pauses and asks a human for help")
    add_card_box(s42, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Deterministic Conflict Trigger", RED, CARD, RED)
    tb_cft = s42.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_cft = tb_cft.text_frame
    tf_cft.word_wrap = True
    cft_points = [
        "• When do conflicts happen?",
        "  1. Two branches modify the EXACT SAME LINE in a file differently.",
        "  2. One branch deletes a file that another branch modified.",
        "• Why can't Git decide automatically?",
        "  - Git is deterministic and safe: it cannot guess developer intent!",
        "  - If Alice set `THEME=dark` and Bob set `THEME=light`, choosing automatically would risk breaking the app.",
        "• Conflicts are NOT errors or failures! They are a natural, routine part of team collaboration."
    ]
    for i, pnt in enumerate(cft_points):
        p = tf_cft.paragraphs[0] if i == 0 else tf_cft.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if "NOT errors" in pnt else TEXT
        p.font.bold = ("NOT errors" in pnt)
        p.space_after = Pt(10)

    add_card_box(s42, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "When Does Git Merge Automatically?", GREEN, CARD, GREEN)
    tb_aut = s42.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_aut = tb_aut.text_frame
    tf_aut.word_wrap = True
    aut_points = [
        "• Git automatically merges when:",
        "  ✓ Different files are modified by different branches.",
        "  ✓ Different parts of the same file are modified (e.g. Alice edited line 10, Bob edited line 85).",
        "• Git handles 95% of merges automatically without any human intervention!",
        "• When conflicts do occur, Git pauses and marks the exact lines so you can resolve them."
    ]
    for i, pnt in enumerate(aut_points):
        p = tf_aut.paragraphs[0] if i == 0 else tf_aut.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5)
        p.font.color.rgb = TEXT
        p.space_after = Pt(12)

    add_notes(s42,
              "Demystify merge conflicts. Remove the fear factor: conflicts are not bugs; they are Git being responsible and refusing to guess.",
              "A merge conflict is like two editors proofreading an article: one editor changed a sentence to active voice, the other changed the vocabulary. The editor-in-chief must look at both and choose the final text.",
              "If Alice changes line 5 and Bob changes line 50 in the same file, will Git conflict? (Answer: No! Git will merge both automatically).",
              "Let's see the exact syntax of conflict markers and how to resolve them.",
              None,
              "Beginners panic and think they broke Git when a conflict occurs. Reassure them that conflict resolution is normal daily work.")

    # SLIDE 43: Resolve a Merge Conflict (Live Demo #4 Cue & Interaction #8)
    s43 = base_slide("Conflict Resolution", "How to Resolve a Merge Conflict", "Step-by-step resolution & Live Demo #4 • Interaction #8")
    if os.path.exists('assets/merge_conflict_anatomy.png'):
        s43.shapes.add_picture('assets/merge_conflict_anatomy.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s43, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "LIVE DEMONSTRATION #4", GREEN, CARD, GREEN)
    tb_cue4 = s43.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_cue4 = tb_cue4.text_frame
    tf_cue4.word_wrap = True
    cue4_steps = [
        "RESOLUTION STEPS:",
        "1. Open conflicted file in editor.",
        "2. Review `<<<<<<< HEAD` (yours) vs `>>>>>>> branch` (incoming).",
        "3. Decide on final code.",
        "4. DELETE ALL CONFLICT MARKERS (`<<<`, `===`, `>>>`)!",
        "5. Test that code compiles.",
        "6. `git add <file>`",
        "7. `git commit -m \"merge: ...\"`",
        "(Reference: DEMO_COMMANDS.md -> Demo 4)"
    ]
    for i, pnt in enumerate(cue4_steps):
        p = tf_cue4.paragraphs[0] if i == 0 else tf_cue4.add_paragraph()
        p.text = pnt
        p.font.name = FONT_C if "git" in pnt or "<<" in pnt else FONT_B
        p.font.size = Pt(10.5)
        p.font.color.rgb = YELLOW if i == 0 else TEXT
        p.font.bold = (i == 0)
        p.space_after = Pt(5)

    add_notes(s43,
              "Execute Live Demo #4 now! Trigger a real conflict on app.config between two branches, inspect the conflict markers in the editor, resolve it cleanly, and commit the merge.",
              "Resolving a conflict is like editing an essay: delete the question marks and keep the best words.",
              "What happens if you leave the '<<<<<<< HEAD' markers in your code and commit? (Answer: Your program will crash with syntax errors!).",
              "Let's review the agreed-upon rules teams use to minimize friction.",
              "SWITCH TO TERMINAL FOR DEMO 4: Simulate conflict, inspect markers, edit, commit merge.",
              "Emphasize deleting all three marker lines before staging.")

    # SLIDE 44: Team Collaboration Rules
    s44 = base_slide("Team Agreements", "Team Collaboration Rules & Conventions", "Best practices adopted by top engineering teams")
    add_card_box(s44, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "The 8 Commandments of Git Teamwork", BLUE, CARD, BLUE)
    rules = [
        ("1. Agree on Branch Naming", "Use prefixes like `feature/`, `fix/`, `docs/`, `chore/` followed by short hyphenated descriptions."),
        ("2. Never Push Directly to Main", "Protect `main` using repository rulesets. All changes must arrive via reviewed pull requests."),
        ("3. Keep Pull Requests Small", "Aim for PRs under 250 lines. Small PRs get thorough reviews; massive PRs get rubber-stamped."),
        ("4. Pull Latest Main Regularly", "Merge or rebase `main` into your feature branch frequently to resolve conflicts early."),
        ("5. Write Informative Commit Messages", "Use imperative mood and clear descriptions (`feat: implement responsive task card component`)."),
        ("6. Never Force-Push Shared Branches", "`git push --force` rewrites history and breaks your teammates' local clones. Never force-push on shared branches!"),
        ("7. Verify Automated Checks", "Never merge a pull request while automated CI build or test checks are failing in red."),
        ("8. Clean Up Merged Branches", "Delete feature branches after merging to keep the repository clean and navigable."),
    ]
    tb_rl = s44.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_rl = tb_rl.text_frame
    tf_rl.word_wrap = True
    for i, (rt, rd) in enumerate(rules):
        p = tf_rl.paragraphs[0] if i == 0 else tf_rl.add_paragraph()
        p.text = f"{rt:<38} |  {rd}"
        p.font.name = FONT_B
        p.font.size = Pt(10)
        p.font.color.rgb = YELLOW if "Force-Push" in rt or "Main" in rt else TEXT
        p.space_after = Pt(5)

    add_notes(s44,
              "Review these 8 team conventions. Emphasize that git technology is only as good as the team culture using it.",
              "These rules are like traffic laws: stop signs and lane dividers exist so everyone gets to their destination safely and quickly.",
              "Why is force-pushing to a shared branch so catastrophic for your team? (Answer: It rewrites commit history out from under your teammates' feet!).",
              "Let's move into Section E: Repository Hygiene, Privacy, and Security.",
              None,
              "Some developers view PR rules as bureaucracy. Explain that rules protect developers from being blamed for broken production code.")

    # =========================================================================
    # SECTION E: Repository Hygiene, Privacy & Security (Slides 45 to 50)
    # =========================================================================

    # SLIDE 45: README.md: The Front Door
    s45 = base_slide("Module 4 • Hygiene & Security", "README.md: The Front Door of Your Project", "First impressions, onboarding, and documentation architecture")
    add_card_box(s45, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "What Makes a Great README?", BLUE, CARD, BLUE)
    tb_rmd = s45.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_rmd = tb_rmd.text_frame
    tf_rmd.word_wrap = True
    rmd_points = [
        "• Project Title & Clear Tagline: What does this app actually do?",
        "• Badges: Build status, license, release version.",
        "• Visual Showcase: Screenshots, architecture diagrams, or GIFs.",
        "• Prerequisites & Quickstart: Exact copy-pasteable commands to run the project locally.",
        "• Contribution Guidelines: How external developers can open PRs.",
        "• License: Clear open-source or proprietary terms (MIT, Apache, GPL)."
    ]
    for i, pnt in enumerate(rmd_points):
        p = tf_rmd.paragraphs[0] if i == 0 else tf_rmd.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_terminal(s45, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), [
        ("# Sample README.md Structure", MUTED, False),
        ("# Team Task Board", TEXT, True),
        ("> A modern, collaborative kanban board for engineering teams.", MUTED, False),
        ("", TEXT, False),
        ("## 🚀 Quickstart", YELLOW, True),
        ("```bash", MUTED, False),
        ("# 1. Clone repo", MUTED, False),
        ("git clone https://github.com/DEMO-ORG/team-task-board.git", TEXT, False),
        ("# 2. Install dependencies", MUTED, False),
        ("npm install", TEXT, False),
        ("# 3. Run development server", MUTED, False),
        ("npm start", TEXT, False),
        ("```", MUTED, False),
        ("", TEXT, False),
        ("## 📜 License", GREEN, True),
        ("MIT License © 2026 Developer Club", TEXT, False),
    ], "README.md - preview")

    add_notes(s45,
              "Explain the role of the README.md file. It is rendered automatically on GitHub and serves as the homepage for the project.",
              "Your README is the storefront sign and instruction manual combined. If a user can't run your project in 3 commands, they will close the tab.",
              "When you look at an open-source project on GitHub, what is the very first thing you look for in the README?",
              "Now let's learn how to keep junk files and secrets out of Git using .gitignore.",
              None,
              "Developers often neglect the README until the end. Encourage writing the README first as a specification.")

    # SLIDE 46: .gitignore
    s46 = base_slide("Hygiene", "Keeping Repos Clean with .gitignore", "Preventing temporary files, build outputs, and dependencies from polluting history")
    add_terminal(s46, Inches(0.8), Inches(2.0), Inches(6.0), Inches(4.8), [
        ("# .gitignore for Team Task Board", MUTED, False),
        ("", TEXT, False),
        ("# Dependency directories (NEVER commit dependencies!)", MUTED, False),
        ("node_modules/", RED, False),
        ("venv/", RED, False),
        (".pnpm-store/", RED, False),
        ("", TEXT, False),
        ("# Build outputs & compiled bundles", MUTED, False),
        ("dist/", ORANGE, False),
        ("build/", ORANGE, False),
        ("*.log", ORANGE, False),
        ("", TEXT, False),
        ("# Environment secrets & local credentials", MUTED, False),
        (".env", RED, True),
        (".env.local", RED, True),
        ("*.pem", RED, True),
        ("", TEXT, False),
        ("# Operating System & Editor metadata", MUTED, False),
        (".DS_Store", MUTED, False),
        ("Thumbs.db", MUTED, False),
        (".vscode/", MUTED, False),
    ], ".gitignore")
    add_card_box(s46, Inches(7.1), Inches(2.0), Inches(5.4), Inches(4.8), "CRITICAL: The .gitignore Trap", YELLOW, CARD, YELLOW)
    tb_ign = s46.shapes.add_textbox(Inches(7.4), Inches(2.7), Inches(4.8), Inches(3.8))
    tf_ign = tb_ign.text_frame
    tf_ign.word_wrap = True
    ign_points = [
        "• What `.gitignore` does:\nTells Git which untracked files should NEVER be staged or committed.",
        "• THE #1 CATCH:\n`.gitignore` only ignores UNTRACKED files!",
        "• If you already committed `.env` or `node_modules` before adding it to `.gitignore`, Git will KEEP tracking it!",
        "• How to fix already-tracked files:\n`git rm --cached <file>`\nThis stops tracking the file without deleting it from your disk!",
        "• Always create `.gitignore` on Day 1 of your project!"
    ]
    for i, pnt in enumerate(ign_points):
        p = tf_ign.paragraphs[0] if i == 0 else tf_ign.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = RED if "THE #1 CATCH" in pnt else TEXT
        p.font.bold = ("CATCH" in pnt or "fix" in pnt)
        p.space_after = Pt(10)

    add_notes(s46,
              "Explain .gitignore syntax and patterns. Highlight the crucial caveat: .gitignore does not untrack files that were already committed earlier.",
              ".gitignore is like a bouncer at a club door: it checks the guest list before people enter. But if someone snuck inside yesterday, the bouncer at the door doesn't automatically kick them out—you have to walk inside and escort them out (git rm --cached).",
              "Why should you NEVER commit the node_modules or venv folder? (Answer: Millions of files, gigabytes of storage, and they can be re-installed with npm install or pip install!).",
              "Now let's talk about the single most dangerous mistake in software development: committing secrets.",
              None,
              "Students often commit node_modules and wonder why pushing takes 45 minutes. Teach .gitignore immediately.")

    # SLIDE 47: Never Commit Secrets (Incident Response)
    s47 = base_slide("Security", "Never Commit Secrets & Incident Response", "Protecting API keys, tokens, and how to respond if a leak occurs")
    add_card_box(s47, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "What is a Secret?", RED, CARD, RED)
    tb_sec = s47.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_sec = tb_sec.text_frame
    tf_sec.word_wrap = True
    sec_points = [
        "• Examples of Sensitive Secrets:",
        "  - Cloud API Keys (AWS, OpenAI, Google Cloud)",
        "  - Database Passwords & Connection Strings",
        "  - Payment Gateway Keys (Stripe, PayPal)",
        "  - SSH Private Keys & Personal Access Tokens (PATs)",
        "• The Automated Threat Reality:\nMalicious bots scan GitHub public commit feeds in REAL-TIME (under 3 seconds)!\nIf an AWS key is pushed, attackers spin up cryptocurrency miners within minutes, racking up thousands of dollars in bills."
    ]
    for i, pnt in enumerate(sec_points):
        p = tf_sec.paragraphs[0] if i == 0 else tf_sec.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_card_box(s47, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "INCIDENT RESPONSE: What If a Secret Leaks?", YELLOW, CARD, YELLOW)
    tb_inc = s47.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_inc = tb_inc.text_frame
    tf_inc.word_wrap = True
    inc_steps = [
        "1. THE FATAL MISTAKE:\nDeleting the key in a new commit DOES NOT FIX IT! The secret remains in Git history forever!",
        "2. STEP 1 (IMMEDIATE):\nROTATE / REVOKE the secret at the provider instantly! Treat it as compromised.",
        "3. STEP 2:\nPurge the commit history using tools like `git-filter-repo` or BFG Repo-Cleaner.",
        "4. PREVENTATIVE SOLUTION:\nUse Environment Variables (`.env`) and GitHub Encrypted Repository Secrets!"
    ]
    for i, pnt in enumerate(inc_steps):
        p = tf_inc.paragraphs[0] if i == 0 else tf_inc.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = RED if "FATAL" in pnt else (YELLOW if "STEP 1" in pnt else TEXT)
        p.font.bold = ("FATAL" in pnt or "STEP" in pnt or "PREVENTATIVE" in pnt)
        p.space_after = Pt(10)

    add_notes(s47,
              "Stress this slide with maximum emphasis. Teach the Golden Rule: deleting a secret line in a subsequent commit does NOT secure it because Git history stores every past commit snapshot.",
              "Committing a secret to GitHub is like accidentally broadcasting your house alarm code on live television. Deleting the tweet 5 minutes later doesn't mean no one recorded it.",
              "If you accidentally commit your OpenAI API key to GitHub, what is the VERY FIRST thing you must do? (Answer: Revoke/delete the key in your OpenAI dashboard!).",
              "Let's see how repository permissions and roles work.",
              None,
              "A very common beginner belief is 'I pushed my API key, but then I made a commit deleting it, so I'm safe'. Explain that anyone can inspect past commits.")

    # SLIDE 48: Repository Permissions and Access
    s48 = base_slide("Access Control", "Repository Permissions and Access Control", "Implementing the Principle of Least Privilege")
    add_card_box(s48, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "GitHub Repository Permission Roles", BLUE, CARD, BLUE)
    roles = [
        ("Role", "Access Capabilities", "Appropriate Audience"),
        ("Read", "View code, clone, open issues, submit pull requests", "General public, community contributors, external reviewers"),
        ("Triage", "Apply labels, assign issues, close/reopen issues & PRs", "Junior team members, project managers, community moderators"),
        ("Write", "Push to unprotected branches, merge approved PRs, edit wiki", "Active development team members, core contributors"),
        ("Maintain", "Manage repository settings, rulesets, issue templates", "Team leads, engineering managers, project architects"),
        ("Admin", "Full access: manage billing, delete repo, configure webhooks", "Organization owners, security leads, DevOps administrators"),
    ]
    tb_rls = s48.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_rls = tb_rls.text_frame
    tf_rls.word_wrap = True
    for i, row in enumerate(roles):
        p = tf_rls.paragraphs[0] if i == 0 else tf_rls.add_paragraph()
        if i == 0:
            p.text = f"{row[0]:<15} |  {row[1]:<55} |  {row[2]}"
            p.font.name = FONT_C
            p.font.size = Pt(10.5)
            p.font.bold = True
            p.font.color.rgb = YELLOW
            p.space_after = Pt(8)
        else:
            p.text = f"{row[0]:<15} |  {row[1]:<55} |  {row[2]}"
            p.font.name = FONT_C
            p.font.size = Pt(9.5)
            p.font.color.rgb = TEXT
            p.space_after = Pt(6)

    add_notes(s48,
              "Explain the Principle of Least Privilege: grant developers only the minimum permissions required to perform their jobs.",
              "Permissions are like office keycards: the janitor has building access, the engineer has lab access, but only the CEO and CFO have access to the bank vault.",
              "Why wouldn't you give every new developer Admin access to the company GitHub repository? (Answer: Accidental deletion, billing changes, or disabling security branch protections).",
              "Let's look at the broader GitHub project management ecosystem.",
              None,
              "Small clubs often give everyone Admin permissions out of convenience. Emphasize using Write or Triage to avoid accidental deletions.")

    # SLIDE 49: Issues, Projects, Discussions, Releases
    s49 = base_slide("Ecosystem", "The GitHub Ecosystem: Beyond Version Control", "Integrated project management and community governance tools")
    eco_cards = [
        ("1. Issues", "• Bug reports, task tracking, feature requests.\n• Markdown descriptions, checklists, labels (`bug`, `enhancement`), assignees, and milestones.\n• Automatically link to PRs via keywords like `Closes #14`.", BLUE),
        ("2. GitHub Projects", "• Built-in interactive Kanban boards and roadmaps.\n• Custom fields, automated column sorting (Backlog -> In Progress -> In Review -> Done).\n• Real-time synchronization with Issues and PRs.", PURPLE),
        ("3. Discussions & Releases", "• Discussions: Community Q&A, RFC ideas, announcements separate from issue triage.\n• Releases: Package compiled binaries, changelogs, and release assets tagged to semantic version points.", GREEN),
    ]
    for i, (ec_t, ec_d, ec_c) in enumerate(eco_cards):
        cx = Inches(0.8 + i*3.9)
        add_card_box(s49, cx, Inches(2.0), Inches(3.6), Inches(4.8), ec_t, ec_c, CARD, ec_c)
        tb = s49.shapes.add_textbox(cx + Inches(0.25), Inches(2.7), Inches(3.1), Inches(3.8))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = ec_d
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.35

    add_notes(s49,
              "Showcase how GitHub serves as a complete project workspace, not just a Git code host.",
              "Issues are your bug tracker; Projects is your Trello board; Discussions is your forum; Releases is your app store shelf.",
              "How many of you have used GitHub Issues to report a bug on a library you used?",
              "Let's see how Git Tags tie directly into GitHub Releases.",
              None,
              "People sometimes think they need external tools like Jira or Trello for small projects. GitHub's native tools are built right in.")

    # SLIDE 50: Tags and Releases
    s50 = base_slide("Releases", "Marking Milestones: Tags and GitHub Releases", "Semantic versioning and distributing stable software")
    add_terminal(s50, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# 1. List existing tags", MUTED, False),
        ("$ git tag", TEXT, True),
        ("", TEXT, False),
        ("# 2. Create an annotated release tag with a message", MUTED, False),
        ('$ git tag -a v1.0.0 -m "Release v1.0.0: Initial public launch"', TEXT, True),
        ("", TEXT, False),
        ("# 3. Inspect tag metadata and commit snapshot", MUTED, False),
        ("$ git show v1.0.0", TEXT, True),
        ("Tagger: Developer <dev@example.com>", MUTED, False),
        ("Date:   Fri Nov 20 2026", MUTED, False),
        ("Release v1.0.0: Initial public launch", GREEN, True),
        ("", TEXT, False),
        ("# 4. Tags are NOT pushed automatically! Push explicitly:", MUTED, False),
        ("$ git push origin v1.0.0", TEXT, True),
        (" * [new tag]         v1.0.0 -> v1.0.0", GREEN, False),
    ], "bash - git tag")
    add_card_box(s50, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "Semantic Versioning (SemVer)", BLUE, CARD, BLUE)
    tb_sem = s50.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_sem = tb_sem.text_frame
    tf_sem.word_wrap = True
    sem_points = [
        "• Format: `vMAJOR.MINOR.PATCH` (e.g. `v2.1.4`)",
        "  - MAJOR: Breaking changes (incompatible API changes).",
        "  - MINOR: New functionality added in a backwards-compatible manner.",
        "  - PATCH: Backwards-compatible bug fixes.",
        "• GitHub Releases:\nBundles the Git tag with formatted release notes, changelogs, and downloadable binary assets (e.g. `.zip`, `.exe`, `.apk`)."
    ]
    for i, pnt in enumerate(sem_points):
        p = tf_sem.paragraphs[0] if i == 0 else tf_sem.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s50,
              "Explain tags and SemVer. Emphasize that tags do NOT push automatically with 'git push'; you must push tags explicitly.",
              "A commit is like a snapshot in a photo album; a tag is putting a gold medal star on page 50 marking your graduation.",
              "If you fix a small typo bug, which part of SemVer changes: Major, Minor, or Patch? (Answer: Patch!).",
              "Now let's enter Section F: GitHub Actions and CI/CD Automation.",
              None,
              "A frequent surprise: developers run git push and wonder why their tags don't appear on GitHub. Remind them to use 'git push origin <tag>' or '--tags'.")

    # =========================================================================
    # SECTION F: GitHub Actions and Automation (Slides 51 to 58)
    # =========================================================================

    # SLIDE 51: What is GitHub Actions?
    s51 = base_slide("Module 5 • Actions & CI/CD", "What is GitHub Actions? (Automation Built-in)", "Transforming your code repository into an automated software delivery pipeline")
    add_card_box(s51, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Why Automation Matters", BLUE, CARD, BLUE)
    tb_act = s51.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_act = tb_act.text_frame
    tf_act.word_wrap = True
    act_points = [
        "• What is GitHub Actions?",
        "  A native continuous integration and automation engine built directly into GitHub.",
        "• Core Automation Capabilities:",
        "  ✓ Run unit tests automatically on every Pull Request.",
        "  ✓ Check code formatting and linting rules.",
        "  ✓ Scan for known security vulnerabilities in dependencies.",
        "  ✓ Build production bundles and compile binaries.",
        "  ✓ Deploy automatically to cloud providers (AWS, Azure, Vercel, Netlify)."
    ]
    for i, pnt in enumerate(act_points):
        p = tf_act.paragraphs[0] if i == 0 else tf_act.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_card_box(s51, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "The GitHub Actions Advantage", GREEN, CARD, GREEN)
    tb_adv = s51.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_adv = tb_adv.text_frame
    tf_adv.word_wrap = True
    adv_points = [
        "• Zero Extra Servers: GitHub provides free cloud virtual machines (Linux, Windows, macOS runners) for public repos.",
        "• Matrix Builds: Run your test suite across Node 18, 20, and 22 across Ubuntu and Windows simultaneously.",
        "• Deep Integration: PR checks show green checkmarks or red X's directly next to your commits.",
        "• GitHub Marketplace: Thousands of pre-built, reusable actions created by official vendors and community leaders."
    ]
    for i, pnt in enumerate(adv_points):
        p = tf_adv.paragraphs[0] if i == 0 else tf_adv.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s51,
              "Introduce GitHub Actions. Explain that automation ensures code quality without requiring manual human testing on every PR.",
              "GitHub Actions is like hiring a dedicated 24/7 quality control inspector who immediately inspects, builds, and tests every piece of code the second it enters the building.",
              "How many of you have ever had a teammate say 'Well, it worked on my machine!'? (GitHub Actions runs on a clean machine to guarantee it works everywhere!).",
              "Let's see the anatomical hierarchy of a workflow.",
              None,
              "Beginners often think CI/CD requires setting up expensive Jenkins servers. GitHub Actions gives you cloud VMs built right in.")

    # SLIDE 52: The Anatomy of a Workflow
    s52 = base_slide("Workflow Hierarchy", "The Anatomy of a GitHub Actions Workflow", "The 6 core building blocks of pipeline automation")
    w_blocks = [
        ("1. Event (on:)", "The trigger that starts automation (`push`, `pull_request`, `schedule`, `workflow_dispatch`).", BLUE),
        ("2. Workflow", "The overall automated process defined in a `.yml` file in your repository.", BLUE),
        ("3. Job", "A series of steps executing on the same runner virtual machine. Jobs run in parallel by default.", PURPLE),
        ("4. Runner (runs-on:)", "The hosted cloud VM running the job (e.g. `ubuntu-latest`, `windows-latest`, `macos-latest`).", PURPLE),
        ("5. Step", "An individual task in a job. Can execute shell commands (`run:`) or actions (`uses:`).", GREEN),
        ("6. Action", "A reusable automation building block (e.g. `actions/checkout@v4`, `actions/setup-node@v4`).", GREEN),
    ]
    for i, (wt, wd, wc) in enumerate(w_blocks):
        col = i % 3
        row = i // 3
        cx = Inches(0.8 + col * 4.0)
        cy = Inches(2.0 + row * 2.5)
        add_card_box(s52, cx, cy, Inches(3.7), Inches(2.2), wt, wc, CARD, wc)
        tb = s52.shapes.add_textbox(cx + Inches(0.25), cy + Inches(0.65), Inches(3.2), Inches(1.3))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = wd
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.line_spacing = 1.35

    add_notes(s52,
              "Explain the hierarchical relationships: Event triggers Workflow, Workflow contains Jobs, Jobs run on Runners, Jobs contain Steps, Steps run Actions or Commands.",
              "Think of a factory assembly line: an order arrives (Event), the factory manager prints the task sheet (Workflow), a station worker receives parts (Runner executing a Job), and the worker performs sequential tightening steps (Steps).",
              "If a workflow has 2 jobs, do they run sequentially or in parallel? (Answer: By default, in parallel unless you specify 'needs:').",
              "Where do these workflow files live in your project? Let's check.",
              None,
              "Students sometimes confuse Actions with Workflows. An Action is a reusable component used within a Workflow step.")

    # SLIDE 53: Where Workflows Live
    s53 = base_slide("Directory Convention", "Where Workflows Live in Your Repository", "Strict folder conventions and YAML file requirements")
    add_terminal(s53, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("# Required directory hierarchy for GitHub Actions", MUTED, False),
        ("team-task-board/", TEXT, True),
        ("├── .github/                  # Hidden root metadata folder", BLUE, True),
        ("│   └── workflows/            # MUST BE PLURAL: 'workflows'", YELLOW, True),
        ("│       ├── ci.yml            # Main test pipeline", GREEN, False),
        ("│       └── deploy.yml        # Production deployment pipeline", GREEN, False),
        ("├── src/", TEXT, False),
        ("│   ├── components/", TEXT, False),
        ("│   └── index.js", TEXT, False),
        ("├── .gitignore", TEXT, False),
        ("├── package.json", TEXT, False),
        ("└── README.md", TEXT, False),
    ], "File Tree - .github/workflows/")
    add_card_box(s53, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "YAML Syntax Rules to Remember", RED, CARD, RED)
    tb_yml = s53.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_yml = tb_yml.text_frame
    tf_yml.word_wrap = True
    yml_points = [
        "• Exact Folder Name: It MUST be `.github/workflows/` (plural). If you name it `.github/workflow/`, GitHub will ignore it completely!",
        "• File Extension: Must be `.yml` or `.yaml`.",
        "• YAML Indentation Rule:\nYAML uses spaces, NEVER TABS! Always use 2 spaces per indentation level.",
        "• Version Controlled: Workflows are committed to your repository just like regular source code."
    ]
    for i, pnt in enumerate(yml_points):
        p = tf_yml.paragraphs[0] if i == 0 else tf_yml.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if "Exact Folder Name" in pnt or "YAML Indentation" in pnt else TEXT
        p.font.bold = ("Exact Folder Name" in pnt or "YAML Indentation" in pnt)
        p.space_after = Pt(12)

    add_notes(s53,
              "Highlight the required directory path: .github/workflows/. Point out the common typo of writing 'workflow' singular.",
              "The .github/workflows directory is like putting mail into the official blue postal box. If you put it in an arbitrary shoe box on the curb, the mail carrier won't pick it up.",
              "Why does YAML prohibit tab characters for indentation? (Answer: Because tabs render at unpredictable widths across different text editors, breaking structure).",
              "Let's read our first working workflow line-by-line.",
              None,
              "Missing the 's' in 'workflows' is the #1 reason a student's workflow fails to trigger on GitHub. Emphasize the plural!")

    # SLIDE 54: Read a Simple Workflow (Interaction #10)
    s54 = base_slide("Workflow Breakdown", "Dissecting a Real Workflow Line-by-Line", "Audience interaction #10 • Reading production YAML syntax")
    add_terminal(s54, Inches(0.8), Inches(2.0), Inches(6.0), Inches(4.8), [
        ("name: Basic CI", TEXT, True),
        ("", TEXT, False),
        ("on:", BLUE, True),
        ("  push:", BLUE, False),
        ("    branches: [ main ]", BLUE, False),
        ("  pull_request:", BLUE, False),
        ("    branches: [ main ]", BLUE, False),
        ("", TEXT, False),
        ("jobs:", PURPLE, True),
        ("  check:", PURPLE, False),
        ("    runs-on: ubuntu-latest", PURPLE, False),
        ("    steps:", GREEN, True),
        ("      - name: Check out repository", GREEN, False),
        ("        uses: actions/checkout@v4", GREEN, True),
        ("", TEXT, False),
        ("      - name: Show verification message", GREEN, False),
        ('        run: echo "Automated CI pipeline active!"', GREEN, True),
    ], ".github/workflows/ci.yml")
    add_card_box(s54, Inches(7.1), Inches(2.0), Inches(5.4), Inches(4.8), "Line-by-Line Dissection", BLUE, CARD, BLUE)
    tb_dis = s54.shapes.add_textbox(Inches(7.4), Inches(2.7), Inches(4.8), Inches(3.8))
    tf_dis = tb_dis.text_frame
    tf_dis.word_wrap = True
    dis_points = [
        "1. `name`: Friendly title shown on GitHub Actions dashboard.",
        "2. `on`: Triggers whenever code is pushed to `main` OR a PR targets `main`.",
        "3. `runs-on: ubuntu-latest`: Spins up a fresh Ubuntu cloud VM in seconds.",
        "4. `uses: actions/checkout@v4`:\nCRITICAL STEP! Clones your repository code onto the runner VM so the workflow can see your files.",
        "5. `run: echo ...`: Executes a standard bash command on the VM."
    ]
    for i, pnt in enumerate(dis_points):
        p = tf_dis.paragraphs[0] if i == 0 else tf_dis.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s54,
              "Walk through each line of this minimal valid workflow. Explain why actions/checkout@v4 is required (otherwise the runner VM is empty!).",
              "actions/checkout@v4 is like opening your laptop and pulling the project down from the shelf. Without it, the runner is an empty computer with no files.",
              "If we omit actions/checkout@v4, can our runner execute tests on our code? (Answer: No, because your files wouldn't exist on that VM!).",
              "Now let's build a real application test workflow in Live Demo #5.",
              None,
              "Beginners often forget actions/checkout and wonder why their build scripts report 'file not found'. Always include checkout as Step 1.")

    # SLIDE 55: Build a Practical Test Workflow (Live Demo #5 Cue)
    s55 = base_slide("Practical Pipeline", "Build a Real Test and Lint Pipeline", "End-to-end automated testing for team-task-board • LIVE DEMO #5")
    add_terminal(s55, Inches(0.8), Inches(2.0), Inches(6.4), Inches(4.8), [
        ("name: Test Pipeline", TEXT, True),
        ("on: [push, pull_request]", BLUE, False),
        ("", TEXT, False),
        ("jobs:", PURPLE, True),
        ("  test:", PURPLE, False),
        ("    runs-on: ubuntu-latest", PURPLE, False),
        ("    steps:", GREEN, True),
        ("      - uses: actions/checkout@v4", GREEN, False),
        ("", TEXT, False),
        ("      - name: Set up Node.js v20", GREEN, False),
        ("        uses: actions/setup-node@v4", GREEN, True),
        ("        with:", GREEN, False),
        ("          node-version: '20'", GREEN, False),
        ("          cache: 'npm'", GREEN, False),
        ("", TEXT, False),
        ("      - name: Install dependencies", GREEN, False),
        ("        run: npm ci", GREEN, True),
        ("", TEXT, False),
        ("      - name: Run automated test suite", GREEN, False),
        ("        run: npm test", GREEN, True),
    ], ".github/workflows/test.yml")
    add_card_box(s55, Inches(7.5), Inches(2.0), Inches(5.0), Inches(4.8), "LIVE DEMONSTRATION #5", GREEN, CARD, GREEN)
    tb_cue5 = s55.shapes.add_textbox(Inches(7.75), Inches(2.7), Inches(4.5), Inches(3.8))
    tf_cue5 = tb_cue5.text_frame
    tf_cue5.word_wrap = True
    cue5_steps = [
        "PRESENTER LIVE DEMO CHECKLIST:",
        "✓ Create `.github/workflows/ci.yml`",
        "✓ Add checkout step & validation scripts",
        "✓ Commit: `git add .github/ && git commit`",
        "✓ Push to GitHub: `git push origin main`",
        "✓ Open browser to GitHub Actions tab",
        "✓ Watch runner spin up live!",
        "✓ Expand step logs and show passing check!",
        "(Reference: DEMO_COMMANDS.md -> Demo 5)"
    ]
    for i, pnt in enumerate(cue5_steps):
        p = tf_cue5.paragraphs[0] if i == 0 else tf_cue5.add_paragraph()
        p.text = pnt
        p.font.name = FONT_C if "git" in pnt or "✓" in pnt else FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if i == 0 else TEXT
        p.font.bold = (i == 0)
        p.space_after = Pt(6)

    add_notes(s55,
              "Execute Live Demo #5 now! Add the workflow file to the project, commit, push, and immediately switch to the browser Actions tab to watch it execute live.",
              "npm ci is like using a factory-sealed kit: it installs the exact locked dependency versions specified in package-lock.json.",
              "Notice how the Actions tab updates in real-time as the cloud VM spins up and runs each step.",
              "Let's see what the live execution logs look like.",
              "SWITCH TO BROWSER FOR DEMO 5: Show Actions run, steps, logs, and green checkmark.",
              "Highlight how fast GitHub spins up cloud runner VMs (usually under 5 seconds).")

    # SLIDE 56: Watch a Workflow Run
    s56 = base_slide("Execution View", "Watch a Workflow Run: Live Logs and Badges", "Inspecting execution, debugging failures, and status badges")
    if os.path.exists('assets/github_actions_run_mockup.png'):
        s56.shapes.add_picture('assets/github_actions_run_mockup.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s56, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "Inspecting Pipeline Results", GREEN, CARD, GREEN)
    tb_wk = s56.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_wk = tb_wk.text_frame
    tf_wk.word_wrap = True
    wk_points = [
        "1. Green Checkmark:\nAll steps exited with status code `0` (Success). Safe to merge!",
        "2. Red Cross (Failure):\nA test failed or command exited with non-zero code. Click step to view exact error logs.",
        "3. Live Step Logs:\nEvery command's stdout and stderr is streamed live with millisecond timestamps.",
        "4. Rerun Controls:\nYou can rerun failed jobs or enable debug logging with one click."
    ]
    for i, pnt in enumerate(wk_points):
        p = tf_wk.paragraphs[0] if i == 0 else tf_wk.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s56,
              "Explain how to inspect Actions execution. Show how to read logs when a step fails.",
              "The Actions run screen is like a hospital vital-signs monitor for your code.",
              "If a step fails on line 42, how do you find the error? (Answer: Click to expand that step's log section!).",
              "Now let's clarify the difference between CI and CD.",
              None,
              "Developers sometimes think they have to re-push a commit to retry a flaky network test. Show the 'Re-run all jobs' button.")

    # SLIDE 57: CI vs CD
    s57 = base_slide("CI vs CD", "CI vs CD: The Modern Software Delivery Pipeline", "Continuous Integration, Continuous Delivery, and Continuous Deployment")
    if os.path.exists('assets/cicd_pipeline.png'):
        s57.shapes.add_picture('assets/cicd_pipeline.png', Inches(0.8), Inches(1.9), width=Inches(7.2))
    add_card_box(s57, Inches(8.3), Inches(1.9), Inches(4.2), Inches(4.9), "The 3 Stages of Modern Delivery", BLUE, CARD, BLUE)
    tb_pipe = s57.shapes.add_textbox(Inches(8.55), Inches(2.5), Inches(3.7), Inches(4.0))
    tf_pipe = tb_pipe.text_frame
    tf_pipe.word_wrap = True
    pipe_points = [
        "• Continuous Integration (CI):\nFrequently merging code changes into `main` and automatically running builds and tests to detect integration bugs early.",
        "• Continuous Delivery (CD):\nAutomating the release preparation so that code is ALWAYS in a deployable state, ready for human release approval.",
        "• Continuous Deployment (CD):\nAutomatically releasing qualifying changes straight into production without manual human approval."
    ]
    for i, pnt in enumerate(pipe_points):
        p = tf_pipe.paragraphs[0] if i == 0 else tf_pipe.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_notes(s57,
              "Distinguish CI, Continuous Delivery, and Continuous Deployment. Many people lump them together under the umbrella 'CI/CD'.",
              "Continuous Integration is like checking the ingredients before cooking; Continuous Delivery is baking the pizza and putting it in the warmer ready to serve; Continuous Deployment is having a drone automatically deliver it to the customer the second it's baked.",
              "Why do banks and healthcare companies use Continuous Delivery instead of Continuous Deployment? (Answer: Regulatory compliance and manual approval requirements).",
              "Let's learn how to keep automated pipelines secure.",
              None,
              "People often use CI and CD interchangeably. Make sure they understand CI is testing/integration, while CD is packaging and deployment.")

    # SLIDE 58: Workflow Security Basics
    s58 = base_slide("Pipeline Security", "GitHub Actions Security: Keeping Pipelines Safe", "Hardening automated workflows against common attack vectors")
    add_card_box(s58, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Core Pipeline Security Rules", RED, CARD, RED)
    tb_wsec = s58.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_wsec = tb_wsec.text_frame
    tf_wsec.word_wrap = True
    wsec_points = [
        "1. Use GitHub Encrypted Secrets:\nStore tokens in Settings -> Secrets and reference them via `${{ secrets.DEPLOY_KEY }}`. GitHub masks secrets in log output automatically.",
        "2. Least-Privilege Permissions:\nAlways specify `permissions:` explicitly in YAML:\n`permissions: contents: read`",
        "3. Pin Third-Party Actions to Commit SHAs:\nInstead of `@v4`, pin to full 40-char SHA in high-security environments to prevent supply chain tampering.",
        "4. Beware of `pull_request_target`:\nNever checkout untrusted PR code in privileged workflow contexts!"
    ]
    for i, pnt in enumerate(wsec_points):
        p = tf_wsec.paragraphs[0] if i == 0 else tf_wsec.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_terminal(s58, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), [
        ("# Secure Workflow Secret Example", MUTED, False),
        ("name: Secure Deployment", TEXT, True),
        ("on:", BLUE, False),
        ("  push:", BLUE, False),
        ("    branches: [ main ]", BLUE, False),
        ("", TEXT, False),
        ("# Enforce least privilege permissions", YELLOW, True),
        ("permissions:", YELLOW, False),
        ("  contents: read", YELLOW, False),
        ("", TEXT, False),
        ("jobs:", PURPLE, False),
        ("  deploy:", PURPLE, False),
        ("    runs-on: ubuntu-latest", PURPLE, False),
        ("    steps:", GREEN, False),
        ("      - uses: actions/checkout@v4", GREEN, False),
        ("      - name: Deploy to Cloud", GREEN, False),
        ("        env:", GREEN, True),
        ("          API_KEY: ${{ secrets.PROD_API_KEY }}", GREEN, True),
        ('        run: ./deploy.sh', GREEN, False),
    ], "ci-secure.yml")

    add_notes(s58,
              "Cover pipeline security basics. Emphasize storing secrets in GitHub Encrypted Secrets and restricting default GITHUB_TOKEN permissions.",
              "Storing a secret in GitHub Secrets is like locking money in a bank vault: the workflow can access it when authorized, but no human can view the plaintext in logs.",
              "If someone opens a malicious Pull Request modifying your workflow, how does GitHub protect your secrets? (Answer: Secrets are not passed to pull requests from forks by default!).",
              "Let's move into Section G: Practice, Recap, and Next Steps.",
              None,
              "Students sometimes echo secrets in debug scripts (echo $API_KEY). GitHub masks known secrets with '***', but best practice is never printing secrets.")

    # =========================================================================
    # SECTION G: Practice, Recap & Next Steps (Slides 59 to 65)
    # =========================================================================

    # SLIDE 59: Live End-to-End Demo Journey
    s59 = base_slide("Module 6 • Recap & Lab", "The Complete End-to-End Developer Journey", "Recapping the 12-step cycle from initial thought to automated deployment")
    e2e_steps = [
        ("1. Local Sandbox", "mkdir team-task-board", BLUE),
        ("2. Initialize Git", "git init", BLUE),
        ("3. Stage & Commit", "git add & git commit", BLUE),
        ("4. Create Remote", "New GitHub Repository", PURPLE),
        ("5. Link & Push", "git push -u origin main", PURPLE),
        ("6. Feature Branch", "git switch -c feat/...", PURPLE),
        ("7. Develop & Test", "Write code & check diff", GREEN),
        ("8. Push Branch", "git push origin feat/...", GREEN),
        ("9. Open PR", "GitHub Pull Request", GREEN),
        ("10. Peer Review", "Inspect diffs & approve", YELLOW),
        ("11. Merge into Main", "Squash & merge PR", YELLOW),
        ("12. Automated CI/CD", "GitHub Actions test run", YELLOW),
    ]
    for i, (st, sc_code, scol) in enumerate(e2e_steps):
        col = i % 4
        row = i // 4
        cx = Inches(0.8 + col * 2.95)
        cy = Inches(2.0 + row * 1.6)
        add_card_box(s59, cx, cy, Inches(2.8), Inches(1.4), st, scol, CARD, scol)
        tb = s59.shapes.add_textbox(cx + Inches(0.15), cy + Inches(0.65), Inches(2.5), Inches(0.65))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = sc_code
        p.font.name = FONT_C
        p.font.size = Pt(9.5)
        p.font.color.rgb = TEXT

    add_notes(s59,
              "Review the entire 12-step cycle we have covered today. Show students how all the pieces connect into a cohesive, professional software delivery system.",
              "This 12-step journey is what millions of engineers at Google, Microsoft, and high-growth startups do every single day.",
              "Look at those 12 steps: which step feels most intuitive to you now compared to when we started today?",
              "Now it's time for the ultimate hands-on challenge: The Team Challenge Lab!",
              None,
              "Remind students that mastering this 12-step cycle is what separates hobbyist programmers from professional software engineers.")

    # SLIDE 60: Team Challenge (Interaction #12)
    s60 = base_slide("Hands-On Lab", "Team Challenge: Build Together in Pairs", "Audience interaction #12 • Collaborative hands-on simulation (15–20 min)")
    add_card_box(s60, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Mission Objectives (Work in Pairs)", BLUE, CARD, BLUE)
    tb_ch = s60.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_ch = tb_ch.text_frame
    tf_ch.word_wrap = True
    ch_steps = [
        "• Pair Up: Person 1 (Repo Owner) & Person 2 (Collaborator).",
        "• Step 1: Person 1 creates GitHub repo `pair-task-board` and invites Person 2 in Settings -> Collaborators.",
        "• Step 2: Person 2 clones the repository locally.",
        "• Step 3: Both create separate feature branches:\n  - Person 1: `feature/header-component`\n  - Person 2: `feature/footer-component`",
        "• Step 4: Both make commits, push branches, and open Pull Requests on GitHub.",
        "• Step 5: Review each other's code, leave a comment, approve, and merge!"
    ]
    for i, pnt in enumerate(ch_steps):
        p = tf_ch.paragraphs[0] if i == 0 else tf_ch.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(8)

    add_card_box(s60, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "Bonus Challenge: Intentional Conflict!", ORANGE, CARD, ORANGE)
    tb_bn = s60.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_bn = tb_bn.text_frame
    tf_bn.word_wrap = True
    bn_steps = [
        "LEVEL 2 BONUS CHALLENGE:",
        "1. Person 1 edits line 5 of `README.md` to say 'Developed by Team Alpha', commits, and pushes to `main`.",
        "2. Person 2 (without pulling!) edits line 5 of `README.md` to say 'Developed by Team Beta' and tries to push.",
        "3. Push rejected! Person 2 must run `git pull`, encounter the conflict markers, resolve them with Person 1, and commit the merge!",
        "✓ Congratulations: You are now official Git veterans!"
    ]
    for i, pnt in enumerate(bn_steps):
        p = tf_bn.paragraphs[0] if i == 0 else tf_bn.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = YELLOW if i == 0 else TEXT
        p.font.bold = (i == 0)
        p.space_after = Pt(10)

    add_notes(s60,
              "Facilitate the hands-on pair challenge. Roam the room assisting students with collaborator invites, pushing branches, and resolving intentional conflicts.",
              "This challenge transforms theoretical knowledge into muscle memory.",
              "If you get stuck, run git status first! It will tell you where you are.",
              "After completing the lab, let's do a rapid-fire knowledge check.",
              None,
              "Remind Person 2 to accept the repository collaboration invite email or GitHub notification before attempting to push.")

    # SLIDE 61: Quick Knowledge Check
    s61 = base_slide("Knowledge Check", "Quick Knowledge Check: 8 Rapid-Fire Questions", "Test your mastery of core Git & GitHub concepts")
    add_card_box(s61, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "8 Rapid-Fire Checkpoints", PURPLE, CARD, PURPLE)
    quiz_items = [
        ("1. Is Git the same thing as GitHub?", "NO! Git is the local CLI version control tool; GitHub is the cloud platform."),
        ("2. Does `git add` commit changes?", "NO! It stages changes into the index. You must run `git commit` to record."),
        ("3. What is a commit under the hood?", "An immutable, cryptographically hashed snapshot of the whole project state."),
        ("4. Difference between `push` and `pull`?", "`push` uploads local commits to remote; `pull` downloads & integrates remote changes."),
        ("5. Why use a branch instead of main?", "To isolate experimental features safely without breaking the working production build."),
        ("6. Is a Pull Request the command `git pull`?", "NO! A PR is a GitHub web review mechanism; `git pull` is a terminal command."),
        ("7. Does `.gitignore` remove already-tracked files?", "NO! It only ignores untracked files. Use `git rm --cached` to stop tracking."),
        ("8. Where must GitHub Actions workflows live?", "In the `.github/workflows/` directory (plural) in YAML format."),
    ]
    tb_qz = s61.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_qz = tb_qz.text_frame
    tf_qz.word_wrap = True
    for i, (qq, aa) in enumerate(quiz_items):
        p = tf_qz.paragraphs[0] if i == 0 else tf_qz.add_paragraph()
        p.text = f"{qq:<48} ->  {aa}"
        p.font.name = FONT_B
        p.font.size = Pt(10)
        p.font.color.rgb = TEXT
        p.space_after = Pt(5)

    add_notes(s61,
              "Run this rapid-fire quiz interactively with the room. Read the question, ask for shout-outs or hand-raising, and reveal the answers.",
              "These 8 questions cover the most common technical interview questions about version control.",
              "Who got 8 out of 8 right? Give yourselves a round of applause!",
              "Now let's examine how to troubleshoot the most common panic moments in Git.",
              None,
              "Use this slide to catch any remaining misconceptions before concluding.")

    # SLIDE 62: Troubleshooting Common Git Pitfalls (Interaction #11)
    s62 = base_slide("Troubleshooting", "Troubleshooting Common Git Pitfalls", "Audience interaction #11 • The developer emergency room")
    add_card_box(s62, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "4 Classic Panic Moments & Their Instant Fixes", RED, CARD, RED)
    pitfalls = [
        ("Error: [rejected - non-fast-forward]", "Cause: Remote GitHub branch has new commits your laptop doesn't have.\nFix: Run `git pull origin main` (or `git fetch` then `git merge origin/main`), resolve conflicts if any, then push."),
        ("Error: fatal: not a git repository", "Cause: You are in the wrong folder in your terminal.\nFix: Run `pwd` to check your location and `cd` into the directory containing `.git`."),
        ("Problem: You committed to main instead of a feature branch", "Cause: Forgot to branch before writing code.\nFix: `git branch new-feature` (saves commits on branch), then `git reset --hard HEAD~1` on main (or switch to branch)."),
        ("Problem: You entered a 'Detached HEAD' state", "Cause: Checked out a raw commit hash instead of a branch name.\nFix: Run `git switch main` to return to your named branch safely."),
    ]
    tb_pf = s62.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_pf = tb_pf.text_frame
    tf_pf.word_wrap = True
    for i, (pt, pd) in enumerate(pitfalls):
        p = tf_pf.paragraphs[0] if i == 0 else tf_pf.add_paragraph()
        p.text = f"{pt}\n{pd}"
        p.font.name = FONT_B
        p.font.size = Pt(10.5)
        p.font.color.rgb = YELLOW if "Fix:" in pd else TEXT
        p.space_after = Pt(10)

    add_notes(s62,
              "Address the common errors that cause junior developers to panic and delete their folders. Reassure them that Git almost never loses committed data.",
              "The Git Emergency Room: don't panic, read the error message carefully, and remember that Git usually tells you the fix in the hint.",
              "If you see 'rejected non-fast-forward', what does Git want you to do first? (Answer: Pull and synchronize remote changes).",
              "Let's review our comprehensive daily command cheat sheet.",
              None,
              "Students often panic when detached HEAD happens. Explain that switching back to main is 100% safe.")

    # SLIDE 63: Command Cheat Sheet
    s63 = base_slide("Cheat Sheet", "The Ultimate Git Command Cheat Sheet", "Your permanent daily developer desk reference")
    add_card_box(s63, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "Command Matrix by Category", BLUE, CARD, BLUE)
    categories = [
        ("Setup & Config", "git init  |  git clone <url>  |  git config --global user.name \"Name\""),
        ("Inspection", "git status  |  git log --oneline --graph  |  git diff  |  git diff --staged"),
        ("Snapshotting", "git add <file>  |  git add .  |  git commit -m \"...\"  |  git restore <file>"),
        ("Branching", "git branch  |  git switch -c <name>  |  git switch <name>  |  git branch -d <name>"),
        ("Remote Sync", "git remote -v  |  git fetch origin  |  git pull origin main  |  git push -u origin <branch>"),
        ("Integration", "git merge <branch>  |  git revert <commit>  |  git tag -a v1.0.0 -m \"...\""),
    ]
    tb_cs = s63.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_cs = tb_cs.text_frame
    tf_cs.word_wrap = True
    for i, (cat_t, cat_cmds) in enumerate(categories):
        p = tf_cs.paragraphs[0] if i == 0 else tf_cs.add_paragraph()
        p.text = f"{cat_t:<18} :  {cat_cmds}"
        p.font.name = FONT_C
        p.font.size = Pt(10)
        p.font.color.rgb = YELLOW if i == 0 or i == 3 else TEXT
        p.space_after = Pt(12)

    add_notes(s63,
              "Offer this slide as a permanent desk reference. These 18 commands cover 99% of daily developer workflows across industry.",
              "Keep this cheat sheet handy on your second monitor or taped to your desk until the muscle memory is second nature.",
              "Notice how clean and organized these commands are when categorized by intent.",
              "What lies beyond today's masterclass? Let's look at advanced horizons.",
              None,
              "Remind students that they don't have to memorize every flag; understanding what each category does is the real skill.")

    # SLIDE 64: What to Learn Next & Closing Takeaways
    s64 = base_slide("Looking Forward", "What to Learn Next & Workshop Takeaways", "The continuing engineering journey beyond the fundamentals")
    add_card_box(s64, Inches(0.8), Inches(2.0), Inches(5.8), Inches(4.8), "Advanced Horizons to Explore", PURPLE, CARD, PURPLE)
    tb_nxt = s64.shapes.add_textbox(Inches(1.1), Inches(2.7), Inches(5.2), Inches(3.8))
    tf_nxt = tb_nxt.text_frame
    tf_nxt.word_wrap = True
    nxt_points = [
        "• Interactive Rebase (`git rebase -i`):\nClean, squash, and reorder past commit history before opening PRs.",
        "• Git Stash (`git stash`):\nShelve uncommitted work temporarily to switch contexts.",
        "• Git Bisect (`git bisect`):\nBinary search through hundreds of commits to find the exact commit that introduced a bug.",
        "• Protected Branch Rulesets & CODEOWNERS:\nEnforce multi-person review approvals and require passing CI.",
        "• Dependabot & Secret Scanning:\nAutomated vulnerability detection and security alerts."
    ]
    for i, pnt in enumerate(nxt_points):
        p = tf_nxt.paragraphs[0] if i == 0 else tf_nxt.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT
        p.space_after = Pt(10)

    add_card_box(s64, Inches(6.9), Inches(2.0), Inches(5.6), Inches(4.8), "Core Takeaways & Closing Thought", GREEN, CARD, GREEN)
    tb_cls = s64.shapes.add_textbox(Inches(7.2), Inches(2.7), Inches(5.0), Inches(3.8))
    tf_cls = tb_cls.text_frame
    tf_cls.word_wrap = True
    cls_points = [
        "\"Git records how your code changes over time.",
        "GitHub empowers developers to build together.",
        "Automation gives engineering teams the confidence to deliver world-class software.\"",
        "",
        "YOUR NEXT IMMEDIATE ACTION:",
        "Go create a new GitHub repository, build a feature on a branch, open a Pull Request, and invite a peer to review it!",
        "",
        "Thank you for participating!"
    ]
    for i, pnt in enumerate(cls_points):
        p = tf_cls.paragraphs[0] if i == 0 else tf_cls.add_paragraph()
        p.text = pnt
        p.font.name = FONT_B
        p.font.size = Pt(11.5) if i < 3 else Pt(11)
        p.font.color.rgb = YELLOW if i < 3 else (GREEN if "ACTION" in pnt else TEXT)
        p.font.bold = (i < 3 or "ACTION" in pnt)
        p.space_after = Pt(8)

    add_notes(s64,
              "Deliver the closing inspirational message. Congratulate participants on mastering local Git, remote collaboration, and automated CI/CD.",
              "Version control is the foundation upon which all modern open-source and commercial software is built.",
              "What is the first project you are going to initialize Git in after today's workshop?",
              "Let's review our references and official sources.",
              None,
              "Encourage students not to wait: practice making a real PR today while the concepts are fresh.")

    # SLIDE 65: References & Official Documentation
    s65 = base_slide("References", "Authoritative References & Official Documentation", "Official documentation, literature, and visual attribution")
    add_card_box(s65, Inches(0.8), Inches(2.0), Inches(11.7), Inches(4.8), "Official Sources & Learning Links", BLUE, CARD, BLUE)
    refs = [
        ("Official Git Documentation", "https://git-scm.com/doc  |  Official manual pages, release notes, and reference guides"),
        ("Pro Git Book (2nd Edition)", "https://git-scm.com/book/en/v2  |  By Scott Chacon & Ben Straub (Creative Commons CC BY-NC-SA 3.0)"),
        ("GitHub Documentation Hub", "https://docs.github.com  |  Managing repositories, branches, pull requests, and code review"),
        ("GitHub Actions Workflow Docs", "https://docs.github.com/en/actions  |  Workflow syntax, events, jobs, runners, and security"),
        ("GitHub Code Security", "https://docs.github.com/en/code-security  |  Secret scanning, Dependabot alerts, and push protection"),
        ("Visual Asset Attribution", "Diagrams generated with matplotlib/Pillow in GitHub Primer Dark theme (#0D1117 canvas, #161B22 cards)."),
        ("Brand Assets", "Git logo by Jason Long (CC BY 3.0). GitHub Invertocat mark by GitHub, Inc. (used for educational instruction)."),
    ]
    tb_rf = s65.shapes.add_textbox(Inches(1.1), Inches(2.6), Inches(11.1), Inches(4.0))
    tf_rf = tb_rf.text_frame
    tf_rf.word_wrap = True
    for i, (rt, rd) in enumerate(refs):
        p = tf_rf.paragraphs[0] if i == 0 else tf_rf.add_paragraph()
        p.text = f"{rt:<32} :  {rd}"
        p.font.name = FONT_C
        p.font.size = Pt(9.5)
        p.font.color.rgb = YELLOW if i < 3 else TEXT
        p.space_after = Pt(8)

    add_notes(s65,
              "Provide official documentation links. Encourage students to consult git-scm.com and docs.github.com as their primary factual authorities.",
              "The Pro Git book is free to read online and is the gold standard reference for Git internals.",
              "Thank you everyone for attending! Slides and demo scripts are available in the repository.",
              "Session concludes.",
              None,
              "Point out that all documentation links are also cataloged in REFERENCES.md in the project folder.")

    # Save presentation
    output_path = "Git_GitHub_Masterclass.pptx"
    prs.save(output_path)
    print(f"Successfully generated {output_path} with {len(prs.slides)} slides!")

if __name__ == "__main__":
    build_presentation()
