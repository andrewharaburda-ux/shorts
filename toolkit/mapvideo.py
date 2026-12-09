"""The Map You Grew Up With Is Lying To You: narrated map video, 16:9.
python3 mapvideo.py --plan | --still t.. | --part i n | --audio | --mux n
"""
import sys, math, os, json, subprocess
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, "/home/user/youtube")
import shortlib as SL
from shortlib import text_img, FB, FS, clamp, eout, eback, Audio, SR, tts, mix

W, H, FPS = 1920, 1080, 30
SCR = "/tmp/claude-0/s/348676788378/scratchpad/map/"
OUT = "/home/user/youtube/long/map_lies.mp4"
os.makedirs(SCR, exist_ok=True)
WHITE, GOLD, GRAY, RED, GREEN = (255, 255, 255), (250, 204, 21), (148, 163, 184), (239, 68, 68), (34, 197, 94)
OCEAN = (12, 20, 40); LAND = (44, 58, 92); EDGE = (74, 92, 136)
HUE = {"gold": (250, 204, 21), "red": (239, 68, 68), "cyan": (34, 211, 238), "green": (74, 222, 128), "pink": (244, 114, 182), "orange": (251, 146, 60), "violet": (167, 139, 250)}

# ---------------- geometry ----------------
WORLD = json.load(open("/home/user/youtube/data/world50m.json"))
AFRICA_IDS = set("012 024 072 108 120 132 140 148 174 178 180 204 226 231 232 262 266 270 288 324 384 404 426 430 434 450 454 466 478 480 504 508 516 562 566 624 646 678 686 690 694 706 710 716 728 729 732 748 768 788 800 818 834 854 894".split())


def decimate(r, tol=0.08):
    out = [r[0]]
    for p in r[1:]:
        if abs(p[0] - out[-1][0]) + abs(p[1] - out[-1][1]) > tol: out.append(p)
    return out if len(out) >= 3 else r


def fix_ring(r):
    """Repair rings that cross the 180° line: close Antarctica at the pole, unwrap the rest."""
    lo = np.array([q[0] for q in r]); la = np.array([q[1] for q in r])
    if lo.max() - lo.min() < 300: return r
    if la.mean() < -60:
        d = np.abs(np.diff(lo)); j = int(np.argmax(d))
        rr = r[j + 1:] + r[:j + 1]
        a, b = rr[0][0], rr[-1][0]
        return rr + [[b, -89.9], [a, -89.9]]
    return [[q[0] + 360 if q[0] < 0 else q[0], q[1]] for q in r]


def outer(poly):
    return fix_ring(max(poly, key=len))


def rings_of(name=None, ids=None, pred=None, tol=0.08):
    res = []
    for c in WORLD:
        if name and c["name"] != name: continue
        if ids and (c["id"] not in ids and c["name"] != "Somaliland"): continue
        for poly in c["polys"]:
            r = outer(poly)
            if pred and not pred(r): continue
            res.append(np.array(decimate(r, tol), dtype=float))
    return res


BASE = []   # all outer rings (country index for highlights)
for ci, c in enumerate(WORLD):
    for poly in c["polys"]:
        BASE.append((ci, np.array(decimate(outer(poly), 0.12), dtype=float)))
NAME_IDX = {c["name"]: i for i, c in enumerate(WORLD)}

SHAPES = {
    "greenland": rings_of("Greenland"), "russia": rings_of("Russia"), "canada": rings_of("Canada"), "china": rings_of("China"),
    "brazil": rings_of("Brazil"), "indonesia": rings_of("Indonesia"), "madagascar": rings_of("Madagascar"), "uk": rings_of("United Kingdom"),
    "australia": rings_of("Australia"), "japan": rings_of("Japan"), "drc": rings_of("Dem. Rep. Congo"), "antarctica": rings_of("Antarctica"),
    "alaska": rings_of("United States of America", pred=lambda r: min(p[0] for p in r) < -129 and min(p[1] for p in r) > 50),
    "lower48": rings_of("United States of America", pred=lambda r: min(p[0] for p in r) > -126 and max(p[1] for p in r) < 50 and min(p[1] for p in r) > 24),
    "africa": rings_of(ids=AFRICA_IDS),
    "india": rings_of("India"), "mexico": rings_of("Mexico"), "germany": rings_of("Germany"),
    "weurope": [r for nm in ("France", "Spain", "Germany", "Italy", "United Kingdom") for r in rings_of(nm, pred=lambda r: min(p[0] for p in r) > -11 and min(p[1] for p in r) > 35)],
}
# Russia: unwrap the bits across the antimeridian so it moves as one piece
SHAPES["russia"] = [np.column_stack([np.where(r[:, 0] < 0, r[:, 0] + 360, r[:, 0]), r[:, 1]]) for r in SHAPES["russia"]]


