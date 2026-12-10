# NXT Cup #1 — hype reel

45.2 s, 1080×1920, 30 fps, plus a 4:5 (1080×1350) crop. Vinol Arun opens and closes, Aditya Soni gives the details.

Footage (raw/, git-ignored; download from Drive in the "NXT reels (Drive downloads)" environment):
- `raw/vinol_fc26.mp4` = Drive `VID_20261205_203022_860_bsl.mp4` (id 1gJk2KEvuPlqPSVQzy4_bL3C9UAEE9j8F)
- `raw/aditya_hype.mp4` = Drive `Hype reel nxt.mp4` (id 1yj2lG6N6VGdQ97BvMprYeFYQ8OuIgeat)

`curl -L -o raw/<name>.mp4 "https://drive.usercontent.google.com/download?id=<id>&export=download&confirm=t"`

## Running order

| Time | Who | Line | Graphic |
| --- | --- | --- | --- |
| 0.0 | Vinol | Delhi, the wait is over. | kinetic type |
| 2.0 | Vinol | EA Sports FC 26, 1v1, 32 players, one champion | FC 26 plate, stat rows, PIP |
| 8.0 | Aditya | NXT presents its first ever tournament, the NXT Cup #1 | NXT CUP #1 slam |
| 12.4 | Aditya | Sunday 20 December, fully online, PS5 and PC cross-play | date block + chips |
| 17.0 | Vinol | And the prize pool? ₹25,000 | ₹25,000 hit, PIP |
| 21.4 | Aditya | ₹12k / 6k / 4k / 3k for 1st–4th | prize ladder, PIP |
| 27.8 | Aditya | Entry just ₹399, only 32 spots | ₹399 + 32 slots |
| 32.0 | Vinol | Semis + final live on YouTube, I'm on the mic. Bring your best. | YouTube pill, mic strap |
| 37.8 | Vinol | Link in bio. Register now. | register slam |
| 40.4 | Both | "N-X-T." (Aditya) / "Next generation." (Vinol) | split screen |
| 42.8 | — | logo end card, NXT CUP #1 · SUN 20 DEC · @NXT._ESPORTS | |

## Commands

```bash
python3 tools/timeline.py        # prints slots, writes cuts.json
python3 tools/prep_footage.py cuts.json
python3 tools/synth_bed.py       # assets/music/cup-bed.mp3 (needs scipy)
python3 tools/build.py
npx --yes hyperframes@0.8.164 render -q delivery -o renders/NXT_Cup1_Hype_9x16.mp4
ffmpeg -i renders/NXT_Cup1_Hype_9x16.mp4 -vf "crop=1080:1350:0:200" -c:a copy renders/NXT_Cup1_Hype_4x5.mp4
```

Every fact on screen (date, prizes, ₹399 entry, 32 spots, YouTube) is what the anchors say; Aditya says "$399", read as ₹399.
