"""Episode 2 (original): cafeteria nugget fight. Blender Workbench, bright pastel.
python3 ep2_scene.py stills t1 t2 ... | range a b"""
import bpy, sys, math, json, random, os, mathutils
sys.path.insert(0, "/home/user/shorts/toolkit/faded")
from chars import *

D = "/home/user/youtube/faded/ep2/"
FPS = 30; G = 9.8; PI = math.pi
TJ = json.load(open(D+"t.json"))
S, E, DUR = TJ["S"], TJ["E"], TJ["dur"]
NF = int(math.ceil(DUR*FPS))
f = lambda t: int(round(t*FPS))+1

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
w = bpy.data.worlds.new("w"); sc.world = w; w.color = srgb("#dfe9f0")
random.seed(21)

def inst(src, loc, scale, rot=(0, 0, 0)):
    o = bpy.data.objects.new("i", src.data); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = scale; o.rotation_euler = rot; return o
def vis(objs, t0, t1):
    for o in objs:
        for fr, v in ((1, False), (f(t0), True), (f(t1), False)):
            o.hide_render = not v; o.keyframe_insert("hide_render", frame=fr)
def rigobjs(rig): return [rig["root"]]+list(rig["root"].children_recursive)
def sway(rig, t0, t1, amp=0.08, per=1.8, head_amp=0.14, phase=0.0, arms=True, yaw=0.0):
    for fr in range(f(t0), f(t1)+1, 2):
        t = (fr-1)/FPS; a = math.sin(2*math.pi*(t/per)+phase)
        key(rig["body"], fr, rot=(0.04*math.sin(2*math.pi*t/(per*1.3)), amp*a, 0))
        key(rig["head"], fr, rot=(0.1*math.sin(2*math.pi*t/(per*0.8)), head_amp*math.sin(2*math.pi*t/per+1.2+phase), yaw+0.08*a))
        if arms:
            key(rig["shL"], fr, rot=(0.2*math.sin(2*math.pi*t/per+2), -0.15-0.1*a, 0))
            key(rig["shR"], fr, rot=(0.2*math.sin(2*math.pi*t/per+3), 0.15-0.1*a, 0))

# ---------------- timing ----------------
T_B = S["b2"]-0.1; T_T = S["b3"]-0.1; T_T2 = S["b3"]+0.75
T_U = S["b4"]-0.1; T_JUMP = S["b4"]+0.9
T_Q = S["b5"]-0.1; T_F = S["b6"]-0.1; T_GRAB = S["b6"]+0.9; T_THROW = S["b6"]+1.9; T_HIT = T_THROW+0.45
T_N = S["b7"]-0.1; T_C = S["b8"]-0.1; T_CHIT = S["b8"]+1.35
T_W = S["b9"]-0.1; T_R = S["b10"]-0.1; T_HOP = S["b10"]+0.5; T_HOPL = T_HOP+0.85; T_CATCH = S["b10"]+2.3
T_R2 = S["b11"]-0.1; T_END = E["b11"]+0.35

SHIRTS = ["#f28c38", "#4cc27a", "#e46aa0", "#6b7ff0", "#f2cf48", "#9b63e0", "#3cc3d4", "#f06b5f", "#7fcf4a", "#f7a1c0", "#4b8ae0", "#d97a45"]
SKINS = ["#f0d2b4", "#9a6646", "#d4a67e", "#f5dcc4", "#6b452c", "#bb8660"]
HAIRS = ["#2a1c14", "#4a3020", "#8a5a2a", "#d8b45a", "#1a1210", None]
YOU = "#3d7ff0"; YOUSKIN = "#f0d2b4"

# ================= CAFETERIA =================
RW, RH = 7.0, 3.4; y0, y1 = -3.4, 12.0
FL = mat("floor", "#f2f0ea"); FL2 = mat("floor2", "#e7b9a3"); WALL = mat("wall", "#ffe3ad"); WALL2 = mat("wall2", "#8fc9b8")
CEIL = mat("ceil", "#ffffff"); TABLE = mat("table", "#f4f4f4"); TLEG = mat("tleg", "#8c96a3"); BENCH = mat("bench", "#3aa0c8")
tile = prim("primitive_cube_add", (0, -60, 0), (0.5, 0.5, 0.05), FL)
tile2 = prim("primitive_cube_add", (0, -60, 0), (0.5, 0.5, 0.05), FL2)
for i in range(-7, 7):
    for j in range(int(y0)-1, int(y1)+1):
        inst(tile2 if (i+j) % 2 else tile, (i+0.5, j+0.5, -0.05), (0.5, 0.5, 0.05))