def merc(lon, lat):
    lat = np.clip(lat, -85, 85)
    return lon, np.degrees(np.log(np.tan(np.pi / 4 + np.radians(lat) / 2)))


A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
def _ee(lon, lat):
    lam, phi = np.radians(lon), np.radians(lat)
    th = np.arcsin(np.sqrt(3) / 2 * np.sin(phi))
    x = 2 * np.sqrt(3) * lam * np.cos(th) / (3 * (9 * A4 * th ** 8 + 7 * A3 * th ** 6 + 3 * A2 * th ** 2 + A1))
    y = A4 * th ** 9 + A3 * th ** 7 + A2 * th ** 3 + A1 * th
    return x, y
EE_K = 180 / _ee(np.array([180.0]), np.array([0.0]))[0][0]
def eqearth(lon, lat):
    x, y = _ee(lon, lat); return x * EE_K, y * EE_K


def project(lon, lat, m=0.0):
    mx, my = merc(lon, lat)
    if m <= 0: return mx, my
    ex, ey = eqearth(lon, lat)
    return mx + (ex - mx) * m, my + (ey - my) * m


def to3(lon, lat):
    lo, la = np.radians(lon), np.radians(lat)
    return np.stack([np.cos(la) * np.cos(lo), np.cos(la) * np.sin(lo), np.sin(la)])


def from3(v):
    return np.degrees(np.arctan2(v[1], v[0])), np.degrees(np.arcsin(np.clip(v[2], -1, 1)))


def Rz(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def Ry(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]])


def move_ring(r, frm, to):
    """Move a lon/lat ring so its reference point goes from frm to to, keeping it upright (true shape on the globe)."""
    v = to3(r[:, 0], r[:, 1])
    M = Rz(math.radians(to[0])) @ Ry(math.radians(to[1] - frm[1])) @ Rz(-math.radians(frm[0]))
    lon, lat = from3(M @ v)
    lon = to[0] + ((lon - to[0] + 180) % 360 - 180)
    return lon, lat


# sanity: reference point must land exactly on the target
_t = move_ring(np.array([[-41.0, 72.0]]), (-41, 72), (20, 2)); assert abs(_t[0][0] - 20) < 1e-6 and abs(_t[1][0] - 2) < 1e-6, _t

