"""Builds the README diagrams in assets/ (see DIAGRAMS at the end of this file).

1000 wide with large type, shown at full width in the README. The text is turned into
paths, so every device shows the same result.

Needs: Python 3 with Pillow and scour (pip install pillow scour), rsvg-convert (librsvg),
and the fonts Inter (Regular and Bold, .otf) and DejaVu Sans Mono installed.

    python3 scripts/diagrams.py                       # writes into assets/
    python3 scripts/diagrams.py --fonts /path/to/inter --out /tmp/d

--fonts only tells the script where to measure Inter; the drawing uses the installed fonts,
and the script stops if Inter or DejaVu Sans Mono is not installed.
"""
import argparse
import os
import subprocess
import tempfile
from xml.sax.saxutils import escape
from PIL import ImageFont

W, M = 1000, 40
BG, CARD, LINE = "#141A1F", "#1C242B", "#2E3943"
TEXT, SOFT, MUTED = "#FFFFFF", "#E8E1D5", "#9AA4AE"
JADE, AMBER, CLAY, SMOKE = "#0E7A52", "#C98A15", "#B3402F", "#5A6570"
# Lighter tones for text on dark cards (WCAG AA, 4.5:1 or more).
TONE = {JADE: "#3DBE8B", AMBER: "#E5A83A", CLAY: "#E8806E", SMOKE: MUTED}
PILL_TEXT = {AMBER: BG}
SANS, MONO = "Inter", "DejaVu Sans Mono"
FONT_FILES = {400: "Inter-Regular.otf", 700: "Inter-Bold.otf"}
FONT_DIR = "/usr/share/fonts/opentype/inter"
_cache = {}


def width(s, size, weight=400, mono=False):
    if mono:
        return len(s) * size * 0.602
    key = (size, weight)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(os.path.join(FONT_DIR, FONT_FILES[weight]), size)
    return _cache[key].getlength(s)


def wrap(s, size, max_w, weight=400):
    lines, cur = [], ""
    for word in s.split():
        t = (cur + " " + word).strip()
        if width(t, size, weight) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = word
    return lines + [cur]


class Svg:
    def __init__(self, title, alt):
        self.parts, self.title, self.alt, self.y = [], title, alt, 0

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=26, color=TEXT, weight=400, anchor="start", mono=False, spacing=0):
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{MONO if mono else SANS}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}"{ls}>{escape(s)}</text>')

    def para(self, x, y, s, size, max_w, color, lh=1.38, weight=400):
        lines = wrap(s, size, max_w, weight)
        for i, line in enumerate(lines):
            self.text(x, y + i * size * lh, line, size, color, weight)
        return len(lines) * size * lh

    @staticmethod
    def para_h(s, size, max_w, lh=1.38, weight=400):
        return len(wrap(s, size, max_w, weight)) * size * lh

    def rect(self, x, y, w, h, fill=CARD, stroke=LINE, rx=14, dash=False):
        st = f' stroke="{stroke}" stroke-width="2.5"' if stroke else ""
        d = ' stroke-dasharray="8 7"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}{d}/>')

    def bar(self, x, y, h, color, w=9, rx=14):
        """Colour strip on the left edge, clipped to the card's rounded corners."""
        self.clips = getattr(self, "clips", 0) + 1
        cid = f"c{self.clips}"
        self.add(f'<clipPath id="{cid}"><rect x="{x:.1f}" y="{y:.1f}" width="{w + rx:.1f}" height="{h:.1f}" '
                 f'rx="{rx}"/></clipPath><rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h:.1f}" '
                 f'fill="{color}" clip-path="url(#{cid})"/>')

    def harrow(self, x1, x2, y, color=MUTED):
        self.add(f'<line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2 - 14:.1f}" y2="{y:.1f}" stroke="{color}" '
                 f'stroke-width="3.5"/>')
        self.add(f'<path d="M{x2 - 16:.1f} {y - 10:.1f} L{x2:.1f} {y:.1f} L{x2 - 16:.1f} {y + 10:.1f} Z" '
                 f'fill="{color}"/>')

    def varrow(self, x, y1, y2, color=MUTED, dash=False):
        d = ' stroke-dasharray="8 7"' if dash else ""
        self.add(f'<line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2 - 14:.1f}" stroke="{color}" '
                 f'stroke-width="3.5"{d}/>')
        self.add(f'<path d="M{x - 10:.1f} {y2 - 16:.1f} L{x:.1f} {y2:.1f} L{x + 10:.1f} {y2 - 16:.1f} Z" '
                 f'fill="{color}"/>')

    def pill(self, x, y, s, color, size=24):
        w = width(s, size, mono=True) + 34
        self.rect(x, y, w, size + 20, fill=color, stroke=None, rx=(size + 20) / 2)
        self.text(x + w / 2, y + size + 4, s, size, PILL_TEXT.get(color, TEXT), anchor="middle", mono=True)
        return w

    def header(self, kicker, title, sub):
        self.text(M, 62, kicker, 20, MUTED, mono=True, spacing=3)
        self.text(M - 2, 116, title, 46, TEXT, 700)
        self.y = 162 + self.para(M, 162, sub, 26, W - 2 * M, MUTED) - 26 * 1.38 + 36

    def render(self, bottom=44):
        h = int(self.y + bottom)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
                '<defs><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse">'
                '<path d="M40 0H0V40" fill="none" stroke="#FFFFFF" stroke-opacity="0.04"/></pattern></defs>'
                f'<rect width="{W}" height="{h}" fill="{BG}"/><rect width="{W}" height="{h}" fill="url(#g)"/>'
                f'<rect width="8" height="{h}" fill="{JADE}"/>' + "".join(self.parts) + "</svg>")


