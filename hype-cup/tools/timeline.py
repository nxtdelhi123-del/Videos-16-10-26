"""Single source of truth for the NXT Cup #1 hype reel. build.py, synth_bed.py and cuts.json come from here.

Each line: id, who, source file, in/out (seconds in the raw clip), speed, layout, caption groups.
Caption groups are (source time the group starts, text). Slots are laid end to end and snapped
to the 150 BPM half-beat grid (0.2 s), so cuts land on the music.
layouts: full (anchor fills the frame), pip (anchor in a box over a graphic scene),
         top / bottom (split-screen halves).
"""
import json
from pathlib import Path

PAD = 0.08          # room kept either side of each cut (matches prep_footage.py)
GRID = 0.2
GAP = 0.06
END_CARD = 2.4

V = "raw/vinol_fc26.mp4"      # Drive: VID_20261205_203022_860_bsl.mp4 (Vinol, 6 Dec)
A = "raw/aditya_hype.mp4"     # Drive: "Hype reel nxt.mp4" (Aditya, 8 Dec)

RAW = [
    ("V1", "vinol", V, 0.19, 2.02, 1.0, "full", [(0.19, "DELHI,"), (0.94, "THE WAIT IS OVER.")]),
    ("V2", "vinol", V, 9.52, 15.60, 1.06, "pip", [(9.52, "EA SPORTS FC 26."), (11.44, "ONE VS ONE."),
                                                (12.72, "32 PLAYERS"), (13.96, "AND ONE CHAMPION.")]),
    ("A1", "aditya", A, 0.62, 5.00, 1.06, "full", [(0.62, "N-X-T PRESENTS"), (1.36, "ITS FIRST EVER TOURNAMENT:"),
                                                 (3.41, "THE N-X-T CUP #1.")]),
    ("A2", "aditya", A, 6.92, 11.64, 1.06, "full", [(6.92, "SUNDAY THE 20TH"), (8.20, "OF DECEMBER."),
                                                  (8.66, "FULLY ONLINE."), (9.56, "PS5 AND PC"), (11.03, "CROSS-PLAY.")]),
    ("V3", "vinol", V, 25.50, 29.66, 1.0, "pip", [(25.58, "AND THE"), (26.16, "PRIZE POOL?"), (27.65, "₹25,000.")]),
    ("A3", "aditya", A, 14.35, 20.82, 1.06, "pip", [(14.35, "₹12,000"), (15.20, "FOR THE CHAMPION,"),
                                                  (16.42, "₹6,000 FOR SECOND,"), (18.15, "₹4,000 FOR THIRD"),
                                                  (19.62, "AND ₹3,000 FOR FOURTH.")]),
    ("A4", "aditya", A, 23.43, 27.40, 1.0, "full", [(23.43, "ENTRY IS JUST ₹399"), (25.46, "AND THERE ARE"),
                                                  (26.05, "ONLY 32 SPOTS.")]),
    ("V4", "vinol", V, 30.33, 36.28, 1.06, "full", [(30.33, "SEMI-FINAL AND FINAL"), (31.52, "LIVE ON YOUTUBE,"),
                                                  (32.64, "AND I'M ON THE MIC"), (34.30, "AS THE COMMENTATOR."),
                                                  (35.12, "SO BRING YOUR BEST.")]),
    ("V5", "vinol", V, 36.66, 39.08, 1.0, "full", [(36.66, "LINK IN BIO."), (37.64, "REGISTER NOW.")]),
    ("A5", "aditya", A, 29.27, 29.76, 1.0, "top", [(29.27, "N-X-T.")]),
    ("V6", "vinol", V, 45.12, 46.62, 1.0, "bottom", [(45.15, "NEXT GENERATION.")]),
]


def _snap(t):
    return round(-(-t // GRID) * GRID, 3) if abs(t / GRID - round(t / GRID)) > 1e-6 else round(t, 3)


LINES = []
t = 0.0
for lid, who, src, t_in, t_out, sp, lay, caps in RAW:
    i0 = max(0.0, t_in - PAD)
    clip = (t_out + PAD - i0) / sp
    LINES.append(dict(id=lid, who=who, src=src, t_in=t_in, t_out=t_out, speed=sp, layout=lay,
                      start=round(t, 3), dur=round(clip, 3), i0=i0,
                      caps=[(round(t + (s - i0) / sp, 3), txt) for s, txt in caps]))
    if lid == "A5":            # V6 answers straight after "N-X-T." in the split screen
        t = t + clip - 0.04
    else:
        t = _snap(t + (t_out - i0) / sp + GAP)

L = {l["id"]: l for l in LINES}
SPLIT_START = L["A5"]["start"]
END_START = _snap(L["V6"]["start"] + L["V6"]["dur"] - 0.05)
LENGTH = round(END_START + END_CARD, 3)


def at(lid, src_time):
    """Composition time of a moment in a line's source clip."""
    l = L[lid]
    return round(l["start"] + (src_time - l["i0"]) / l["speed"], 3)


if __name__ == "__main__":
    root = Path(__file__).resolve().parent.parent
    cuts = {l["id"]: {"src": l["src"], "in": l["t_in"], "out": l["t_out"], "speed": l["speed"]} for l in LINES}
    (root / "cuts.json").write_text(json.dumps(cuts, indent=2, ensure_ascii=False) + "\n")
    for l in LINES:
        print(f'{l["id"]:3} {l["start"]:6.2f} +{l["dur"]:5.2f}  {l["layout"]}')
    print("end card", END_START, "length", LENGTH)
