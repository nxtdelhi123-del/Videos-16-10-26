"""Writes index.html for the NXT Cup #1 hype reel from tools/timeline.py. Re-run after any timing change."""
from pathlib import Path

from timeline import END_START, LENGTH, LINES, L, SPLIT_START, at

ROOT = Path(__file__).resolve().parent.parent
html, js = [], []


def r(x):
    return round(x, 3)


def add(s):
    html.append(s)


def tw(s):
    js.append(s)


def rs(txt):
    """Big Shoulders has no ₹ glyph: set it in Inter Black."""
    return txt.replace("₹", '<span class="rs">₹</span>')


def pop(sel, t, frm="{y:40,opacity:0,scale:1.12}", to="{y:0,opacity:1,scale:1,duration:0.18,ease:'power4.out'}"):
    tw(f'tl.fromTo("{sel}",{frm},{to},{r(t)});')


# ---------------------------------------------------------------- anchor footage
PIP = "left:120px;top:1080px;width:300px;height:533px"
FOCUS = {"vinol": "50% 32%", "aditya": "50% 60%"}
for i, l in enumerate(LINES):
    lid, lay, start = l["id"], l["layout"], l["start"]
    nxt = LINES[i + 1]["start"] if i + 1 < len(LINES) else END_START
    d = l["dur"] if lid == "A5" else min(l["dur"], nxt - start + 0.02)
    if lay == "full":
        style = "left:0;top:0;width:1080px;height:1920px"
    elif lay == "pip":
        style = PIP
        add(f'<div id="pipf-{lid}" class="clip pipframe" data-start="{r(start)}" data-duration="{r(d)}" data-track-index="4" style="z-index:11">'
            f'<div class="piptag mono">{"VINOL" if l["who"] == "vinol" else "ADITYA"}</div></div>')
        tw(f'tl.fromTo("#pipf-{lid}",{{scale:0.8,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"back.out(1.7)"}},{r(start)});')
    elif lay == "top":
        style = f"left:0;top:0;width:1080px;height:960px;object-position:{FOCUS[l['who']]}"
    else:
        style = f"left:0;top:960px;width:1080px;height:960px;object-position:{FOCUS[l['who']]}"
    z = 12 if lay == "pip" else 10
    add(f'<video id="v-{lid}" class="clip foot" src="assets/footage/{lid}.mp4" data-start="{r(start)}" data-duration="{r(d)}" '
        f'data-media-start="0" data-has-audio="true" data-volume="1" data-track-index="{2 if l["who"] == "aditya" else 3}" '
        f'playsinline style="{style};z-index:{z}"></video>')

# hold Aditya in the top half after his "N-X-T." (his clip is 0.65 s): a still from the end of the take
add(f'<img id="a5hold" class="clip foot" src="assets/footage/A5_hold.jpg" alt="" data-start="{r(SPLIT_START + 0.6)}" '
    f'data-duration="{r(END_START - SPLIT_START - 0.6)}" data-track-index="5" style="left:0;top:0;width:1080px;height:960px;object-fit:cover;object-position:{FOCUS["aditya"]};z-index:9" />')

v6 = L["V6"]
add(f'<img id="v6hold" class="clip foot" src="assets/footage/V6_hold.jpg" alt="" data-start="{r(SPLIT_START)}" '
    f'data-duration="{r(v6["start"] - SPLIT_START + 0.1)}" data-track-index="5" style="left:0;top:960px;width:1080px;height:960px;object-fit:cover;object-position:{FOCUS["vinol"]};z-index:9" />')

# ---------------------------------------------------------------- persistent event bug
add(f'<div id="bug" class="clip" data-start="{L["A1"]["start"]}" data-duration="{r(SPLIT_START - L["A1"]["start"])}" data-track-index="6" style="z-index:60">'
    '<span class="bugA mono">NXT CUP #1</span><span class="bugB mono">SUN 20 DEC · ONLINE</span></div>')
tw(f'tl.fromTo("#bug",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.25,ease:"power3.out"}},{L["A1"]["start"]});')