prim("primitive_cube_add", (0, (y0+y1)/2, RH+0.05), (RW, (y1-y0)/2, 0.05), CEIL)
for i in range(3):
    for j in range(4):
        prim("primitive_cube_add", (-4+i*4, -1+j*3.6, RH-0.01), (0.7, 0.25, 0.02), mat("lamp", "#fffdf2"))
prim("primitive_cube_add", (0, y0, RH/2), (RW, 0.05, RH/2), WALL)
prim("primitive_cube_add", (0, y1, RH/2), (RW, 0.05, RH/2), WALL)
for s in (-1, 1):
    prim("primitive_cube_add", (RW*s, (y0+y1)/2, RH/2), (0.05, (y1-y0)/2, RH/2), WALL)
    prim("primitive_cube_add", (RW*s*0.99, (y0+y1)/2, 0.5), (0.05, (y1-y0)/2, 0.5), WALL2)
    for k in range(3):
        prim("primitive_cube_add", (RW*s*0.995, 2+k*3.5, 2.1), (0.04, 1.0, 0.6), mat("win", "#bfe8ff"))
prim("primitive_cube_add", (0, y1-0.05, 2.5), (2.2, 0.03, 0.4), mat("banner", "#e2534a"))
for k in range(8): prim("primitive_cube_add", (-1.6+k*0.45, y1-0.08, 2.5), (0.13, 0.01, 0.18), mat("bannerl", "#ffffff"))
# serving counter with sneeze guard, pans of food
CY = -1.5
prim("primitive_cube_add", (0, CY, 0.5), (4.0, 0.35, 0.5), mat("counter", "#9aa6b2"))
prim("primitive_cube_add", (0, CY, 1.02), (4.1, 0.4, 0.03), mat("countertop", "#d7dde3"))
prim("primitive_cube_add", (0, CY+0.15, 1.45), (4.0, 0.01, 0.3), mat("guard", "#dff3ff"))
for k, c in enumerate(["#e8a54a", "#7fcf4a", "#f2e0a0", "#e86a4a", "#d9a35a", "#f0f0e6"]):
    prim("primitive_cube_add", (-3.2+k*1.28, CY-0.05, 1.07), (0.55, 0.25, 0.04), mat("pan"+c, c))
prim("primitive_cube_add", (0, y0+0.06, 2.2), (2.5, 0.03, 0.5), mat("menu", "#2f5d4a"))
# long tables (along y) with benches, kids sitting facing each other
TXS = [-4.2, 0.0, 4.2]; TY0, TY1 = 1.5, 9.0
TCY = (TY0+TY1)/2; THL = (TY1-TY0)/2
for tx in TXS:
    prim("primitive_cube_add", (tx, TCY, 0.76), (0.55, THL, 0.03), TABLE)
    for yy in (TY0+0.4, TY1-0.4):
        prim("primitive_cube_add", (tx, yy, 0.38), (0.04, 0.04, 0.38), TLEG)
    for s in (-1, 1):
        prim("primitive_cube_add", (tx+0.85*s, TCY, 0.4), (0.18, THL, 0.04), BENCH)
SEATS = [TY0+0.9+i*1.2 for i in range(6)]
YOU_Y = SEATS[2]                      # you + Tyler at the middle table, facing each other
kids = []
for tx in TXS:
    for s in (-1, 1):
        for yy in SEATS:
            if tx == 0 and yy == YOU_Y: continue
            if random.random() < 0.18: continue
            fac = -PI/2 if s > 0 else PI/2
            k = person(f"k{tx}{s}{yy}", (tx+0.85*s, yy, 0.42), random.choice(SHIRTS), random.choice(SKINS), random.choice(HAIRS),
                       sit=True, scale=0.8, facing=fac, bun=random.random() < 0.3, mouth="open" if random.random() < 0.5 else "closed")
            k["home"] = (tx+0.85*s, yy, 0.42); k["fac"] = fac; kids.append(k)
            # a tray in front of each kid
            prim("primitive_cube_add", (tx+0.3*s, yy, 0.8), (0.18, 0.25, 0.015), mat("tray", "#e8834a"))