# ---------------- script ----------------
# each beat: key, text, and optional visual directions
SECTIONS = [
 ("intro", [
  dict(k="a1", t="Look at this map. Greenland looks about as big as Africa.", cam=(10, 30, 3.9), hl=[("greenland", "cyan"), ("africa", "gold")]),
  dict(k="a2", t="But watch what happens when we move Greenland down to the equator.", hold=3.0,
       move=[("greenland", (-41, 72), (20, 4), "cyan", 1.2, 4.5)], hl=[("africa", "gold")]),
  dict(k="a3", t="Africa is actually fourteen times bigger. The map you grew up with has been lying to you, and today I'll show you just how much.",
       cards=[("GREENLAND", "2.2 million km²", "cyan"), ("AFRICA", "30.4 million km²", "gold")]),
  dict(k="a4", t="And some of these will genuinely surprise you.")]),
 ("why", [
  dict(k="b1", t="This is the Mercator map. It was made in 1569 by a Flemish mapmaker called Gerardus Mercator, and versions of it still hang in classrooms all over the world.", cam=(10, 30, 3.9), title=("1569", "THE MERCATOR MAP")),
  dict(k="b2", t="Mercator designed it for sailors. On his map, a straight line is a constant compass direction, which made it perfect for navigating the oceans.", sail=True),
  dict(k="b3", t="But there's a catch. The Earth is a ball, and you can't flatten a ball without stretching it. Mercator's map stretches things more and more, the further they are from the equator."),
  dict(k="b4", t="Look at these circles. On a globe, every single one of them is exactly the same size.", tissot=True, cam=(10, 20, 3.6)),
  dict(k="b5", t="At sixty degrees north, the map draws everything twice as wide and twice as tall. So it looks four times bigger than it really is. And near the poles, it gets completely out of control.", tissot=True, line60=True),
  dict(k="b5b", t="It's also why online maps like Google Maps use a version of Mercator. When you zoom in to your street, it keeps shapes and corners looking right. The price is that the whole world looks wrong when you zoom out.", cam=(-0.1, 51.5, 60.0)),
  dict(k="b6", t="So let's fix it. We're going to drag countries around the map, and watch them shrink and grow to their true size.", cam=(10, 30, 3.9))]),
 ("greenland", [
  dict(k="g1", t="Let's start with Greenland. On this map, it looks about as big as all of South America.", cam=(-30, 30, 4.2), hl=[("greenland", "cyan")], label="GREENLAND vs THE CONGO"),
  dict(k="g2", t="In reality, Greenland is about two point two million square kilometres. Let's put it on top of the Democratic Republic of the Congo.", hold=2.5, cam=(20, 4, 13.0),
       hl=[("drc", "gold")], move=[("greenland", (-41, 72), (23.5, -3), "cyan", 3.5, 5.0)]),
  dict(k="g3", t="It's actually smaller. Greenland would fit inside the Congo, a country most of us never think of as huge.",
       cards=[("GREENLAND", "2.17 million km²", "cyan"), ("DR CONGO", "2.34 million km²", "gold")])]),
 ("russia", [
  dict(k="r1", t="Next, the biggest country in the world. Russia.", cam=(60, 30, 3.6), hl=[("russia", "red")], label="RUSSIA vs AFRICA"),
  dict(k="r2", t="At seventeen million square kilometres, Russia really is huge. But watch what happens when we move it down to Africa.", hold=3.0,
       hl=[("africa", "gold")], move=[("russia", (97, 62), (20, 4), "red", 3.5, 5.0)]),
  dict(k="r3", t="Africa is almost twice the size of Russia. In fact, you could fit the United States, China, India, and most of Europe inside Africa, and still have room to spare.",
       cards=[("RUSSIA", "17.1 million km²", "red"), ("AFRICA", "30.4 million km²", "gold")])]),
 ("usafrica", [
  dict(k="ua1", t="And here's one more Africa fact. Let's take the lower forty eight states, and drop them into the middle of Africa.", hold=3.0, cam=(5, 12, 3.9),
       hl=[("africa", "gold")], move=[("lower48", (-98, 39), (20, 8), "cyan", 2.8, 5.0)], label="THE USA vs AFRICA"),
  dict(k="ua2", t="Africa is more than three times the size of the entire United States, and that's including Alaska.",
       cards=[("USA (ALL 50)", "9.83 million km²", "cyan"), ("AFRICA", "30.4 million km²", "gold")])]),
 ("india", [
  dict(k="id1", t="Here's another one. Greenland, and India.", cam=(20, 40, 3.6), hl=[("greenland", "cyan"), ("india", "orange")], label="GREENLAND vs INDIA"),
  dict(k="id2", t="On this map, India looks smaller than Greenland. But put Greenland on top of India.", hold=3.0, cam=(76, 26, 9.0),
       move=[("greenland", (-41, 72), (79, 22), "cyan", 1.8, 5.0)], hl=[("india", "orange")]),
  dict(k="id3", t="India is about one and a half times bigger. And it's home to more than a billion people, while Greenland has fewer than sixty thousand.",
       cards=[("INDIA", "3.29 million km²", "orange"), ("GREENLAND", "2.17 million km²", "cyan")])]),
 ("alaska", [
  dict(k="al1", t="Now, Alaska. On a Mercator map, it looks gigantic, more than half the size of the rest of the United States.", cam=(-120, 48, 7.0), hl=[("alaska", "cyan"), ("lower48", "gold")], label="ALASKA vs THE USA"),
  dict(k="al2", t="But drop it down into the middle of the country, and it shrinks.", hold=3.0, move=[("alaska", (-152, 64), (-100, 39), "cyan", 0.8, 4.5)], hl=[("lower48", "gold")]),
  dict(k="al3", t="Alaska is still the biggest state by far. But it's only about a fifth the size of the lower forty eight.",
       cards=[("ALASKA", "1.72 million km²", "cyan"), ("LOWER 48", "8.08 million km²", "gold")])]),
 ("canada", [
  dict(k="c1", t="Here's one that fools almost everyone. Canada, and China.", cam=(0, 42, 3.4), hl=[("canada", "red"), ("china", "gold")], label="CANADA vs CHINA"),
  dict(k="cq", t="Before we move anything, which one do you think is bigger?", hold=2.5, quiz=True),
  dict(k="c2", t="On this map, Canada looks way bigger. But slide Canada across and down to China, and look.", hold=3.0, move=[("canada", (-100, 62), (104, 37), "red", 1.5, 5.5)], hl=[("china", "gold")]),
  dict(k="c3", t="They're almost exactly the same size. Canada is just under ten million square kilometres, and China is about nine point six million. Practically a tie.",
       cards=[("CANADA", "9.98 million km²", "red"), ("CHINA", "9.60 million km²", "gold")])]),
 ("brazil", [
  dict(k="br1", t="What about Brazil, and the United States?", cam=(-75, 15, 4.0), hl=[("brazil", "green"), ("lower48", "gold")], label="BRAZIL vs THE USA"),
  dict(k="bq", t="Take a guess. Which one is bigger?", hold=2.5, quiz=True),
  dict(k="br2", t="Brazil sits right on the equator, where the map shrinks things. Move it north, and it grows.", hold=3.0, move=[("brazil", (-53, -10), (-98, 39), "green", 1.0, 5.0)], hl=[("lower48", "gold")]),
  dict(k="br3", t="Brazil is actually bigger than the entire lower forty eight states.",
       cards=[("BRAZIL", "8.52 million km²", "green"), ("LOWER 48", "8.08 million km²", "gold")])]),
 ("mexico", [
  dict(k="mx1", t="Now let's look at Mexico, and Western Europe.", cam=(-50, 35, 3.6), hl=[("mexico", "green"), ("weurope", "gold")], label="MEXICO vs WESTERN EUROPE"),
  dict(k="mx2", t="Move Mexico across the Atlantic and drop it on top of Europe.", hold=3.0, cam=(5, 46, 14.0),
       move=[("mexico", (-102, 23.5), (5, 46.5), "green", 0.5, 5.0)], hl=[("weurope", "gold")]),
  dict(k="mx3", t="Mexico is about the same size as France, Spain, Germany, Italy and the United Kingdom, all put together.",
       cards=[("MEXICO", "1.96 million km²", "green"), ("THOSE 5 COUNTRIES", "1.96 million km²", "gold")])]),
 ("indonesia", [
  dict(k="in1", t="Now, Indonesia. It's a chain of more than seventeen thousand islands, so it's easy to overlook.", cam=(118, 0, 6.0), hl=[("indonesia", "pink")], label="INDONESIA vs THE USA"),
  dict(k="in2", t="But lay it across the United States, and it stretches from coast to coast.", hold=3.0, cam=(-97, 39, 7.5),
       move=[("indonesia", (118, -2.5), (-97, 39), "pink", 0.3, 4.5)], hl=[("lower48", "gold")]),
  dict(k="in3", t="From end to end, Indonesia is more than five thousand kilometres wide. That's about the same as the distance from New York to Los Angeles, and then some.",
       cards=[("INDONESIA", "5,100+ km end to end", "pink"), ("ISLANDS", "more than 17,000", "pink")])]),
 ("australia", [
  dict(k="au1", t="Next, Australia. Down here near the bottom of the map, it doesn't look that big.", cam=(80, 10, 3.6), hl=[("australia", "orange")], label="AUSTRALIA vs EUROPE"),
  dict(k="au2", t="Now bring it up to Europe.", hold=3.5, cam=(20, 45, 4.6), move=[("australia", (134, -25), (15, 50), "orange", 0.3, 5.0)]),
  dict(k="au3", t="It covers almost the whole continent. Australia is nearly twice the size of the entire European Union.",
       cards=[("AUSTRALIA", "7.69 million km²", "orange"), ("EUROPEAN UNION", "4.23 million km²", "gold")])]),
 ("japan", [
  dict(k="jp1", t="What about Japan? It looks like a small island nation.", cam=(80, 45, 3.8), hl=[("japan", "pink"), ("germany", "gold")], label="JAPAN vs GERMANY"),
  dict(k="jq", t="Japan, or Germany. Which is bigger? Most people get this one wrong.", hold=2.5, quiz=True),
  dict(k="jp2", t="Bring it over to Europe, and lay it next to Germany.", hold=3.0, cam=(12, 47, 30.0),
       move=[("japan", (138, 37), (11, 50), "pink", 0.3, 5.0)], hl=[("germany", "gold")]),
  dict(k="jp3", t="Japan is actually bigger than Germany. And it has around forty million more people.",
       cards=[("JAPAN", "378,000 km²", "pink"), ("GERMANY", "357,000 km²", "gold")])]),
 ("madagascar", [
  dict(k="m1", t="And a quick one. The United Kingdom, and Madagascar.", cam=(20, 20, 3.8), hl=[("uk", "violet"), ("madagascar", "gold")], label="THE UK vs MADAGASCAR"),
  dict(k="m2", t="Bring Madagascar up next to Britain.", hold=3.0, cam=(3, 51, 28.0), move=[("madagascar", (46.7, -19), (6, 53), "gold", 0.3, 4.5)], hl=[("uk", "violet")]),
  dict(k="m3", t="It's more than twice the size. Madagascar is the fourth biggest island in the world.",
       cards=[("UK", "0.24 million km²", "violet"), ("MADAGASCAR", "0.59 million km²", "gold")])]),
 ("antarctica", [
  dict(k="an1", t="But the biggest lie of all is at the bottom of the map.", cam=(0, -20, 2.75), hl=[("antarctica", "cyan")], label="ANTARCTICA"),
  dict(k="an2", t="Mercator's map stretches Antarctica into a giant band, wider than any continent on Earth. On some versions, it just goes on forever."),
  dict(k="an3", t="In reality, Antarctica is about fourteen million square kilometres. That's smaller than Russia.",
       cards=[("ANTARCTICA", "14.2 million km²", "cyan"), ("RUSSIA", "17.1 million km²", "red")])]),
 ("finale", [
  dict(k="f0", t="People have argued about this for decades. In 2017, public schools in Boston started switching to a different world map, so that students would see countries at their true size.", cam=(10, 30, 3.9)),
  dict(k="f1", t="So, what does the world really look like?", cam=(10, 8, 3.9)),
  dict(k="f2", t="This is the Equal Earth map, created in 2018. Every country is shown at its true size.", hold=2.5, morph=True),
  dict(k="f3", t="Africa is enormous. South America is bigger than you'd think. And Greenland, Russia and Canada shrink right down.", morph=True, hl=[("africa", "gold"), ("greenland", "cyan"), ("russia", "red"), ("canada", "red")]),
  dict(k="f4", t="No flat map is perfect. But the next time you look at a world map, remember: the countries near the poles are a lot smaller than they look.", morph=True)]),
 ("outro", [
  dict(k="o1", t="Which one surprised you the most? Tell me in the comments, and subscribe for more videos like this.", morph=True)]),
]