# 1. The map -----------------------------------------------------------------------------

MAP_ALT = ("Which skill, and when. In order: brainstorm, optional, for an idea whose why or scope is still "
           "open; adopt-method, once per project, sets up the method; cycle, for every change, at one of five "
           "levels: trivial, small, intermediate, full or urgent; delivery, to finish, hands you the git "
           "commands. cycle calls testing, security and data-migration when the change needs them. When "
           "something fails, debugging finds the cause and a failing test, then the fix goes through cycle. "
           "Agents never write to git; one optional exception: a cloud session pushes its own cycle branch.")


def skills_map():
    s = Svg("Which skill, and when", MAP_ALT)
    s.header("CRAFT-SKILLS · THE MAP", "Which skill, and when", "Left to right: the order you usually meet them.")
    steps = [(AMBER, "brainstorm", "OPTIONAL", "An idea whose why or scope is still open"),
             (JADE, "adopt-method", "ONCE", "Sets up the method in the project"),
             (JADE, "cycle", "EVERY CHANGE", "Five levels, trivial to full, or urgent"),
             (SMOKE, "delivery", "TO FINISH", "Hands you the git commands")]
    gap = 30
    bw = (W - 2 * M - 3 * gap) / 4
    top = s.y
    bh = 120 + max(s.para_h(d, 22, bw - 44) for *_, d in steps) + 24
    for i, (c, name, tier, desc) in enumerate(steps):
        x = M + i * (bw + gap)
        s.rect(x, top, bw, bh, fill="#0E1317" if c == SMOKE else CARD)
        s.bar(x, top, bh, c)
        s.text(x + 24, top + 40, tier, 16, MUTED, mono=True, spacing=1)
        s.pill(x + 22, top + 56, name, c, 19 if len(name) > 10 else 21)
        s.para(x + 24, top + 140, desc, 22, bw - 44, SOFT)
        if i < 3:
            s.harrow(x + bw + 3, x + bw + gap - 3, top + bh / 2)
    cx = M + 2 * (bw + gap) + bw / 2

    sy = top + bh + 74
    s.varrow(cx, top + bh + 4, sy, JADE, dash=True)
    s.text(cx - 16, top + bh + 46, "calls when needed", 20, TONE[JADE], anchor="end")
    s.rect(M, sy, W - 2 * M, 156, fill="none", stroke=JADE, dash=True)
    items = [("testing", "What to test"), ("security", "Auth, personal data, money"),
             ("data-migration", "Schema and data changes")]
    pad, g = 18, 18
    iw = (W - 2 * M - 2 * pad - 2 * g) / 3
    for i, (n, d) in enumerate(items):
        x = M + pad + i * (iw + g)
        s.rect(x, sy + 20, iw, 116)
        s.text(x + iw / 2, sy + 68, n, 24, TEXT, anchor="middle", mono=True)
        s.text(x + iw / 2, sy + 106, d, 21, MUTED, anchor="middle")

    dy = sy + 156 + 60
    s.text(M, dy, "WHEN SOMETHING FAILS", 18, MUTED, mono=True, spacing=3)
    dy += 22
    dbg = "Finds the cause and writes a failing test first. Then the fix goes through cycle."
    dh = 106 + s.para_h(dbg, 24, W - 2 * M - 56) - 24 * 1.38 + 34
    s.rect(M, dy, W - 2 * M, dh)
    s.bar(M, dy, dh, CLAY)
    s.pill(M + 28, dy + 24, "debugging", CLAY, 22)
    s.para(M + 28, dy + 106, dbg, 24, W - 2 * M - 56, SOFT)
    s.y = dy + dh + 50
    s.y += s.para(M, s.y, "Agents never write to git: every commit and release is yours. One optional exception: "
                  "a cloud session pushes its own cycle branch.", 22, W - 2 * M, MUTED)
    return s