# you (left, facing +x) and Tyler (right, facing -x)
you = person("you", (-0.85, YOU_Y, 0.42), YOU, YOUSKIN, None, eyes="faded", sit=True, scale=0.8, facing=PI/2)
ty = person("tyler", (0.85, YOU_Y, 0.42), "#f28c38", "#9a6646", "#1a1210", eyes="faded", sit=True, scale=0.8, facing=-PI/2, mouth="open")
NUG = mat("nugget", "#d99a3e"); NUG2 = mat("nugget2", "#c4822e")
nsrc = prim("primitive_uv_sphere_add", (0, -60, 0), (0.07, 0.05, 0.035), NUG, segments=8, ring_count=5)
nsrc2 = prim("primitive_uv_sphere_add", (0, -60, 0), (0.06, 0.045, 0.03), NUG2, segments=8, ring_count=5)
plate = prim("primitive_cylinder_add", (0, YOU_Y, 0.8), (0.16, 0.16, 0.01), mat("plate", "#ffffff"))
the_nug = inst(nsrc, (0, YOU_Y, 0.83), (0.07, 0.05, 0.035))
# Tyler's tray of nuggets (gets launched)
tray = empty("tray", (0, 0, 0))
prim("primitive_cube_add", (0, 0, 0), (0.22, 0.3, 0.015), mat("traybig", "#4b8ae0"), tray)
for i in range(4):
    for j in range(5): inst(nsrc, (-0.13+i*0.09, -0.22+j*0.11, 0.03), (0.06, 0.045, 0.03)).parent = tray
tray.location = (0.35, YOU_Y+0.4, 0.8)
# ceiling fan right above the middle table
FAN = (0.0, YOU_Y+0.4, RH-0.45)
fan = empty("fan", (0, 0, 0))
prim("primitive_cylinder_add", (0, 0, 0.25), (0.03, 0.03, 0.25), mat("fanrod", "#555c66"))
prim("primitive_cylinder_add", (0, 0, 0), (0.18, 0.18, 0.08), mat("fanhub", "#6b737e"), fan)
for k in range(4):
    a = k*PI/2
    prim("primitive_cube_add", (0.65*math.cos(a), 0.65*math.sin(a), 0), (0.5, 0.1, 0.012), mat("blade", "#b78a5a"), fan, rot=(0, 0, a))
bpy.context.view_layer.update()
for o in bpy.data.objects:
    if o.name.startswith("Cylinder") and abs(o.location.z-0.25) < 1e-3 and abs(o.location.x) < 1e-3 and o.parent is None and o.data.materials and o.data.materials[0].name == "fanrod":
        o.location = (FAN[0], FAN[1], FAN[2]+0.25)
fan.location = FAN
ang = 0.0
for fr in range(1, NF+1):
    t = (fr-1)/FPS
    spd = 2.0 if t < T_HIT else 14.0
    ang += spd/FPS
    fan.rotation_euler = (0, 0, ang); fan.keyframe_insert("rotation_euler", frame=fr)

