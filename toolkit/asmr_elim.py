"""Last Country Standing: 12 country balls in a spinning ring with a gap. Fall out = eliminated."""
import sys, math, random; sys.path.insert(0, "/home/user/youtube")
from asmrlib import *
SCR = "/tmp/claude-0/s/348676788378/scratchpad/"
TAG = sys.argv[sys.argv.index("--tag")+1] if "--tag" in sys.argv else "a"
THEME = sys.argv[sys.argv.index("--theme")+1] if "--theme" in sys.argv else "soccer"
OUT = f"/home/user/youtube/shorts/asmr_{THEME}_{TAG}.mp4"
SEED0 = int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 1
# name, main colour, stripe colour (drawn as a band across the ball)
THEMES = {
 "soccer": ([("REAL MADRID", (245, 245, 245), (254, 190, 16)), ("BARCELONA", (165, 0, 68), (0, 77, 152)), ("MAN UNITED", (218, 41, 28), (20, 20, 20)),
             ("LIVERPOOL", (200, 16, 46), (246, 235, 97)), ("ARSENAL", (239, 1, 7), (245, 245, 245)), ("BAYERN", (220, 5, 45), (0, 102, 178)),
             ("PSG", (0, 65, 112), (218, 41, 28)), ("JUVENTUS", (20, 20, 20), (245, 245, 245)), ("CHELSEA", (3, 70, 148), (245, 245, 245)),
             ("MAN CITY", (108, 171, 221), (245, 245, 245)), ("AC MILAN", (251, 9, 11), (20, 20, 20)), ("INTER MIAMI", (247, 181, 205), (35, 31, 32))],
            "LAST CLUB", "STANDING WINS", "Pick your club before it starts", "DID YOUR CLUB MAKE IT?", (130, 230, 160), "IS OUT!"),
 "nfl": ([("CHIEFS", (227, 24, 55), (255, 184, 28)), ("EAGLES", (0, 76, 84), (165, 172, 175)), ("COWBOYS", (0, 34, 68), (134, 147, 151)),
          ("49ERS", (170, 0, 0), (173, 153, 93)), ("PACKERS", (24, 48, 40), (255, 184, 28)), ("BILLS", (0, 51, 141), (198, 12, 48)),
          ("RAVENS", (36, 23, 115), (158, 124, 12)), ("LIONS", (0, 118, 182), (176, 183, 188)), ("STEELERS", (16, 24, 32), (255, 182, 18)),
          ("BEARS", (11, 22, 42), (200, 56, 3)), ("DOLPHINS", (0, 142, 151), (252, 76, 2)), ("BRONCOS", (251, 79, 20), (0, 34, 68))],
         "LAST NFL TEAM", "STANDING WINS", "Pick your team before it starts", "DID YOUR TEAM MAKE IT?", (120, 190, 255), "ARE OUT!"),
}
C, H1, H2, H3, ENDQ, ARENA, OUTW = THEMES[THEME]
NB = len(C); CX, CY, RA = 540, 1000, 450; BR = 54; G = 1500.0; GAP = 0.62; FPS = 30
if THEME == "soccer": RA, BR, G = 470, 52, 1350.0
pass
TXT = {"JAPAN": (200, 16, 46), "KOREA": (0, 71, 160), "ARGENTINA": (20, 40, 90)}