# 2. The first message, step by step -------------------------------------------------------

STARTS_ALT = ("When you call a skill, step by step. 1. It looks first, without asking: instructions, BACKLOG, "
              "open questions, briefs and code. 2. It works out where your request stands: clear, business unclear "
              "or existing system. 3. Its first message has "
              "four parts: what it understood, in your words or as assumptions with a reason; what it found in the "
              "project; where this stands, with the level, or for adopt-method what it detected and the mode it "
              "recommends; and one thing: a question, up to four closed ones, or the next step it takes. 4. You "
              "answer: yes takes every recommendation, or change only what differs; open questions in your own "
              "words. If cycle asked nothing and no assumption is costly, it goes on. 5. It stops asking and "
              "writes when nothing has to be invented, the limit is reached, or you say start.")


def how_it_starts():
    s = Svg("When you call a skill", STARTS_ALT)
    s.header("CRAFT-SKILLS · STEP BY STEP", "When you call a skill",
             "brainstorm, adopt-method and cycle follow the same protocol.")
    steps = [
        ("It looks first, without asking", ["Instructions, BACKLOG, open questions, briefs and code."]),
        ("It works out where your request stands", ["Clear, business unclear or existing system."]),
        ("Its first message has four parts", [
            "What it understood: your words, or its assumptions with a reason.",
            "What it found in the project, if it changes something.",
            "Where this stands, with the level. adopt-method shows what it detected and the mode it recommends.",
            "One thing: a question, up to four closed ones, or the next step it takes."]),
        ("You answer", ["\"Yes\" takes every recommendation, or change only what differs.",
                        "Open questions: in your own words.",
                        "If cycle asked nothing and no assumption is costly, it goes on."]),
        ("It stops asking and writes", ["When nothing has to be invented, the limit is reached, or you say "
                                        "\"start\"."]),
    ]
    tx = M + 100
    inner = W - M - tx - 30
    for n, (title, lines) in enumerate(steps, 1):
        bullets = len(lines) > 1
        bi = inner - (22 if bullets else 0)
        hb = sum(s.para_h(t, 23, bi) + (6 if bullets else 0) for t in lines)
        h = 62 + 40 + hb + 10
        y0 = s.y
        s.rect(M, y0, W - 2 * M, h)
        s.add(f'<circle cx="{M + 50}" cy="{y0 + 52}" r="26" fill="{JADE}"/>')
        s.text(M + 50, y0 + 61, str(n), 26, TEXT, 700, anchor="middle")
        s.text(tx, y0 + 62, title, 30, TEXT, 700)
        yy = y0 + 62 + 42
        for t in lines:
            if bullets:
                s.add(f'<circle cx="{tx + 6}" cy="{yy - 8}" r="4.5" fill="{TONE[JADE]}"/>')
                yy += s.para(tx + 22, yy, t, 23, bi, SOFT) + 6
            else:
                yy += s.para(tx, yy, t, 23, bi, SOFT)
        s.y = y0 + h
        if n < len(steps):
            s.varrow(W / 2, s.y + 4, s.y + 40)
            s.y += 44
    return s


