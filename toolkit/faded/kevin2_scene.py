"""Faded on the field trip bus v2 (second-person hype story). Blender Workbench render.
python3 kevin2_scene.py stills t1 t2 ... | range a b | (all)"""
import bpy, sys, math, json, random, os, mathutils
sys.path.insert(0, "/home/user/shorts/toolkit/faded")
from chars import *

FPS = 30; G = 9.8
TJ = json.load(open("/home/user/youtube/faded/kevin_t.json"))
S, E, DUR = TJ["S"], TJ["E"], TJ["dur"]
NF = int(math.ceil(DUR*FPS))
f = lambda t: int(round(t*FPS))+1

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
w = bpy.data.worlds.new("w"); sc.world = w; w.color = srgb("#9db7cc")
random.seed(7)

# ---------------- shot timing ----------------
T_B = S["b2"]-0.1                 # Gary
T_C = S["b3"]-0.1                 # you stand on the seat
T_D = S["b4"]-0.12                # exterior: bump + launch
T_BUMP = E["b4"]+0.02
T_LAUNCH = T_BUMP+0.1
T_S = S["b6"]-0.08                # boy screams (interior)
T_H = S["b7"]-0.1                 # way up high, house + mom
T_LAND = S["b9"]+0.3
T_E = T_LAND-0.32                 # interior landing
T_F = S["b10"]-0.08               # bus goes crazy
T_G = E["b10"]-0.75               # "Even Gary"
T_END = E["b10"]+0.2

# ================= INTERIOR =================
YEL = mat("busyellow", "#f2c12e"); YEL2 = mat("busyellow2", "#e0ac1c")
GRN = mat("seatgreen", "#2f8a4a"); GRN2 = mat("seatgreen2", "#24733c")
FLR = mat("busfloor", "#3b3f46"); CEIL = mat("ceil", "#efe9d8"); GLASS = mat("glass", "#d9eef7", 0.1)
DARK = mat("dark", "#22252b"); RED = mat("red", "#d23b33")
L = 11.0
prim("primitive_cube_add", (0, L/2, -0.05), (1.3, L/2+0.7, 0.05), FLR)
prim("primitive_cube_add", (0, L/2, 2.45), (1.3, L/2+0.7, 0.05), CEIL)
for s in (-1, 1):
    prim("primitive_cube_add", (1.3*s, L/2, 0.5), (0.05, L/2+0.7, 0.55), YEL)
    prim("primitive_cube_add", (1.3*s, L/2, 2.2), (0.05, L/2+0.7, 0.3), YEL)
    prim("primitive_cube_add", (1.32*s, L/2, 1.5), (0.03, L/2+0.7, 0.42), GLASS)
    for i in range(13):
        prim("primitive_cube_add", (1.29*s, -0.6+i*0.95, 1.5), (0.04, 0.05, 0.42), YEL2)
prim("primitive_cube_add", (0, L, 1.2), (1.3, 0.05, 1.25), YEL)
prim("primitive_cube_add", (0, L-0.02, 1.45), (0.5, 0.05, 0.35), GLASS)
prim("primitive_cube_add", (0, L-0.03, 2.05), (0.35, 0.04, 0.08), RED)
prim("primitive_cube_add", (0, -1.3, 1.2), (1.3, 0.05, 1.25), YEL)
prim("primitive_cube_add", (0, -1.28, 1.5), (1.1, 0.05, 0.5), GLASS)
for i in range(8):
    prim("primitive_cube_add", (0, 0.8+i*1.3, 2.39), (0.5, 0.15, 0.02), mat("light", "#fffbe8", 0.1))
# driver area: seat, wheel, dash
prim("primitive_cube_add", (-0.7, -0.15, 0.42), (0.4, 0.35, 0.07), DARK)
prim("primitive_cube_add", (-0.7, 0.2, 0.9), (0.42, 0.07, 0.5), DARK)
prim("primitive_cube_add", (0, -1.05, 0.75), (1.25, 0.2, 0.4), DARK)
prim("primitive_torus_add", (-0.7, -0.75, 1.15), (1, 1, 1), mat("wheel", "#111111"), rot=(math.radians(60), 0, 0),
     major_radius=0.25, minor_radius=0.03)