def sim(seed, maxt=60):
    rnd = random.Random(seed)
    pos = [];
    while len(pos) < NB:
        a = rnd.uniform(0, 2*math.pi); r = rnd.uniform(0, RA-BR-30)
        p = (CX+r*math.cos(a), CY+r*math.sin(a))
        if all(math.hypot(p[0]-q[0], p[1]-q[1]) > 2*BR+4 for q in pos): pos.append(p)
    x = [p[0] for p in pos]; y = [p[1] for p in pos]
    vx = [rnd.uniform(-500, 500) for _ in range(NB)]; vy = [rnd.uniform(-500, 200) for _ in range(NB)]
    alive = [True]*NB; out_t = [None]*NB; spin = rnd.choice([-1, 1])*rnd.uniform(0.9, 1.3); ph = rnd.uniform(0, 2*math.pi)
    dt = 1/600; t = 0.0; frames = []; hits = []; k = 0; falling = {}
    while t < maxt:
        gap_a = (ph+spin*t) % (2*math.pi); GW = 0.62+0.05*(NB-sum(alive))
        for i in range(NB):
            if out_t[i] is not None and t-out_t[i] > 2.0: continue
            vy[i] += G*dt; x[i] += vx[i]*dt; y[i] += vy[i]*dt
            if not alive[i]: continue
            dx, dy = x[i]-CX, y[i]-CY; d = math.hypot(dx, dy)
            if d+BR >= RA:
                a = (math.atan2(dy, dx)-gap_a) % (2*math.pi)
                if sum(alive) > 1 and a < GW and (a > BR/RA*0.9 and a < GW-BR/RA*0.9):
                    if d > RA: alive[i] = False; out_t[i] = t
                else:
                    nx, ny = dx/d, dy/d; vn = vx[i]*nx+vy[i]*ny
                    if vn > 0:
                        vx[i] -= 2*vn*nx; vy[i] -= 2*vn*ny
                        sp = math.hypot(vx[i], vy[i]); tg = max(sp, 900)
                        an = math.atan2(vy[i], vx[i])+rnd.uniform(-0.1, 0.1); vx[i], vy[i] = math.cos(an)*tg, math.sin(an)*tg
                        hits.append((t, i))
                    x[i], y[i] = CX+nx*(RA-BR-0.2), CY+ny*(RA-BR-0.2)
        for i in range(NB):
            if not alive[i]: continue
            for j in range(i+1, NB):
                if not alive[j]: continue
                dx, dy = x[j]-x[i], y[j]-y[i]; d = math.hypot(dx, dy)
                if 0 < d < 2*BR:
                    nx, ny = dx/d, dy/d; rv = (vx[j]-vx[i])*nx+(vy[j]-vy[i])*ny
                    if rv < 0:
                        vx[i] += rv*nx; vy[i] += rv*ny; vx[j] -= rv*nx; vy[j] -= rv*ny
                        if abs(rv) > 250: hits.append((t, -1))
                    o = (2*BR-d)/2; x[i] -= nx*o; y[i] -= ny*o; x[j] += nx*o; y[j] += ny*o
        if k % 20 == 0: frames.append((list(x), list(y), list(alive), gap_a, GW))
        k += 1; t += dt
        if sum(alive) == 1:
            if not falling: falling["end"] = t
            if t > falling["end"]+4.5: break
    return frames, hits, out_t, falling.get("end"), (spin, ph)

best = None
for s in ([SEED0] if '--fixed' in sys.argv else range(SEED0, SEED0+1200)):
    if s in (1541, 2963, 4033) and THEME != 'soccer': continue
    fr, hits, out_t, end, _ = sim(s, maxt=40)
    if end is None or (not (20 <= end <= 32) and '--fixed' not in sys.argv): continue
    ts = sorted(t for t in out_t if t is not None)
    first = ts[0]; gaps = [b-a for a, b in zip(ts, ts[1:])]
    # want: first elimination fast (hook), steady pacing, dramatic last duel
    duel = ts[-1]-ts[-2]
    if (duel > 7 or first > 3.0) and '--fixed' not in sys.argv: continue
    score = -abs(first-1.5)*2 - max(gaps)*0.4 + min(duel, 5)*0.5
    if best is None or score > best[0]: best = (score, s)
SEED = best[1]
FR, HITS, OUT_T, END, _ = sim(SEED, maxt=40)
WIN = [i for i in range(NB) if OUT_T[i] is None][0]
ORDER = sorted([i for i in range(NB) if OUT_T[i] is not None], key=lambda i: OUT_T[i])
print("seed", SEED, "end", round(END, 1), "winner", C[WIN][0], "outs", [(C[i][0], round(OUT_T[i], 1)) for i in ORDER])
DUR = END+4.5