# ---------------- timing ----------------
SPEED = 0.93
S, E, BEAT, SEC_OF, SEC_START, SEC_END = {}, {}, {}, {}, {}, {}
clips = []; t = 0.6; prev = None
for sid, beats in SECTIONS:
    for b in beats:
        if prev is not None: t += 1.8 if sid != prev else 0.4
        a = tts(b["t"], "bm_george", SPEED)
        S[b["k"]] = t; E[b["k"]] = t + len(a) / SR; clips.append((t, a)); t = E[b["k"]] + b.get("hold", 0) * 1.3
        BEAT[b["k"]] = b; SEC_OF[b["k"]] = sid; prev = sid
        SEC_START.setdefault(sid, S[b["k"]])
DUR = t + 3.0
VOICE = np.zeros(int(SR * DUR) + 1)
for st, a in clips: i = int(st * SR); VOICE[i:i + len(a)] += a
ORDER = [s for s, _ in SECTIONS]
for i, sid in enumerate(ORDER): SEC_END[sid] = SEC_START[ORDER[i + 1]] - 0.65 if i + 1 < len(ORDER) else DUR
KEYS = [b["k"] for _, bs in SECTIONS for b in bs]


def beat_at(t):
    cur = KEYS[0]
    for k in KEYS:
        if t >= S[k] - 0.65: cur = k
    return cur


