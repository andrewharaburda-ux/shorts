"""Gold Slot: country balls drop through a peg board one at a time. Red slot = out. First into GOLD wins."""
import sys, math, random; sys.path.insert(0, "/home/user/youtube")
from asmrlib import *
SCR = "/tmp/claude-0/s/348676788378/scratchpad/"
TAG = sys.argv[sys.argv.index("--tag")+1] if "--tag" in sys.argv else "a"
OUT = f"/home/user/youtube/shorts/asmr_goldslot_{TAG}.mp4"
SEED0 = int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 1
C = [("USA", (37, 70, 170), (220, 40, 50)), ("BRAZIL", (0, 156, 59), (255, 223, 0)), ("JAPAN", (245, 245, 245), (200, 16, 46)),
     ("MEXICO", (0, 104, 71), (206, 17, 38)), ("GERMANY", (20, 20, 20), (255, 206, 0)), ("FRANCE", (0, 85, 164), (239, 65, 53)),
     ("ITALY", (0, 146, 70), (206, 43, 55)), ("CANADA", (216, 6, 33), (245, 245, 245)), ("KOREA", (245, 245, 245), (0, 71, 160)),
     ("ARGENTINA", (116, 172, 223), (245, 245, 245)), ("SPAIN", (170, 21, 27), (241, 191, 0)), ("UK", (1, 33, 105), (200, 16, 46))]
NB = len(C); BR = 30; FPS = 30
TXT = {"JAPAN": (200, 16, 46), "KOREA": (0, 71, 160), "ARGENTINA": (20, 40, 90)}
PR = 9; ROWS = 8; PY0 = 580; PDY = 92; PDX = 112
PEGS = []
for r in range(ROWS):
    n = 8 if r % 2 == 0 else 7
    for k in range(n): PEGS.append((540+(k-(n-1)/2)*PDX, PY0+r*PDY))
LX, RX = 90, 990
NBIN = 7; BW = (RX-LX)/NBIN; BIN_TOP = PY0+ROWS*PDY+10; BIN_BOT = BIN_TOP+170
GOLDBIN = 3
DROP = 1.75; T1 = 1.2