def ball(L, d, x, y, i, a=255, scale=1.0):
    nm, c1, c2 = C[i]; r = BR*scale
    b = Image.new("RGBA", (int(2*r)+4, int(2*r)+4), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.ellipse((2, 2, 2*r+2, 2*r+2), fill=c1+(255,))
    m = Image.new("L", b.size, 0); ImageDraw.Draw(m).ellipse((2, 2, 2*r+2, 2*r+2), fill=255)
    st = Image.new("RGBA", b.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(st)
    if nm in ("JAPAN", "KOREA"): sd.ellipse((r+2-r*0.45, r+2-r*0.45, r+2+r*0.45, r+2+r*0.45), fill=c2+(255,))
    elif nm in ("FRANCE", "ITALY", "MEXICO"): sd.rectangle((r+2-r*0.35, 0, r+2+r*0.35, 2*r+4), fill=(245, 245, 245, 255)); sd.rectangle((r+2+r*0.35, 0, 2*r+4, 2*r+4), fill=c2+(255,))
    elif nm == "CANADA": sd.rectangle((r+2-r*0.5, 0, r+2+r*0.5, 2*r+4), fill=(245, 245, 245, 255)); sd.ellipse((r+2-r*0.28, r+2-r*0.28, r+2+r*0.28, r+2+r*0.28), fill=c1+(255,))
    elif nm == "GERMANY": sd.rectangle((0, r+2-r*0.33, 2*r+4, r+2+r*0.33), fill=(221, 0, 0, 255)); sd.rectangle((0, r+2+r*0.33, 2*r+4, 2*r+4), fill=c2+(255,))
    elif nm == "UK": sd.line((0, 0, 2*r+4, 2*r+4), fill=(245, 245, 245, 255), width=int(r*0.5)); sd.line((0, 2*r+4, 2*r+4, 0), fill=(245, 245, 245, 255), width=int(r*0.5)); sd.rectangle((r+2-r*0.22, 0, r+2+r*0.22, 2*r+4), fill=(245, 245, 245, 255)); sd.rectangle((0, r+2-r*0.22, 2*r+4, r+2+r*0.22), fill=(245, 245, 245, 255)); sd.rectangle((r+2-r*0.12, 0, r+2+r*0.12, 2*r+4), fill=c2+(255,)); sd.rectangle((0, r+2-r*0.12, 2*r+4, r+2+r*0.12), fill=c2+(255,))
    elif nm == "USA":
        for k in range(7): sd.rectangle((0, k*(2*r+4)/7, 2*r+4, k*(2*r+4)/7+(2*r+4)/14), fill=(c2 if k % 2 == 0 else (245, 245, 245))+(255,))
        sd.rectangle((0, 0, r+2, r+2), fill=c1+(255,))
    else: sd.rectangle((0, r+2-r*0.33, 2*r+4, r+2+r*0.33), fill=c2+(255,))
    b.paste(st, (0, 0), Image.composite(st, Image.new("RGBA", b.size, (0, 0, 0, 0)), m).split()[3])
    bd.ellipse((2, 2, 2*r+2, 2*r+2), outline=(255, 255, 255, 230), width=3)
    if a < 255: b.putalpha(Image.eval(b.split()[3], lambda v: v*a//255))
    L.alpha_composite(b, (int(x-r-2), int(y-r-2)))

def frame(t):
    c = BG.copy(); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    i = min(len(FR)-1, int(t*FPS)); xs, ys, al, ga, GWf = FR[i]
    nalive = sum(al)
    # arena with gap
    col = ARENA+(235,) if nalive > 1 else GOLD+(255,)
    d.arc((CX-RA-6, CY-RA-6, CX+RA+6, CY+RA+6), math.degrees(ga+GWf), math.degrees(ga+2*math.pi), fill=col, width=12)
    if nalive > 1:
        for ea in (ga, ga+GWf):
            ex, ey = CX+(RA+6)*math.cos(ea), CY+(RA+6)*math.sin(ea); d.ellipse((ex-13, ey-13, ex+13, ey+13), fill=(255, 70, 70, 255))
    G2 = L.filter(ImageFilter.GaussianBlur(10)); c.alpha_composite(G2); c.alpha_composite(L)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(NB):
        if OUT_T[k] is not None and t > OUT_T[k]+1.6: continue
        a = 255 if al[k] else int(255*clamp(1-(t-OUT_T[k])/1.6))
        if ys[k] > H+60: continue
        sc = 1.0
        if k == WIN and t > END: sc = 1.0+0.25*eout((t-END)/0.4)
        ball(L, d, xs[k], ys[k], k, a, sc)
    c.alpha_composite(L)
    # labels: name above each alive ball
    for k in range(NB):
        if al[k] and nalive > 1: put(c, text_img(C[k][0], FB, 32 if len(C[k][0])<9 else 26, WHITE), xs[k], ys[k]-BR-24, 1, 0.95)
    # header
    if t < 1.6:
        a = fade(t, 0.0, 1.6, 0.01, 0.3)
        put(c, text_img(H1, FB, 104, WHITE), W/2, 250, 1, a)
        put(c, text_img(H2, FB, 104, GOLD), W/2, 365, 1, a)
        put(c, text_img(H3, FB, 50, WHITE), W/2, 465, 1, a)
    elif t < END:
        put(c, text_img(f"{nalive} LEFT", FB, 96, WHITE), W/2, 300, 1, 1)
        last = [k for k in ORDER if OUT_T[k] <= t]
        if last:
            k = last[-1]; e = t-OUT_T[k]
            if e < 1.4: put(c, text_img(f"{C[k][0]} {OUTW}", FB, 70, (255, 110, 110)), W/2, 410, 0.8+0.2*eback(e/0.3), clamp(e/0.1)*clamp((1.4-e)/0.3))
        if nalive == 2: put(c, text_img("FINAL TWO", FB, 58, GOLD), W/2, 490, 1, 0.6+0.4*abs(math.sin(t*4)))
    else:
        e = t-END
        put(c, text_img(f"{C[WIN][0]}", FB, 120 if len(C[WIN][0])<9 else 92, GOLD), W/2, 280, 0.6+0.4*eback(clamp(e/0.4)), clamp(e/0.2))
        put(c, text_img("WIN!" if THEME == "nfl" else "WINS!", FB, 104, WHITE), W/2, 400, 0.6+0.4*eback(clamp((e-0.15)/0.4)), clamp((e-0.15)/0.2))
        if e > 1.2: pill(c, ENDQ, W/2, 1380, RED, WHITE, clamp((e-1.2)/0.3), 52)
        if e > 1.8: pill(c, "FOLLOW FOR THE NEXT ROUND", W/2, 1470, GOLD, NAVY, clamp((e-1.8)/0.3), 44)
    return c.convert("RGB")

if "--still" in sys.argv:
    for a in sys.argv[sys.argv.index("--still")+1:]: frame(float(a)).save(SCR+f"{THEME}_{TAG}_{a}.png")
    sys.exit()

au = Audio(DUR)
au.pad([130.8, 196, 261.6, 329.6], 0, END, 0.04)
# heartbeat-ish pulse that speeds up as fewer remain
tt = 0.3
while tt < END:
    n = sum(1 for k in range(NB) if OUT_T[k] is None or OUT_T[k] > tt)
    click(au, tt, 70, 0.5); tt += 0.25+0.04*n
last = -1
for t0, i in HITS:
    if t0-last < 0.045 or t0 > END: continue
    last = t0
    f = SCALE[(int(t0*7)) % len(SCALE)] if i >= 0 else SCALE[-1]*1.5
    marimba(au, t0, f, 0.22 if i >= 0 else 0.12)
for k in ORDER:
    t0 = OUT_T[k]; n = int(0.7*SR); ts = np.arange(n)/SR
    au.add(np.sin(2*np.pi*np.cumsum(520*np.exp(-ts*2.5))/SR)*np.exp(-ts*3)*0.35, t0)
    n = int(0.25*SR); ts = np.arange(n)/SR; au.add(np.sin(2*np.pi*55*ts)*np.exp(-ts*12)*0.6, t0)
for j, f in enumerate([523.3, 659.3, 784.0, 1046.5]):
    marimba(au, END+0.08*j, f, 0.5)
au.pad([261.6, 329.6, 392.0, 523.3], END, DUR, 0.07)
au.save(SCR+f"{THEME}_{TAG}.wav"); render(frame, DUR, SCR+f"{THEME}_{TAG}.wav", OUT, SCR+f"{THEME}_{TAG}_")