def sec_beats(sid): return [b for s, bs in SECTIONS if s == sid for b in bs]


# camera keyframes: (time, (lon, lat, zoom))
CAMS = []
for k in KEYS:
    if "cam" in BEAT[k]: CAMS.append((S[k] - 0.65, BEAT[k]["cam"]))


def camera(t):
    prev = CAMS[0]
    for i, (tc, c) in enumerate(CAMS):
        if t < tc: break
        prev = (tc, c); nxt = CAMS[i + 1] if i + 1 < len(CAMS) else None
    tc, c = prev
    # find previous camera to ease from
    idx = CAMS.index(prev)
    if idx == 0: return c
    pc = CAMS[idx - 1][1]; f = SL.clamp((t - tc) / 1.6); f = f * f * (3 - 2 * f)
    if f >= 1: return c
    # interpolate in projected space and zoom in log space
    return (pc[0] + (c[0] - pc[0]) * f, pc[1] + (c[1] - pc[1]) * f, math.exp(math.log(pc[2]) + (math.log(c[2]) - math.log(pc[2])) * f))


def morph_amt(t):
    k0 = next(k for k in KEYS if BEAT[k].get("morph"))
    return SL.clamp((t - S[k0] - 0.3) / 3.5) ** 1 if t >= S[k0] else 0.0


# ---------------- drawing ----------------
_tc = {}
def T(s, fp, size, col):
    k = (s, fp, size, col)
    if k not in _tc: _tc[k] = text_img(s, fp, size, col)
    return _tc[k]


def put(c, img, cx, cy, sc=1.0, a=1.0, anchor="c"):
    if a <= 0.01: return
    if sc != 1.0: img = img.resize((max(1, int(img.width * sc)), max(1, int(img.height * sc))), Image.LANCZOS)
    if a < 0.999:
        img = img.copy(); img.putalpha(img.getchannel("A").point(lambda v: int(v * a)))
    x = cx - img.width / 2 if anchor == "c" else cx
    c.alpha_composite(img, (int(x), int(cy - img.height / 2)))


def screen(x, y, cam, m):
    lon0, lat0, z = cam
    cx, cy = project(np.array([lon0]), np.array([lat0]), m)
    return W / 2 + (x - cx[0]) * z, H / 2 - (y - cy[0]) * z