ROWS = [1.6+1.15*i for i in range(8)]
SHIRTS = ["#e9822f", "#3fae6a", "#d84e8a", "#5b6ee1", "#e2c23b", "#8a4fd1", "#2fb3c4", "#e05a4f", "#6fbf3b", "#f08fb0", "#3d78c9", "#c4622d"]
SKINS = ["#e8c9a8", "#8d5a3b", "#c99a72", "#f1d3b8", "#5e3a24", "#b07a52"]
HAIRS = ["#1a1210", "#3a2618", "#7a4a22", "#c9a14a", "#2b1a10", None]
KEV_ROW, KEV_SIDE = 3, -1
kids = []; boy = None
for r, y in enumerate(ROWS):
    for s in (-1, 1):
        prim("primitive_cube_add", (0.78*s, y+0.05, 0.42), (0.45, 0.3, 0.07), GRN)
        bk = prim("primitive_cube_add", (0.78*s, y+0.38, 0.85), (0.47, 0.07, 0.5), GRN2); bevel(bk, 0.05)
        if (r, s) == (KEV_ROW, KEV_SIDE): continue
        isboy = (r, s) == (KEV_ROW, 1)
        if not isboy and random.random() < 0.15: continue
        k = person(f"kid{r}{s}", (0.78*s, y+0.15, 0.42), "#e9822f" if isboy else random.choice(SHIRTS),
                   "#8d5a3b" if isboy else random.choice(SKINS), "#1a1210" if isboy else random.choice(HAIRS),
                   sit=True, scale=0.78, mouth="open" if isboy else "closed")
        k["home"] = (0.78*s, y+0.15, 0.42)
        if isboy: boy = k
        else: kids.append(k)
KEV_SEAT = (0.78*KEV_SIDE, ROWS[KEV_ROW]+0.15, 0.42)
ky = KEV_SEAT[1]
prim("primitive_cube_add", (KEV_SEAT[0], ky, 2.42), (0.42, 0.42, 0.04), DARK)
prim("primitive_cube_add", (KEV_SEAT[0], ky, 2.41), (0.36, 0.36, 0.045), mat("skyhole", "#bfe3ff", 0.1))

def show(rig, t0, t1):
    for o in [rig["root"]]+list(rig["root"].children_recursive):
        for fr, v in ((1, False), (f(t0), True), (f(t1), False)):
            o.hide_render = not v; o.keyframe_insert("hide_render", frame=fr)

def sway(rig, t0, t1, amp=0.12, per=1.7, head_amp=0.18, phase=0.0, arms=True):
    for fr in range(f(t0), f(t1)+1, 2):
        t = (fr-1)/FPS; a = math.sin(2*math.pi*(t/per)+phase)
        key(rig["body"], fr, rot=(0.04*math.sin(2*math.pi*t/(per*1.3)), amp*a, 0))
        key(rig["head"], fr, rot=(0.1*math.sin(2*math.pi*t/(per*0.8)), head_amp*math.sin(2*math.pi*t/per+1.2+phase), 0.1*a))
        if arms:
            key(rig["shL"], fr, rot=(0.2*math.sin(2*math.pi*t/per+2), -0.15-0.1*a, 0))
            key(rig["shR"], fr, rot=(0.2*math.sin(2*math.pi*t/per+3), 0.15-0.1*a, 0))

YOU = "#2f6fd6"
kev_sit = person("youS", KEV_SEAT, YOU, "#e8c9a8", None, eyes="faded", sit=True, scale=0.78)
show(kev_sit, 0, T_C); sway(kev_sit, 0, T_C)
kev_std = person("youT", (KEV_SEAT[0], ky, 0.49), YOU, "#e8c9a8", None, eyes="faded", scale=0.78)
show(kev_std, T_C, T_D+1.0); sway(kev_std, T_C, T_D+1.0, amp=0.22, per=1.3, head_amp=0.25)
kev_land = person("youL", KEV_SEAT, YOU, "#e8c9a8", None, eyes="faded", sit=True, scale=0.78)
show(kev_land, T_E, DUR+1); sway(kev_land, T_LAND, DUR+0.1, phase=1.0, arms=False)
fall = math.sqrt(2*(2.45-0.42+0.6)/G); t_h = T_LAND-fall
for fr in range(f(T_E), f(T_LAND)+1):
    t = (fr-1)/FPS
    z = 3.4 if t < t_h else max(KEV_SEAT[2], 3.05-0.5*G*(t-t_h)**2)
    key(kev_land["root"], fr, loc=(KEV_SEAT[0], ky, z))