# ---------------------------------------------------------------- name straps
for lid, t0, name, sub, top in (("V1", 0.15, "VINOL ARUN", "NXT ESPORTS", 990), ("A1", L["A1"]["start"] + 0.15, "ADITYA SONI", "NXT ESPORTS", 1400)):
    add(f'<div id="name-{lid}" class="clip namestrap" data-start="{r(t0)}" data-duration="1.75" data-track-index="7" style="z-index:31;top:{top}px">'
        f'<div class="nsIn" id="nsIn-{lid}"><div class="nsName disp">{name}</div><div class="nsSub mono">{sub}</div></div></div>')
    tw(f'tl.fromTo("#nsIn-{lid}",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.22,ease:"power3.out"}},{r(t0)});')
    tw(f'tl.to("#nsIn-{lid}",{{x:-40,opacity:0,duration:0.15,ease:"power2.in"}},{r(t0 + 1.55)});')

# ---------------------------------------------------------------- V1: Delhi, the wait is over
s, e = L["V1"]["start"], L["V2"]["start"]
add(f'<div id="s1" class="clip" data-start="{s}" data-duration="{r(e - s)}" data-track-index="8" style="z-index:20">'
    '<div class="layer scrim-b"></div>'
    '<div id="s1a" class="abs disp" style="left:90px;top:1120px;font-size:120px">DELHI,</div>'
    '<div id="s1b" class="abs disp chrome" style="left:90px;top:1232px;font-size:150px">THE WAIT</div>'
    '<div id="s1c" class="abs disp red" style="left:90px;top:1362px;font-size:150px">IS OVER.</div></div>')
pop("#s1a", at("V1", 0.19), "{x:-80,opacity:0}", "{x:0,opacity:1,duration:0.18,ease:'power4.out'}")
pop("#s1b", at("V1", 0.94))
pop("#s1c", at("V1", 1.4))

# ---------------------------------------------------------------- V2: EA SPORTS FC 26 — 1v1 · 32 players · 1 champion
s, e = L["V2"]["start"], L["A1"]["start"]
add(f'<section id="s2" class="clip scene ink" data-start="{s}" data-duration="{r(e - s)}" data-track-index="1" style="z-index:5">'
    '<div class="in"><div class="plate" id="s2p"><img src="assets/games/plates/916/01.jpg" alt="" /></div>'
    '<div class="layer scrim-t"></div><div class="layer" id="s2dim"></div><div class="gslash" id="s2sl"></div>'
    '<div id="s2a" class="abs disp chrome" style="left:470px;top:330px;font-size:120px">EA SPORTS</div>'
    '<div id="s2b" class="abs disp" style="left:466px;top:430px;font-size:300px">FC 26</div>'
    '<div id="s2r1" class="abs stat" style="top:760px"><span class="sv disp red">1V1</span><span class="sl mono">FORMAT</span></div>'
    '<div id="s2r2" class="abs stat" style="top:850px"><span class="sv disp">32</span><span class="sl mono">PLAYERS</span></div>'
    '<div id="s2r3" class="abs stat" style="top:940px"><span class="sv disp chrome">1</span><span class="sl mono">CHAMPION</span></div>'
    '</div></section>')
tw(f'tl.fromTo("#s2p",{{scale:1.18}},{{scale:1.0,duration:{r(e - s)},ease:"power2.out"}},{s});')
tw(f'tl.fromTo("#s2sl",{{x:-1400}},{{x:1400,duration:0.32,ease:"power2.inOut"}},{s});')
pop("#s2a", at("V2", 9.52), "{x:90,opacity:0}", "{x:0,opacity:1,duration:0.18,ease:'power4.out'}")
pop("#s2b", at("V2", 10.22), "{scale:1.6,opacity:0}", "{scale:1,opacity:1,duration:0.16,ease:'power4.out'}")
for i, t in enumerate((11.44, 12.72, 14.46)):
    pop(f"#s2r{i + 1}", at("V2", t), "{x:120,opacity:0}", "{x:0,opacity:1,duration:0.18,ease:'power4.out'}")