_base_cache = {}
def base_map(cam, m):
    key = (round(cam[0], 2), round(cam[1], 2), round(cam[2], 3), round(m, 3))
    if key in _base_cache: return _base_cache[key]
    img = Image.new("RGB", (W, H), OCEAN); d = ImageDraw.Draw(img)
    # graticule
    for lat in range(-75, 90, 15):
        lons = np.linspace(-180, 180, 73); xs, ys = project(lons, np.full_like(lons, lat), m); X, Y = screen(xs, ys, cam, m)
        d.line(list(zip(X, Y)), fill=(20, 32, 58), width=1)
    for lon in range(-180, 181, 30):
        lats = np.linspace(-85, 85, 69); xs, ys = project(np.full_like(lats, lon), lats, m); X, Y = screen(xs, ys, cam, m)
        d.line(list(zip(X, Y)), fill=(20, 32, 58), width=1)
    for ci, r in BASE:
        xs, ys = project(r[:, 0], r[:, 1], m); X, Y = screen(xs, ys, cam, m)
        if X.max() < -50 or X.min() > W + 50 or Y.max() < -50 or Y.min() > H + 50: continue
        d.polygon(list(zip(X, Y)), fill=LAND, outline=EDGE)
    if len(_base_cache) > 40: _base_cache.clear()
    _base_cache[key] = img
    return img


def draw_rings(d, rings, cam, m, col, fa, oa, width=3, lonlat=None):
    for r in rings:
        lon, lat = (r[:, 0], r[:, 1]) if lonlat is None else lonlat(r)
        xs, ys = project(lon, lat, m); X, Y = screen(xs, ys, cam, m)
        if X.max() < -50 or X.min() > W + 50 or Y.max() < -50 or Y.min() > H + 50: continue
        pts = list(zip(X, Y))
        d.polygon(pts, fill=col + (int(fa),))
        d.line(pts + [pts[0]], fill=col + (int(oa),), width=width)


def tissot(d, cam, m, a, grow=1.0):
    for lat in (-60, -30, 0, 30, 60):
        for lon in range(-150, 181, 60):
            # circle of 7 degrees radius on the sphere
            c0 = to3(np.array([lon]), np.array([lat]))[:, 0]
            east = np.array([-math.sin(math.radians(lon)), math.cos(math.radians(lon)), 0])
            north = np.cross(c0, east)
            ang = np.linspace(0, 2 * np.pi, 48); rad = math.radians(7)
            v = (np.outer(c0, np.ones_like(ang)) * math.cos(rad) + (np.outer(east, np.cos(ang)) + np.outer(north, np.sin(ang))) * math.sin(rad))
            lo, la = from3(v); lo = lon + ((lo - lon + 180) % 360 - 180)
            xs, ys = project(lo, la, m); X, Y = screen(xs, ys, cam, m)
            pts = list(zip(X, Y))
            d.polygon(pts, fill=GOLD + (int(70 * a),)); d.line(pts + [pts[0]], fill=GOLD + (int(230 * a),), width=3)


def shape_center_screen(name, frm, to, f, cam, m):
    lon = frm[0] + (to[0] - frm[0]) * f; lat = frm[1] + (to[1] - frm[1]) * f
    xs, ys = project(np.array([lon]), np.array([lat]), m); X, Y = screen(xs, ys, cam, m)
    return X[0], Y[0]


def active_moves(t):
    """All moves in the current section that have started (they persist until the section ends)."""
    sid = SEC_OF[beat_at(t)]; res = []
    for b in sec_beats(sid):
        for mv in b.get("move", []):
            name, frm, to, colname, delay, dur = mv
            t0 = S[b["k"]] + delay
            if t >= t0 - 0.01: res.append((name, frm, to, HUE[colname], eout(clamp((t - t0) / dur)) if True else 0))
    return res


def frame(t):
    k = beat_at(t); b = BEAT[k]; sid = SEC_OF[k]
    cam = camera(t); m = morph_amt(t)
    c = base_map(cam, m).convert("RGBA")
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    sa = clamp((t - (SEC_START[sid] - 0.65)) / 0.6) * clamp((SEC_END[sid] + 0.6 - t) / 0.6)
    # highlights: inherit from the latest beat in this section that defines them
    hl = None
    for bb in sec_beats(sid):
        if S[bb["k"]] - 0.65 <= t and "hl" in bb: hl = bb["hl"]
    moving = {mv[0] for mv in active_moves(t)}
    if hl:
        for name, colname in hl:
            col = HUE[colname]
            ghost = name in moving
            draw_rings(d, SHAPES[name], cam, m, col, (40 if ghost else 110) * sa, (90 if ghost else 255) * sa, 2 if ghost else 3)
    # tissot circles
    if b.get("tissot"):
        tk = next(x for x in KEYS if BEAT[x].get("tissot")); tissot(d, cam, m, clamp((t - S[tk]) / 0.8) * sa)
    if b.get("line60"):
        lons = np.linspace(-180, 180, 73); xs, ys = project(lons, np.full_like(lons, 60.0), m); X, Y = screen(xs, ys, cam, m)
        a = clamp((t - S[k] - 0.3) / 0.5) * sa
        d.line(list(zip(X, Y)), fill=RED + (int(255 * a),), width=4)
    # moving shapes
    for name, frm, to, col, f in active_moves(t):
        lon = frm[0] + (to[0] - frm[0]) * f; lat = frm[1] + (to[1] - frm[1]) * f
        draw_rings(d, SHAPES[name], cam, m, col, 150 * sa, 255 * sa, 4, lonlat=lambda r, lon=lon, lat=lat: move_ring(r, frm, (lon, lat)))
    c.alpha_composite(L)
    for name, frm, to, col, f in active_moves(t):
        x, y = shape_center_screen(name, frm, to, f, cam, m)
        put(c, T(name.upper() if name != "drc" else "DR CONGO", FB, 34, WHITE), x, y, 1, sa)
    draw_overlays(c, t, k, b, sid, sa)
    return c.convert("RGB")