# ---- Barb the lunch lady: hairnet, apron, behind counter ----
barb = person("barb", (0, 0, 0), "#e46aa0", "#d4a67e", "#8a5a2a", pants="#3a3a5a", scale=1.05, mouth="open", bun=True)
bpy.context.view_layer.update()
prim("primitive_uv_sphere_add", (0, 0.04, 1.95), (0.38, 0.36, 0.25), mat("hairnet", "#bfe2f5"), barb["head"])
prim("primitive_cube_add", (0, -0.205, 0.95), (0.28, 0.01, 0.42), mat("apron", "#ffffff"), barb["body"])
prim("primitive_cube_add", (0, -0.36, 1.86), (0.2, 0.02, 0.03), mat("brow", "#3a2618"), barb["head"], rot=(0, 0.15, 0))
ladle = None and prim("primitive_cylinder_add", (0.42, -0.1, 0.7), (0.025, 0.025, 0.3), mat("ladle", "#c8ccd2"), barb["shR"])
BHOME = (0.0, CY-0.8, 0.0); BLAND = (0.0, CY+1.1, 0.0)
for fr in range(1, NF+1, 1):
    t = (fr-1)/FPS
    if t < T_HOP:
        pos = BHOME; rot = (0, 0, PI); lean = 0
    elif t < T_HOPL:
        u = (t-T_HOP)/(T_HOPL-T_HOP)
        pos = (0, BHOME[1]+(BLAND[1]-BHOME[1])*u, 2.0*4*u*(1-u)); rot = (0.35*math.sin(PI*u), 0, PI)
    else:
        pos = BLAND; rot = (0, 0, PI)
    yell = 1 if S["b2"]+0.3 < t < E["b2"]+0.2 else 0
    key(barb["root"], fr, loc=pos, rot=rot)
    if t < T_HOP:
        key(barb["shR"], fr, rot=(-0.4*yell, 2.4*yell+0.2*math.sin(t*3), 0))
        key(barb["shL"], fr, rot=(-0.2, -0.3-1.8*yell, 0))
        key(barb["head"], fr, rot=(-0.15*yell+0.05*math.sin(t*2), 0.1*yell*math.sin(t*18), 0.15*math.sin(t*0.9)))
    elif t < T_CATCH+0.4:
        key(barb["shR"], fr, rot=(0, 2.6, 0)); key(barb["shL"], fr, rot=(0, -2.6, 0))
        key(barb["head"], fr, rot=(-0.55 if t > T_CATCH-0.7 else 0, 0, 0))
    else:
        tu = 1 if t > S["b11"]-0.1 else 0
        key(barb["shR"], fr, rot=(-1.3*tu, 0.5+0.9*tu, 0)); key(barb["shL"], fr, rot=(0, -0.3, 0))
        key(barb["head"], fr, rot=(0.05, 0.08*math.sin(t*3), 0))
# the catch nugget: tossed up by Tyler from the table, lands in Barb's mouth
cn = inst(nsrc, (0, -60, 0), (0.08, 0.06, 0.04))
mouth = mathutils.Vector((BLAND[0], BLAND[1]-0.36, 1.68*1.05))
st = mathutils.Vector((0.4, YOU_Y-0.4, 1.1)); TT = 1.1; t0c = T_CATCH-TT
vz = (mouth.z-st.z+0.5*G*TT*TT)/TT
for fr in range(f(t0c)-1, NF+1, 2):
    t = (fr-1)/FPS; d = t-t0c
    if d < 0: p = (0, -60, 0)
    elif d < TT: p = tuple(st+(mouth-st)*(d/TT)); p = (p[0], p[1], st.z+vz*d-0.5*G*d*d)
    else: p = (0, -60, 0)
    key(cn, fr, loc=p, rot=(d*10, d*7, 0))

# ---- Coach Dale standing by the side wall ----
CO = (2.1, 10.3)
coach = person("coach", (0, 0, 0), "#d63a3a", "#d4a67e", "#4a3020", pants="#2b2f3a", scale=1.0, mouth="open")
bpy.context.view_layer.update()
prim("primitive_cylinder_add", (0, 0.02, 2.0), (0.37, 0.37, 0.09), mat("ccap", "#1f2f5a"), coach["head"])
prim("primitive_cube_add", (0, -0.37, 1.95), (0.22, 0.16, 0.025), mat("ccap", "#1f2f5a"), coach["head"])
prim("primitive_cube_add", (0.03, -0.38, 1.6), (0.05, 0.08, 0.035), mat("whistle", "#c8ccd2"), coach["head"])
WHISTLE = mathutils.Vector((CO[0]+0.03, CO[1]-0.38, 1.6))
for fr in range(1, NF+1, 2):
    t = (fr-1)/FPS; hit = t > T_CHIT
    if hit:
        d = t-T_CHIT; wob = math.exp(-d*2.5)
        key(coach["root"], fr, loc=(CO[0], CO[1]+0.25*(1-wob), 0), rot=(-0.35*wob*math.cos(d*9), 0, 0))
        key(coach["head"], fr, rot=(0.4*wob, 0.3*wob*math.sin(d*14), 0))
        cheer = 1 if t > S["b9"]+0.2 else 0
        key(coach["shL"], fr, rot=(0, -2.7*cheer-0.8*(1-cheer), 0)); key(coach["shR"], fr, rot=(0, 2.7*cheer+0.8*(1-cheer), 0))
    else:
        key(coach["root"], fr, loc=(CO[0], CO[1], 0), rot=(0, 0, 0))
        key(coach["head"], fr, rot=(0.05*math.sin(t*1.5), 0, 0.2*math.sin(t*0.6)))
        key(coach["shL"], fr, rot=(0, -0.3, 0)); key(coach["shR"], fr, rot=(-1.4, 0.4, 0))