for fr, sz in ((f(T_LAND), 0.78), (f(T_LAND)+3, 0.64), (f(T_LAND)+8, 0.84), (f(T_LAND)+13, 0.78)):
    kev_land["root"].scale = (0.78, 0.78, sz); kev_land["root"].keyframe_insert("scale", frame=fr)
# "you" throws arms up too once everyone cheers (unbothered sway + slow arms)
for fr in range(f(T_LAND), NF+1, 2):
    t = (fr-1)/FPS; u = min(1, max(0, (t-T_F-0.3)/0.5))
    key(kev_land["shL"], fr, rot=(0, -2.6*u, 0)); key(kev_land["shR"], fr, rot=(0, 2.6*u, 0))

# Gary the driver: sits facing forward, owl-turns his head around to talk, cheers at the end
gary = person("gary", (-0.7, -0.25, 0.42), "#4a6fa5", "#d9a77f", "#2b2b2b", pants="#2a2f3a", sit=True, scale=0.9, mouth="open")
gary["root"].location = (0, 0, 0); gary["root"].scale = (1, 1, 1); bpy.context.view_layer.update()
cap = prim("primitive_cylinder_add", (0, 0, 2.08-0.2), (0.38, 0.38, 0.07), mat("cap", "#1f3b73"), gary["head"])
prim("primitive_cube_add", (0, -0.36, 2.02-0.2), (0.22, 0.16, 0.025), mat("cap", "#1f3b73"), gary["head"])
prim("primitive_cube_add", (0, -0.33, 1.66-0.2), (0.16, 0.03, 0.035), mat("stache", "#3a2618"), gary["head"])
gary["root"].scale = (0.9,)*3; gary["root"].location = (-0.7, -0.25, 0.42)
key(gary["head"], 1, rot=(0, 0, 0))
key(gary["head"], f(S["b2"]+0.55), rot=(0, 0, 0))
key(gary["head"], f(S["b2"]+0.85), rot=(0, 0, math.pi))   # full owl turn to face the kids
key(gary["head"], f(E["b2"]+0.3), rot=(0, 0, math.pi))
key(gary["head"], f(E["b2"]+0.55), rot=(0, 0, 0))
key(gary["shL"], 1, rot=(-1.2, 0, 0)); key(gary["shR"], 1, rot=(-1.2, 0, 0))   # hands on wheel
for fr in range(f(T_G), NF+1, 2):
    t = (fr-1)/FPS; u = min(1, (t-T_G)/0.25)
    key(gary["shL"], fr, rot=(-1.2*(1-u), -2.7*u-0.2*u*math.sin(t*10), 0)); key(gary["shR"], fr, rot=(-1.2*(1-u), 2.7*u+0.2*u*math.sin(t*10+1), 0))
    key(gary["head"], fr, rot=(0, 0.15*u*math.sin(t*12), math.pi*u))
    key(gary["root"], fr, loc=(-0.7, -0.25, 0.42+0.07*u*abs(math.sin(t*8))))

# kids idle; cheer after landing
for i, k in enumerate(kids):
    ph = i*0.7
    for fr in range(1, NF+1, 3):
        t = (fr-1)/FPS; up = min(1, max(0, (t-T_LAND-0.15)/0.25))
        key(k["root"], fr, loc=(k["home"][0], k["home"][1], k["home"][2]+0.07*up*abs(math.sin(t*7+ph))))
        key(k["head"], fr, rot=(0, 0.05*math.sin(t*1.3+ph), 0.08*math.sin(t*0.7+ph)))
        a = up*(2.7+0.25*math.sin(t*9+ph))
        key(k["shL"], fr, rot=(0, -a*0.95, 0)); key(k["shR"], fr, rot=(0, a*0.95, 0))
# your boy: screams at the ceiling while you're gone (arms flailing, head shaking), cheers after
for fr in range(1, NF+1, 2):
    t = (fr-1)/FPS
    scream = 1.0 if T_LAUNCH+0.3 < t < T_LAND else 0.0
    up = min(1, max(0, (t-T_LAND-0.15)/0.25))
    key(boy["head"], fr, rot=(-0.5*scream, 0.25*scream*math.sin(t*25), 0.5*scream*math.sin(t*3.3)))
    a = scream*(2.2+0.8*math.sin(t*14)) + up*(2.7+0.25*math.sin(t*9))
    key(boy["shL"], fr, rot=(0, -a, 0)); key(boy["shR"], fr, rot=(0, a+0.3*scream*math.sin(t*16), 0))
    key(boy["root"], fr, loc=(boy["home"][0], boy["home"][1], boy["home"][2]+0.06*(scream+up)*abs(math.sin(t*9))))