# 3. Where the request stands --------------------------------------------------------------

STANDS_ALT = ("Where your request stands. The skill looks at the project first and says it in one line you can "
              "correct. Clear: no system yet, and one concrete example can be written; it goes to cycle. Business "
              "unclear: the example would need invented business facts; it goes to brainstorm first. Existing "
              "system: code already in use; it follows the same two paths, with safety-net tests before changing "
              "code. If the "
              "method is not set up in the project yet, adopt-method comes first.")


def request_stands():
    s = Svg("Where your request stands", STANDS_ALT)
    s.header("CRAFT-SKILLS · WHERE IT STANDS", "Where your request stands",
             "The skill looks at the project first and says it in one line you can correct.")
    cols = [(JADE, "Clear", "cycle", "No system yet, and one concrete example can be written."),
            (AMBER, "Business unclear", "brainstorm", "The example would need invented business facts."),
            (CLAY, "Existing system", "either path", "Code already in use. Then clear or unclear, like the "
             "other two, with safety-net tests before changing code.")]
    gap = 24
    cw = (W - 2 * M - 2 * gap) / 3
    inner = cw - 52
    bh = 100 + max(s.para_h(d, 23, inner) for *_, d in cols) + 76
    y0 = s.y
    for i, (c, title, dest, desc) in enumerate(cols):
        x = M + i * (cw + gap)
        s.rect(x, y0, cw, bh, stroke=c)
        s.text(x + 26, y0 + 54, title, 27, TEXT, 700)
        s.para(x + 26, y0 + 100, desc, 23, inner, SOFT)
        s.text(x + 26, y0 + bh - 32, "→ " + dest, 24, TONE[c], mono=True)
    s.y = y0 + bh + 30
    s.rect(M, s.y, W - 2 * M, 84, fill="#0E1317")
    s.text(M + 26, s.y + 52, "Method not set up in the project yet?", 23, SOFT, 700)
    s.text(W - M - 26, s.y + 52, "→ adopt-method first", 23, TONE[JADE], anchor="end", mono=True)
    s.y += 84
    return s


# 4. What each skill asks ------------------------------------------------------------------

ASKS_ALT = ("What each skill asks you, only what the project cannot answer. brainstorm, no fixed limit: the "
            "problem and who has it, what success looks like, how much time it is worth, what is left out; a "
            "summary every five questions. adopt-method, 12 questions or short rounds: stack and languages, data "
            "sensitivity and git flow, and where each document goes; it proposes a docs structure if you have "
            "none. cycle at trivial, small and urgent level: no questions, it states the level and works. cycle "
            "at intermediate level, up to 3: the problem, one concrete example, what is left out. cycle at full "
            "level, up to 6: the same three, what must never happen, odd cases and terms. Closed questions can "
            "come together, up to four, each with a recommended answer; a block counts as one question. The pace "
            "does not change these limits.")


