"""Generate the animated grayscale SVGs used by README.md.  Run: python3 gen.py"""
import random
from pathlib import Path
from xml.sax.saxutils import escape as esc

OUT = Path(__file__).parent / "assets"
OUT.mkdir(exist_ok=True)
random.seed(7)

W = 840
BG, PANEL, LINE = "#0a0a0a", "#111111", "#262626"
TXT, MUTED, DIM = "#fafafa", "#a3a3a3", "#525252"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Inter',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,Georgia,serif"

CSS = f"""
.s{{font-family:{SANS}}} .m{{font-family:{MONO}}} .q{{font-family:{SERIF}}}
.up{{opacity:0;animation:up .7s cubic-bezier(.2,.7,.2,1) forwards}}
@keyframes up{{from{{opacity:0;transform:translateY(10px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important;opacity:1!important}}}}
"""


def svg(name, h, body, w=W):
    Path(OUT / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="none">'
        f"<style>{CSS}</style>"
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="14" fill="{BG}" stroke="{LINE}"/>'
        f"{body}</svg>"
    )


def head(x, y, title, sub):
    """Section header: pulsing dot + title + muted subtitle."""
    return (
        f'<circle cx="{x+4}" cy="{y-5}" r="4" fill="{TXT}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>'
        f'<text x="{x+16}" y="{y}" class="s" font-size="17" font-weight="600" fill="{TXT}">{esc(title)}</text>'
        f'<text x="{x+16}" y="{y+20}" class="m" font-size="11.5" fill="{DIM}">{esc(sub)}</text>'
    )


def up(delay, inner):
    return f'<g class="up" style="animation-delay:{delay}s">{inner}</g>'