# ---------------------------------------------------------------- A1: N-X-T presents its first ever tournament: NXT CUP #1
s, e = L["A1"]["start"], L["A2"]["start"]
add(f'<div id="s3" class="clip" data-start="{s}" data-duration="{r(e - s)}" data-track-index="8" style="z-index:20">'
    '<div class="layer scrim-top"></div>'
    '<div id="s3a" class="abs mono kicker" style="top:330px">N-X-T PRESENTS</div>'
    '<div id="s3b" class="abs mono kicker red" style="top:380px">ITS FIRST EVER TOURNAMENT</div>'
    '<div class="abs" style="left:90px;top:450px;display:flex;align-items:flex-end;gap:26px">'
    '<div id="s3c" class="disp chrome" style="font-size:200px">NXT CUP</div>'
    '<div id="s3d" class="disp red" style="font-size:250px">#1</div></div></div>')
pop("#s3a", at("A1", 0.62), "{x:-60,opacity:0}", "{x:0,opacity:1,duration:0.18,ease:'power3.out'}")
pop("#s3b", at("A1", 1.64), "{x:-60,opacity:0}", "{x:0,opacity:1,duration:0.18,ease:'power3.out'}")
pop("#s3c", at("A1", 3.48), "{scale:1.7,opacity:0}", "{scale:1,opacity:1,duration:0.16,ease:'power4.out'}")
pop("#s3d", at("A1", 4.30), "{scale:2.2,opacity:0,rotate:-12}", "{scale:1,opacity:1,rotate:0,duration:0.16,ease:'power4.out'}")
tw(f'tl.fromTo("#s3c",{{x:0}},{{x:10,duration:0.04,repeat:5,yoyo:true,ease:"none"}},{at("A1", 4.30)});')

# ---------------------------------------------------------------- A2: Sunday 20 Dec · fully online · PS5 + PC cross-play
s, e = L["A2"]["start"], L["V3"]["start"]
add(f'<div id="s4" class="clip" data-start="{s}" data-duration="{r(e - s)}" data-track-index="8" style="z-index:20">'
    '<div class="layer scrim-top"></div>'
    '<div id="s4d" class="abs datebox"><div class="mono dDay">SUNDAY</div><div class="disp dNum">20</div><div class="disp dMon red">DEC</div></div>'
    '<div id="s4c1" class="abs chip mono" style="top:350px">FULLY ONLINE</div>'
    '<div id="s4c2" class="abs chip mono" style="top:450px">PS5 <b class="red">×</b> PC</div>'
    '<div id="s4c3" class="abs chip mono redchip" style="top:550px">CROSS-PLAY</div></div>')
pop("#s4d", at("A2", 7.32), "{scale:1.4,opacity:0}", "{scale:1,opacity:1,duration:0.18,ease:'power4.out'}")
for i, t in enumerate((8.66, 9.56, 11.03)):
    pop(f"#s4c{i + 1}", at("A2", t), "{x:120,opacity:0}", "{x:0,opacity:1,duration:0.16,ease:'power4.out'}")

# ---------------------------------------------------------------- V3: and the prize pool? ₹25,000
s, e = L["V3"]["start"], L["A3"]["start"]
add(f'<section id="s5" class="clip scene ink" data-start="{s}" data-duration="{r(e - s)}" data-track-index="1" style="z-index:5">'
    '<div class="in"><div class="layer" id="s5glow"></div><div class="gslash" id="s5sl" style="top:820px"></div>'
    '<div id="s5a" class="abs mono kicker" style="top:420px;font-size:40px">THE PRIZE POOL</div>'
    f'<div id="s5b" class="abs disp chrome" style="left:0;width:1080px;text-align:center;top:520px;font-size:290px">{rs("₹25,000")}</div>'
    '<div id="s5c" class="abs mono kicker red" style="top:800px;left:0;width:1080px;text-align:center">TOP 4 GET PAID</div>'
    '</div></section>')