def what_it_asks():
    s = Svg("What each skill asks you", ASKS_ALT)
    s.header("CRAFT-SKILLS · QUESTIONS", "What each skill asks you", "Only what the project cannot answer.")
    rows = [
        (AMBER, "brainstorm", "no fixed limit", ["The problem and who has it", "What success looks like",
                                                "How much time it is worth", "What is left out"],
         "A summary every five questions."),
        (JADE, "adopt-method", "12 or rounds", ["Stack and languages", "Data sensitivity, git flow",
                                              "Where each document goes"],
         "It proposes a docs structure if you have none."),
        (SMOKE, "cycle · trivial, small, urgent", "none", ["It states the level and works."], None),
        (JADE, "cycle · intermediate", "up to 3", ["The problem", "One concrete example", "What is left out"], None),
        (CLAY, "cycle · full", "up to 6", ["The same three", "What must never happen", "Odd cases and terms"], None),
    ]
    left_w = 380
    rx = M + left_w
    rw = W - M - rx - 28
    for c, name, limit, items, note in rows:
        y0 = s.y
        name_lines = wrap(name, 26, left_w - 50, 700)
        left_h = 48 + len(name_lines) * 34 + 30
        nh = s.para_h(note, 21, rw) + 8 if note else 0
        h = max(52 + len(items) * 36 + nh, left_h)
        s.rect(M, y0, W - 2 * M, h)
        s.bar(M, y0, h, c)
        for i, ln in enumerate(name_lines):
            s.text(M + 30, y0 + 48 + i * 34, ln, 26, TEXT, 700)
        s.text(M + 30, y0 + 48 + len(name_lines) * 34 + 4, limit, 22, TONE[c], mono=True)
        for i, it in enumerate(items):
            yy = y0 + 50 + i * 36
            s.add(f'<circle cx="{rx + 6:.1f}" cy="{yy - 8:.1f}" r="4.5" fill="{TONE[c]}"/>')
            s.text(rx + 22, yy, it, 23, SOFT)
        if note:
            s.para(rx, y0 + 50 + len(items) * 36 + 4, note, 21, rw, MUTED)
        s.y = y0 + h + 18
    s.y += 10
    s.y += s.para(M, s.y + 14, "Closed questions can come together, up to four, each with a recommended answer. "
                  "A block counts as one question. The pace does not change these limits.", 23, W - 2 * M, MUTED)
    return s


# 5. A cycle, step by step -----------------------------------------------------------------

CYCLE_ALT = ("A cycle, step by step, with who does each step. 1. Branch: if the project uses branches, you "
             "create it before any document. 2. Context: the main "
             "session plays back what it understood and asks what is missing. 3. Spec: the planner writes it; the "
             "goldfish reviews it without context. 4. Approval: you reply approved. 5. Plan with the test list: "
             "the planner writes it; the goldfish reviews it and you approve it; at intermediate level spec and "
             "plan are one document, reviewed and approved once. 6. Build: the developer works test by test, red, green, refactor. 7. "
             "Verification: the main session runs every check. 8. Code review: the code reviewer reads the diff, "
             "spec, plan and verification, without the conversation, two rounds at most. 9. Close: the closer updates status, BACKLOG and the cycle "
             "log and proposes an ADR. Then delivery: you run the git commands. Trivial, small and urgent levels "
             "skip steps 2 to 5; trivial also skips the code review and the close. Urgent fixes first "
             "and adds the regression test before closing. At fast pace, planning stays the same; at intermediate "
             "level the developer does every step in one run, and intermediate and small get one code-review "
             "round; a change in a critical area is never "
             "affected.")