def panel(c, x0, y0, x1, y1, a, col=(14, 20, 40)):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
    d.rounded_rectangle((x0, y0, x1, y1), 20, fill=col + (int(215 * a),)); c.alpha_composite(L)


def draw_overlays(c, t, k, b, sid, sa):
    # section label
    lab = next((bb["label"] for bb in sec_beats(sid) if "label" in bb), None)
    if lab:
        a = sa
        img = T(lab, FB, 40, WHITE); panel(c, 50, 40, 50 + img.width + 60, 112, a)
        put(c, img, 80, 76, 1, a, anchor="l")
    # comparison cards (stay until the section ends)
    cards = None; ck = None
    for bb in sec_beats(sid):
        if "cards" in bb and S[bb["k"]] <= t: cards = bb["cards"]; ck = bb["k"]
    if cards:
        for j, (nm, val, colname) in enumerate(cards):
            a = sa * clamp((t - S[ck] - j * 0.5) / 0.35); y = 160 + j * 130
            off = (1 - eout(clamp((t - S[ck] - j * 0.5) / 0.4))) * -60
            panel(c, 50 + off, y, 560 + off, y + 112, a)
            put(c, T(nm, FB, 40, HUE[colname]), 80 + off, y + 36, 1, a, anchor="l")
            put(c, T(val, FS, 34, WHITE), 80 + off, y + 80, 1, a, anchor="l")
    # special titles
    if "title" in b:
        a = clamp((t - S[k]) / 0.4) * clamp((E[k] - t) / 0.4)
        panel(c, W / 2 - 420, 360, W / 2 + 420, 720, a * 0.95)
        put(c, T(b["title"][0], FB, 140, GOLD), W / 2, 480, 0.85 + 0.15 * eback(clamp((t - S[k]) / 0.5)), a)
        put(c, T(b["title"][1], FB, 64, WHITE), W / 2, 620, 1, a)
    if b.get("sail"):
        a = clamp((t - S[k]) / 0.4) * clamp((E[k] + 0.3 - t) / 0.4)
        cam = camera(t); m = 0
        # a straight rhumb line from Spain to the Caribbean
        P = [screen(*merc(np.array([lo]), np.array([la])), cam, m) for lo, la in [(-9, 38.7), (-66, 18.5)]]
        L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(L)
        f = clamp((t - S[k] - 0.5) / 2.5)
        x0, y0 = P[0][0][0], P[0][1][0]; x1, y1 = P[1][0][0], P[1][1][0]
        d.line((x0, y0, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f), fill=GOLD + (int(255 * a),), width=6)
        for (x, y) in ((x0, y0), (x0 + (x1 - x0) * f, y0 + (y1 - y0) * f)): d.ellipse((x - 10, y - 10, x + 10, y + 10), fill=GOLD + (int(255 * a),))
        c.alpha_composite(L)
        put(c, T("SAME COMPASS DIRECTION THE WHOLE WAY", FB, 40, GOLD), W / 2, 980, 1, a)
    if b.get("tissot") and b["k"] == "b4":
        a = clamp((t - S[k] - 0.6) / 0.4) * sa
        panel(c, W / 2 - 460, 940, W / 2 + 460, 1030, a)
        put(c, T("Every circle is the same size on a globe", FB, 44, WHITE), W / 2, 985, 1, a)
    if b.get("line60"):
        a = clamp((t - S[k] - 0.6) / 0.4) * sa
        panel(c, W / 2 - 430, 940, W / 2 + 430, 1030, a)
        put(c, T("60°N: drawn 4x bigger than reality", FB, 46, RED), W / 2, 985, 1, a)
    if b.get("quiz"):
        a = clamp((t - S[k]) / 0.3) * clamp((E[k] + b.get("hold", 0) * 1.3 - t) / 0.3)
        panel(c, W / 2 - 400, 860, W / 2 + 400, 1030, a)
        put(c, T("WHICH IS BIGGER?", FB, 64, GOLD), W / 2, 920, 0.85 + 0.15 * eback(clamp((t - S[k]) / 0.4)), a)
        left = E[k] + b.get("hold", 0) * 1.3 - t
        if t > E[k]: put(c, T(str(max(1, math.ceil(left))), FB, 52, WHITE), W / 2, 990, 1, a)
        else: put(c, T("Comment your guess!", FS, 38, WHITE), W / 2, 990, 1, a)
    if sid == "finale":
        a = clamp((t - S["f2"] - 0.5) / 0.6) * sa
        panel(c, W / 2 - 420, 30, W / 2 + 420, 110, a)
        put(c, T("THE EQUAL EARTH MAP  ·  TRUE SIZES", FB, 40, GOLD), W / 2, 70, 1, a)
    if sid == "outro":
        a = clamp((t - S["o1"]) / 0.6)
        panel(c, W / 2 - 520, 380, W / 2 + 520, 700, a * 0.92)
        put(c, T("WHICH ONE SURPRISED YOU?", FB, 64, WHITE), W / 2, 470, 1, a)
        put(c, T("Tell me in the comments", FS, 48, GOLD), W / 2, 560, 1, a * clamp((t - S["o1"] - 1.5) / 0.4))
        k2 = clamp((t - S["o1"] - 3.0) / 0.4)
        if k2 > 0: SL.pill(c, "SUBSCRIBE", W / 2, 640, RED, WHITE, a * k2, 42)
    if sid == "intro" and k in ("a1", "a2"):
        pass


