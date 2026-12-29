import base64, json, os, urllib.request
from collections import Counter
from html import escape

# ====== فقط این بخش را ویرایش کن ======
ME = {
  "name": "Hanieh",
  "username": "harleydesign",
  "title": "Social Media & Brand Identity Designer • Building • Branding • Repeating",
  "status": "Open to Design Roles & Freelance",
  "focus": [("Active", "Designing brands people remember — 30+ brands, 41 case studies"),
            ("Studying", "Motion, AI-assisted concept visuals & photo manipulation"),
            ("Notes", "Remote-first from Kerman, Iran · 10+ years of design")],
  "log": [("a7c91f2", "HEAD -> main", "Hira Identity — perfume & cologne brand system"),
          ("4e28b0d", "origin/main", "22 social stories, logos, banners, print & packaging"),
          ("91f0c3a", "feature/social", "Senior designer — ToloWeb · Partonama · Cryptal · Rockpa"),
          ("2d5e1b8", "brand/harley", "Sharing selected work at harleydesign.cv")],
  "stack": ["Photoshop", "Illustrator", "InDesign", "After Effects", "Premiere Pro",
            "Figma", "Branding", "Logo Design", "Social Media", "Packaging",
            "Print", "Motion", "AI Visuals", "Retouching", "harleydesign.cv"],
}
# =======================================

BG, LINE, TEXT, MUTED = "#0d1117", "#30363d", "#e6edf3", "#9da7b3"
PINK, PURPLE, LILAC = "#ff7ac6", "#9b7bff", "#cdb4ff"
COLORS = [PURPLE, PURPLE, LILAC, PINK, PURPLE]

def t(x, y, s, size=13, color=TEXT, bold=False):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{700 if bold else 400}">{escape(s)}</text>')

def box(x, y, w, h, stroke=LINE, r=8):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{BG}" stroke="{stroke}"/>'

def save(name, h, body):
    os.makedirs("assets", exist_ok=True)
    with open(f"assets/{name}.svg", "w", encoding="utf-8") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 {h}" width="800" '
                f'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">'
                f'{box(1, 1, 798, h - 2)}{body}</svg>')

def header():
    b = box(20, 20, 150, 150, PURPLE)
    if os.path.exists("avatar.png"):
        data = base64.b64encode(open("avatar.png", "rb").read()).decode()
        b += (f'<image x="23" y="23" width="144" height="144" preserveAspectRatio="xMidYMid slice" '
              f'href="data:image/png;base64,{data}"/>')
    else:
        b += t(62, 100, "avatar", color=MUTED)
    size = min(34, int(590 / (0.62 * (len(ME["name"]) + len(ME["username"]) + 2))))
    b += (f'<text x="190" y="70" font-size="{size}" font-weight="700" fill="{TEXT}">{escape(ME["name"])} '
          f'<tspan fill="{PINK}">@{escape(ME["username"])}</tspan></text>')
    b += t(190, 103, ME["title"], 12, MUTED)
    b += box(190, 122, len(ME["status"]) * 7.3 + 40, 28, PURPLE, 6)
    b += t(202, 141, "● " + ME["status"], 12, LILAC)
    for x, y, c in [(750, 40, PINK), (765, 90, LILAC), (710, 145, PURPLE)]:
        b += t(x, y, "✦", 18, c)
    save("header", 190, b)

def focus():
    b = t(20, 32, "$ cat .focus --coffee", bold=True, color=LILAC)
    for i, (k, v) in enumerate(ME["focus"]):
        y = 62 + i * 24
        b += t(20, y, f"● {k}:", color=PINK if i else PURPLE, bold=True) + t(135, y, v)
    save("focus", 135, b)

def log():
    b = t(20, 32, f"$ git log --graph --oneline --decorate -n {len(ME['log'])}", bold=True, color=PINK)
    for i, (h, ref, msg) in enumerate(ME["log"]):
        y = 62 + i * 24
        b += t(20, y, "*") + t(40, y, h, color=LILAC) + t(115, y, f"({ref})", 12, PURPLE) + t(260, y, msg)
    save("log", 50 + len(ME["log"]) * 24, b)

def stack():
    b = t(20, 32, "// TECH STACK", bold=True, color=LILAC)
    for i, name in enumerate(ME["stack"]):
        x, y, c = 20 + (i % 5) * 154, 48 + (i // 5) * 36, COLORS[(i + i // 5) % 5]
        b += box(x, y, 144, 26, c, 5)
        b += f'<rect x="{x+9}" y="{y+8}" width="10" height="10" rx="2" fill="{c}"/>' + t(x + 27, y + 18, name, 12)
    save("stack", 62 + ((len(ME["stack"]) + 4) // 5) * 36, b)

def stats():
    langs = Counter()
    try:
        url = f"https://api.github.com/users/{ME['username']}/repos?per_page=100"
        req = urllib.request.Request(url, headers={"User-Agent": "readme"})
        if os.getenv("GITHUB_TOKEN"):
            req.add_header("Authorization", "Bearer " + os.environ["GITHUB_TOKEN"])
        for r in json.load(urllib.request.urlopen(req, timeout=20)):
            if not r["fork"] and r["language"]:
                langs[r["language"]] += 1
    except Exception as e:
        print("stats not loaded:", e)
        if os.path.exists("assets/stats.svg"):
            return
    b = t(20, 32, "// GITHUB STATS (repos per language)", bold=True, color=LILAC)
    top = langs.most_common(6)
    if not top:
        b += t(20, 90, "No data yet", color=MUTED)
    for i, (name, n) in enumerate(top):
        x, c = 30 + i * 128, [PINK, LILAC, PURPLE][i % 3]
        for k in range(max(1, round(n / top[0][1] * 8))):
            b += f'<rect x="{x}" y="{140 - k*11}" width="80" height="8" rx="2" fill="{c}"/>'
        b += t(x, 168, f"{name[:12]} {n}", 12)
    save("stats", 185, b)

for make in (header, focus, log, stack, stats):
    make()
print("done")