tw(f'tl.fromTo("#s5glow",{{opacity:0}},{{opacity:1,duration:0.6,ease:"power2.out"}},{s});')
pop("#s5a", at("V3", 26.16), "{y:20,opacity:0}", "{y:0,opacity:1,duration:0.2,ease:'power3.out'}")
pop("#s5b", at("V3", 27.65), "{scale:2,opacity:0}", "{scale:1,opacity:1,duration:0.16,ease:'power4.out'}")
tw(f'tl.fromTo("#s5sl",{{x:-1400}},{{x:0,duration:0.25,ease:"power4.out"}},{at("V3", 27.65)});')
tw(f'tl.fromTo("#s5b",{{x:0}},{{x:12,duration:0.04,repeat:5,yoyo:true,ease:"none"}},{at("V3", 27.7)});')
pop("#s5c", at("V3", 28.6), "{y:20,opacity:0}", "{y:0,opacity:1,duration:0.2,ease:'power3.out'}")

# ---------------------------------------------------------------- A3: prize ladder
s, e = L["A3"]["start"], L["A4"]["start"]
rows = [("1ST", "₹12,000", 14.35, "first"), ("2ND", "₹6,000", 16.42, ""), ("3RD", "₹4,000", 18.15, ""), ("4TH", "₹3,000", 19.62, "")]
rh = "".join(
    f'<div id="lad{i}" class="abs lrow {c}" style="top:{300 + i * 170 + (0 if i == 0 else 40)}px">'
    f'<span class="lpos mono">{p}</span><span class="lamt disp{" chrome" if i == 0 else ""}">{rs(a)}</span></div>'
    for i, (p, a, _t, c) in enumerate(rows))
add(f'<section id="s6" class="clip scene ink" data-start="{s}" data-duration="{r(e - s)}" data-track-index="1" style="z-index:5">'
    f'<div class="in"><div class="layer" id="s6glow"></div>{rh}'
    f'<div id="s6t" class="abs mono kicker" style="top:1000px">TOTAL {"₹"}25,000 · NXT CUP #1</div></div></section>')
for i, (_p, _a, t, _c) in enumerate(rows):
    pop(f"#lad{i}", at("A3", t), "{x:-160,opacity:0}", "{x:0,opacity:1,duration:0.2,ease:'power4.out'}")
pop("#s6t", at("A3", 20.3), "{opacity:0}", "{opacity:1,duration:0.2}")

# ---------------------------------------------------------------- A4: entry ₹399 · only 32 spots
s, e = L["A4"]["start"], L["V4"]["start"]
slots = "".join(f'<i class="slot" id="sl{k}"></i>' for k in range(32))
add(f'<div id="s7" class="clip" data-start="{s}" data-duration="{r(e - s)}" data-track-index="8" style="z-index:20">'
    '<div class="layer scrim-top"></div>'
    '<div id="s7a" class="abs mono kicker" style="top:290px">ENTRY</div>'
    f'<div id="s7b" class="abs disp chrome" style="left:84px;top:335px;font-size:210px">{rs("₹399")}</div>'
    f'<div id="s7g" class="abs slots" style="left:90px;top:530px">{slots}</div>'
    '<div id="s7c" class="abs disp red" style="left:90px;top:615px;font-size:80px">ONLY 32 SPOTS</div></div>')
pop("#s7a", at("A4", 23.43), "{x:-60,opacity:0}", "{x:0,opacity:1,duration:0.16,ease:'power3.out'}")
pop("#s7b", at("A4", 24.16), "{scale:1.6,opacity:0}", "{scale:1,opacity:1,duration:0.16,ease:'power4.out'}")
tw(f'tl.fromTo("#s7g .slot",{{opacity:0,scale:0.4}},{{opacity:1,scale:1,duration:0.08,stagger:0.02,ease:"power2.out"}},{at("A4", 25.46)});')
tw(f'tl.to("#s7g .slot",{{backgroundColor:"#e1060f",duration:0.05,stagger:0.018}},{at("A4", 26.30)});')
pop("#s7c", at("A4", 26.30), "{scale:1.4,opacity:0}", "{scale:1,opacity:1,duration:0.16,ease:'power4.out'}")

