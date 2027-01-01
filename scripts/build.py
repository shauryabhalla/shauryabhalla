import json, os, urllib.request
from html import escape

USER = "shauryabhalla"
W = 840
os.makedirs("assets", exist_ok=True)

def text(x, y, s, fill="#e6e6e6", size=15, extra=""):
    return f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" xml:space="preserve" {extra}>{escape(s)}</text>'

def window(name, h, title, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" '
           'font-family="ui-monospace,SFMono-Regular,Menlo,Consolas,monospace">'
           '<style>.in{opacity:0;animation:in .4s forwards}@keyframes in{to{opacity:1}}'
           '.cur{animation:b 1s steps(1) infinite}@keyframes b{50%{opacity:0}}</style>'
           f'<rect x="1" y="1" width="{W-2}" height="{h-2}" rx="10" fill="#0a0a0a" stroke="#3a3a3a"/>'
           f'<line x1="1" y1="34" x2="{W-1}" y2="34" stroke="#3a3a3a"/>'
           + text(18, 23, title, "#8a8a8a", 13) + body + '</svg>')
    open(f"assets/{name}.svg", "w", encoding="utf-8").write(svg)

def fade(delay, inner):
    return f'<g class="in" style="animation-delay:{delay}s">{inner}</g>'

def boot():
    art = [" #####   ######  ", "##       ##   ## ", "##       ##   ## ", " #####   ######  ",
           "     ##  ##   ## ", "     ##  ##   ## ", " #####   ######  "]
    b = "".join(fade(i * .15, text(40, 82 + i * 22, l, size=18)) for i, l in enumerate(art))
    lines = [("$ whoami", "#8a8a8a"), ("Shaurya Bhalla", "#ffffff"), ("Data Engineer @ Cognizant", "#e6e6e6"),
             ("Kolkata, India", "#e6e6e6"), ("SQL by day, side projects by night", "#8a8a8a")]
    for i, (s, c) in enumerate(lines):
        b += fade(1.2 + i * .45, text(330, 90 + i * 30, s, c, 26 if i == 1 else 15))
    b += fade(3.6, text(40, 268, "$ ./explore --projects") + '<rect class="cur" x="248" y="255" width="9" height="16" fill="#e6e6e6"/>')
    window("boot", 290, f"{USER}@github: ~", b)

def project(name, title, lang, desc):
    b = (text(24, 68, title, "#ffffff", 20) + text(24, 94, desc, "#a0a0a0", 14)
         + text(W - 24, 68, lang, "#8a8a8a", 14, 'text-anchor="end"')
         + text(W - 24, 94, "open ->", "#e6e6e6", 14, 'text-anchor="end"'))
    window(name, 114, f"~/projects/{title}", b)

def activity(days):
    if not days:
        window("activity", 100, "activity.log", text(24, 72, "waiting for the first workflow run...", "#8a8a8a"))
        return
    roll = [sum(days[max(0, i - 6):i + 1]) for i in range(len(days))]
    weeks = [roll[i:i + 7] for i in range(max(0, len(roll) - 182), len(roll), 7)]
    top = max(max(roll[-182:]), 1)
    y = lambda v: 230 - v / top * 165
    b = ""
    for i, w in enumerate(weeks):
        o, c, x = w[0], w[-1], 30 + i * 30
        fill = "#e6e6e6" if c >= o else "#0a0a0a"
        b += fade(round(i * .07, 2),
            f'<line x1="{x+8}" x2="{x+8}" y1="{y(max(w))}" y2="{y(min(w))}" stroke="#e6e6e6"/>'
            f'<rect x="{x}" y="{y(max(o,c))}" width="16" height="{max(abs(y(o)-y(c)),2)}" fill="{fill}" stroke="#e6e6e6"/>')
    b += text(24, 262, f"{sum(days)} contributions in the past year | candles: 7-day totals, last 26 weeks", "#8a8a8a", 13)
    window("activity", 282, "activity.log", b)

def fetch():
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        return []
    q = '{user(login:"%s"){contributionsCollection{contributionCalendar{weeks{contributionDays{contributionCount}}}}}}' % USER
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": q}).encode(),
                                 {"Authorization": f"bearer {token}"})
    data = json.load(urllib.request.urlopen(req, timeout=30))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [d["contributionCount"] for w in weeks for d in w["contributionDays"]]

boot()
project("project-1", "PasswordManager", "Python", "Password manager for company laptops")
project("project-2", "Mohar", "Android", "Privacy policy for the Mohar Android app")
activity(fetch())