# ================= EXTERIOR =================
OX, OY = 0.0, 300.0
ROAD = mat("road", "#3d4148"); GRASS = mat("grass", "#6fb35a"); LINE = mat("line", "#f4f4f4")
prim("primitive_plane_add", (OX, OY, 0.0), (900, 900, 1), GRASS)
prim("primitive_cube_add", (OX, OY, 0.01), (900, 4.5, 0.01), ROAD)
def inst(src, loc, scale):
    o = bpy.data.objects.new("i", src.data); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = scale; return o
ln = prim("primitive_cube_add", (OX-400, OY, 0.025), (1.4, 0.1, 0.01), LINE)
for i in range(-30, 200): inst(ln, (OX+i*6.0, OY, 0.025), (1.4, 0.1, 0.01))
trunk = prim("primitive_cylinder_add", (OX-400, OY, 0), (0.18, 0.18, 1), mat("trunk", "#6b4a2f"))
leaf = prim("primitive_uv_sphere_add", (OX-400, OY, 0), (1.3, 1.3, 1.5), mat("leaf", "#2f8a3e"), segments=12, ring_count=8)
V = 9.0; WB = 6.6
def bus_x(t): return V*(t-T_BUMP)-WB/2
T_HOUSE = (T_H+E["b8"])/2
HX_HOUSE = OX+bus_x(T_HOUSE)+1.0; HY_HOUSE = OY+38
for i in range(-60, 520):
    for side in (-1, 1):
        if random.random() < 0.5:
            x = OX+i*2.5+random.uniform(-1, 1); y = OY+side*random.uniform(8, 60)
            if abs(x-HX_HOUSE) < 14 and abs(y-HY_HOUSE) < 14: continue
            h = random.uniform(1.6, 3.0); k = random.uniform(0.8, 1.3)
            inst(trunk, (x, y, h/2), (0.18, 0.18, h/2)); inst(leaf, (x, y, h+1.0*k), (1.3*k, 1.3*k, 1.5*k))
# your house + giant-ish waving mom (big enough to read from 50 m up)
prim("primitive_cube_add", (HX_HOUSE, HY_HOUSE, 2.5), (4, 3.5, 2.5), mat("house", "#f3e4cf"))
roof = prim("primitive_cone_add", (HX_HOUSE, HY_HOUSE, 6.6), (6.2, 5.2, 1.6), mat("roof", "#c2452d"), vertices=4, rot=(0, 0, math.pi/4))
prim("primitive_cube_add", (HX_HOUSE, HY_HOUSE-3.52, 1.2), (0.7, 0.05, 1.2), mat("door", "#6b3e22"))
mom = person("mom", (HX_HOUSE+5.5, HY_HOUSE-5, 0), "#e0457b", "#e8c9a8", "#c9a14a", pants="#3a3a5a", bun=True, mouth="open", scale=2.6)
mom["root"].rotation_euler = (0, 0, 0)
for fr in range(f(T_H), f(T_E)+2, 2):
    t = (fr-1)/FPS; u = 1 if t > S["b8"]+0.2 else 0
    key(mom["shR"], fr, rot=(0, 2.6*u+0.4*u*math.sin(t*14), 0))
# speed bump
for j in range(6):
    prim("primitive_cube_add", (OX, OY-3.75+j*1.5, 0.08), (0.35, 0.75, 0.08), mat("bumpY", "#f2c12e") if j % 2 == 0 else mat("bumpK", "#1a1a1a"))
bus = empty("bus", (0, 0, 0))
bb = prim("primitive_cube_add", (0, 0, 2.0), (5.2, 1.3, 1.05), YEL, bus); bevel(bb, 0.15)
prim("primitive_cube_add", (5.45, 0, 1.55), (0.35, 1.25, 0.6), YEL, bus)
for s in (-1, 1):
    for i in range(8): prim("primitive_cube_add", (-3.9+i*1.05, 1.31*s, 2.35), (0.42, 0.02, 0.38), GLASS, bus)
    prim("primitive_cube_add", (0, 1.32*s, 1.6), (5.15, 0.02, 0.05), DARK, bus)
    prim("primitive_cube_add", (0, 1.32*s, 1.35), (5.15, 0.02, 0.05), DARK, bus)