def cycle_flow():
    s = Svg("A cycle, step by step", CYCLE_ALT)
    s.header("CRAFT-SKILLS · CYCLE", "A cycle, step by step", "Who does each step. Whoever writes never "
             "reviews their own work.")
    who = {"you": (AMBER, "you"), "main": (SMOKE, "main session"), "planner": (JADE, "planner"),
           "goldfish": (CLAY, "goldfish"), "dev": (JADE, "developer"), "rev": (CLAY, "code-reviewer"),
           "closer": (JADE, "closer")}
    rows = [  # (number in cycle/SKILL.md, step, who, what)
        ("1", "Branch", "you", "If the project uses branches: created before any document."),
        ("2", "Context", "main", "Plays back what it understood; asks only what is missing."),
        ("3", "Spec", "planner", "Problem, scope, criteria (Given / When / Then), risks."),
        ("", "Spec review", "goldfish", "Reads only the spec, without the conversation."),
        ("4", "Approval", "you", "You reply \"approved\". Nothing moves without it."),
        ("5", "Plan", "planner", "Small steps and the test list; reviewed by the goldfish, approved by you."),
        ("6", "Build", "dev", "Test by test: red, green, refactor."),
        ("7", "Verification", "main", "Tests, lint, types and coverage, on a non-production setup."),
        ("8", "Code review", "rev", "Reads the diff, spec, plan and verification, without the conversation. "
         "Two rounds at most."),
        ("9", "Close", "closer", "Status, BACKLOG, cycle log; proposes an ADR."),
        ("", "Delivery", "you", "You run the git commands."),
    ]
    name_w, who_w = 230, 220
    tx = M + 70 + name_w
    dx = tx + who_w
    dw = W - M - dx - 24
    for num, step, k, desc in rows:
        c, label = who[k]
        h = max(76, 30 + s.para_h(desc, 21, dw) + 14)
        y0 = s.y
        s.rect(M, y0, W - 2 * M, h, fill="#0E1317" if k == "you" else CARD)
        if num:
            s.text(M + 36, y0 + h / 2 + 8, num, 22, MUTED, mono=True, anchor="middle")
        s.text(M + 70, y0 + h / 2 + 9, step, 24, TEXT, 700)
        pw = width(label, 18, mono=True) + 28
        s.rect(tx, y0 + h / 2 - 17, pw, 34, fill=c, stroke=None, rx=17)
        s.text(tx + pw / 2, y0 + h / 2 + 6, label, 18, PILL_TEXT.get(c, TEXT), anchor="middle", mono=True)
        s.para(dx, y0 + h / 2 + 7 - (s.para_h(desc, 21, dw) - 21 * 1.38) / 2, desc, 21, dw, SOFT)
        s.y = y0 + h + 10
    s.y += 14
    s.y += s.para(M, s.y + 10, "Trivial, small and urgent levels skip steps 2 to 5; trivial also skips the code "
                  "review and the close. At intermediate level, spec and plan are one document, reviewed and approved "
                  "once. Urgent fixes first and adds the regression test before closing. At fast pace, planning stays "
                  "the same; at intermediate level the developer does every step in one run, and intermediate and "
                  "small get one code-review round; a change in a critical area is never affected.",
                  22, W - 2 * M, MUTED)
    return s


# 6. What gets created ---------------------------------------------------------------------

CREATED_ALT = ("What gets created in your project. At the start: AGENTS.md and CLAUDE.md, the rules any agent "
               "follows; docs/status.md, where work stopped and the next step; docs/BACKLOG.md, prioritized "
               "pending work, 40 lines at most for the status; docs/README.md, the index; docs/decisions, one ADR per decision, starting with 0001; "
               ".claude/rules, rules per area; .claude/agents, the five agents of the cycle; .claude/settings.json "
               "and .claude/hooks, local guards. When "
               "needed: docs/spec, one folder per cycle; docs/ideas, briefs from brainstorm; docs/questions.md, "
               "open questions; docs/design, data design, threat model and architecture.md; docs/debug, bug "
               "investigations; docs/cycle-log.md, one line per cycle; docs/reference and docs/archive, client "
               "documents and closed reviews. If your project already has a structure, "
               "adopt-method maps it instead.")