def sim(seed, maxt=40):
    rnd = random.Random(seed)
    order = list(range(NB)); rnd.shuffle(order)
    x = [0.0]*NB; y = [0.0]*NB; vx = [0.0]*NB; vy = [0.0]*NB
    st = [0]*NB  # 0 waiting, 1 falling, 2 out, 3 gold
    rel = {order[n]: T1+n*DROP for n in range(NB)}
    xo = {i: rnd.uniform(-380, 380) for i in range(NB)}
    dt = 1/600; t = 0.0; k = 0; frames = []; hits = []; res = {}; win = None; end = None
    while t < maxt:
        for i in range(NB):
            if st[i] == 0 and t >= rel[i] and win is None:
                st[i] = 1; x[i] = 540+xo[i]; y[i] = 470; vx[i] = rnd.uniform(-150, 150); vy[i] = 0
        for i in range(NB):
            if st[i] != 1: continue
            vy[i] += 1300*dt; x[i] += vx[i]*dt; y[i] += vy[i]*dt
            for (px, py) in PEGS:
                dx, dy = x[i]-px, y[i]-py; d2 = dx*dx+dy*dy
                if d2 < (BR+PR)**2:
                    d = math.sqrt(d2) or 1; nx, ny = dx/d, dy/d; vn = vx[i]*nx+vy[i]*ny
                    if vn < 0:
                        vx[i] -= 1.55*vn*nx; vy[i] -= 1.55*vn*ny
                        vx[i] += rnd.uniform(-35, 35)
                        if abs(vx[i]) < 60: vx[i] += rnd.choice([-1, 1])*rnd.uniform(70, 130)
                        if -vn > 120: hits.append((t, i, py))
                    x[i], y[i] = px+nx*(BR+PR+0.2), py+ny*(BR+PR+0.2)
            if x[i] < LX+BR: x[i] = LX+BR; vx[i] = abs(vx[i])*0.6
            if x[i] > RX-BR: x[i] = RX-BR; vx[i] = -abs(vx[i])*0.6
            if y[i] > BIN_TOP+BR+10:
                b = int(min(NBIN-1, max(0, (x[i]-LX)//BW)))
                res[i] = (b, t)
                if b == GOLDBIN and win is None: st[i] = 3; win = i; end = t
                else: st[i] = 2
                bx = LX+(b+0.5)*BW; x[i] = bx
        for i in range(NB):
            if st[i] != 1: continue
            for j in range(i+1, NB):
                if st[j] != 1: continue
                dx, dy = x[j]-x[i], y[j]-y[i]; d = math.hypot(dx, dy)
                if 0 < d < 2*BR:
                    nx, ny = dx/d, dy/d; rv = (vx[j]-vx[i])*nx+(vy[j]-vy[i])*ny
                    if rv < 0: vx[i] += rv*nx; vy[i] += rv*ny; vx[j] -= rv*nx; vy[j] -= rv*ny
                    o = (2*BR-d)/2; x[i] -= nx*o; y[i] -= ny*o; x[j] += nx*o; y[j] += ny*o
        if k % 20 == 0: frames.append((list(x), list(y), list(st)))
        k += 1; t += dt
        if end is not None and t > end+4.6: break
        if all(s >= 2 for s in st) and win is None: break
    return frames, hits, res, win, end, order, rel

best = None
for s in ([SEED0] if "--fixed" in sys.argv else range(SEED0, SEED0+400)):
    fr, hits, res, win, end, order, rel = sim(s)
    if win is None: continue
    n = order.index(win)
    if "--fixed" not in sys.argv and not (16 <= end <= 25): continue
    outs = sorted(t for i, (b, t) in res.items() if i != win)
    score = n*1.0 - abs(end-21)*0.3
    if best is None or score > best[0]: best = (score, s)
SEED = best[1]
FR, HITS, RES, WIN, END, ORDER, REL = sim(SEED)
print("seed", SEED, "end", round(END, 1), "winner", C[WIN][0], "drop#", ORDER.index(WIN)+1, "outs", [(C[i][0], b) for i, (b, t) in sorted(RES.items(), key=lambda q: q[1][1])])
DUR = END+4.5
OUTS = sorted([(t, i) for i, (b, t) in RES.items() if i != WIN])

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
    fi = min(len(FR)-1, int(t*FPS)); xs, ys, st = FR[fi]
    # bins
    for b in range(NBIN):
        x0 = LX+b*BW; gold = b == GOLDBIN
        colb = GOLD if gold else (225, 60, 70)
        glow = 0.55+0.45*abs(math.sin(t*3)) if gold else 0.5
        d.rounded_rectangle((x0+6, BIN_TOP, x0+BW-6, BIN_BOT), 14, fill=colb+(int(90*glow),), outline=colb+(255,), width=4)
    d.line((LX, 470, LX, BIN_BOT), fill=(120, 140, 190, 160), width=6); d.line((RX, 470, RX, BIN_BOT), fill=(120, 140, 190, 160), width=6)
    for (px, py) in PEGS:
        d.ellipse((px-PR, py-PR, px+PR, py+PR), fill=(215, 225, 245, 255))
    G2 = L.filter(ImageFilter.GaussianBlur(8)); c.alpha_composite(G2); c.alpha_composite(L)
    for b in range(NBIN):
        x0 = LX+b*BW
        put(c, text_img("WIN" if b == GOLDBIN else "OUT", FB, 40 if b == GOLDBIN else 32, NAVY if b == GOLDBIN else WHITE), x0+BW/2, BIN_BOT-40, 1, 1)
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    for k in range(NB):
        if st[k] == 0: continue
        a = 255
        if st[k] == 2:
            e = t-RES[k][1]; a = int(255*clamp(1-e/0.9))
            if a <= 0: continue
        if t > END and k != WIN: a = int(a*clamp(1-(t-END)/0.4))
        if a <= 0: continue
        sc = 1.0
        if k == WIN and t > END: sc = 1.0+0.6*eout(clamp((t-END)/0.5))
        ball(L, d, xs[k], ys[k], k, a, sc)
    c.alpha_composite(L)
    for k in range(NB):
        if st[k] == 1: put(c, text_img(C[k][0], FB, 28, WHITE), xs[k], ys[k]-BR-20, 1, 0.95)
    # next up preview
    waiting = [i for i in ORDER if REL[i] > t]
    if t < END and waiting:
        nx = waiting[0]
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        ball(L, d, 540, 470, nx, 140, 0.9); c.alpha_composite(L)
        put(c, text_img("NEXT: "+C[nx][0], FB, 34, (200, 210, 230)), 540, 520, 1, 0.9)
    if t < 1.6:
        a = fade(t, 0.0, 1.6, 0.01, 0.3)
        put(c, text_img("WHICH COUNTRY", FB, 104, WHITE), W/2, 200, 1, a)
        put(c, text_img("LANDS IN GOLD?", FB, 104, GOLD), W/2, 312, 1, a)
        put(c, text_img("Red slot = OUT. Pick yours", FB, 48, WHITE), W/2, 400, 1, a)
    elif t < END:
        left = NB-sum(1 for (tt, i) in OUTS if tt <= t)
        put(c, text_img(f"{left} LEFT", FB, 96, WHITE), W/2, 250, 1, 1)
        last = [i for (tt, i) in OUTS if tt <= t]
        if last:
            k = last[-1]; e = t-RES[k][1]
            if e < 1.3: put(c, text_img(f"{C[k][0]} IS OUT!", FB, 66, (255, 110, 110)), W/2, 355, 0.8+0.2*eback(e/0.3), clamp(e/0.1)*clamp((1.3-e)/0.3))
        if len(waiting) <= 3 and len(waiting) > 0: put(c, text_img("LAST DROP!" if len(waiting) == 1 else f"ONLY {len(waiting)} DROPS LEFT", FB, 50, GOLD), W/2, 440, 1, 0.6+0.4*abs(math.sin(t*4)))
    else:
        e = t-END
        put(c, text_img(C[WIN][0], FB, 120 if len(C[WIN][0]) < 9 else 96, GOLD), W/2, 260, 0.6+0.4*eback(clamp(e/0.4)), clamp(e/0.2))
        put(c, text_img("HITS GOLD!", FB, 100, WHITE), W/2, 380, 0.6+0.4*eback(clamp((e-0.15)/0.4)), clamp((e-0.15)/0.2))
        if e > 1.2: pill(c, "WHO WAS YOUR PICK?", W/2, 620, RED, WHITE, clamp((e-1.2)/0.3), 52)
        if e > 1.8: pill(c, "FOLLOW FOR THE NEXT DROP", W/2, 715, GOLD, NAVY, clamp((e-1.8)/0.3), 44)
    return c.convert("RGB")

if "--still" in sys.argv:
    for a in sys.argv[sys.argv.index("--still")+1:]: frame(float(a)).save(SCR+f"gold_{TAG}_{a}.png")
    sys.exit()
au = Audio(DUR)
au.pad([146.8, 220.0, 293.7, 349.2], 0, END, 0.04)
last = -1
for t0, i, py in HITS:
    if t0-last < 0.03 or t0 > END: continue
    last = t0; row = int((py-PY0)/PDY)
    marimba(au, t0, SCALE[(row+i) % len(SCALE)], 0.2)
for tt, i in OUTS:
    n = int(0.6*SR); ts = np.arange(n)/SR
    au.add(np.sin(2*np.pi*np.cumsum(420*np.exp(-ts*2.5))/SR)*np.exp(-ts*3.5)*0.3, tt)
    n = int(0.25*SR); ts = np.arange(n)/SR; au.add(np.sin(2*np.pi*55*ts)*np.exp(-ts*12)*0.5, tt)
for j, f in enumerate([523.3, 659.3, 784.0, 1046.5, 1318.5]): marimba(au, END+0.07*j, f, 0.5)
au.pad([261.6, 329.6, 392.0, 523.3], END, DUR, 0.07)
au.save(SCR+f"gold_{TAG}.wav"); render(frame, DUR, SCR+f"gold_{TAG}.wav", OUT, SCR+f"gold_{TAG}_")