# ---------------------------------------------------------------- V4: semis + final live on YouTube · on the mic · bring your best
s, e = L["V4"]["start"], L["V5"]["start"]
add(f'<div id="s8" class="clip" data-start="{s}" data-duration="{r(e - s)}" data-track-index="8" style="z-index:20">'
    '<div class="layer scrim-b"></div>'
    '<div id="s8a" class="abs disp" style="left:90px;top:1060px;font-size:100px">SEMI-FINAL + FINAL</div>'
    '<div id="s8b" class="abs ytpill"><i class="play"></i><span class="mono">LIVE ON YOUTUBE</span></div>'
    '<div id="s8c" class="abs micstrap"><span class="mono msA">ON THE MIC</span><span class="disp msB">VINOL ARUN</span></div>'
    '<div id="s8d" class="abs disp chrome" style="left:90px;top:1380px;font-size:140px">BRING YOUR BEST.</div></div>')
pop("#s8a", at("V4", 30.33), "{x:-80,opacity:0}", "{x:0,opacity:1,duration:0.18,ease:'power4.out'}")
pop("#s8b", at("V4", 31.52), "{scale:0.6,opacity:0}", "{scale:1,opacity:1,duration:0.2,ease:'back.out(2)'}")
pop("#s8c", at("V4", 33.46), "{x:-80,opacity:0}", "{x:0,opacity:1,duration:0.18,ease:'power4.out'}")
tw(f'tl.to(["#s8a","#s8b","#s8c"],{{opacity:0,y:-30,duration:0.15,ease:"power2.in"}},{r(at("V4", 35.12) - 0.15)});')
tw(f'tl.set("#s8d",{{top:1160}},0);')
pop("#s8d", at("V4", 35.38), "{scale:1.5,opacity:0}", "{scale:1,opacity:1,duration:0.16,ease:'power4.out'}")

# ---------------------------------------------------------------- V5: link in bio · register now
s, e = L["V5"]["start"], SPLIT_START
add(f'<div id="s9" class="clip" data-start="{s}" data-duration="{r(e - s)}" data-track-index="8" style="z-index:20">'
    '<div class="layer scrim-b"></div><div class="gslash" id="s9sl" style="top:1240px"></div>'
    '<div id="s9a" class="abs disp chrome" style="left:0;width:1080px;text-align:center;top:1060px;font-size:170px">LINK IN BIO</div>'
    '<div id="s9b" class="abs disp regbox" style="top:1300px">REGISTER NOW</div></div>')
pop("#s9a", at("V5", 36.66), "{scale:1.5,opacity:0}", "{scale:1,opacity:1,duration:0.16,ease:'power4.out'}")
tw(f'tl.fromTo("#s9sl",{{x:-1400}},{{x:0,duration:0.22,ease:"power4.out"}},{at("V5", 37.5)});')
pop("#s9b", at("V5", 37.64), "{scaleX:0}", "{scaleX:1,duration:0.2,ease:'power4.out'}")

# ---------------------------------------------------------------- split: A "N-X-T." / V "Next generation."
add(f'<div id="seam" class="clip" data-start="{SPLIT_START}" data-duration="{r(END_START - SPLIT_START)}" data-track-index="8" style="z-index:32">'
    '<div id="seamBar"></div><div id="seamTxt" class="disp">N-X-T.</div><div id="seamGen" class="disp">NEXT GENERATION.</div></div>')
tw(f'tl.fromTo("#seamBar",{{scaleX:0}},{{scaleX:1,duration:0.2,ease:"power4.out"}},{SPLIT_START});')
pop("#seamTxt", at("A5", 29.27), "{scale:1.6,opacity:0}", "{scale:1,opacity:1,duration:0.15,ease:'power4.out'}")
pop("#seamGen", at("V6", 45.15), "{y:30,opacity:0}", "{y:0,opacity:1,duration:0.18,ease:'power3.out'}")