def what_gets_created():
    s = Svg("What gets created", CREATED_ALT)
    s.header("CRAFT-SKILLS · YOUR PROJECT", "What gets created", "Only the essentials at the start; the rest "
             "appears the first time it is needed.")
    groups = [
        ("AT THE START", JADE, [
            ("AGENTS.md, CLAUDE.md", "Rules any agent follows, and what to read first"),
            ("docs/README.md", "Index of the documents"),
            ("docs/status.md", "Where work stopped, next step (40 lines max)"),
            ("docs/BACKLOG.md", "Prioritized pending work"),
            ("docs/decisions/", "One ADR per decision, starting with 0001"),
            (".claude/rules/", "Rules per area: git, testing, security…"),
            (".claude/agents/", "The five agents of the cycle"),
            (".claude/settings.json", "Local guards: git lock, forbidden paths"),
            (".claude/hooks/", "git_guard.py, the git lock as you chose it"),
        ]),
        ("WHEN NEEDED", AMBER, [
            ("docs/spec/NNN-topic/", "One folder per cycle: context, spec, plan"),
            ("docs/ideas/", "Briefs from brainstorm"),
            ("docs/questions.md", "Open questions, with date and answer"),
            ("docs/design/", "Data design, threat model, architecture.md"),
            ("docs/debug/", "Bug investigations"),
            ("docs/cycle-log.md", "One line per cycle"),
            ("docs/reference/, archive/", "Client documents; closed reviews"),
        ]),
    ]
    name_w = 360
    for title, c, items in groups:
        y0 = s.y
        h = 70 + len(items) * 52 + 10
        s.rect(M, y0, W - 2 * M, h)
        s.bar(M, y0, h, c)
        s.text(M + 32, y0 + 46, title, 19, TONE[c], mono=True, spacing=3)
        for i, (n, d) in enumerate(items):
            yy = y0 + 98 + i * 52
            if i:
                s.add(f'<line x1="{M + 32}" y1="{yy - 34}" x2="{W - M - 28}" y2="{yy - 34}" stroke="{LINE}" '
                      f'stroke-width="1.5"/>')
            s.text(M + 32, yy, n, 21, TEXT, mono=True)
            s.text(M + 32 + name_w, yy, d, 22, SOFT)
        s.y = y0 + h + 22
    s.y += 4
    s.y += s.para(M, s.y + 10, "Already have a structure? adopt-method maps it instead of moving your files.",
                  22, W - 2 * M, MUTED)
    return s


# 7. Which pace ----------------------------------------------------------------------------

PACE_ALT = ("Which pace. First: does the change touch a critical area, such as money, "
            "permissions, personal data, a migration with production data or secrets? If yes, standard, always, "
            "even in a fast project. If not: does the project have users in production, or would a mistake be "
            "costly to correct? If yes, standard. If not, for example a prototype, an internal tool or a project "
            "with no users yet, fast. At fast pace, planning stays as in standard: questions, spec, plan, the "
            "goldfish review and your approval. Only building is faster: at intermediate level the developer does "
            "every step in one run, and at intermediate and small level the code review gets one round, after "
            "which you accept or dismiss each finding.")


