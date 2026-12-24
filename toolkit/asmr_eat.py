"""Which color eats everyone? Blobs eat food and each other; last one wins."""
import sys, math, random; sys.path.insert(0, "/home/user/youtube")
from asmrlib import *
SCR = "/tmp/claude-0/s/348676788378/scratchpad/"
TAG = sys.argv[sys.argv.index("--tag")+1] if "--tag" in sys.argv else "a"
OUT = f"/home/user/youtube/shorts/asmr_eat_{TAG}.mp4"
SEED0 = int(sys.argv[sys.argv.index("--seed")+1]) if "--seed" in sys.argv else 1
NAMES = ["RED", "ORANGE", "YELLOW", "GREEN", "CYAN", "BLUE", "PURPLE", "PINK"]
COLS = [(239, 68, 68), (249, 115, 22), (250, 204, 21), (34, 197, 94), (34, 211, 238), (59, 130, 246), (168, 85, 247), (236, 72, 153)]
NB = 8; CX, CY, RA = 540, 1000, 470; FPS = 30; NF0 = 260

def sim(seed, maxt=45):
    rnd = random.Random(seed)
    x = []; y = []
    for i in range(NB):
        a = 2*math.pi*i/NB+rnd.uniform(-0.2, 0.2); r = rnd.uniform(220, 330)
        x.append(CX+r*math.cos(a)); y.append(CY+r*math.sin(a))
    r = [36.0]*NB; ang = [rnd.uniform(0, 2*math.pi) for _ in range(NB)]
    alive = [True]*NB; eaten_by = [None]*NB; out_t = [None]*NB
    food = []
    def spawn():
        while True:
            a = rnd.uniform(0, 2*math.pi); d = RA*math.sqrt(rnd.random())*0.95
            return [CX+d*math.cos(a), CY+d*math.sin(a)]
    for _ in range(NF0): food.append(spawn())
    dt = 1/240; t = 0; frames = []; ev = []; k = 0; end = None; nf = 0
    while t < maxt:
        for i in range(NB):
            if not alive[i]: continue
            sp = 330*(36/r[i])**0.35
            ang[i] += rnd.uniform(-0.6, 0.6)*dt*3
            x[i] += math.cos(ang[i])*sp*dt; y[i] += math.sin(ang[i])*sp*dt
            dx, dy = x[i]-CX, y[i]-CY; d = math.hypot(dx, dy)
            if d+r[i] > RA:
                nx, ny = dx/d, dy/d; vx, vy = math.cos(ang[i]), math.sin(ang[i]); vn = vx*nx+vy*ny
                if vn > 0: vx -= 2*vn*nx; vy -= 2*vn*ny; ang[i] = math.atan2(vy, vx)
                x[i], y[i] = CX+nx*(RA-r[i]), CY+ny*(RA-r[i])
            # eat food
            keep = []
            for fd in food:
                if (fd[0]-x[i])**2+(fd[1]-y[i])**2 < r[i]**2:
                    r[i] = math.sqrt(r[i]**2+7**2); ev.append((t, "food", i))
                else: keep.append(fd)
            food = keep
        for i in range(NB):
            if not alive[i]: continue
            for j in range(NB):
                if i == j or not alive[j]: continue
                d = math.hypot(x[j]-x[i], y[j]-y[i])
                if d < r[i]+r[j]:
                    if r[i] > r[j]*1.12 and d < r[i]-r[j]*0.3:
                        alive[j] = False; out_t[j] = t; eaten_by[j] = i; r[i] = math.sqrt(r[i]**2+r[j]**2); ev.append((t, "eat", i, j))
                    elif not (r[i] > r[j]*1.12 or r[j] > r[i]*1.12):
                        # bounce apart
                        nx, ny = (x[j]-x[i])/max(d, 1e-6), (y[j]-y[i])/max(d, 1e-6)
                        o = (r[i]+r[j]-d)/2; x[i] -= nx*o; y[i] -= ny*o; x[j] += nx*o; y[j] += ny*o
                        ang[i] = math.atan2(-ny, -nx)+rnd.uniform(-0.4, 0.4); ang[j] = math.atan2(ny, nx)+rnd.uniform(-0.4, 0.4)
                        ev.append((t, "bump", i))
        nf += dt
        if nf > 0.05 and len(food) < NF0: food.append(spawn()); nf = 0
        if k % 8 == 0: frames.append((list(x), list(y), list(r), list(alive), [tuple(f) for f in food]))
        k += 1; t += dt
        if sum(alive) == 1 and end is None: end = t
        if end is not None and t > end+4.5: break
    return frames, ev, out_t, eaten_by, end

