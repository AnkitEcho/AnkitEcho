"""Builds README.md and assets/*.svg from your live GitHub data. Edit the CONFIG block."""
import os, json, base64, datetime as dt, urllib.request
from html import escape

# ---------- CONFIG ----------
USER = "AnkitEcho"
NAME = "ANKIT SHRIVASTAVA"
CITY, LAT, LON = "Delhi", 28.61, 77.21
LINKEDIN = "https://www.linkedin.com/in/ankit--shrivastava/"
ABOUT = ["Fresher at IIT Roorkee. AI/ML enthusiast working across",
         "data science, deep learning, computer vision,",
         "robotics and intelligent systems."]
SKILLS = {
 "Languages": ["Python", "C++", "HTML/CSS"],
 "Frameworks": ["PyTorch"],
 "Tools": ["Git", "GitHub", "VS Code", "Jupyter", "Kaggle", "Google Colab"],
 "Libraries": ["NumPy", "Pandas", "Matplotlib", "OpenCV", "Pillow", "PIQ", "scikit-learn", "SciPy"],
}
# ----------------------------
BG, CARD, LINE, TEXT, DIM, ACC, SUN = "#121a2b", "#192338", "#2b3956", "#e8edf7", "#93a1bd", "#5ce1c6", "#ffcf6b"
FONT = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", """25755 65656 34443 65556 74647 74644 34553 55755 72227 11152 55655 44447 57755
57775 25552 65644 25563 65655 34216 72222 55557 55552 55775 55255 55222 71247""".split()))

def rect(x, y, w, h, c, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'
def text(x, y, s, size=13, c=TEXT, extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" {extra}>{escape(str(s))}</text>'
def pixel(x, y, s, p, c=TEXT):
    out = ""
    for i, ch in enumerate(s.upper()):
        for r, row in enumerate(FONT.get(ch, "00000")):
            for b in range(3):
                if int(row) & (4 >> b): out += rect(x+(i*4+b)*p, y+r*p, p, p, c)
    return out
def save(name, w, h, body, bg=CARD):
    style = "text{font-family:ui-monospace,Menlo,Consolas,monospace}.b{animation:b 1.4s steps(1) infinite}@keyframes b{50%{opacity:0}}"
    open(f"assets/{name}.svg", "w").write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" shape-rendering="crispEdges"><style>{style}</style><rect width="{w}" height="{h}" rx="8" fill="{bg}"/>{body}</svg>')

def get(url, data=None, token=None):
    head = {"User-Agent": "readme"}
    if token: head["Authorization"] = "bearer " + token
    return urllib.request.urlopen(urllib.request.Request(url, data, head), timeout=20).read()

def github():
    token = os.getenv("GITHUB_TOKEN")
    if not token: return None
    q = """query($u:String!){user(login:$u){avatarUrl(size:48) followers{totalCount}
    pullRequests{totalCount}
    repositories(first:100,ownerAffiliations:OWNER,privacy:PUBLIC,isFork:false,orderBy:{field:PUSHED_AT,direction:DESC}){totalCount
    nodes{name url description stargazerCount primaryLanguage{name color}
    defaultBranchRef{target{... on Commit{history(first:3){nodes{messageHeadline}}}}}}}
    contributionsCollection{totalCommitContributions contributionCalendar{totalContributions weeks{contributionDays{contributionCount date}}}}}}"""
    res = json.loads(get("https://api.github.com/graphql", json.dumps({"query": q, "variables": {"u": USER}}).encode(), token))
    if "errors" in res: raise SystemExit(res["errors"])  # keep the old files on failure
    return res["data"]["user"]

def weather():
    try:
        c = json.loads(get(f"https://api.open-meteo.com/v1/forecast?latitude={LAT}&longitude={LON}&current=temperature_2m,weather_code,is_day"))["current"]
        return round(c["temperature_2m"]), c["weather_code"], c["is_day"]
    except Exception: return None, 0, 0

os.makedirs("assets", exist_ok=True)
u = github()
repos = [r for r in u["repositories"]["nodes"] if r["name"].lower() != USER.lower()] if u else []
cal = u["contributionsCollection"]["contributionCalendar"] if u else None
days = [d for w in cal["weeks"] for d in w["contributionDays"]] if u else []
best = run = 0
for d in days:
    run = run+1 if d["contributionCount"] else 0
    best = max(best, run)
current = 0
for i, d in enumerate(reversed(days)):
    if d["contributionCount"]: current += 1
    elif i: break   # today may still be empty

# ---- hero: the night lab ----
temp, code, day = weather()
b = "".join(rect(x, 0, 2, 250, "#18223a") for x in range(20, 800, 40))
b += rect(0, 250, 800, 70, "#3b2a33") + "".join(rect(0, y, 800, 2, "#2a1d26") for y in (268, 290))
# window with live weather
b += rect(40, 45, 150, 120, "#0b1020") + rect(46, 51, 138, 108, "#7cc4ff" if day else "#24325c")
b += rect(140, 65, 24, 24, SUN if day else "#f1f3ff")
if code >= 2: b += rect(60, 80, 60, 16, "#dfe6f5") + rect(72, 68, 32, 12, "#dfe6f5")
if code >= 51: b += "".join(rect(x, y, 3, 9, "#d9f0ff", 'class="b"') for x in range(60, 180, 22) for y in (108, 134))
b += rect(113, 51, 4, 108, "#0b1020") + rect(46, 103, 138, 4, "#0b1020") + rect(34, 165, 162, 8, "#6b4a3f")
b += text(40, 190, f"{CITY} {temp}°C" if temp is not None else CITY, 12, DIM)
# name sign
w = (len(NAME)*4-1)*5
b += rect(400-w/2-14, 18, w+28, 47, "#f4ead2") + pixel(400-w/2, 29, NAME, 5, "#1b1f2e")
# desk and monitor
b += rect(240, 210, 320, 12, "#8a5a44") + rect(256, 222, 12, 55, "#6b4535") + rect(532, 222, 12, 55, "#6b4535")
b += rect(285, 86, 230, 108, "#07090f") + rect(292, 93, 216, 94, "#0d1b2a") + rect(388, 194, 24, 16, "#3a4257")
logs = [c["messageHeadline"] for r in repos if r["defaultBranchRef"] for c in r["defaultBranchRef"]["target"]["history"]["nodes"]][:3]
logs = logs or ["import torch", "model = Net().to(device)", "train(model, epochs=50)"]
b += text(300, 111, "$ git log --oneline" if repos else "$ python train.py", 11, SUN)
b += "".join(text(300, 130+i*17, "> "+l[:28], 11, ACC) for i, l in enumerate(logs)) + rect(300, 174, 7, 10, ACC, 'class="b"')
# shelf: one book per skill group, then a little robot
b += rect(610, 130, 155, 8, "#6b4a3f")
for i, c in enumerate(["#4b8bd8", "#ee6c4d", SUN, ACC]): b += rect(622+i*20, 82+(i%2)*8, 15, 48-(i%2)*8, c)
b += rect(718, 98, 30, 22, "#aab4cc") + rect(724, 105, 6, 6, ACC, 'class="b"') + rect(736, 105, 6, 6, ACC, 'class="b"') + rect(731, 90, 4, 8, "#aab4cc") + rect(722, 120, 8, 10, "#7d87a0") + rect(736, 120, 8, 10, "#7d87a0")
# cat asleep
b += rect(640, 270, 70, 24, "#e89b56") + rect(694, 254, 30, 30, "#e89b56") + rect(694, 246, 8, 8, "#e89b56") + rect(716, 246, 8, 8, "#e89b56") + rect(626, 282, 18, 8, "#c97a3c") + text(734, 248, "z Z", 16, DIM, 'class="b"')
# plant
b += rect(78, 260, 38, 30, "#b5654a") + rect(94, 214, 7, 46, "#3fa66b") + rect(76, 224, 22, 10, "#3fa66b") + rect(98, 238, 24, 10, "#3fa66b")
save("hero", 800, 320, b, BG)

# ---- about ----
b = pixel(28, 24, "about", 4, ACC)
b += text(28, 76, "Ankit Shrivastava", 24, TEXT, 'font-weight="bold"')
b += "".join(text(28, 104+i*20, l, 14, DIM) for i, l in enumerate(ABOUT))
meta = "Delhi, India" + (f"   {u['followers']['totalCount']} followers   {u['repositories']['totalCount']} repositories" if u else "")
b += text(28, 178, meta, 12, SUN)
if u:
    img = base64.b64encode(get(u["avatarUrl"])).decode()
    b += rect(652, 40, 120, 120, TEXT) + f'<image x="656" y="44" width="112" height="112" href="data:image/png;base64,{img}" style="image-rendering:pixelated"/>'
save("about", 800, 200, b)

# ---- stats ----
vals = [(u["contributionsCollection"]["totalCommitContributions"], "commits, past year"), (u["pullRequests"]["totalCount"], "pull requests"),
        (sum(r["stargazerCount"] for r in repos), "stars"), (f"{best}d", "best streak")] if u else [("--", l) for l in ("commits, past year", "pull requests", "stars", "best streak")]
save("stats", 800, 90, "".join(text(30+i*195, 46, v, 30, TEXT, 'font-weight="bold"')+text(30+i*195, 70, l, 12, DIM) for i, (v, l) in enumerate(vals)))

# ---- skills ----
b, y = pixel(28, 24, "tech stack", 4, ACC), 68
colors = [SUN, "#ee6c4d", "#4b8bd8", ACC]
for (group, items), c in zip(SKILLS.items(), colors):
    b += text(28, y+18, group, 13, DIM); x = 150
    for s in items:
        wide = len(s)*8+34
        if x+wide > 776: x, y = 150, y+38
        b += rect(x, y, wide, 28, BG) + rect(x, y+28, wide, 3, c) + rect(x+10, y+10, 8, 8, c) + text(x+24, y+19, s)
        x += wide+10
    y += 48
save("skills", 800, y+4, b)

# ---- projects ----
cards = sorted(repos, key=lambda r: -r["stargazerCount"])[:4]
links = ""
for i, r in enumerate(cards):
    seed = sum(map(ord, r["name"]))*2654435761
    b = rect(16, 24, 78, 78, BG)
    for yy in range(6):
        for xx in range(3):
            if seed >> (yy*3+xx) & 1:
                b += rect(25+xx*10, 33+yy*10, 10, 10, ACC) + rect(75-xx*10, 33+yy*10, 10, 10, ACC)
    d = r["description"] or "No description yet."
    lang = r["primaryLanguage"] or {"name": "", "color": CARD}
    b += text(110, 36, r["name"][:30], 15, TEXT, 'font-weight="bold"') + text(110, 60, d[:35], 11, DIM) + text(110, 76, d[35:68]+("..." if len(d) > 68 else ""), 11, DIM)
    b += text(110, 108, f"★ {r['stargazerCount']}", 12, SUN) + rect(270, 99, 9, 9, lang["color"] or DIM) + text(285, 108, lang["name"][:16], 11, DIM)
    save(f"project{i}", 395, 126, b)
    links += f'<a href="{r["url"]}"><img src="assets/project{i}.svg" width="49%" alt="{escape(r["name"])}"></a>\n'

# ---- activity ----
b = pixel(28, 24, "activity", 4, ACC)
weeks = cal["weeks"][-36:] if u else [{"contributionDays": [{"contributionCount": 0}]*7}]*36
for x, wk in enumerate(weeks):
    for yy, d in enumerate(wk["contributionDays"]):
        n = d["contributionCount"]
        b += rect(28+x*15, 62+yy*15, 12, 12, LINE if not n else "#1f6f68" if n < 3 else "#33a895" if n < 7 else ACC)
for i, (l, v) in enumerate([("Current streak", f"{current} days"), ("Best streak", f"{best} days"), ("Past year", cal["totalContributions"] if u else 0)]):
    b += text(610, 70+i*44, l, 11, DIM) + text(610, 90+i*44, v if u else "--", 17)
save("activity", 800, 190, b)

img = lambda n, a: f'<img src="assets/{n}.svg" width="100%" alt="{a}">\n\n'
md = '<div align="center">\n\n' + img("hero", f"Pixel night lab of {NAME.title()}")
md += f'<sub>The window shows the weather in {CITY}; the monitor shows my latest commits.</sub>\n\n'
md += f'<a href="https://github.com/{USER}">GitHub</a> · <a href="{LINKEDIN}">LinkedIn</a>\n\n'
md += img("about", escape(" ".join(ABOUT))) + img("stats", "GitHub stats")
md += img("skills", "Tech stack: " + ", ".join(sum(SKILLS.values(), [])))
if links: md += "<h3>Projects</h3>\n\n" + links + "\n"
md += img("activity", "Contribution activity") + "</div>\n"
open("README.md", "w").write(md)