def which_pace():
    s = Svg("Which pace", PACE_ALT)
    s.header("CRAFT-SKILLS · PACE", "Which pace",
             "Fast plans as in standard and builds faster.")
    qs = [("Does the change touch a critical area?", "Money, permissions, personal data, secrets…",
           "standard, always"),
          ("Users in production, or a costly mistake?", "A defect that reaches users costs more.",
           "standard")]
    for i, (q, hint, yes) in enumerate(qs, 1):
        y0 = s.y
        h = 132
        s.rect(M, y0, W - 2 * M, h)
        s.add(f'<circle cx="{M + 48}" cy="{y0 + 50}" r="24" fill="{JADE}"/>')
        s.text(M + 48, y0 + 59, str(i), 24, TEXT, 700, anchor="middle")
        s.text(M + 92, y0 + 58, q, 27, TEXT, 700)
        s.text(M + 92, y0 + 98, hint, 21, MUTED)
        bx = W - M - 262
        s.rect(bx, y0 + 30, 236, 72, fill=BG, stroke=TONE[CLAY])
        s.text(bx + 118, y0 + 60, "YES", 18, MUTED, anchor="middle", mono=True, spacing=2)
        s.text(bx + 118, y0 + 88, yes, 20, TONE[CLAY], anchor="middle", mono=True)
        s.y = y0 + h
        s.varrow(W / 2 - 120, s.y + 4, s.y + 44)
        s.text(W / 2 - 100, s.y + 32, "no", 20, MUTED, mono=True)
        s.y += 48
    y0 = s.y
    s.rect(M, y0, W - 2 * M, 96, stroke=TONE[JADE])
    s.text(M + 32, y0 + 44, "Prototype, internal tool, no users yet", 25, TEXT, 700)
    s.text(M + 32, y0 + 76, "A mistake is cheap to correct.", 21, MUTED)
    s.text(W - M - 32, y0 + 62, "fast", 26, TONE[JADE], anchor="end", mono=True)
    s.y = y0 + 96 + 34
    cols = [(JADE, "Same at both paces", ["Questions before the spec", "Spec and plan", "Goldfish review",
                                         "Your \"approved\"", "Verification; you run git"]),
            (AMBER, "Faster at fast pace", ["Intermediate: the developer does every step in one run",
                                           "Intermediate and small: one code-review round; you accept or "
                                           "dismiss each finding"])]
    gap = 24
    cw = (W - 2 * M - gap) / 2
    y0 = s.y
    heights = []
    for c, title, items in cols:
        heights.append(70 + sum(s.para_h(it, 22, cw - 74) + 8 for it in items) + 14)
    h = max(heights)
    for i, (c, title, items) in enumerate(cols):
        x = M + i * (cw + gap)
        s.rect(x, y0, cw, h)
        s.bar(x, y0, h, c)
        s.text(x + 30, y0 + 46, title, 23, TONE[c], 700)
        yy = y0 + 88
        for it in items:
            s.add(f'<circle cx="{x + 36:.1f}" cy="{yy - 8:.1f}" r="4.5" fill="{TONE[c]}"/>')
            yy += s.para(x + 52, yy, it, 22, cw - 74, SOFT) + 8
    s.y = y0 + h + 28
    s.y += s.para(M, s.y + 10, "You can switch for one cycle: \"this cycle in fast\" or \"in standard\".", 22,
                  W - 2 * M, MUTED)
    return s


DIAGRAMS = [("skills-map", skills_map), ("how-it-starts", how_it_starts),
            ("request-stands", request_stands), ("what-it-asks", what_it_asks),
            ("cycle-flow", cycle_flow), ("which-pace", which_pace), ("what-gets-created", what_gets_created)]


def accessible(svg_text, title, alt):
    """rsvg-convert drops the title; put it back with role and label."""
    i = svg_text.index(">", svg_text.index("<svg")) + 1
    head = svg_text[:i - 1] + f' role="img" aria-label="{escape(alt, {chr(34): "&quot;"})}">'
    return head + f"<title>{escape(title)}</title>" + svg_text[i:]


def check_fonts():
    """rsvg-convert draws with installed fonts and substitutes silently; fail instead."""
    found = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True).stdout
    missing = [f for f in (SANS, MONO) if f not in found]
    if missing:
        raise SystemExit(f"Install these fonts first: {', '.join(missing)}")


def build(out):
    check_fonts()
    os.makedirs(out, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for name, fn in DIAGRAMS:
            svg = fn()
            src, paths, small = (os.path.join(tmp, f"{name}{k}.svg") for k in (".src", ".paths", ".min"))
            with open(src, "w") as f:
                f.write(svg.render())
            subprocess.run(["rsvg-convert", "-f", "svg", src, "-o", paths], check=True)
            subprocess.run(["scour", "-i", paths, "-o", small, "--enable-viewboxing", "--enable-id-stripping",
                            "--shorten-ids", "--remove-metadata", "--strip-xml-prolog", "--set-precision=4",
                            "-q"], check=True)
            with open(small) as f:
                text = f.read()
            with open(os.path.join(out, f"{name}.svg"), "w") as f:
                f.write(accessible(text, svg.title, svg.alt))


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=os.path.join(here, "..", "assets"))
    ap.add_argument("--fonts", default=FONT_DIR, help="folder with Inter-Regular.otf and Inter-Bold.otf")
    args = ap.parse_args()
    FONT_DIR = args.fonts
    build(args.out)