# ---------------- audio ----------------
def make_audio():
    au = Audio(DUR)
    ch = [[130.8, 196, 261.6, 329.6], [110, 164.8, 220, 261.6], [87.3, 130.8, 174.6, 220], [98, 146.8, 196, 246.9]]
    tt = 0; i = 0
    while tt < DUR: au.pad(ch[i % 4], tt, min(DUR, tt + 8.4), 0.05); tt += 8; i += 1
    for sid in ORDER[1:]: au.whoosh(SEC_START[sid] - 0.4, 0.2)
    for k in KEYS:
        b = BEAT[k]
        for mv in b.get("move", []):
            t0 = S[k] + mv[4]; au.whoosh(t0 + 0.3, 0.16); au.bell(t0 + mv[5] * 0.8, 0.12)
        if "cards" in b:
            for j in range(len(b["cards"])): au.tick(S[k] + j * 0.5, 0.15)
        if b.get("morph") and k == "f2": au.impact(S[k] + 0.3, 0.25)
    au.save(SCR + "music.wav")
    mix(au, VOICE, SCR + "map.wav", duck=0.3, music_level=0.35)


def bitrate(): return int((91e6 * 8 / DUR - 140e3) / 1000)


if __name__ == "__main__":
    if "--plan" in sys.argv:
        print("duration", round(DUR, 1), "s =", round(DUR / 60, 2), "min; kbps", bitrate())
        for sid in ORDER: print(f"{int(SEC_START[sid]//60)}:{int(SEC_START[sid]%60):02d}  {sid}")
    elif "--still" in sys.argv:
        for v in map(float, sys.argv[sys.argv.index("--still") + 1:]): frame(v).save(f"{SCR}still_{v}.png")
    elif "--at" in sys.argv:   # stills at beat keys + offset, e.g. --at g2+6 r2+7
        for spec in sys.argv[sys.argv.index("--at") + 1:]:
            kk, off = spec.split("+"); tv = S[kk] + float(off); frame(tv).save(f"{SCR}at_{spec}.png")
    elif "--part" in sys.argv:
        i, n = int(sys.argv[sys.argv.index("--part") + 1]), int(sys.argv[sys.argv.index("--part") + 2])
        nf = int(DUR * FPS); a, b = nf * i // n, nf * (i + 1) // n; br = bitrate()
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-b:v", f"{br}k", "-maxrate", f"{int(br*1.6)}k", "-bufsize", f"{br*3}k",
                              "-pix_fmt", "yuv420p", "-profile:v", "high", "-g", "60", SCR + f"part{i}.mp4"], stdin=subprocess.PIPE)
        for f in range(a, b): p.stdin.write(frame(f / FPS).tobytes())
        p.stdin.close(); p.wait(); print("part", i, "rc", p.returncode)
    elif "--audio" in sys.argv:
        make_audio(); print("audio ok")
    elif "--mux" in sys.argv:
        n = int(sys.argv[sys.argv.index("--mux") + 1])
        open(SCR + "parts.txt", "w").write("".join(f"file 'part{i}.mp4'\n" for i in range(n)))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", SCR + "parts.txt", "-i", SCR + "map.wav",
                        "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
                        "-shortest", "-movflags", "+faststart", OUT], check=True)
        print("muxed", OUT, os.path.getsize(OUT) // 1e6, "MB")