# ---- you: stare, look at Tyler, jump on the table, scream, cheer ----
yous = rigobjs(you)
youT = person("youT", (0, 0, 0), YOU, YOUSKIN, None, eyes="faded", scale=0.8, mouth="open")
vis(yous, 0, T_JUMP); vis(rigobjs(youT), T_JUMP, DUR+1)
sway(you, 0, T_T2, phase=0.5, head_amp=0.05)
for fr in range(1, f(T_T2)+1, 2):
    t = (fr-1)/FPS
    key(you["head"], fr, rot=(0.35+0.03*math.sin(t*2), 0, 0.03*math.sin(t*1.3)))   # staring down at the nugget
for fr in range(f(T_T2), f(T_JUMP)+1, 2):
    t = (fr-1)/FPS
    key(you["head"], fr, rot=(0.05, 0, 0.0)); key(you["shL"], fr, rot=(0, -0.2, 0)); key(you["shR"], fr, rot=(0, 0.2, 0))
for fr in range(f(T_JUMP), NF+1, 2):
    t = (fr-1)/FPS; d = t-T_JUMP
    z = 0.8+max(0, 0.9*math.sin(PI*min(1, d/0.4)))*(1 if d < 0.4 else 0)
    cheer = 1 if t > S["b9"] else 0
    bounce = 0.12*abs(math.sin(t*8))*cheer
    key(youT["root"], fr, loc=(-0.15, YOU_Y-0.2, z+bounce), rot=(0, 0, 0.35))
    scream = 1 if d < 2.0 else 0
    a = 2.75+0.2*math.sin(t*10)
    key(youT["shL"], fr, rot=(0, -a, 0)); key(youT["shR"], fr, rot=(0, a, 0))
    key(youT["head"], fr, rot=(-0.35*scream+0.1*math.sin(t*9)*cheer, 0.1*scream*math.sin(t*20), 0))
# Tyler: stare, look, (b5) stare at you, grab tray, throw
sway(ty, 0, T_T, phase=2.0, head_amp=0.05)
for fr in range(1, f(T_T)+1, 2):
    t = (fr-1)/FPS; key(ty["head"], fr, rot=(0.35, 0, 0.03*math.sin(t*1.1)))
for fr in range(f(T_T), f(T_GRAB)+1, 2):
    t = (fr-1)/FPS; up = 1 if t > T_JUMP else 0
    key(ty["head"], fr, rot=(-0.45*up, 0, 0.3*up)); key(ty["shL"], fr, rot=(0, -0.2, 0)); key(ty["shR"], fr, rot=(0, 0.2, 0))
TRAY0 = mathutils.Vector(tray.location)
for fr in range(f(T_GRAB), NF+1, 1):
    t = (fr-1)/FPS
    if t < T_THROW:
        u = min(1, (t-T_GRAB)/0.6); wind = max(0, (t-T_THROW+0.35)/0.35)
        key(ty["shL"], fr, rot=(-1.2*u+0.8*wind, -0.25, 0)); key(ty["shR"], fr, rot=(-1.2*u+0.8*wind, 0.25, 0))
        p = TRAY0+mathutils.Vector((0.0, 0, 0.1*u-0.15*wind))
        key(tray, fr, loc=tuple(p), rot=(0, 0, 0))
    elif t < T_HIT:
        d = (t-T_THROW)/(T_HIT-T_THROW)
        key(ty["shL"], fr, rot=(-2.9, -0.25, 0)); key(ty["shR"], fr, rot=(-2.9, 0.25, 0))
        p = TRAY0.lerp(mathutils.Vector(FAN)-mathutils.Vector((0, 0, 0.1)), d)
        key(tray, fr, loc=tuple(p), rot=(d*1.5, d*2, d*3))
    else:
        cheer = 1 if t > S["b9"] else 0
        a = 2.7+0.25*math.sin(t*10)
        key(ty["shL"], fr, rot=(0, -a, 0) if cheer else (-0.5, -0.4, 0)); key(ty["shR"], fr, rot=(0, a, 0) if cheer else (-0.5, 0.4, 0))
        key(ty["head"], fr, rot=(-0.5, 0.15*math.sin(t*9)*cheer, 0))
        key(ty["root"], fr, loc=(0.85, YOU_Y, 0.42+0.06*abs(math.sin(t*8))*cheer))