if __name__ == "__main__":
    best = None
    for s in ([SEED0] if "--fixed" in sys.argv else range(SEED0, SEED0+120)):
        fr, ev, out_t, eb, end = sim(s)
        if end is None or (not (20 <= end <= 32) and "--fixed" not in sys.argv): continue
        ts = sorted(t for t in out_t if t is not None)
        sc = -abs(ts[0]-3)-max(b-a for a, b in zip([0]+ts, ts))*0.5
        if best is None or sc > best[0]: best = (sc, s)
    SEED = best[1]
    FR, EV, OUT_T, EB, END = sim(SEED)
    WIN = [i for i in range(NB) if OUT_T[i] is None][0]
    ORDER = sorted([i for i in range(NB) if OUT_T[i] is not None], key=lambda i: OUT_T[i])
    print("seed", SEED, "end", round(END, 1), "winner", NAMES[WIN], [(NAMES[EB[i]], NAMES[i], round(OUT_T[i], 1)) for i in ORDER])
    DUR = END+4.5

    def frame(t):
        c = BG.copy(); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        fi = min(len(FR)-1, int(t*FPS)); xs, ys, rs, al, food = FR[fi]
        d.ellipse((CX-RA-5, CY-RA-5, CX+RA+5, CY+RA+5), outline=(255, 255, 255, 200), width=6)
        for k_, (fx, fy) in enumerate(food):
            col = COLS[k_ % NB]; d.ellipse((fx-5, fy-5, fx+5, fy+5), fill=col+(200,))
        G2 = L.filter(ImageFilter.GaussianBlur(6)); c.alpha_composite(G2); c.alpha_composite(L)
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        idx = sorted([i for i in range(NB) if al[i]], key=lambda i: rs[i])
        for i in idx:
            x, y, r = xs[i], ys[i], rs[i]
            if i == WIN and t > END: r = r*(1+0.06*math.sin((t-END)*10)*math.exp(-(t-END)*2))
            d.ellipse((x-r, y-r, x+r, y+r), fill=COLS[i]+(255,), outline=(255, 255, 255, 235), width=4)
            d.ellipse((x-r*0.55, y-r*0.6, x-r*0.15, y-r*0.25), fill=tuple(int(v*0.55+255*0.45) for v in COLS[i])+(255,))
        c.alpha_composite(L)
        for i in idx:
            if rs[i] > 26: put(c, text_img(NAMES[i], FB, int(min(54, max(26, rs[i]*0.45))), WHITE), xs[i], ys[i], 1, 1)
        n = sum(al)
        if t < 1.6:
            a = fade(t, 0, 1.6, 0.01, 0.3)
            put(c, text_img("WHICH COLOR", FB, 110, WHITE), W/2, 250, 1, a); put(c, text_img("EATS EVERYONE?", FB, 110, GOLD), W/2, 370, 1, a)
            put(c, text_img("Pick one before it starts", FB, 50, WHITE), W/2, 470, 1, a)
        elif t < END:
            put(c, text_img(f"{n} LEFT", FB, 96, WHITE), W/2, 300, 1, 1)
            done = [i for i in ORDER if OUT_T[i] <= t]
            if done:
                j = done[-1]; e = t-OUT_T[j]
                if e < 1.4:
                    put(c, text_img(f"{NAMES[EB[j]]} ATE {NAMES[j]}!", FB, 72, COLS[EB[j]]), W/2, 410, 0.8+0.2*eback(e/0.3), clamp(e/0.1)*clamp((1.4-e)/0.3))
            if n == 2: put(c, text_img("FINAL TWO", FB, 58, GOLD), W/2, 490, 1, 0.6+0.4*abs(math.sin(t*4)))
        else:
            e = t-END
            put(c, text_img(NAMES[WIN], FB, 130, COLS[WIN]), W/2, 280, 0.6+0.4*eback(clamp(e/0.4)), clamp(e/0.2))
            put(c, text_img("ATE EVERYONE!", FB, 96, WHITE), W/2, 400, 0.6+0.4*eback(clamp((e-0.15)/0.4)), clamp((e-0.15)/0.2))
            if e > 1.2: pill(c, "DID YOU PICK RIGHT?", W/2, 1530, RED, WHITE, clamp((e-1.2)/0.3), 52)
            if e > 1.8: pill(c, "FOLLOW FOR THE NEXT ROUND", W/2, 1620, GOLD, NAVY, clamp((e-1.8)/0.3), 44)
        return c.convert("RGB")

    if "--still" in sys.argv:
        for a in sys.argv[sys.argv.index("--still")+1:]: frame(float(a)).save(SCR+f"eat_{TAG}_{a}.png")
        sys.exit()
    au = Audio(DUR); au.pad([130.8, 196, 261.6, 329.6], 0, END, 0.045)
    last = -1
    for e in EV:
        t0 = e[0]
        if t0 > END: continue
        if e[1] == "food":
            if t0-last < 0.06: continue
            last = t0; click(au, t0, SCALE[int(t0*11) % len(SCALE)]*2, 0.12)
        elif e[1] == "eat":
            n = int(0.35*SR); ts = np.arange(n)/SR
            au.add(np.sin(2*np.pi*np.cumsum(180+500*np.exp(-ts*9))/SR)*np.exp(-ts*7)*0.55, t0)
            marimba(au, t0+0.05, SCALE[min(10, 3+ORDER.index(e[3]))], 0.4)
    for j, f in enumerate([523.3, 659.3, 784.0, 1046.5]): marimba(au, END+0.08*j, f, 0.5)
    au.pad([261.6, 329.6, 392.0, 523.3], END, DUR, 0.07)
    au.save(SCR+f"eat_{TAG}.wav"); render(frame, DUR, SCR+f"eat_{TAG}.wav", OUT, SCR+f"eat_{TAG}_")
