"""16-Marble Escape Tournament: long-form 16:9 video.
python3 tournament.py --plan            -> simulate + print timeline
python3 tournament.py --still t1 t2 ... -> preview PNGs
python3 tournament.py --part i n        -> render video-only part i of n
python3 tournament.py --audio           -> write the soundtrack
python3 tournament.py --mux n           -> join parts + audio -> final mp4
"""
import sys, math, colorsys, random, subprocess, json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, "/home/user/youtube")
import shortlib as S
from shortlib import text_img, FB, FS, clamp, eout, eback, Audio, SR

W, H, FPS = 1920, 1080, 30
SCR = "/tmp/claude-0/s/348676788378/scratchpad/tour/"
OUT = "/home/user/youtube/long/marble_tournament.mp4"
os.makedirs(SCR, exist_ok=True); os.makedirs(os.path.dirname(OUT), exist_ok=True)
WHITE, GOLD, GRAY = (255, 255, 255), (250, 204, 21), (148, 163, 184)


def make_bg():
    g = Image.radial_gradient("L").resize((W, H))
    a = Image.new("RGBA", (W, H), (7, 10, 24, 255)); b = Image.new("RGBA", (W, H), (20, 30, 62, 255))
    return Image.composite(a, b, g)
BG = make_bg()

# ---------------- players ----------------
NAMES = ["RUBY", "BLAZE", "AMBER", "LEMON", "LIME", "JADE", "MINT", "TEAL",
         "AQUA", "SKY", "COBALT", "INDIGO", "VIOLET", "ORCHID", "ROSE", "CORAL"]
def pcol(i):
    r, g, b = colorsys.hsv_to_rgb((i / 16) * 0.97, 0.78, 1.0); return (int(r * 255), int(g * 255), int(b * 255))
COLS = [pcol(i) for i in range(16)]
SEED_ORDER = [0, 8, 4, 12, 2, 10, 6, 14, 1, 9, 5, 13, 3, 11, 7, 15]   # mixes colors across the bracket

# ---------------- arena + physics ----------------
NR = 10; R_IN, R_OUT = 70, 390; BR = 11; GRAV = 1500.0; GAP = 0.78
RADII = [R_IN + (R_OUT - R_IN) * i / (NR - 1) for i in range(NR)]
SPIN = [(0.85 + 0.12 * i) * (1 if i % 2 == 0 else -1) for i in range(NR)]
ARENA_Y = 600; ARENA_X = (500, 1420)


def simulate(seed, max_t=60):
    """Ball escape in a local frame centred at (0,0). Returns samples at 120Hz, bounces, breaks, escape time."""
    rnd = random.Random(seed)
    ang = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(250, 420)
    x, y = 0.0, -20.0; vx, vy = math.cos(ang) * sp, math.sin(ang) * sp
    dt = 1 / 600; t = 0.0; ring = 0; stuck = 0.0; k = 0
    samples = []; bounces = []; breaks = []; esc = None
    while t < max_t:
        vy += GRAV * dt; x += vx * dt; y += vy * dt
        if ring < NR:
            R = RADII[ring]; rot = SPIN[ring] * t + ring * 0.9
            d = math.hypot(x, y); gap = GAP + 0.004 * stuck
            if d + BR >= R:
                a = (math.atan2(y, x) - rot) % (2 * math.pi); m = BR / R
                if d - BR > R + 2:
                    breaks.append((t, ring)); ring += 1; stuck = 0.0
                    if ring == NR: esc = t
                elif not (m < a < gap - m) and d < R + BR * 0.6:
                    nx, ny = x / d, y / d; vn = vx * nx + vy * ny
                    if vn > 0:
                        vx -= 2 * vn * nx; vy -= 2 * vn * ny
                        s = math.hypot(vx, vy); tg = max(s, 900)
                        an = math.atan2(vy, vx) + rnd.uniform(-0.06, 0.06)
                        vx, vy = math.cos(an) * tg, math.sin(an) * tg
                        bounces.append((t, ring))
                    x, y = nx * (R - BR - 0.5), ny * (R - BR - 0.5)
            stuck += dt
        if k % 5 == 0: samples.append((x, y, ring))
        k += 1; t += dt
        if esc is not None and t > esc + 1.0: break
    return dict(s=samples, b=bounces, br=breaks, esc=esc)