vis([tray]+list(tray.children), 0, T_HIT+0.02)

# kids: idle; turn to stare at you during the silence; duck during the nugget storm; cheer at b9
for i, k in enumerate(kids):
    ph = i*0.9
    to = mathutils.Vector((-0.15, YOU_Y, 1.5))-mathutils.Vector(k["home"])
    yaw_to = math.atan2(to.x, -to.y)-k["fac"]
    yaw_to = (yaw_to+PI) % (2*PI)-PI
    yaw_to = max(-1.2, min(1.2, yaw_to))
    for fr in range(1, NF+1, 3):
        t = (fr-1)/FPS
        stare = min(1, max(0, (t-T_JUMP)/0.3)) * (1 if t < T_N+0.2 else 0)
        duck = 1 if T_N+0.2 <= t < S["b9"] else 0
        cheer = 1 if t >= S["b9"] else 0
        key(k["head"], fr, rot=(0.05*math.sin(t*1.3+ph)-0.2*stare, 0, yaw_to*stare+(1-stare)*0.1*math.sin(t*0.7+ph)))
        key(k["body"], fr, rot=(0.5*duck, 0, 0))
        a = cheer*(2.7+0.25*math.sin(t*10+ph)) + duck*2.9
        key(k["shL"], fr, rot=(-0.6*duck, -a, 0)); key(k["shR"], fr, rot=(-0.6*duck, a, 0))
        key(k["root"], fr, loc=(k["home"][0], k["home"][1], k["home"][2]+0.07*cheer*abs(math.sin(t*8+ph))))

# nugget storm from the fan
NN = 260
for k in range(NN):
    o = inst(random.choice([nsrc, nsrc2]), (0, -60, 0), (0.11, 0.08, 0.055))
    t0 = T_HIT+random.uniform(0, 2.4)
    th = random.uniform(0, 2*PI); vr = random.uniform(4, 10); vz = random.uniform(-1.5, 2.5)
    vx, vy = vr*math.cos(th), vr*math.sin(th); r0 = 0.6
    spin = (random.uniform(-15, 15), random.uniform(-15, 15), 0)
    for fr in range(f(t0)-1, NF+1, 2):
        t = (fr-1)/FPS; d = t-t0
        if d < 0: key(o, fr, loc=(0, -60, 0)); continue
        x = FAN[0]+r0*math.cos(th)+vx*d; y = FAN[1]+r0*math.sin(th)+vy*d; z = FAN[2]+vz*d-0.5*G*d*d
        if x > RW-0.1: x = 2*(RW-0.1)-x
        if x < -RW+0.1: x = 2*(-RW+0.1)-x
        if y > y1-0.1: y = 2*(y1-0.1)-y
        if y < y0+0.1: y = 2*(y0+0.1)-y
        x = max(-RW+0.1, min(RW-0.1, x)); y = max(y0+0.1, min(y1-0.1, y))
        rest = z < 0.04
        z = max(0.04, z)
        key(o, fr, loc=(x, y, z), rot=(0, 0, 0) if rest else (d*spin[0], d*spin[1], 0))