# ---------------------------------------------------------------- captions (lines whose words aren't already the graphic)
for l in LINES:
    if l["id"] not in ():
        continue
    caps = l["caps"]
    for gi, (gs, txt) in enumerate(caps):
        ge = caps[gi + 1][0] if gi + 1 < len(caps) else l["start"] + l["dur"] - 0.1
        cid = f"cap-{l['id']}-{gi}"
        add(f'<div id="{cid}" class="clip cap" data-start="{r(gs)}" data-duration="{r(ge - gs)}" data-track-index="9" style="z-index:40">'
            f'<span id="{cid}-t" class="capt disp">{rs(txt)}</span></div>')
        tw(f'tl.fromTo("#{cid}-t",{{scale:0.86,opacity:0}},{{scale:1,opacity:1,duration:0.09,ease:"back.out(2.4)"}},{r(gs)});')

# ---------------------------------------------------------------- end card
add(f'<video id="v-end" class="clip" src="assets/footage/logo-end.mp4" data-start="{END_START}" data-duration="{r(LENGTH - END_START)}" data-media-start="0" muted playsinline data-track-index="4" style="left:0;top:0;width:1080px;height:1920px;z-index:50"></video>')
add(f'<div id="endtxt" class="clip" data-start="{r(END_START + 0.5)}" data-duration="{r(LENGTH - END_START - 0.5)}" data-track-index="7" style="z-index:51">'
    '<div id="et1" class="disp">NXT CUP #1 · SUN 20 DEC</div><div id="et2" class="mono">REGISTER · LINK IN BIO · @NXT._ESPORTS</div></div>')
tw(f'tl.fromTo("#et1",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.25,ease:"power2.out"}},{r(END_START + 0.5)});')
tw(f'tl.fromTo("#et2",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.25,ease:"power2.out"}},{r(END_START + 0.7)});')
add(f'<div id="grain" class="clip layer" data-start="0" data-duration="{LENGTH}" data-track-index="10" data-layout-ignore style="z-index:90"></div>')

# ---------------------------------------------------------------- sound
add(f'<audio id="bed" src="assets/music/cup-bed.mp3" data-start="0" data-duration="{LENGTH}" data-track-index="20" data-volume="0.22"></audio>')
hits = [L["V2"]["start"], at("A1", 3.48), at("V3", 27.65), SPLIT_START]
for k, t in enumerate(hits):
    add(f'<audio id="sfx-i{k}" src="assets/sfx/impact.mp3" data-start="{r(t)}" data-duration="1.4" data-track-index="21" data-volume="0.4"></audio>')
for k, lid in enumerate(("A1", "A2", "V3", "A3", "A4", "V4", "V5")):
    f = "whoosh-1" if k % 2 == 0 else "whoosh-2"
    add(f'<audio id="sfx-w{k}" src="assets/sfx/{f}.mp3" data-start="{r(L[lid]["start"] - 0.08)}" data-duration="0.5" data-media-start="0.05" data-track-index="22" data-volume="0.25"></audio>')
add(f'<audio id="sfx-end" src="assets/sfx/whoosh-1.mp3" data-start="{r(END_START - 0.08)}" data-duration="0.5" data-track-index="22" data-volume="0.32"></audio>')

CSS = (ROOT / "tools/style.css").read_text()
page = f"""<!doctype html>
<html lang="en" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>NXT Cup #1 hype reel</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
{CSS}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{LENGTH}" data-fps="30" data-width="1080" data-height="1920">
      <div id="bg" class="layer ink"></div>
      {chr(10).join("      " + h for h in html).lstrip()}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {chr(10).join("      " + j for j in js).lstrip()}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
(ROOT / "index.html").write_text(page)
print("wrote index.html", len(html), "elements", len(js), "tweens", "length", LENGTH)