def pick_match(seed_base, want_close=False):
    """Search seeds so both balls escape in a watchable time and the finish isn't a tie."""
    best = None
    for k in range(400):
        sa, sb = seed_base * 1000 + 2 * k, seed_base * 1000 + 2 * k + 1
        A, B = simulate(sa), simulate(sb)
        if A["esc"] is None or B["esc"] is None: continue
        first = min(A["esc"], B["esc"]); diff = abs(A["esc"] - B["esc"])
        if not (19 <= first <= 32) or diff < 0.6: continue
        if want_close and diff > 2.5: continue
        if not want_close and diff > 12: continue
        return A, B
    raise RuntimeError("no seeds for match %d" % seed_base)


# ---------------- tournament ----------------
ROUND_NAMES = ["ROUND OF 16", "QUARTERFINALS", "SEMIFINALS", "THE FINAL"]
INTRO, BRACKET_T, MATCH_INTRO, AFTER_WIN, OUTRO = 12.0, 7.0, 3.5, 3.5, 14.0
CACHE = SCR + "plan.json"


def build_plan():
    rounds = [[SEED_ORDER[i] for i in range(16)]]
    timeline = []; t = 0.0
    timeline.append(dict(kind="intro", t0=t, t1=t + INTRO)); t += INTRO
    sims = {}
    mid = 0
    for r in range(4):
        players = rounds[r]
        timeline.append(dict(kind="bracket", t0=t, t1=t + BRACKET_T, round=r)); t += BRACKET_T
        winners = []
        for m in range(len(players) // 2):
            a, b = players[2 * m], players[2 * m + 1]
            A, B = pick_match(1 + mid, want_close=(r == 3))
            first = min(A["esc"], B["esc"]); win = a if A["esc"] <= B["esc"] else b
            dur = MATCH_INTRO + first + AFTER_WIN
            timeline.append(dict(kind="match", t0=t, t1=t + dur, round=r, m=m, nm=len(players) // 2,
                                 a=a, b=b, win=win, first=first, ea=A["esc"], eb=B["esc"], id=mid))
            sims[mid] = (A, B); t += dur; winners.append(win); mid += 1
        rounds.append(winners)
    timeline.append(dict(kind="bracket", t0=t, t1=t + BRACKET_T, round=4)); t += BRACKET_T
    timeline.append(dict(kind="outro", t0=t, t1=t + OUTRO, champ=rounds[4][0])); t += OUTRO
    return rounds, timeline, sims, t


ROUNDS, TL, SIMS, DUR = build_plan()
CHAMP = ROUNDS[4][0]


def seg_at(t):
    for s in TL:
        if s["t0"] <= t < s["t1"]: return s
    return TL[-1]


# ---------------- drawing helpers ----------------
_txt = {}
def txt(s, fp, size, col):
    k = (s, fp, size, col)
    if k not in _txt: _txt[k] = text_img(s, fp, size, col)
    return _txt[k]


def put(c, img, cx, cy, sc=1.0, a=1.0):
    if a <= 0.01: return
    if sc != 1.0:
        img = img.resize((max(1, int(img.width * sc)), max(1, int(img.height * sc))), Image.LANCZOS)
    if a < 1:
        img = img.copy(); al = img.getchannel("A").point(lambda v: int(v * a)); img.putalpha(al)
    c.alpha_composite(img, (int(cx - img.width / 2), int(cy - img.height / 2)))


def ball(dr, x, y, r, col, a=255):
    dr.ellipse((x - r * 1.9, y - r * 1.9, x + r * 1.9, y + r * 1.9), fill=col + (int(a * 0.18),))
    dr.ellipse((x - r, y - r, x + r, y + r), fill=col + (a,))
    hl = tuple(min(255, int(v * 0.5 + 128)) for v in col)
    dr.ellipse((x - r * 0.45, y - r * 0.55, x - r * 0.05, y - r * 0.15), fill=hl + (a,))


def ring_col(i, a=255):
    r, g, b = colorsys.hsv_to_rgb(0.55 + 0.35 * i / NR, 0.55, 0.95); return (int(r * 255), int(g * 255), int(b * 255), a)


def sample(sim, st):
    s = sim["s"]; i = min(len(s) - 1, max(0, int(st * 120))); return s[i]


def draw_arena(c, dr, cx, cy, sim, st, pl, stopped_at, alpha=1.0):
    ring = sample(sim, min(st, stopped_at))[2] if st >= 0 else 0
    tt = max(0.0, min(st, stopped_at))
    lb = max([b[0] for b in sim["br"] if b[0] <= tt] or [0.0])
    for i in range(NR):
        if i < ring: continue
        R = RADII[i]; rot = SPIN[i] * tt + i * 0.9
        gap = GAP + (0.004 * max(0, tt - lb) if i == ring else 0)
        dr.arc((cx - R, cy - R, cx + R, cy + R), math.degrees(rot + gap), math.degrees(rot + 2 * math.pi),
               fill=ring_col(i, int(255 * alpha)), width=7)
    # break particles
    for tb, ri in sim["br"]:
        age = st - tb
        if 0 <= age < 0.9 and tb <= stopped_at:
            R = RADII[ri]; pr = random.Random(int(tb * 1000))
            for _ in range(26):
                an = pr.uniform(0, 2 * math.pi); sp = pr.uniform(150, 500)
                px = cx + R * math.cos(an) + math.cos(an) * sp * age; py = cy + R * math.sin(an) + math.sin(an) * sp * age + 400 * age * age
                al = int(255 * (1 - age / 0.9) * alpha); s = 4
                dr.rectangle((px - s, py - s, px + s, py + s), fill=ring_col(ri, al))
    col = COLS[pl]
    if st >= 0:
        for k in range(10, 0, -1):
            t2 = min(st, stopped_at) - k * 0.015
            if t2 < 0: continue
            x, y, _ = sample(sim, t2); r = BR * (1 - k / 14)
            dr.ellipse((cx + x - r, cy + y - r, cx + x + r, cy + y + r), fill=col + (int(80 * (1 - k / 10) * alpha),))
        x, y, _ = sample(sim, min(st, stopped_at))
    else:
        x, y = 0, -20
    ball(dr, cx + x, cy + y, BR, col, int(255 * alpha))
    return ring


def bracket_pos(r, i):
    """Centre of slot i in round r (r=0..4)."""
    xs = [175, 595, 1015, 1435, 1755]
    n = 16 >> r; top, bot = 150, 1040
    step = (bot - top) / 16
    span = 16 // n
    y = top + step * (i * span + span / 2)
    return xs[r], y


def draw_bracket(c, upto_round, t_local, reveal_round):
    dr = ImageDraw.Draw(c)
    put(c, txt("THE BRACKET" if upto_round < 4 else "CHAMPION", FB, 46, GOLD), W / 2, 70)
    for r in range(5):
        n = 16 >> r
        for i in range(n):
            x, y = bracket_pos(r, i)
            if r < 4:
                x2, y2 = bracket_pos(r + 1, i // 2)
                lc = (60, 72, 100, 255)
                dr.line((x + 170, y, (x + 170 + x2 - 170) / 2, y), fill=lc, width=3)
                dr.line(((x + 170 + x2 - 170) / 2, y, (x + 170 + x2 - 170) / 2, y2), fill=lc, width=3)
                dr.line(((x + 170 + x2 - 170) / 2, y2, x2 - 170, y2), fill=lc, width=3)
            if r > upto_round:
                dr.rounded_rectangle((x - 170, y - 20, x + 170, y + 20), 10, outline=(60, 72, 100, 255), width=2)
                continue
            p = ROUNDS[r][i]
            a = 1.0
            if r == reveal_round: a = clamp((t_local - 0.8 - i * 0.12) / 0.3)
            if a <= 0:
                dr.rounded_rectangle((x - 170, y - 20, x + 170, y + 20), 10, outline=(60, 72, 100, 255), width=2)
                continue
            out = r < upto_round and p not in ROUNDS[r + 1]
            fill = (30, 40, 66, int(255 * a)) if not out else (22, 28, 46, int(255 * a))
            dr.rounded_rectangle((x - 170, y - 20, x + 170, y + 20), 10, fill=fill, outline=COLS[p] + (int(255 * a * (0.35 if out else 1)),), width=2)
            ball(dr, x - 140, y, 9, COLS[p], int(255 * a * (0.4 if out else 1)))
            put(c, txt(NAMES[p], FB, 24, (100, 110, 130) if out else WHITE), x + 10, y, 1, a)


# ---------------- frames ----------------
def frame(t):
    c = BG.copy(); s = seg_at(t); lt = t - s["t0"]; d = s["t1"] - s["t0"]
    k = s["kind"]
    if k == "intro":
        a = clamp(lt / 0.5) * clamp((d - lt) / 0.5)
        put(c, txt("16 MARBLES.", FB, 96, WHITE), W / 2, 150, 0.8 + 0.2 * eback(clamp(lt / 0.5)), a)
        put(c, txt("ONLY ONE ESCAPES.", FB, 96, GOLD), W / 2, 260, 0.8 + 0.2 * eback(clamp((lt - 0.6) / 0.5)), a * clamp((lt - 0.6) / 0.3))
        dr = ImageDraw.Draw(c)
        for i in range(16):
            p = i; col, row = i % 8, i // 8
            x = 240 + col * 206; y = 520 + row * 230
            ai = a * clamp((lt - 1.6 - i * 0.12) / 0.3)
            if ai <= 0: continue
            bob = 8 * math.sin(lt * 2.2 + i)
            ball(dr, x, y + bob, 38, COLS[p], int(255 * ai))
            put(c, txt(NAMES[p], FB, 34, WHITE), x, y + 80, 1, ai)
        put(c, txt("Pick your marble now and comment it below!", FS, 44, GRAY), W / 2, 980, 1, a * clamp((lt - 4.5) / 0.4))
    elif k == "bracket":
        r = s["round"]
        a = clamp(lt / 0.4) * clamp((d - lt) / 0.4)
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        draw_bracket(L, r, lt, r if r > 0 else -1)
        if a < 1: L.putalpha(L.getchannel("A").point(lambda v: int(v * a)))
        c.alpha_composite(L)
        if r < 4:
            put(c, txt("NEXT: " + ROUND_NAMES[r], FB, 34, GRAY), W / 2, 1060 - 20, 1, a * clamp((lt - 2) / 0.4))
    elif k == "match":
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dr = ImageDraw.Draw(L)
        A, B = SIMS[s["id"]]; st = lt - MATCH_INTRO; first = s["first"]
        fa = clamp(lt / 0.4) * clamp((d - lt) / 0.4)
        stop = first + 0.9   # freeze the loser shortly after the winner escapes
        sides = [(s["a"], A, s["ea"]), (s["b"], B, s["eb"])]
        for j, (p, sim, esc) in enumerate(sides):
            winner = p == s["win"]
            lose_fade = 1.0 if winner or st < first else max(0.35, 1 - (st - first) / 0.8 * 0.65)
            ring = draw_arena(L, dr, ARENA_X[j], ARENA_Y, sim, st, p, sim["esc"] + 1.0 if winner else stop, fa * lose_fade)
        for j, (p, sim, esc) in enumerate(sides):
            if p == s["win"] and st >= first + 0.5:
                k2 = clamp((st - first - 0.5) / 0.45); cx = ARENA_X[j]
                rr = 70 * (0.6 + 0.4 * eback(k2))
                for q in range(4):
                    R2 = rr + 30 + q * 26 + 6 * math.sin(st * 4 + q)
                    dr.ellipse((cx - R2, ARENA_Y - R2, cx + R2, ARENA_Y + R2), outline=COLS[p] + (int(160 * k2 * fa / (q + 1)),), width=4)
                ball(dr, cx, ARENA_Y, rr, COLS[p], int(255 * k2 * fa))
        c.alpha_composite(L)
        # header
        hdr = f"{ROUND_NAMES[s['round']]}" + (f"  ·  MATCH {s['m'] + 1} OF {s['nm']}" if s["nm"] > 1 else "")
        put(c, txt(hdr, FB, 34, GRAY), W / 2, 48, 1, fa)
        put(c, txt("VS", FB, 64, WHITE), W / 2, ARENA_Y, 1, fa)
        for j, (p, sim, esc) in enumerate(sides):
            cx = ARENA_X[j]
            nm_a = fa
            put(c, txt(NAMES[p], FB, 64, COLS[p]), cx, 140, 1 if lt > 0.3 else 0.9 + 0.1 * eback(lt / 0.3), nm_a)
            ring = sample(sim, min(max(st, 0), stop if p != s["win"] else first))[2] if st > 0 else 0
            left = NR - ring
            if p == s["win"] and st >= first:
                k2 = st - first
                put(c, txt("ESCAPED!", FB, 56, GOLD), cx, 1040, 0.7 + 0.3 * eback(clamp(k2 / 0.35)), fa * clamp(k2 / 0.15))
            elif p != s["win"] and st >= first:
                put(c, txt(f"OUT  ·  {left} rings left", FS, 40, (120, 130, 150)), cx, 1040, 1, fa)
            else:
                put(c, txt(f"RINGS LEFT: {left}", FB, 40, WHITE), cx, 1040, 1, fa)
        if st < 0:
            n = int(-st) + 1
            put(c, txt(str(n) if st < -0.05 else "GO!", FB, 120, GOLD), W / 2, 260, 1 + 0.3 * (1 - (st % 1)), fa * clamp(-st * 3 if st > -0.3 else 1))
        else:
            clock = min(st, first)
            put(c, txt(f"{clock:4.1f}s", FS, 40, GRAY), W / 2, 680, 1, fa)
    elif k == "outro":
        a = clamp(lt / 0.5) * clamp((d - lt) / 0.6)
        p = s["champ"]
        dr = ImageDraw.Draw(c)
        # confetti (behind everything)
        pr = random.Random(3)
        for _ in range(140):
            x0 = pr.uniform(0, W); sp = pr.uniform(120, 300); ph = pr.uniform(0, 10); cc = COLS[pr.randrange(16)]
            y = (pr.uniform(-H, 0) + sp * lt) % (H + 40) - 20
            x = x0 + 30 * math.sin(lt * 2 + ph)
            dr.rectangle((x - 5, y - 8, x + 5, y + 8), fill=cc + (int(220 * a),))
        bob = 10 * math.sin(lt * 2)
        for k3 in range(5):
            rr = 120 + k3 * 30 + 10 * math.sin(lt * 3 + k3)
            dr.ellipse((W / 2 - rr, 470 - rr + bob, W / 2 + rr, 470 + rr + bob), outline=COLS[p] + (int(110 * a / (k3 + 1)),), width=4)
        ball(dr, W / 2, 470 + bob, 90, COLS[p], int(255 * a))
        put(c, txt("YOUR CHAMPION", FB, 60, GRAY), W / 2, 130, 1, a)
        put(c, txt(NAMES[p], FB, 150, COLS[p]), W / 2, 760, 0.7 + 0.3 * eback(clamp(lt / 0.5)), a)
        put(c, txt("Did your marble win? Tell me in the comments!", FS, 46, WHITE), W / 2, 900, 1, a * clamp((lt - 1.5) / 0.4))
        put(c, txt("Subscribe for the next tournament", FB, 40, GOLD), W / 2, 990, 1, a * clamp((lt - 3) / 0.4))
    return c.convert("RGB")


# ---------------- audio ----------------
def make_audio():
    au = Audio(DUR)
    chords = [[130.8, 196, 261.6, 329.6], [110, 164.8, 220, 261.6], [87.3, 130.8, 174.6, 220], [98, 146.8, 196, 246.9]]
    t = 0; i = 0
    while t < DUR:
        au.pad(chords[i % 4], t, min(DUR, t + 8.2), 0.035); t += 8; i += 1
    scale = [261.6, 293.7, 329.6, 392.0, 440.0, 523.3, 587.3, 659.3, 784.0, 880.0]
    mel = [0, 2, 4, 5, 4, 2, 3, 4, 6, 5, 4, 2, 0, 1, 2, 4, 5, 7, 6, 4]
    def mar(t0, f, v):
        n = int(0.5 * SR); ts = np.arange(n) / SR
        sg = (np.sin(2 * np.pi * f * ts) + 0.3 * np.sin(2 * np.pi * f * 4 * ts) * np.exp(-ts * 30)) * np.exp(-ts * 8)
        au.add(sg * v, t0)
    def shat(t0, v):
        n = int(0.5 * SR); ts = np.arange(n) / SR; nz = np.random.default_rng(int(t0 * 100)).normal(0, 1, n)
        nz = nz - Audio._lp(nz, 3); sg = nz * np.exp(-ts * 11) * 0.25 * v
        for f in (1568, 2093): sg += np.sin(2 * np.pi * f * ts) * np.exp(-ts * 6) * 0.1 * v
        au.add(sg, t0)
    for s in TL:
        if s["kind"] in ("bracket",): au.whoosh(s["t0"] + 0.1, 0.12)
        if s["kind"] == "intro": au.impact(s["t0"] + 0.2, 0.25); au.impact(s["t0"] + 0.8, 0.25)
        if s["kind"] == "outro": au.bell(s["t0"] + 0.2, 0.3); au.impact(s["t0"] + 0.2, 0.3)
        if s["kind"] != "match": continue
        A, B = SIMS[s["id"]]; g0 = s["t0"] + MATCH_INTRO; first = s["first"]
        for cnt in (3, 2, 1): au.tick(g0 - cnt, 0.25)
        au.bell(g0, 0.18)
        for j, sim in enumerate((A, B)):
            mult = 1.0 if j == 0 else 1.5
            last = -1; win = (s["a"] if j == 0 else s["b"]) == s["win"]
            stop = first + 0.9
            for n, (tb, ri) in enumerate(sim["b"]):
                if tb > (sim["esc"] if win else stop) or tb - last < 0.08: continue
                last = tb; mar(g0 + tb, scale[mel[n % len(mel)]] * mult, 0.13)
            for tb, ri in sim["br"]:
                if tb <= (sim["esc"] if win else stop): shat(g0 + tb, 0.8)
        au.bell(g0 + first, 0.3); au.impact(g0 + first, 0.22)
    au.save(SCR + "tour.wav")


# ---------------- entry points ----------------
if __name__ == "__main__":
    if "--plan" in sys.argv:
        print("duration", round(DUR, 1), "s =", round(DUR / 60, 2), "min; champion", NAMES[CHAMP])
        for s in TL:
            extra = ""
            if s["kind"] == "match": extra = f"{NAMES[s['a']]} vs {NAMES[s['b']]} -> {NAMES[s['win']]}  ({s['ea']:.1f} / {s['eb']:.1f})"
            print(f"{int(s['t0']//60)}:{int(s['t0']%60):02d}  {s['kind']:8s} {ROUND_NAMES[s['round']] if 'round' in s and s['round']<4 else ''} {extra}")
    elif "--still" in sys.argv:
        for v in map(float, sys.argv[sys.argv.index("--still") + 1:]): frame(v).save(f"{SCR}still_{v}.png")
    elif "--part" in sys.argv:
        i, n = int(sys.argv[sys.argv.index("--part") + 1]), int(sys.argv[sys.argv.index("--part") + 2])
        nf = int(DUR * FPS); a, b = nf * i // n, nf * (i + 1) // n
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-b:v", "1300k", "-maxrate", "2000k", "-bufsize", "4000k",
                              "-pix_fmt", "yuv420p", "-profile:v", "high", "-g", "60", SCR + f"part{i}.mp4"], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("part", i, "rc", p.returncode)
    elif "--audio" in sys.argv:
        make_audio(); print("audio ok")
    elif "--mux" in sys.argv:
        n = int(sys.argv[sys.argv.index("--mux") + 1])
        open(SCR + "parts.txt", "w").write("".join(f"file 'part{i}.mp4'\n" for i in range(n)))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", SCR + "parts.txt", "-i", SCR + "tour.wav",
                        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                        "-shortest", "-movflags", "+faststart", OUT], check=True)
        print("muxed", OUT, os.path.getsize(OUT) // 1e6, "MB")