# ---------------------------------------------------------------- hero
FONT = {
    "J": ["..###", "...#.", "...#.", "...#.", "#..#.", "#..#.", ".##.."],
    "X": ["#...#", "#...#", ".#.#.", "..#..", ".#.#.", "#...#", "#...#"],
    "N": ["#...#", "##..#", "#.#.#", "#.#.#", "#..##", "#...#", "#...#"],
    "G": [".###.", "#...#", "#....", "#.###", "#...#", "#...#", ".###."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
}


def hero():
    b = []
    # window chrome
    for i, c in enumerate(["#3f3f3f", "#2e2e2e", "#262626"]):
        b.append(f'<circle cx="{26+i*16}" cy="24" r="5" fill="{c}"/>')
    b.append(f'<text x="{W/2}" y="28" text-anchor="middle" class="m" font-size="11" fill="{DIM}">jxngrx / README.md</text>')
    b.append(f'<line x1="0" y1="46" x2="{W}" y2="46" stroke="{LINE}"/>')

    b.append(up(0.1, f'<text x="36" y="84" class="m" font-size="13" fill="{MUTED}">Hi, I\'m Shubham Jangra <tspan fill="{DIM}">— Rohtak, India</tspan></text>'))
    b.append(up(0.25, f'<text x="36" y="122" class="s" font-size="30" font-weight="700" letter-spacing="-.5" fill="{TXT}">Software Engineer — Mobile</text>'))
    b.append(up(0.4, f'<text x="36" y="150" class="s" font-size="15" fill="{MUTED}">React Native · TypeScript · Swift · Node.js</text>'))
    b.append(up(0.55, f'<text x="36" y="174" class="s" font-size="15" fill="{MUTED}">Shipping <tspan fill="{TXT}" font-weight="600">@ParallelDots</tspan>  ·  Building <tspan fill="{TXT}" font-weight="600" text-decoration="underline">SARAJOD</tspan></text>'))

    # status panel (right)
    px, py, pw_, ph = 572, 66, 240, 142
    rows_ = [("status", "open to work"), ("now", "ShelfWatch · mobile"), ("building", "sarajod.com"),
             ("shipped", "7 Android releases"), ("base", "Rohtak, IN")]
    panel = (f'<rect x="{px}" y="{py}" width="{pw_}" height="{ph}" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
             f'<circle cx="{px+18}" cy="{py+22}" r="4" fill="{TXT}"><animate attributeName="opacity" values="1;.2;1" dur="1.4s" repeatCount="indefinite"/></circle>')
    for k, (key, val) in enumerate(rows_):
        y = py + 26 + k * 25
        panel += (f'<text x="{px+(30 if k == 0 else 18)}" y="{y}" class="m" font-size="11" fill="{DIM}">{key}</text>'
                  f'<text x="{px+pw_-18}" y="{y}" text-anchor="end" class="m" font-size="11.5" fill="{TXT if k == 0 else MUTED}">{esc(val)}</text>')
        if k < len(rows_) - 1:
            panel += f'<line x1="{px+18}" y1="{y+9}" x2="{px+pw_-18}" y2="{y+9}" stroke="#1c1c1c"/>'
    b.append(up(0.7, panel))

    # rotating typed taglines
    phrases = [
        "> apps that hold up in production, not just in demos",
        "> offline-first, real-time, shipped over the air",
        "> from MVP to 10K+ users, then the next release",
    ]
    period = 4 * len(phrases)
    for i, p in enumerate(phrases):
        pw = len(p) * 8.1 + 4
        kt = "0;.14;.27;.3;1"
        b.append(
            f'<clipPath id="c{i}"><rect x="36" y="190" height="24" width="0">'
            f'<animate attributeName="width" values="0;{pw};{pw};0;0" keyTimes="{kt}" dur="{period}s" begin="{i*4}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text x="36" y="207" class="m" font-size="13.5" fill="{TXT}" clip-path="url(#c{i})">{esc(p)}</text>'
            f'<rect y="194" width="8" height="16" fill="{TXT}" x="36" opacity="0">'
            f'<animate attributeName="x" values="36;{36+pw};{36+pw};36;36" keyTimes="{kt}" dur="{period}s" begin="{i*4}s" repeatCount="indefinite"/>'
            f'<animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.3;.301;1" dur="{period}s" begin="{i*4}s" repeatCount="indefinite"/></rect>'
        )

    # pixel band with JXNGRX
    cell, gap, rows, cols, y0 = 11, 2, 9, 62, 236
    x0 = (W - cols * (cell + gap) + gap) / 2
    lit = set()
    start = (cols - (6 * 5 + 5 * 2)) // 2
    for li, ch in enumerate("JXNGRX"):
        for r, row in enumerate(FONT[ch]):
            for c, v in enumerate(row):
                if v == "#":
                    lit.add((r + 1, start + li * 7 + c))
    for r in range(rows):
        for c in range(cols):
            x, y = x0 + c * (cell + gap), y0 + r * (cell + gap)
            if (r, c) in lit:
                b.append(
                    f'<rect x="{x:.1f}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="#e5e5e5" opacity="0">'
                    f'<animate attributeName="opacity" from="0" to="1" begin="{0.8+c*0.025:.3f}s" dur=".35s" fill="freeze"/></rect>'
                )
            else:
                g = random.choice(["#141414", "#171717", "#1c1c1c", "#202020", "#262626", "#2e2e2e"])
                tw = ""
                if random.random() < 0.18:
                    tw = f'<animate attributeName="fill" values="{g};#5a5a5a;{g}" dur="{random.uniform(2.5,6):.1f}s" begin="{random.uniform(0,5):.1f}s" repeatCount="indefinite"/>'
                b.append(f'<rect x="{x:.1f}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{g}">{tw}</rect>')
    # light sweep across the band
    b.append(
        '<linearGradient id="sw" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".5" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<rect x="-160" y="{y0}" width="160" height="{rows*(cell+gap)}" fill="url(#sw)">'
        f'<animate attributeName="x" values="-160;{W};{W}" keyTimes="0;.45;1" dur="6s" begin="2s" repeatCount="indefinite"/></rect>'
    )
    svg("hero", 370, "".join(b))


# ---------------------------------------------------------------- impact
def impact():
    stats = [
        ("10K+", "active users", "scaled from MVP at Suffai"),
        ("7", "Android releases", "release owner for v2.2.1"),
        ("15+", "modules shipped", "across 3 society apps"),
        ("3", "police apps", "LoR from Gujarat Police"),
    ]
    b = [head(28, 40, "Impact", "numbers from the work so far")]
    cw, gap, x0 = 186, 14, 28
    for i, (n, l1, l2) in enumerate(stats):
        x = x0 + i * (cw + gap)
        d = 0.2 + i * 0.15
        b.append(up(d,
            f'<rect x="{x}" y="76" width="{cw}" height="112" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
            f'<text x="{x+18}" y="122" class="s" font-size="34" font-weight="700" letter-spacing="-1" fill="{TXT}">{esc(n)}</text>'
            f'<rect x="{x+18}" y="134" height="2" width="0" fill="{TXT}"><animate attributeName="width" from="0" to="{cw-36}" begin="{d+.4}s" dur="1s" fill="freeze"/></rect>'
            f'<text x="{x+18}" y="157" class="s" font-size="13" font-weight="600" fill="{TXT}">{esc(l1)}</text>'
            f'<text x="{x+18}" y="175" class="m" font-size="10.5" fill="{MUTED}">{esc(l2)}</text>'
        ))
    svg("impact", 212, "".join(b))


# ---------------------------------------------------------------- quote
def quote():
    words = "I build things that hold up in".split() + ["production"] + "— not just in demos.".split()
    b = [f'<text x="40" y="86" class="q" font-size="80" fill="#1f1f1f">“</text>',
         f'<text x="{W/2}" y="70" text-anchor="middle" class="q" font-size="24" font-style="italic" fill="{TXT}">']
    for i, w in enumerate(words):
        fill = f' text-decoration="underline" font-weight="700"' if w == "production" else ""
        b.append(f'<tspan opacity="0"><tspan{fill}>{esc(w)}</tspan> <animate attributeName="opacity" from="0" to="1" begin="{0.2+i*0.12:.2f}s" dur=".4s" fill="freeze"/></tspan>')
    b.append("</text>")
    b.append(up(1.9, f'<text x="{W/2}" y="104" text-anchor="middle" class="m" font-size="11.5" fill="{DIM}">— how I approach every app I ship</text>'))
    svg("quote", 132, "".join(b))


# ---------------------------------------------------------------- how I work
def how():
    steps = [
        ("Trace", ["Read the real flow", "end to end before", "writing a line"]),
        ("Build", ["Offline-first, typed,", "feature-flagged", "screens & hooks"]),
        ("Sync", ["Real-time state over", "WebSockets, cached", "by date & context"]),
        ("Ship", ["OTA updates, CI/CD,", "monitoring, then", "own the release"]),
    ]
    b = [head(28, 40, "How I work", "from a vague ticket to a release people actually use")]
    cw, gap, x0, y = 178, 26, 28, 80
    T = 8
    for i, (t, lines) in enumerate(steps):
        x = x0 + i * (cw + gap)
        kt = f"0;{i/4:.3f};{i/4+.02:.3f};{(i+1)/4-.02:.3f};{(i+1)/4:.3f};1"
        b.append(up(0.2 + i * 0.12,
            f'<rect x="{x}" y="{y}" width="{cw}" height="118" rx="10" fill="{PANEL}" stroke="{LINE}" stroke-width="1.5">'
            f'<animate attributeName="stroke" values="{LINE};{LINE};{TXT};{TXT};{LINE};{LINE}" keyTimes="{kt}" dur="{T}s" repeatCount="indefinite"/></rect>'
            f'<circle cx="{x+26}" cy="{y+28}" r="11" fill="{TXT}"/>'
            f'<text x="{x+26}" y="{y+32}" text-anchor="middle" class="m" font-size="11" font-weight="700" fill="{BG}">{i+1}</text>'
            f'<text x="{x+46}" y="{y+33}" class="s" font-size="15" font-weight="600" fill="{TXT}">{t}</text>'
            + "".join(f'<text x="{x+18}" y="{y+66+k*17}" class="s" font-size="12" fill="{MUTED}">{esc(l)}</text>' for k, l in enumerate(lines))
        ))
        if i < 3:
            cx = x + cw
            b.append(f'<line x1="{cx+3}" y1="{y+59}" x2="{cx+gap-3}" y2="{y+59}" stroke="{MUTED}" stroke-width="1.5" stroke-dasharray="3 3">'
                     f'<animate attributeName="stroke-dashoffset" from="12" to="0" dur=".8s" repeatCount="indefinite"/></line>')
    svg("how", 222, "".join(b))


# ---------------------------------------------------------------- experience
def experience():
    jobs = [
        ("Software Engineer — Mobile", "ParallelDots · ShelfWatch", "Jul 2026 — now", "Offline-first KPI sync, Pusher WebSockets, unified typed logging"),
        ("Software Engineer Intern — Mobile", "ParallelDots · ShelfWatch", "Feb — Jul 2026", "Dependency-based task locking, device-ID auth, stock screen redesign"),
        ("React Native Developer", "Gujarat Police · contract", "2026", "3 internal apps: CCTV, IPDR, IP / vehicle / cell-tower analysis"),
        ("React Native Developer", "Tekora Labs · MeraNivas", "Feb 2025 — Feb 2026", "Multi-tenant society platform, 3 apps, 15+ modules"),
        ("SDE Intern", "Suffai", "May 2024 — Feb 2026", "MVP to 10K+ users, Expo migration, OTA + CI/CD"),
    ]
    rh, y0 = 66, 82
    h = y0 + len(jobs) * rh + 6
    b = [head(28, 40, "Experience", "where the code went to production")]
    lx = 44
    b.append(f'<line x1="{lx}" y1="{y0+4}" x2="{lx}" y2="{y0+4}" stroke="{LINE}" stroke-width="2">'
             f'<animate attributeName="y2" from="{y0+4}" to="{y0+(len(jobs)-1)*rh+4}" dur="1.4s" begin=".2s" fill="freeze"/></line>')
    for i, (role, org, when, what) in enumerate(jobs):
        y = y0 + i * rh
        d = 0.25 + i * 0.25
        ring = ""
        if i == 0:
            ring = (f'<circle cx="{lx}" cy="{y+4}" r="6" stroke="{TXT}" fill="none">'
                    f'<animate attributeName="r" values="6;14" dur="1.8s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values=".9;0" dur="1.8s" repeatCount="indefinite"/></circle>')
        b.append(up(d,
            ring + f'<circle cx="{lx}" cy="{y+4}" r="6" fill="{TXT if i == 0 else BG}" stroke="{TXT}" stroke-width="2"/>'
            f'<text x="{lx+24}" y="{y+9}" class="s" font-size="14.5" font-weight="600" fill="{TXT}">{esc(role)}</text>'
            f'<text x="{W-28}" y="{y+9}" text-anchor="end" class="m" font-size="11" fill="{MUTED}">{esc(when)}</text>'
            f'<text x="{lx+24}" y="{y+28}" class="m" font-size="11.5" fill="{MUTED}">{esc(org)}</text>'
            f'<text x="{lx+24}" y="{y+46}" class="s" font-size="12.5" fill="{DIM}">{esc(what)}</text>'
        ))
    svg("experience", h, "".join(b))


# ---------------------------------------------------------------- stack marquee
def stack():
    rows = [
        ["TypeScript", "JavaScript", "Swift", "Python", "SQL", "React Native", "Expo", "SwiftUI", "Flutter", "React", "Next.js"],
        ["Node.js", "NestJS", "Express", "PostgreSQL", "MongoDB", "Convex", "Firebase", "Cloudflare", "AWS", "GCP", "Docker", "RabbitMQ"],
    ]
    b = [head(28, 40, "Stack", "what I reach for, daily"),
         f'<clipPath id="clip"><rect x="1" y="64" width="{W-2}" height="100"/></clipPath>',
         '<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#0a0a0a"/><stop offset=".08" stop-color="#0a0a0a" stop-opacity="0"/>'
         '<stop offset=".92" stop-color="#0a0a0a" stop-opacity="0"/><stop offset="1" stop-color="#0a0a0a"/></linearGradient>',
         '<g clip-path="url(#clip)">']
    for ri, items in enumerate(rows):
        y = 72 + ri * 46
        pills, x = [], 0
        for t in items * 2:
            pw = len(t) * 7.6 + 30
            pills.append(f'<rect x="{x}" y="{y}" width="{pw:.0f}" height="32" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
                         f'<circle cx="{x+14}" cy="{y+16}" r="3" fill="{MUTED}"/>'
                         f'<text x="{x+24}" y="{y+20.5}" class="m" font-size="12" fill="{TXT}">{esc(t)}</text>')
            x += pw + 10
        half = x / 2
        a, z = (0, -half) if ri == 0 else (-half, 0)
        b.append(f'<g><animateTransform attributeName="transform" type="translate" from="{a} 0" to="{z} 0" dur="{22+ri*4}s" repeatCount="indefinite"/>{"".join(pills)}</g>')
    b.append(f'</g><rect x="1" y="64" width="{W-2}" height="100" fill="url(#fade)"/>')
    svg("stack", 178, "".join(b))


# ---------------------------------------------------------------- project cards
PROJECTS = [
    ("sarajod", "SARAJOD", "PLAY STORE", ["AI personal finance for India. Voice expense", "logging in Hindi / Hinglish, bill OCR, udhar."], "React Native · NestJS · Cloudflare · LLMs"),
    ("jerox", "Jerox", "LIVE", ["Native macOS clipboard manager with on-device", "OCR and AI rewriting via Foundation Models."], "Swift · SwiftUI · Apple Vision"),
    ("cosmic", "Cosmic", "LIVE", ["AI customer-support SaaS: real-time chat, voice", "agents, RAG answers and human handoff."], "Next.js · Convex · VAPI · Clerk"),
    ("jxpush", "JXPush", "OPEN SOURCE", ["One TypeScript SDK for Expo Push + FCM. Bulk", "send, retries, metrics. Runs in gov apps."], "TypeScript · Expo Push · FCM"),
    ("disklens", "DiskLens", "LIVE", ["Zoomable treemap of your Mac's disk. Safely", "clean Xcode, node_modules and Docker junk."], "Swift · macOS"),
    ("jxupdate", "jxupdate", "OPEN SOURCE", ["Self-hosted OTA updates for React Native:", "publish bundles, APKs and store metadata."], "TypeScript · pnpm · Turborepo"),
    ("design-studio", "Design Studio", "CLAUDE CODE", ["Describe an app, answer a few questions, get", "a clickable screen set on localhost."], "JavaScript · AI · Claude skills"),
    ("jnote", "JNote", "LIVE", ["Fast, local-first workspace: sticky notes,", "rich pages and drawing in one place."], "TypeScript · Next.js"),
]


def card(i, slug, title, badge, lines, tech):
    cw, ch = 410, 158
    bw = len(badge) * 7 + 26
    b = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{cw}" height="{ch}" viewBox="0 0 {cw} {ch}" fill="none"><style>{CSS}</style>'
        '<linearGradient id="sh" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        '<stop offset=".5" stop-color="#fff" stop-opacity=".05"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
        f'<clipPath id="r"><rect width="{cw}" height="{ch}" rx="12"/></clipPath>'
        f'<g class="up" style="animation-delay:{0.1+i*0.08:.2f}s">'
        f'<rect x=".5" y=".5" width="{cw-1}" height="{ch-1}" rx="12" fill="{PANEL}" stroke="{LINE}"/>'
        f'<g clip-path="url(#r)"><rect x="-200" width="200" height="{ch}" fill="url(#sh)">'
        f'<animate attributeName="x" values="-200;{cw};{cw}" keyTimes="0;.35;1" dur="7s" begin="{1+i*0.6:.1f}s" repeatCount="indefinite"/></rect></g>'
        f'<text x="22" y="40" class="s" font-size="19" font-weight="700" letter-spacing="-.3" fill="{TXT}">{esc(title)}</text>'
        f'<text x="{cw-22}" y="40" text-anchor="end" class="s" font-size="18" fill="{MUTED}">↗</text>'
        f'<rect x="22" y="52" width="{bw}" height="20" rx="10" fill="#1a1a1a" stroke="{LINE}"/>'
        f'<circle cx="33" cy="62" r="3" fill="{TXT}"><animate attributeName="opacity" values="1;.2;1" dur="1.6s" repeatCount="indefinite"/></circle>'
        f'<text x="42" y="66" class="m" font-size="10" letter-spacing=".5" fill="{MUTED}">{esc(badge)}</text>'
        + "".join(f'<text x="22" y="{96+k*18}" class="s" font-size="12.5" fill="{MUTED}">{esc(l)}</text>' for k, l in enumerate(lines))
        + f'<line x1="22" y1="{ch-34}" x2="{cw-22}" y2="{ch-34}" stroke="{LINE}"/>'
        f'<text x="22" y="{ch-15}" class="m" font-size="10.5" fill="{DIM}">{esc(tech)}</text>'
        "</g></svg>"
    )
    (OUT / f"card-{slug}.svg").write_text(b)


def work_head():
    svg("work", 70, head(28, 40, "Selected work", "things I built and shipped · click a card"))


# ---------------------------------------------------------------- footer
def footer():
    b = [f'<text x="{W/2}" y="40" text-anchor="middle" class="s" font-size="14" fill="{MUTED}">Open to strong teams, hard problems, and work that ships.</text>',
         f'<text x="{W/2}" y="62" text-anchor="middle" class="m" font-size="11" fill="{DIM}">jxngrx.com  ·  work@jxngrx.com</text>',
         f'<rect y="84" height="1" width="120" fill="{TXT}" opacity=".7"><animate attributeName="x" values="-120;{W};-120" dur="6s" repeatCount="indefinite"/></rect>']
    svg("footer", 86, "".join(b))


if __name__ == "__main__":
    hero(); impact(); quote(); how(); experience(); stack(); work_head(); footer()
    for i, p in enumerate(PROJECTS):
        card(i, *p)
    print("wrote", len(list(OUT.glob("*.svg"))), "svgs to", OUT)
