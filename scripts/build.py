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

PORTRAIT = """
00000000000000000000000000000000000000000000000000
00000000000000000099999999999999000000000000000000
00000000000000009999999999999999990000000000000000
00000000000009999999999999999999999990000000000000
00000000000099999999999999999999999999000000000000
00000000009999999999999999999999999999990000000000
00000000099999999999999999999999999999999000000000
00000000999999999999999999999999999999999900000000
00000009999999999999999999999999999999999990000000
00000099999999999999999999999999999999999999000000
00000999999999999999999999999999999999999999900000
00000999999999999999999999999999999999999999900000
00009999999999999999999898899999999999999999990000
00099999999999999999994186169999999999999999999000
00099999999999999999620186003799999999999999999000
00099999999999999973001186010048999999999999999000
00999999999999998400111186011101599999999999999900
00999999999999951010011186010011026999999999999900
09999999999998200102510186003500100399999999999980
09999999999997011149811186004973010189999999999990
09999999999997110499820186004999401189999999999990
09999999999997011027995186004999601189999999999990
09999999999999400100489896004999501189999999999990
09999999999999973001016996004995110189999999999990
09999999999998699610100396004720002799999999999990
09999999999997037995111086004830001699999999999990
09999999999997100899711186004997200189999999999990
09999999999997010799811186004999601189999999999990
09999999999997011899810186004999601189999999999990
09999999999997110599810186004999401189999999999990
09999999999997011038910186004962010189999999999990
09999999999998400101410186003300101599999999999980
00999999999999972011011186010010038999999999999900
00999999999999999510110186011102699999999999999900
00099999999999999984001186010159999999999999999000
00099999999999999999730096014899999999999999999000
00099999999999999999996186279999999999999999998000
00009999999999999999999998999999999999999999990000
00000999999999999999999999999999999999999999700000
00000999999999999999999999999999999999999997100000
00000099999999999999999999999999999999999993000000
00000009999999999999999999999999999999999990000000
00000000999999999999999999999999999999999900000000
00000000099999999999999999999999999999999000000000
00000000009999999999999999999999999999990000000000
00000000000099999999999999999999999999000000000000
00000000000009999999999999999999999980000000000000
00000000000000009999999999999999990000000000000000
00000000000000000089999999999998000000000000000000
00000000000000000000000000000000000000000000000000
""".split()

def boot():
    b, n, step, ox, oy = "", len(PORTRAIT), 6, 34, 56
    for j, row in enumerate(PORTRAIT):
        cy, t = oy + j * step + 3, round(j * .09, 2)
        dots = "".join(f'<circle cx="{ox+i*step+3}" cy="{cy}" r="{.5+int(v)*.24:.2f}"/>'
                       for i, v in enumerate(row) if v > "1")
        b += (f'<clipPath id="r{j}"><rect x="{ox}" y="{cy-3}" width="0" height="6">'
              f'<animate attributeName="width" from="0" to="{n*step}" begin="{t}s" dur=".12s" fill="freeze"/></rect></clipPath>'
              f'<g clip-path="url(#r{j})" fill="#e6e6e6">{dots}</g>')
    lines = [("$ whoami", "#777777", 13), ("Shaurya Bhalla", "#ffffff", 24), ("Data Engineer @ Cognizant", "#d0d0d0", 14),
             ("Kolkata, India", "#d0d0d0", 14), ("SQL by day, side projects by night", "#777777", 13),
             ("$ ./explore --projects", "#d0d0d0", 13)]
    for i, (s, c, size) in enumerate(lines):
        b += fade(round(4.6 + i * .35, 2), text(420, 144 + i * 30, s, c, size))
    b += '<rect class="cur" x="600" y="282" width="7" height="14" fill="#e6e6e6"/>'
    window("boot", 380, f"{USER}@github: ~", b)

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