prim("primitive_cube_add", (5.21, 0, 2.4), (0.02, 1.1, 0.4), GLASS, bus)
prim("primitive_cube_add", (0, 0, 3.06), (5.0, 1.15, 0.02), YEL2, bus)
prim("primitive_cube_add", (1.0, 0, 3.08), (0.45, 0.45, 0.03), DARK, bus)
prim("primitive_cube_add", (-5.21, 0, 1.6), (0.02, 0.6, 0.9), RED, bus)          # rear emergency door
wheels = []
for x in (WB/2, -WB/2):
    for s in (-1, 1):
        wh = prim("primitive_cylinder_add", (x, 1.25*s, 0.55), (0.55, 0.55, 0.18), mat("tire", "#151515"), bus, rot=(math.pi/2, 0, 0))
        prim("primitive_cylinder_add", (x, 1.44*s, 0.55), (0.25, 0.25, 0.02), mat("hub", "#cfd3d8"), bus, rot=(math.pi/2, 0, 0))
        wheels.append(wh)
for i in range(7):
    c = SHIRTS[i % len(SHIRTS)]
    prim("primitive_uv_sphere_add", (-3.6+i*1.05, -1.1, 2.4), (0.25, 0.25, 0.27), mat("skin"+SKINS[i % 6], SKINS[i % 6]), bus)
    prim("primitive_cube_add", (-3.6+i*1.05, -1.1, 1.95), (0.25, 0.15, 0.22), mat("shirt"+c, c), bus)
def jolt(t):
    dz = 0; p = 0
    for t0, sgn in ((T_BUMP, 1), (T_BUMP+WB/V, -1)):
        if t >= t0:
            d = t-t0; e = math.exp(-d*4.5)*math.sin(d*14); dz += 0.32*e; p += -sgn*0.07*e
    return dz, p
for fr in range(f(T_D), f(T_E)+2):
    t = (fr-1)/FPS; dz, p = jolt(t)
    key(bus, fr, loc=(OX+bus_x(t), OY, dz), rot=(0, p, 0))
    for wh in wheels: wh.rotation_euler = (math.pi/2, V*t/0.55, 0); wh.keyframe_insert("rotation_euler", frame=fr)

T_AIR = T_LAND-0.25-T_LAUNCH; VZ = G*T_AIR/2; HX = 1.0
kev_fly = person("youF", (0, 0, 0), YOU, "#e8c9a8", None, eyes="faded", mouth="open", scale=0.78)
show(kev_fly, T_D, T_E)
def kz_of(t):
    if t < T_LAUNCH: return 1.76
    d = t-T_LAUNCH; return 1.76+VZ*d-0.5*G*d*d
for fr in range(f(T_D), f(T_E)+2):
    t = (fr-1)/FPS; x = OX+bus_x(t)+HX; z = kz_of(t); d = max(0, t-T_LAUNCH)
    waving = S["b8"] < t < E["b8"]+0.6
    if t < T_LAUNCH: rot = (0, 0, 0)
    elif waving or (T_H <= t < E["b8"]+0.6): rot = (0, 0, 0.3*math.sin(t*1.3))   # upright and chill at the top
    else: rot = (0, 2*math.pi*2*min(1, d/T_AIR), 0.4*math.sin(d*1.7))
    key(kev_fly["root"], fr, loc=(x, OY, z), rot=rot)
    if waving:
        key(kev_fly["shR"], fr, rot=(0, 2.5+0.5*math.sin(t*16), 0)); key(kev_fly["shL"], fr, rot=(0, -0.3, 0))
        key(kev_fly["head"], fr, rot=(0.35, 0, 0))
    else:
        a = 1+math.sin(t*11); b = 1+math.sin(t*9+1)
        key(kev_fly["shL"], fr, rot=(0.6*math.sin(t*8), -a*1.3, 0)); key(kev_fly["shR"], fr, rot=(0.6*math.sin(t*7), b*1.3, 0))
        key(kev_fly["head"], fr, rot=(0.25*math.sin(t*6), 0.25*math.sin(t*5), 0))

# ================= CAMERAS =================
def cam(name, lens=30):
    bpy.ops.object.camera_add(); c = bpy.context.object; c.name = name; c.data.lens = lens
    c.data.sensor_fit = "VERTICAL"; c.data.sensor_height = 36; c.data.clip_end = 2000
    return c