# the one that hits Coach Dale's whistle
hn = inst(nsrc, (0, -60, 0), (0.08, 0.06, 0.04))
src_ = mathutils.Vector(FAN); TT2 = T_CHIT-(T_CHIT-0.55)
for fr in range(f(T_CHIT-0.55)-1, NF+1, 1):
    t = (fr-1)/FPS; d = t-(T_CHIT-0.55)
    if d < 0: p = (0, -60, 0)
    elif d <= 0.55: p = tuple(src_.lerp(WHISTLE+mathutils.Vector((0, -0.05, 0)), d/0.55))
    else:
        dd = d-0.55; p = (WHISTLE.x, WHISTLE.y-1.5*dd, max(0.04, WHISTLE.z+1.5*dd-0.5*G*dd*dd))
    key(hn, fr, loc=p, rot=(d*12, d*9, 0))

# ================= CAMERAS =================
def cam(name, lens=30):
    bpy.ops.object.camera_add(); c = bpy.context.object; c.name = name; c.data.lens = lens
    c.data.sensor_fit = "VERTICAL"; c.data.sensor_height = 36; c.data.clip_end = 500
    return c
def look(c, loc, target):
    c.location = loc; d = mathutils.Vector(target)-mathutils.Vector(loc)
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
HZ = 1.62
cA = cam("A", 24); look(cA, (0.45, YOU_Y-0.4, 1.3), (-0.55, YOU_Y+0.02, 1.2))
cB = cam("B", 26); look(cB, (0.2, CY+0.9, 2.05), (0, BHOME[1], 1.85))
cT = cam("T", 28); look(cT, (-0.35, YOU_Y-0.45, 1.75), (0.85, YOU_Y, HZ))
cT2 = cam("T2", 28); look(cT2, (0.35, YOU_Y-0.45, 1.75), (-0.85, YOU_Y, HZ))
cU = cam("U", 20); look(cU, (1.9, YOU_Y-2.2, 0.9), (-0.15, YOU_Y-0.2, 2.0))
cQ = cam("Q", 18); look(cQ, (6.2, -2.6, 3.0), (0, YOU_Y+1, 0.6))
cF = cam("F", 18); look(cF, (2.2, YOU_Y-2.4, 1.3), (0.3, YOU_Y+0.3, 2.1))
cN = cam("N", 15); look(cN, (-3.2, YOU_Y-3.0, 1.6), (0.2, YOU_Y+1.0, 2.3))
cC = cam("C", 28); look(cC, (CO[0]+0.35, CO[1]-1.8, 1.85), (CO[0], CO[1], 1.75))
cW = cam("W", 17); look(cW, (-6.3, -2.6, 2.8), (0.5, YOU_Y+1, 0.9))
cR = cam("R", 18); look(cR, (2.6, CY+3.4, 1.4), (0, CY, 1.8))
cR2 = cam("R2", 34); look(cR2, (0.25, BLAND[1]+1.6, 1.85), (0, BLAND[1], 1.85))
shots = [(0, cA), (T_B, cB), (T_T, cT), (T_T2, cT2), (T_U, cU), (T_Q, cQ), (T_F, cF), (T_N, cN), (T_C, cC), (T_W, cW), (T_R, cR), (T_R2, cR2)]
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
sh.show_shadows = True; sh.shadow_intensity = 0.18; sh.show_cavity = False
sc.display.light_direction = (0.3, -0.5, 0.85); sc.display.render_aa = "5"
sc.view_settings.view_transform = "Standard"
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920
os.makedirs(D+"frames", exist_ok=True)
sc.render.filepath = D+"frames/f_"
json.dump({"NF": NF, "T_END": T_END, "T_JUMP": T_JUMP, "T_THROW": T_THROW, "T_HIT": T_HIT, "T_CHIT": T_CHIT,
           "T_HOP": T_HOP, "T_HOPL": T_HOPL, "T_CATCH": T_CATCH, "T_N": T_N, "T_Q": T_Q}, open(D+"ev.json", "w"))
args = [a for a in sys.argv[1:] if a != "--"]
if args and args[0] == "stills":
    for tt_ in [float(x) for x in args[1:]]:
        sc.frame_set(f(tt_)); sc.render.filepath = D+f"still_{tt_:05.2f}.png"
        bpy.ops.render.render(write_still=True)
elif args and args[0] == "range":
    sc.frame_start = int(args[1]); sc.frame_end = int(args[2]); bpy.ops.render.render(animation=True)
