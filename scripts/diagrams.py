"""Builds the README diagrams: assets/skills-map.svg, how-it-starts.svg, what-it-asks.svg.

540 wide so the text stays legible on a phone. The text is turned into paths, so every
device shows the same result.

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

W, M = 540, 24
BG, CARD, LINE = "#141A1F", "#1C242B", "#2E3943"
TEXT, SOFT, MUTED = "#FFFFFF", "#E8E1D5", "#9AA4AE"
JADE, AMBER, CLAY, SMOKE = "#0E7A52", "#C98A15", "#B3402F", "#5A6570"
# Lighter tones for text on dark cards (WCAG AA, 4.5:1 or more).
TEXT_TONE = {JADE: "#3DBE8B", AMBER: "#E5A83A", CLAY: "#E8806E", SMOKE: MUTED}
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

    def text(self, x, y, s, size=20, color=TEXT, weight=400, anchor="start", mono=False, spacing=0):
        ls = f' letter-spacing="{spacing}"' if spacing else ""
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-family="{MONO if mono else SANS}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{color}" text-anchor="{anchor}"{ls}>{escape(s)}</text>')

    def para(self, x, y, s, size, max_w, color, lh=1.42, weight=400):
        lines = wrap(s, size, max_w, weight)
        for i, line in enumerate(lines):
            self.text(x, y + i * size * lh, line, size, color, weight)
        return len(lines) * size * lh

    @staticmethod
    def para_h(s, size, max_w, lh=1.42, weight=400):
        return len(wrap(s, size, max_w, weight)) * size * lh

    def rect(self, x, y, w, h, fill=CARD, stroke=LINE, rx=12, dash=False):
        st = f' stroke="{stroke}" stroke-width="2"' if stroke else ""
        d = ' stroke-dasharray="6 6"' if dash else ""
        self.add(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{st}{d}/>')

    def bar(self, y, h, color):
        self.add(f'<rect x="{M}" y="{y:.1f}" width="7" height="{h:.1f}" rx="3.5" fill="{color}"/>')

    def arrow(self, color=SMOKE, dash=False, n=26):
        x, y1, y2 = W / 2, self.y, self.y + n
        d = ' stroke-dasharray="6 6"' if dash else ""
        self.add(f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2 - 11}" stroke="{color}" stroke-width="3"{d}/>')
        self.add(f'<path d="M{x - 8} {y2 - 13} L{x} {y2} L{x + 8} {y2 - 13} Z" fill="{color}"/>')
        self.y = y2

    def pill(self, x, y, s, color, size=19):
        w = width(s, size, mono=True) + 28
        self.rect(x, y, w, size + 16, fill=color, stroke=None, rx=(size + 16) / 2)
        self.text(x + w / 2, y + size + 2, s, size, PILL_TEXT.get(color, TEXT), anchor="middle", mono=True)

    def header(self, kicker, title, sub):
        self.text(M, 52, kicker, 15, MUTED, mono=True, spacing=2)
        self.text(M - 1, 94, title, 31, TEXT, 700)
        self.y = 132 + self.para(M, 132, sub, 19, W - 2 * M, MUTED) + 4

    def tag(self, s):
        self.y += 20
        self.text(M, self.y + 14, s, 16, MUTED, mono=True, spacing=2)
        self.y += 28

    def render(self, bottom=30):
        h = int(self.y + bottom)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
                '<defs><pattern id="g" width="32" height="32" patternUnits="userSpaceOnUse">'
                '<path d="M32 0H0V32" fill="none" stroke="#FFFFFF" stroke-opacity="0.04"/></pattern></defs>'
                f'<rect width="{W}" height="{h}" fill="{BG}"/><rect width="{W}" height="{h}" fill="url(#g)"/>'
                f'<rect width="5" height="{h}" fill="{JADE}"/>' + "".join(self.parts) + "</svg>")


PAD = 22
INNER = W - 2 * M - 2 * PAD


def skill_card(s, accent, name, tier, body, note=None, fill=CARD):
    y0 = s.y
    h = 20 + 35 + 30 + s.para_h(body, 20, INNER) + (4 + s.para_h(note, 18, INNER) if note else 0) + 14
    s.rect(M, y0, W - 2 * M, h, fill=fill)
    s.bar(y0, h, accent)
    s.pill(M + PAD, y0 + 18, name, accent)
    if tier:
        s.text(W - M - PAD, y0 + 41, tier, 16, MUTED, anchor="end", mono=True, spacing=1)
    yy = y0 + 18 + 35 + 30
    yy += s.para(M + PAD, yy, body, 20, INNER, SOFT)
    if note:
        s.para(M + PAD, yy + 4, note, 18, INNER, MUTED)
    s.y = y0 + h


MAP_ALT = ("Which skill, and when. brainstorm, optional: an idea whose why or scope is still open; you get an "
           "approved brief. adopt-method, once: sets up the method in a new or existing project. cycle, every "
           "change, at one of five levels: trivial, small, intermediate, full or urgent; it calls testing, "
           "security and data-migration when the change needs them. delivery, to finish: explains the changes "
           "and hands you the git commands. When something fails, debugging finds the cause and a failing test, "
           "then the fix goes through cycle. Agents never write to git; one optional exception: a cloud session "
           "pushes its own cycle branch.")


def skills_map():
    s = Svg("Which skill, and when", MAP_ALT)
    s.header("CRAFT-SKILLS · THE MAP", "Which skill, and when", "Top to bottom: the order you usually meet them.")
    skill_card(s, AMBER, "brainstorm", "OPTIONAL", "An idea whose why or scope is still open.",
               "You get an approved brief.")
    s.arrow()
    skill_card(s, JADE, "adopt-method", "ONCE", "Sets up the method in a new or existing project.",
               "You get instructions, rules, agents and a place for each document.")
    s.arrow()
    skill_card(s, JADE, "cycle", "EVERY CHANGE", "Every feature or change, at one of five levels: trivial, "
               "small, intermediate, full or urgent.", "Spec, plan, tests and a review without context when the "
               "level needs them.")
    s.arrow(JADE, dash=True, n=22)
    items = [("testing", "what to test"), ("security", "auth, personal data, money"),
             ("data-migration", "schema and data changes")]
    y0 = s.y
    rh = 46
    s.rect(M, y0, W - 2 * M, rh * len(items) + 14, stroke=JADE, dash=True)
    for i, (n, d) in enumerate(items):
        yy = y0 + 36 + i * rh
        s.text(M + PAD, yy, n, 18, TEXT, mono=True)
        s.text(W - M - PAD, yy, d, 18, MUTED, anchor="end")
    s.y = y0 + rh * len(items) + 14
    s.y += 8 + s.para(M, s.y + 22, "Called by cycle when the change needs them.", 18, W - 2 * M, MUTED)
    s.y += 12
    s.arrow()
    skill_card(s, SMOKE, "delivery", "TO FINISH", "Explains your changes and hands you the git commands to run.",
               fill="#0E1317")
    s.tag("WHEN SOMETHING FAILS")
    skill_card(s, CLAY, "debugging", "SIDE ENTRY", "Finds the cause and writes a failing test first. "
               "Then the fix goes through cycle.")
    s.y += 30
    s.y += s.para(M, s.y, "Agents never write to git: every commit and release is yours. One optional "
                  "exception: a cloud session pushes its own cycle branch.", 18, W - 2 * M, MUTED)
    return s


STARTS_ALT = ("When you call a skill: brainstorm, adopt-method and cycle follow the same protocol. 1. It looks first, "
              "without asking: instructions, BACKLOG, open questions, briefs and code. 2. It says where your "
              "request stands, in one line you can correct; if the method is not set up yet, adopt-method comes first. Clear, when there is no system yet and one concrete "
              "example can be written, goes to cycle; business unclear, when the example would need invented "
              "facts, goes to brainstorm; an existing system goes to cycle as above, "
              "with safety-net tests before changing code. 3. Its first message has four parts: "
              "what it understood, what it found, where this stands (adopt-method shows what it detected and the mode it recommends), and one thing: a question, up to four closed "
              "ones, or the next step it takes. 4. You answer: yes takes every recommendation, or change only "
              "what differs; open questions in your own words. If cycle asked nothing and no assumption is costly, it goes on. 5. It stops "
              "asking and writes when nothing has to be invented, the limit is reached, or you say start.")


def how_it_starts():
    s = Svg("When you call a skill", STARTS_ALT)
    s.header("CRAFT-SKILLS · FIRST MESSAGE", "When you call a skill",
             "brainstorm, adopt-method and cycle follow the same protocol.")
    tx = M + 62
    inner = W - M - tx - PAD

    def step(n, title, body=None, bullets=(), extra=None):
        y0 = s.y
        hb = (s.para_h(body, 19, inner) if body else 0) + sum(s.para_h(b, 19, inner - 16) + 4 for b in bullets)
        th = s.para_h(title, 22, inner, 1.25, 700)
        h = 26 + th + 12 + hb + (extra[0] if extra else 0) + 14
        s.rect(M, y0, W - 2 * M, h)
        s.add(f'<circle cx="{M + 32}" cy="{y0 + 40}" r="17" fill="{JADE}"/>')
        s.text(M + 32, y0 + 47, str(n), 19, TEXT, 700, anchor="middle")
        yy = y0 + 46 + s.para(tx, y0 + 46, title, 22, inner, TEXT, 1.25, 700) - 22 * 1.25 + 30
        if body:
            yy += s.para(tx, yy, body, 19, inner, SOFT)
        for b in bullets:
            s.add(f'<circle cx="{tx + 4}" cy="{yy - 6}" r="3" fill="{JADE}"/>')
            yy += s.para(tx + 16, yy, b, 19, inner - 16, SOFT) + 4
        if extra:
            extra[1](yy)
        s.y = y0 + h

    step(1, "It looks first, without asking", "Instructions, BACKLOG, open questions, briefs and code.")
    s.arrow()
    rows = [(JADE, "Clear", "cycle", "No system yet, and one concrete example can be written."),
            (AMBER, "Business unclear", "brainstorm", "The example would need invented business facts."),
            (CLAY, "Existing system", "cycle", "Code already in use. As above, with safety-net tests before "
             "changing code.")]
    rx, rw = M + 14, W - 2 * M - 28
    heights = [28 + 10 + s.para_h(d, 17, rw - 32) + 10 for *_, d in rows]

    def draw_rows(yy):
        y = yy - 2
        for (c, t, dest, d), hh in zip(rows, heights):
            s.rect(rx, y, rw, hh, fill=BG, stroke=c)
            s.text(rx + 16, y + 30, t, 18, TEXT, 700)
            s.text(rx + rw - 16, y + 30, "→ " + dest, 17, TEXT_TONE[c], anchor="end", mono=True)
            s.para(rx + 16, y + 56, d, 17, rw - 32, MUTED)
            y += hh + 8

    step(2, "It says where your request stands", "One line with its reason. You can correct it. If the method "
         "is not set up yet, adopt-method comes first.",
         extra=(sum(heights) + 8 * len(rows) + 4, draw_rows))
    s.arrow()
    step(3, "Its first message has four parts", bullets=[
        "What it understood: your words, or its assumptions with a reason.",
        "What it found in the project, if it changes something.",
        "Where this stands, with the level. adopt-method shows what it detected and the mode it recommends.",
        "One thing: a question, up to four closed ones, or the next step it takes.",
    ])
    s.arrow()
    step(4, "You answer", "\"Yes\" takes every recommendation, or change only what differs. Open questions: "
         "in your own words. If cycle asked nothing and no assumption is costly, it goes on.")
    s.arrow()
    step(5, "It stops asking and writes", "When nothing has to be invented, the limit is reached, or you say "
         "\"start\".")
    return s


ASKS_ALT = ("What each skill asks you, only what the project cannot answer. brainstorm, no fixed limit: the "
            "problem and who has it, what success looks like, how much time it is worth, what is left out; a "
            "summary every five questions. adopt-method, 12 questions or short rounds: stack, languages, data "
            "sensitivity, git flow, and where each document goes; it proposes a docs structure if you have none. "
            "cycle at trivial, small and urgent level: no questions, it states the level and works. cycle at "
            "intermediate level, up to 3: the problem, one concrete example, what is left out. cycle at full "
            "level, up to 6: the same three, what must never happen, odd cases and terms. Closed questions can "
            "come together, up to four, each with a recommended answer; a block counts as one question.")


def what_it_asks():
    s = Svg("What each skill asks you", ASKS_ALT)
    s.header("CRAFT-SKILLS · QUESTIONS", "What each skill asks you", "Only what the project cannot answer.")
    rows = [
        (AMBER, "brainstorm", "no fixed limit", ["The problem and who has it", "What success looks like",
                                                "How much time it is worth", "What is left out"],
         "A summary every five questions."),
        (JADE, "adopt-method", "12 or rounds", ["Stack and languages", "Data sensitivity and git flow",
                                              "Where each document goes"],
         "It proposes a docs structure if you have none."),
        (SMOKE, "cycle: trivial, small, urgent", "none", ["It states the level and works."], None),
        (JADE, "cycle: intermediate", "up to 3", ["The problem", "One concrete example", "What is left out"], None),
        (CLAY, "cycle: full", "up to 6", ["The same three", "What must never happen", "Odd cases and terms"], None),
    ]
    for c, name, limit, items, note in rows:
        y0 = s.y
        nh = 4 + s.para_h(note, 17, INNER) if note else 0
        stacked = width(name, 20, 700) + width(limit, 18, mono=True) + 16 > INNER
        y_items = y0 + 42 + (24 + 32 if stacked else 34)
        h = (y_items - y0) - 19 + len(items) * 19 * 1.5 + nh + 12
        s.rect(M, y0, W - 2 * M, h)
        s.bar(y0, h, c)
        s.text(M + PAD, y0 + 42, name, 20, TEXT, 700)
        if stacked:
            s.text(M + PAD, y0 + 66, limit, 18, TEXT_TONE[c], mono=True)
        else:
            s.text(W - M - PAD, y0 + 42, limit, 18, TEXT_TONE[c], anchor="end", mono=True)
        yy = y_items
        for it in items:
            s.add(f'<circle cx="{M + PAD + 4}" cy="{yy - 6}" r="3" fill="{TEXT_TONE[c]}"/>')
            s.text(M + PAD + 16, yy, it, 19, SOFT)
            yy += 19 * 1.5
        if note:
            s.para(M + PAD, yy + 2, note, 17, INNER, MUTED)
        s.y = y0 + h + 14
    s.y += 8
    s.y += s.para(M, s.y + 10, "Closed questions can come together, up to four, each with a recommended answer. "
                  "A block counts as one question.", 18, W - 2 * M, MUTED)
    return s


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
        for name, fn in [("skills-map", skills_map), ("how-it-starts", how_it_starts),
                         ("what-it-asks", what_it_asks)]:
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