def look(c, loc, target):
    c.location = loc; d = mathutils.Vector(target)-mathutils.Vector(loc)
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
cA = cam("A", 20); look(cA, (KEV_SEAT[0]+0.3, ky-1.0, 1.62), (KEV_SEAT[0]+0.08, ky, 1.42))
cB = cam("B", 22); look(cB, (-0.55, 0.85, 1.45), (-0.7, -0.25, 1.45))
cC = cam("C", 20); look(cC, (0.45, ky-1.5, 1.2), (KEV_SEAT[0], ky, 1.55))
cS = cam("S", 22); look(cS, (0.6, ky-0.85, 1.45), (0.78, ky, 1.4))
cE = cam("E", 24); look(cE, (0.55, ky-2.3, 1.6), (KEV_SEAT[0], ky+0.2, 1.3))
cF = cam("F", 18); look(cF, (0.3, 0.5, 1.7), (0, ky+2.5, 1.0))
cG = cam("G", 22); look(cG, (-0.4, 1.2, 1.5), (-0.7, -0.25, 1.4))
cD = cam("D", 28); cH = cam("H", 26)
zc_prev = None
for fr in range(f(T_D), f(T_E)+2):
    t = (fr-1)/FPS; bx = OX+bus_x(t); kz = max(2.0, kz_of(t))
    span = max(6.0, kz+4.5); dist = span/1.15+4
    zc = max(2.2, (kz+0.5)/2+0.6)
    if zc_prev is not None: zc = zc_prev+(zc-zc_prev)*0.35
    zc_prev = zc
    cD.location = (bx+HX-1.0, OY-dist, zc*0.85+0.6)
    cD.rotation_euler = (mathutils.Vector((bx+HX, OY, zc))-cD.location).to_track_quat('-Z', 'Y').to_euler()
    cD.keyframe_insert("location", frame=fr); cD.keyframe_insert("rotation_euler", frame=fr)
    # H: beside you up high, looking down past you at your house
    kx = bx+HX; kzz = kz_of(t)
    cH.location = (kx-2.5, OY-6.5, kzz+2.2)
    tgt = mathutils.Vector((kx+0.5*(HX_HOUSE-kx), OY+12, kzz-14))
    cH.rotation_euler = (tgt-cH.location).to_track_quat('-Z', 'Y').to_euler()
    cH.keyframe_insert("location", frame=fr); cH.keyframe_insert("rotation_euler", frame=fr)
shots = [(0, cA), (T_B, cB), (T_C, cC), (T_D, cD), (T_S, cS), (T_H, cH), (E["b8"]+0.3, cD), (T_E, cE), (T_F, cF), (T_G, cG)]
for t0, c in shots:
    m = sc.timeline_markers.new(c.name, frame=f(t0)); m.camera = c
sc.camera = cA
for o in bpy.data.objects:
    ad = o.animation_data
    if ad and ad.action:
        try:
            for fc in ad.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
        except Exception: pass

# ================= RENDER =================
sc.render.engine = "BLENDER_WORKBENCH"
sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"
sh.show_shadows = True; sh.shadow_intensity = 0.3; sh.show_cavity = False
sc.display.light_direction = (0.35, -0.45, 0.8); sc.display.render_aa = "5"
sc.view_settings.view_transform = "Standard"
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920
os.makedirs("/home/user/youtube/faded/frames", exist_ok=True)
sc.render.filepath = "/home/user/youtube/faded/frames/f_"
json.dump({"T_LAUNCH": T_LAUNCH, "T_BUMP": T_BUMP, "T_LAND": T_LAND, "T_END": T_END, "NF": NF, "T_E": T_E, "T_D": T_D,
           "T_C": T_C, "T_S": T_S, "T_H": T_H, "T_F": T_F, "T_G": T_G}, open("/home/user/youtube/faded/kevin_ev.json", "w"))
args = [a for a in sys.argv[1:] if a != "--"]
if args and args[0] == "stills":
    for tt_ in [float(x) for x in args[1:]]:
        sc.frame_set(f(tt_)); sc.render.filepath = f"/home/user/youtube/faded/still_{tt_:05.2f}.png"
        bpy.ops.render.render(write_still=True)
elif args and args[0] == "range":
    sc.frame_start = int(args[1]); sc.frame_end = int(args[2]); bpy.ops.render.render(animation=True)
else:
    bpy.ops.render.render(animation=True)
