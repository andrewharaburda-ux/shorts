"""Episode 1 (original): science class volcano. Blender Workbench, bright pastel style.
python3 ep1_scene.py stills t1 t2 ... | range a b"""
import bpy, sys, math, json, random, os, mathutils
sys.path.insert(0, "/home/user/shorts/toolkit/faded")
from chars import *

D = "/home/user/youtube/faded/ep1/"
FPS = 30; G = 9.8
TJ = json.load(open(D+"t.json"))
S, E, DUR = TJ["S"], TJ["E"], TJ["dur"]
NF = int(math.ceil(DUR*FPS))
f = lambda t: int(round(t*FPS))+1

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
w = bpy.data.worlds.new("w"); sc.world = w; w.color = srgb("#cfe0ec")
random.seed(11)

def inst(src, loc, scale, rot=(0, 0, 0)):
    o = bpy.data.objects.new("i", src.data); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = scale; o.rotation_euler = rot; return o
def vis(objs, t0, t1):
    for o in objs:
        for fr, v in ((1, False), (f(t0), True), (f(t1), False)):
            o.hide_render = not v; o.keyframe_insert("hide_render", frame=fr)
def rigobjs(rig): return [rig["root"]]+list(rig["root"].children_recursive)
def sway(rig, t0, t1, amp=0.1, per=1.8, head_amp=0.16, phase=0.0, arms=True):
    for fr in range(f(t0), f(t1)+1, 2):
        t = (fr-1)/FPS; a = math.sin(2*math.pi*(t/per)+phase)
        key(rig["body"], fr, rot=(0.04*math.sin(2*math.pi*t/(per*1.3)), amp*a, 0))
        key(rig["head"], fr, rot=(0.1*math.sin(2*math.pi*t/(per*0.8)), head_amp*math.sin(2*math.pi*t/per+1.2+phase), 0.1*a))
        if arms:
            key(rig["shL"], fr, rot=(0.2*math.sin(2*math.pi*t/per+2), -0.15-0.1*a, 0))
            key(rig["shR"], fr, rot=(0.2*math.sin(2*math.pi*t/per+3), 0.15-0.1*a, 0))

# ---------------- timing ----------------
T_P = S["b2"]-0.1; T_T = S["b4"]-0.1; T_T2 = S["b4"]+0.68
T_A2 = S["b5"]-0.1; T_DUMP = S["b5"]+1.35
T_Y = S["b6"]-0.08; T_V = S["b7"]-0.1; T_DIVE = S["b7"]+1.5
T_V2 = S["b8"]-0.1; T_BLOW = S["b8"]+0.75; T_LAUNCH = T_BLOW+0.05
T_X1 = S["b9"]-0.1; T_X2 = S["b10"]-0.1; T_X3 = S["b11"]-0.1
T_LAND = S["b11"]+2.05; T_X4 = S["b12"]-0.1; T_RUN = S["b12"]+0.9
T_F = S["b13"]-0.1; T_F2 = S["b14"]-0.1; T_END = E["b14"]+0.35

SHIRTS = ["#f28c38", "#4cc27a", "#e46aa0", "#6b7ff0", "#f2cf48", "#9b63e0", "#3cc3d4", "#f06b5f", "#7fcf4a", "#f7a1c0", "#4b8ae0", "#d97a45"]
SKINS = ["#f0d2b4", "#9a6646", "#d4a67e", "#f5dcc4", "#6b452c", "#bb8660"]
HAIRS = ["#2a1c14", "#4a3020", "#8a5a2a", "#d8b45a", "#1a1210", None]
YOU = "#3d7ff0"; YOUSKIN = "#f0d2b4"

# ================= CLASSROOM (origin) =================
FL = mat("floor", "#eef0f2"); FL2 = mat("floor2", "#c3cfdc"); WALL = mat("wall", "#bfe0e8"); WALL2 = mat("wall2", "#f4efe2")
BOARD = mat("board", "#2f5d4a"); WOOD = mat("wood", "#c9935c"); MET = mat("metal", "#8c96a3"); CEIL = mat("ceil", "#ffffff")
DESK = mat("desk", "#e8c48f"); CHAIR = mat("chair", "#4b7fd1")
RW, RL, RH = 5.0, 7.0, 3.2          # half-width x, length y (from -2.5 to 9.5), height
y0, y1 = -2.6, 9.0
tile = prim("primitive_cube_add", (0, 0, -0.05), (0.5, 0.5, 0.05), FL)
for i in range(-5, 5):
    for j in range(int(y0), int(y1)+1):
        inst(tile, (i+0.5, j+0.5, -0.05), (0.5, 0.5, 0.05))
# floor two-tone: second checker layer slightly above using a different mesh
tile2 = prim("primitive_cube_add", (0.5, y0+0.5, -0.049), (0.5, 0.5, 0.05), FL2)
for i in range(-5, 5):
    for j in range(int(y0), int(y1)+1):
        if (i+j) % 2: inst(tile2, (i+0.5, j+0.5, -0.049), (0.5, 0.5, 0.05))
ceil_parts = []
HOLE = (-0.9, 3.2)                   # ceiling hole above your desk (x,y)
for (cx, cy, sx, sy) in ((0, (y0+HOLE[1]-0.6)/2, RW, (HOLE[1]-0.6-y0)/2), (0, (HOLE[1]+0.6+y1)/2, RW, (y1-HOLE[1]-0.6)/2),
                         ((-RW+HOLE[0]-0.6)/2, HOLE[1], (HOLE[0]-0.6+RW)/2, 0.6), ((RW+HOLE[0]+0.6)/2, HOLE[1], (RW-HOLE[0]-0.6)/2, 0.6)):
    ceil_parts.append(prim("primitive_cube_add", (cx, cy, RH+0.05), (sx, sy, 0.05), CEIL))
plug = prim("primitive_cube_add", (HOLE[0], HOLE[1], RH+0.05), (0.6, 0.6, 0.05), CEIL)
sky = prim("primitive_cube_add", (HOLE[0], HOLE[1], RH+0.4), (0.62, 0.62, 0.02), mat("skyhole", "#a9d8ff"))
for i in range(3):
    for j in range(3):
        prim("primitive_cube_add", (-3+i*3, -0.5+j*3.3, RH-0.01), (0.6, 0.2, 0.02), mat("lamp", "#fffdf2"))
prim("primitive_cube_add", (0, y0, RH/2), (RW, 0.05, RH/2), WALL)                  # front wall
prim("primitive_cube_add", (0, y1, RH/2), (RW, 0.05, RH/2), WALL)                  # back wall
for s in (-1, 1):
    prim("primitive_cube_add", (RW*s, (y0+y1)/2, RH/2), (0.05, (y1-y0)/2, RH/2), WALL)
    prim("primitive_cube_add", (RW*s*0.99, (y0+y1)/2, 0.45), (0.05, (y1-y0)/2, 0.45), WALL2)
for k in range(3):                                                                  # windows on right wall
    prim("primitive_cube_add", (RW-0.03, 0.5+k*3, 1.9), (0.04, 1.0, 0.7), mat("win", "#bfe8ff"))
    prim("primitive_cube_add", (RW-0.04, 0.5+k*3, 1.9), (0.05, 0.04, 0.72), mat("frame", "#ffffff"))
prim("primitive_cube_add", (0, y0+0.06, 1.75), (2.6, 0.04, 0.8), BOARD)
prim("primitive_cube_add", (0, y0+0.08, 0.93), (2.7, 0.08, 0.04), WOOD)
# chalk scribbles: volcano drawing + "VOLCANOES"
for k in range(9):
    prim("primitive_cube_add", (-1.6+k*0.22, y0+0.09, 2.25), (0.08, 0.01, 0.015), mat("chalk", "#f2f2f2"))
prim("primitive_cone_add", (1.4, y0+0.09, 1.6), (0.5, 0.01, 0.45), mat("chalkv", "#e8a06a"), vertices=3, rot=(math.pi/2, 0, 0))
# periodic table-ish poster + clock
for k in range(12):
    prim("primitive_cube_add", (-RW+0.06, -1+k*0.12, 2.0+0.12*(k % 3)), (0.01, 0.05, 0.05), mat("pt"+str(k % 4), ["#f28c38", "#4cc27a", "#6b7ff0", "#f2cf48"][k % 4]))
prim("primitive_cylinder_add", (2.8, y0+0.08, 2.7), (0.25, 0.02, 0.25), mat("clock", "#ffffff"), rot=(math.pi/2, 0, 0))
# teacher desk
tdesk = prim("primitive_cube_add", (2.4, -1.3, 0.78), (0.9, 0.45, 0.04), WOOD)
prim("primitive_cube_add", (2.4, -1.3, 0.4), (0.88, 0.43, 0.36), mat("tdesk", "#b07a48"))
prim("primitive_cube_add", (2.0, -1.4, 0.88), (0.15, 0.1, 0.06), mat("apple", "#e0302a"))
# student desks
dtop = prim("primitive_cube_add", (0, -50, 0), (0.42, 0.3, 0.03), DESK)
dleg = prim("primitive_cube_add", (0, -50, 0), (0.03, 0.03, 0.37), MET)
cseat = prim("primitive_cube_add", (0, -50, 0), (0.3, 0.28, 0.04), CHAIR)
cback = prim("primitive_cube_add", (0, -50, 0), (0.3, 0.04, 0.3), CHAIR)
COLS = [-2.7, -0.9, 0.9, 2.7]; ROWS = [1.0, 3.2, 5.4, 7.4]
YOU_C, YOU_R = 1, 1                    # you at (-0.9, 3.2); Tyler at (0.9, 3.2)
kids = []
for r, y in enumerate(ROWS):
    for c, x in enumerate(COLS):
        dy = y-0.75
        inst(dtop, (x, dy, 0.77), (0.42, 0.3, 0.03))
        for sx in (-1, 1):
            for sy in (-1, 1): inst(dleg, (x+0.36*sx, dy+0.24*sy, 0.37), (0.03, 0.03, 0.37))
        inst(cseat, (x, y+0.05, 0.42), (0.3, 0.28, 0.04)); inst(cback, (x, y+0.32, 0.75), (0.3, 0.04, 0.3))
        if (c, r) in ((YOU_C, YOU_R), (YOU_C+1, YOU_R)): continue
        if random.random() < 0.12: continue
        k = person(f"k{r}{c}", (x, y+0.15, 0.42), random.choice(SHIRTS), random.choice(SKINS), random.choice(HAIRS),
                   sit=True, scale=0.8, bun=random.random() < 0.3)
        k["home"] = (x, y+0.15, 0.42); kids.append(k)
YX, YY = COLS[YOU_C], ROWS[YOU_R]; TX = COLS[YOU_C+1]
DESK_Z = 0.8

# you (seated) + Tyler
you = person("you", (YX, YY+0.15, 0.42), YOU, YOUSKIN, None, eyes="faded", sit=True, scale=0.8)
ty = person("tyler", (TX, YY+0.15, 0.42), "#f28c38", "#9a6646", "#1a1210", eyes="faded", sit=True, scale=0.8, mouth="open")
# volcano on your desk
VX, VY = YX+0.15, YY-0.6
volc = empty("volc", (0, 0, 0))
prim("primitive_cone_add", (0, 0, 0.17), (0.22, 0.22, 0.17), mat("volcano", "#8a5a3a"), volc, vertices=16)
prim("primitive_cylinder_add", (0, 0, 0.33), (0.06, 0.06, 0.02), mat("crater", "#e8552e"), volc)
for k in range(5):
    prim("primitive_uv_sphere_add", (0.2*math.cos(k), 0.2*math.sin(k)-0.05, 0.02), (0.04, 0.04, 0.02), mat("moss", "#6aa84f"), volc)
volc.location = (VX, VY, DESK_Z)
# baking soda box (in your hand, attached to right shoulder)
box = prim("primitive_cube_add", (0, 0, 0), (0.09, 0.05, 0.13), mat("soda", "#f2b623"))
prim("primitive_cube_add", (0, -0.051, 0.02), (0.07, 0.002, 0.05), mat("sodalabel", "#d6332c"), box)
box.parent = you["shR"]
box.location = (0.42/1, -0.0, -0.05)   # local in shoulder space (pre-scale), set properly below
bpy.context.view_layer.update()

# ---- Mr. Pruitt (lab coat, glasses, grey hair) ----
pr = person("pruitt", (0, 0, 0), "#f7f7f7", "#f0d2b4", "#b9b9b9", pants="#4a4f5a", scale=1.0, mouth="open")
bpy.context.view_layer.update()
GL = mat("glass_k", "#151515")
for s in (-1, 1):
    prim("primitive_torus_add", (0.12*s, -0.345, 1.78), (1, 1, 1), GL, pr["head"], rot=(math.pi/2, 0, 0), major_radius=0.085, minor_radius=0.014)
prim("primitive_cube_add", (0, -0.35, 1.79), (0.05, 0.01, 0.012), GL, pr["head"])
prim("primitive_cube_add", (0, -0.205, 1.2), (0.04, 0.01, 0.2), mat("tie", "#c0392b"), pr["body"])
for s in (-1, 1):
    prim("primitive_cube_add", (0.22*s, -0.205, 1.25), (0.08, 0.01, 0.12), mat("coatlapel", "#e2e2e2"), pr["body"])
prim("primitive_uv_sphere_add", (0, 0.02, 2.0), (0.3, 0.28, 0.1), mat("bald", "#f0d2b4"), pr["head"])   # bald top
PR_HOME = (0.6, -1.4, 0)
pr["root"].location = PR_HOME
# Pruitt animation: lecture, hold up one finger on "Only one", dive under desk at b7
for fr in range(1, f(T_V2)+1, 2):
    t = (fr-1)/FPS
    finger = 1 if S["b3"]+0.9 < t < E["b3"]+0.4 else 0
    key(pr["shR"], fr, rot=(-0.3*finger, 2.6*finger+0.3*math.sin(t*3)*(1-finger), 0))
    key(pr["shL"], fr, rot=(0.15*math.sin(t*2.5), -0.2, 0))
    key(pr["head"], fr, rot=(0.05*math.sin(t*2), 0.12*math.sin(t*1.7), 0.2*math.sin(t*0.9)))
dive0 = T_DIVE-0.35
PI = math.pi
key(pr["root"], 1, loc=PR_HOME, rot=(0, 0, PI))
key(pr["root"], f(dive0), loc=PR_HOME, rot=(0, 0, PI))
key(pr["root"], f(dive0+0.18), loc=(1.0, -1.4, 0.7), rot=(1.0, 0, PI-1.3))
key(pr["root"], f(dive0+0.36), loc=(1.3, -1.3, 0.25), rot=(1.57, 0, PI-1.57))
key(pr["root"], f(T_F), loc=(1.3, -1.3, 0.25), rot=(1.57, 0, PI-1.57))
for fr in (f(dive0), f(dive0+0.2)):
    key(pr["shL"], fr, rot=(0, -2.8, 0)); key(pr["shR"], fr, rot=(0, 2.8, 0))
# teacher desk shakes with eruption
# ---- you: idle sway, look at Tyler, dump the box, launch ----
sway(you, 0, T_A2, phase=0.5)
sway(ty, 0, T_T, phase=2.0)
for fr in range(f(T_T), f(T_A2)+1, 2):        # look at each other
    t = (fr-1)/FPS
    key(ty["head"], fr, rot=(0, 0.05*math.sin(t*2), -0.75)); key(you["head"], fr, rot=(0, 0.05*math.sin(t*2+1), 0.75))
# dump: right arm raises box over volcano, tips it
bpy.context.view_layer.update()
box.matrix_parent_inverse.identity()
box.location = (0, -0.1, -0.64)
vis([box]+list(box.children), T_A2, T_LAUNCH+0.05)
for fr in range(f(T_A2), f(T_LAUNCH)+1, 1):
    t = (fr-1)/FPS
    u = min(1, max(0, (t-T_A2-0.2)/0.5)); tip = min(1, max(0, (t-T_DUMP+0.4)/0.3))
    key(you["shR"], fr, rot=(-1.55*u, 0, -0.35*u)); key(you["shL"], fr, rot=(0, -0.2, 0))
    key(you["head"], fr, rot=(0.35*u, 0, -0.1))
    box.rotation_euler = (2.3*tip, 0, 0); box.keyframe_insert("rotation_euler", frame=fr)
# soda pouring: white grains from box to crater
grain = prim("primitive_uv_sphere_add", (0, -50, 0), (0.018, 0.018, 0.018), mat("soda_w", "#ffffff"), segments=6, ring_count=4)
grains = []
for k in range(40):
    g = inst(grain, (0, -50, 0), (0.018,)*3); grains.append(g)
    t0 = T_DUMP-0.1+k*0.03
    for fr in range(f(t0)-1, f(t0+0.5)+2):
        t = (fr-1)/FPS; d = t-t0
        if d < 0 or d > 0.45: loc = (0, -50, 0)
        else: loc = (VX+random.uniform(-0.03, 0.03), VY+0.03, DESK_Z+0.5-0.5*G*d*d)
        if loc[2] < DESK_Z+0.33: loc = (0, -50, 0)
        key(g, fr, loc=loc)
# Tyler "Hell yeah!" arms up b6, then stays hyped; screams after launch
for fr in range(f(T_Y), NF+1, 2):
    t = (fr-1)/FPS; a = 2.7+0.25*math.sin(t*10)
    key(ty["shL"], fr, rot=(0, -a, 0)); key(ty["shR"], fr, rot=(0, a, 0))
    key(ty["head"], fr, rot=(-0.3, 0.15*math.sin(t*9), 0.2*math.sin(t*2)))
    key(ty["root"], fr, loc=(TX, YY+0.15, 0.42+0.06*abs(math.sin(t*8))))
# volcano shake
for fr in range(f(T_V), f(T_BLOW)+2):
    t = (fr-1)/FPS; a = min(1, (t-T_V)/2.5)*0.04
    key(volc, fr, loc=(VX+a*math.sin(t*61), VY+a*math.sin(t*47), DESK_Z+a*abs(math.sin(t*53))))
# kids: idle, react (lean back) at eruption, cover heads
for i, k in enumerate(kids):
    ph = i*0.9
    for fr in range(1, f(T_X1)+1, 3):
        t = (fr-1)/FPS; scared = min(1, max(0, (t-T_V-1.0)/0.4))
        key(k["head"], fr, rot=(0.05*math.sin(t*1.3+ph), 0.06*math.sin(t*0.8+ph), (1-scared)*0.1*math.sin(t*0.7+ph)))
        key(k["body"], fr, rot=(0.25*scared, 0.05*math.sin(t+ph)*scared, 0))
        a = scared*(2.9+0.15*math.sin(t*11+ph))
        key(k["shL"], fr, rot=(-0.4*scared, -a, 0)); key(k["shR"], fr, rot=(-0.4*scared, a, 0))
# eruption foam: orange/pink/white blobs
FOAMC = [mat("foam1", "#ff8a3d"), mat("foam2", "#ffb347"), mat("foam3", "#fff1e0"), mat("foam4", "#ff6f61")]
fsrc = [prim("primitive_uv_sphere_add", (0, -50, 0), (1, 1, 1), m_, segments=10, ring_count=6) for m_ in FOAMC]
NFOAM = 260
for k in range(NFOAM):
    s_ = random.uniform(0.06, 0.16)
    o = inst(random.choice(fsrc), (0, -50, 0), (s_,)*3)
    t0 = T_BLOW-0.1+random.uniform(0, 1.6)
    th = random.uniform(0, 2*math.pi); vr = random.uniform(0.5, 3.2); vz = random.uniform(5, 10)
    vx, vy = vr*math.cos(th), vr*math.sin(th)
    for fr in range(f(t0)-1, f(T_X1)+1, 2):
        t = (fr-1)/FPS; d = t-t0
        if d < 0: loc = (0, -50, 0)
        else:
            x = VX+vx*d; y = VY+vy*d; z = DESK_Z+0.35+vz*d-0.5*G*d*d
            if z > RH-0.1:  # splat on ceiling, then drip
                z = RH-0.1
            if z < 0.05: z = 0.05; x = VX+vx*d; y = VY+vy*d
            x = max(-RW+0.2, min(RW-0.2, x)); y = max(y0+0.2, min(y1-0.2, y))
            loc = (x, y, z)
        key(o, fr, loc=loc)
# ceiling breaks open at launch: plug hides, debris flies
vis([plug], 0, T_LAUNCH+0.08)
deb = prim("primitive_cube_add", (0, -50, 0), (0.15, 0.15, 0.04), CEIL)
for k in range(14):
    o = inst(deb, (0, -50, 0), (random.uniform(0.08, 0.2), random.uniform(0.08, 0.2), 0.04))
    vx, vy, vz = random.uniform(-2, 2), random.uniform(-2, 2), random.uniform(2, 7)
    for fr in range(f(T_LAUNCH)-1, f(T_X1)+1, 2):
        t = (fr-1)/FPS; d = t-T_LAUNCH-0.06
        if d < 0: loc, rot = (0, -50, 0), (0, 0, 0)
        else: loc = (HOLE[0]+vx*d, HOLE[1]+vy*d, max(0.05, RH+vz*d-0.5*G*d*d)); rot = (d*9, d*7, 0)
        key(o, fr, loc=loc, rot=rot)
# you rocket up through the hole
for fr in range(f(T_LAUNCH), f(T_X1)+2):
    t = (fr-1)/FPS; d = t-T_LAUNCH
    key(you["root"], fr, loc=(YX, YY+0.15, 0.42+22*d), rot=(0, 0, 0))
    key(you["shL"], fr, rot=(0, -2.9, 0)); key(you["shR"], fr, rot=(0, 2.9, 0))
key(you["root"], f(T_LAUNCH)-1, loc=(YX, YY+0.15, 0.42))
vis(rigobjs(you), 0, T_X1)

# ================= EXTERIOR: school =================
OX, OY = 0.0, 500.0
GRASS = mat("grass", "#86c96a"); ASPH = mat("asph", "#6b6f76"); LINE = mat("line", "#ffffff"); BRICK = mat("brick", "#d9714f")
prim("primitive_plane_add", (OX, OY, 0), (1200, 1200, 1), GRASS)
SW, SD, SH_ = 28.0, 9.0, 8.0          # school half-width x, half-depth y, height
SCY = OY+12                            # school center y; front face at SCY-SD
prim("primitive_cube_add", (OX, SCY, SH_/2), (SW, SD, SH_/2), BRICK)
prim("primitive_cube_add", (OX, SCY, SH_+0.15), (SW+0.3, SD+0.3, 0.15), mat("roof", "#8f97a3"))
prim("primitive_cube_add", (OX, SCY-SD-0.05, SH_-0.9), (6, 0.1, 0.6), mat("sign", "#2d4f8f"))
for k in range(10):
    prim("primitive_cube_add", (OX-4.6+k*1.0, SCY-SD-0.16, SH_-0.9), (0.3, 0.02, 0.32), mat("signl", "#ffffff"))
wsrc = prim("primitive_cube_add", (0, -50, 0), (0.9, 0.06, 0.75), mat("swin", "#bfe8ff"))
wfr = prim("primitive_cube_add", (0, -50, 0), (1.0, 0.05, 0.85), mat("swfr", "#ffffff"))
for i in range(-12, 13):
    for z in (2.2, 5.4):
        if abs(i) <= 1 and z == 2.2: continue
        inst(wfr, (OX+i*2.2, SCY-SD-0.03, z), (1.0, 0.05, 0.85)); inst(wsrc, (OX+i*2.2, SCY-SD-0.08, z), (0.9, 0.06, 0.75))
DOOR_X = OX
prim("primitive_cube_add", (DOOR_X, SCY-SD-0.06, 1.4), (2.0, 0.1, 1.4), mat("sdoor", "#3b6fd1"))
prim("primitive_cube_add", (DOOR_X, SCY-SD-1.5, 0.08), (3.5, 1.5, 0.08), mat("steps", "#d8d8d8"))
# roof hole (your exit) on the roof above classroom position
RHX, RHY = OX+8.0, SCY+2.0
prim("primitive_cube_add", (RHX, RHY, SH_+0.31), (0.9, 0.9, 0.02), mat("rhole", "#3a2a22"))
# parking lot + principal's convertible in front of school
prim("primitive_cube_add", (OX+6, OY-14, 0.01), (22, 9, 0.01), ASPH)
pl = prim("primitive_cube_add", (0, -50, 0), (0.06, 2.2, 0.01), LINE)
for k in range(-10, 11): inst(pl, (OX+6+k*2.8, OY-14, 0.025), (0.06, 2.2, 0.01))
CARX, CARY = OX+14.0, OY-14.0
car = empty("car", (0, 0, 0))
cb = prim("primitive_cube_add", (0, 0, 0.6), (1.0, 2.2, 0.32), mat("carred", "#e23b3b"), car); bevel(cb, 0.12)
prim("primitive_cube_add", (0, -0.9, 0.95), (0.9, 0.04, 0.22), mat("windsh", "#cfefff"), car, rot=(0.5, 0, 0))
prim("primitive_cube_add", (0, 0.3, 0.75), (0.85, 0.9, 0.12), mat("carseat", "#f2e6d0"), car)
for sx in (-1, 1):
    for sy in (-1, 1):
        prim("primitive_cylinder_add", (1.0*sx, 1.4*sy, 0.33), (0.33, 0.33, 0.12), mat("tire", "#1b1b1b"), car, rot=(0, math.pi/2, 0))
prim("primitive_cube_add", (0, -2.21, 0.6), (0.7, 0.02, 0.1), mat("grill", "#cccccc"), car)
car.location = (CARX, CARY, 0)
airbags = []
for sx in (-0.45, 0.45):
    a = prim("primitive_uv_sphere_add", (CARX+sx, CARY-0.55, 1.05), (0.42, 0.3, 0.38), mat("airbag", "#ffffff"), car)
    airbags.append(a)
for a in airbags:
    for fr, sc_ in ((1, 0.01), (f(T_LAND), 0.01), (f(T_LAND)+3, 1.15), (f(T_LAND)+7, 1.0)):
        a.scale = (0.42*sc_, 0.3*sc_, 0.38*sc_); a.keyframe_insert("scale", frame=fr)
# football field to the right with goalposts
FX, FY = OX+60.0, OY-5.0
prim("primitive_cube_add", (FX, FY, 0.012), (14, 26, 0.01), mat("field", "#5fb04a"))
for k in range(-5, 6): prim("primitive_cube_add", (FX, FY+k*4.8, 0.03), (14, 0.08, 0.01), LINE)
for sy in (-1, 1):
    gy = FY+sy*25
    prim("primitive_cylinder_add", (FX, gy, 1.5), (0.1, 0.1, 1.5), mat("goal", "#f2d23a"))
    prim("primitive_cylinder_add", (FX, gy, 3.0), (0.08, 0.08, 2.6), mat("goal", "#f2d23a"), rot=(0, math.pi/2, 0))
    for sx in (-1, 1): prim("primitive_cylinder_add", (FX+2.6*sx, gy, 4.6), (0.08, 0.08, 1.6), mat("goal", "#f2d23a"))
# trees
trunk = prim("primitive_cylinder_add", (0, -50, 0), (0.25, 0.25, 1), mat("trunk", "#7a5534"))
leaf = prim("primitive_uv_sphere_add", (0, -50, 0), (1.8, 1.8, 2.0), mat("leaf", "#4fa35a"), segments=12, ring_count=8)
for k in range(160):
    x = OX+random.uniform(-140, 160); y = OY+random.uniform(-80, 90)
    if abs(x-OX) < SW+6 and -26 < y-OY < SD+20: continue
    if abs(x-FX) < 18 and abs(y-FY) < 30: continue
    h = random.uniform(2, 3.5); s_ = random.uniform(0.8, 1.4)
    inst(trunk, (x, y, h/2), (0.25, 0.25, h/2)); inst(leaf, (x, y, h+1.4*s_), (1.8*s_, 1.8*s_, 2.0*s_))
# Coach Dale on the field: red polo, cap, whistle
coach = person("coach", (FX-6, FY-10, 0), "#d63a3a", "#d4a67e", "#4a3020", pants="#2b2f3a", scale=1.0, mouth="open")
bpy.context.view_layer.update()
prim("primitive_cylinder_add", (0, 0.02, 2.0), (0.37, 0.37, 0.09), mat("ccap", "#1f2f5a"), coach["head"])
prim("primitive_cube_add", (0, -0.37, 1.95), (0.22, 0.16, 0.025), mat("ccap", "#1f2f5a"), coach["head"])
whistle = prim("primitive_cube_add", (0.03, -0.38, 1.6), (0.05, 0.08, 0.035), mat("whistle", "#c8ccd2"), coach["head"])
coach["root"].rotation_euler = (0, 0, math.radians(-125))   # face the school
for fr in range(f(T_X1), f(T_X4)+1, 2):
    t = (fr-1)/FPS; blow = 1 if S["b10"]+0.3 < t else 0
    key(coach["head"], fr, rot=(-0.55, 0.08*blow*math.sin(t*20), 0))
    key(coach["shR"], fr, rot=(-1.4*blow, 0.9*blow+0.1*math.sin(t*15)*blow, 0))
    key(coach["shL"], fr, rot=(0, -2.5*blow-0.25*blow*math.sin(t*9), 0))
# flight path: roof hole -> above school -> car
T_ROOF = T_LAUNCH+0.12           # you exit the roof
P0 = mathutils.Vector((RHX, RHY, SH_+0.3)); P1 = mathutils.Vector((CARX, CARY, 0.75))
T_FL = T_LAND-T_ROOF
VZ0 = (P1.z-P0.z+0.5*G*T_FL*T_FL)/T_FL
def fly_pos(t):
    d = min(max(0, t-T_ROOF), T_FL)
    return mathutils.Vector((P0.x+(P1.x-P0.x)*d/T_FL, P0.y+(P1.y-P0.y)*d/T_FL, P0.z+VZ0*d-0.5*G*d*d))
youX = person("youX", (0, 0, 0), YOU, YOUSKIN, None, eyes="faded", scale=0.8, mouth="open")
youS = person("youS", (0, 0, 0), YOU, YOUSKIN, None, eyes="faded", sit=True, scale=0.8, mouth="open")
T_TUCK = S["b11"]+0.5
vis(rigobjs(youX), T_X1, T_LAND)
vis(rigobjs(youS), T_LAND, DUR+1)
for fr in range(f(T_X1), f(T_LAND)+2):
    t = (fr-1)/FPS; p = fly_pos(t); d = t-T_ROOF
    if t < T_TUCK:
        rot = (0.2*math.sin(t*2), 0.3*math.sin(t*1.6), 0.6+0.4*math.sin(t*0.8))
        key(youX["shL"], fr, rot=(0.5*math.sin(t*9), -1.3-math.sin(t*11), 0)); key(youX["shR"], fr, rot=(0.5*math.sin(t*8), 1.3+math.sin(t*10), 0))
        key(youX["body"], fr, rot=(0, 0, 0))
    else:
        u = min(1, (t-T_TUCK)/0.25); spin = (t-T_TUCK)*9
        rot = (spin, 0, 0.6)
        key(youX["shL"], fr, rot=(-2.0*u, -0.3*u, 0)); key(youX["shR"], fr, rot=(-2.0*u, 0.3*u, 0))
        key(youX["body"], fr, rot=(0.9*u, 0, 0))
    key(youX["root"], fr, loc=(p.x, p.y, p.z-0.9), rot=rot)
# landed in car: sit in driver seat, arms up, chill
for fr in range(f(T_LAND), NF+1, 2):
    t = (fr-1)/FPS; u = min(1, (t-T_LAND-0.4)/0.4) if t > T_LAND+0.4 else 0
    key(youS["root"], fr, loc=(CARX, CARY+0.35, 0.55+0.08*max(0, 1-(t-T_LAND)*4)), rot=(0, 0, 0))
    key(youS["shL"], fr, rot=(0, -2.7*u-0.2*u*math.sin(t*8), 0)); key(youS["shR"], fr, rot=(0, 2.7*u+0.2*u*math.sin(t*8+1), 0))
    key(youS["head"], fr, rot=(0.05*math.sin(t*2), 0.15*math.sin(t*1.5), 0.2*math.sin(t*1.1)))
for fr, sz in ((f(T_LAND), 0.8), (f(T_LAND)+3, 0.66), (f(T_LAND)+8, 0.86), (f(T_LAND)+13, 0.8)):
    youS["root"].scale = (0.8, 0.8, sz); youS["root"].keyframe_insert("scale", frame=fr)
# crowd pours out of the school, runs to the car, cheers
crowd = []
for k in range(22):
    c = person(f"cr{k}", (0, 0, 0), random.choice(SHIRTS), random.choice(SKINS), random.choice(HAIRS), scale=0.85,
               mouth="open", bun=random.random() < 0.3)
    st = mathutils.Vector((DOOR_X+random.uniform(-1.6, 1.6), SCY-SD-0.8, 0))
    ang = random.uniform(-2.6, 2.6) if k > 6 else random.uniform(-1, 1)
    rr = random.uniform(3.2, 6.5)
    en = mathutils.Vector((CARX+rr*math.sin(ang), CARY-0.5+rr*math.cos(ang)*0.8+1.5, 0))
    t0 = T_RUN-0.2+k*0.045; tr = (en-st).length/7.0
    head = math.atan2(-(en-st).x, (en-st).y)+math.pi
    face_car = math.atan2(-(CARX-en.x), (CARY-en.y))+math.pi
    vis(rigobjs(c), T_RUN-0.25, DUR+1)
    for fr in range(f(T_RUN-0.25), NF+1, 2):
        t = (fr-1)/FPS; u = min(1, max(0, (t-t0)/tr)); p = st.lerp(en, u)
        run = 1 if 0 < u < 1 else 0; arr = 1 if u >= 1 else 0
        z = 0.12*abs(math.sin(t*12+k))*run + 0.18*abs(math.sin(t*7+k))*arr
        key(c["root"], fr, loc=(p.x, p.y, z), rot=(0, 0, face_car if arr else head))
        a = arr*(2.7+0.25*math.sin(t*10+k)) + run*0.6*math.sin(t*12+k)
        key(c["shL"], fr, rot=(run*0.8*math.sin(t*12+k), -a if arr else -0.2, 0)); key(c["shR"], fr, rot=(-run*0.8*math.sin(t*12+k), a if arr else 0.2, 0))
    crowd.append(c)
# Mr. Pruitt crawls out of a window, foam-covered, gives a thumbs up
WX, WZ = OX-6.6, 2.2
prw = person("prW", (0, 0, 0), "#f7f7f7", "#f0d2b4", "#b9b9b9", pants="#4a4f5a", scale=1.0, mouth="open")
bpy.context.view_layer.update()
for s in (-1, 1):
    prim("primitive_torus_add", (0.12*s, -0.345, 1.78), (1, 1, 1), GL, prw["head"], rot=(math.pi/2, 0, 0), major_radius=0.085, minor_radius=0.014)
prim("primitive_uv_sphere_add", (0, 0.02, 2.0), (0.3, 0.28, 0.1), mat("bald", "#f0d2b4"), prw["head"])
for k in range(22):   # foam glops all over him
    par = random.choice([prw["head"], prw["body"], prw["body"]])
    zc = random.uniform(1.75, 2.15) if par == prw["head"] else random.uniform(0.75, 1.4)
    th = random.uniform(-2.6, 2.6)
    prim("primitive_uv_sphere_add", (0.3*math.sin(th), -0.3*math.cos(th)*0.9, zc), (random.uniform(0.06, 0.12),)*3,
         random.choice(FOAMC), par, segments=10, ring_count=6)
vis(rigobjs(prw), T_F-0.05, DUR+1)
for fr in range(f(T_F-0.05), NF+1, 2):
    t = (fr-1)/FPS; u = min(1, max(0, (t-T_F-0.15)/1.4))
    st = mathutils.Vector((WX, SCY-SD+0.7, 1.45)); en = mathutils.Vector((WX, SCY-SD-1.1, 0))
    p = st.lerp(en, u); p.z = 1.45*(1-u*u)
    key(prw["root"], fr, loc=tuple(p), rot=(1.25*(1-u), 0, 0))
    key(prw["shL"], fr, rot=(-1.4+0.5*math.sin(t*5), -0.3, 0))
    tu = 1 if t > S["b14"]-0.15 else 0
    key(prw["shR"], fr, rot=((-1.4+0.5*math.sin(t*5+1))*(1-tu)-1.2*tu, 0.3+1.1*tu, 0))
    key(prw["head"], fr, rot=(0.1, 0.05*math.sin(t*3), 0))

# ================= CAMERAS =================
def cam(name, lens=30):
    bpy.ops.object.camera_add(); c = bpy.context.object; c.name = name; c.data.lens = lens
    c.data.sensor_fit = "VERTICAL"; c.data.sensor_height = 36; c.data.clip_end = 3000
    return c
def look(c, loc, target):
    c.location = loc; d = mathutils.Vector(target)-mathutils.Vector(loc)
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
def lookk(c, fr, loc, target):
    look(c, loc, target); c.keyframe_insert("location", frame=fr); c.keyframe_insert("rotation_euler", frame=fr)
YHEAD = 1.28    # seated head height (scaled)
cA = cam("A", 24); look(cA, (YX+0.3, YY-1.3, 1.8), (YX, YY+0.15, 1.5))
cP = cam("P", 26); look(cP, (0.0, 1.8, 1.55), (PR_HOME[0], PR_HOME[1], 1.6))
cT = cam("T", 28); look(cT, (TX-0.45, YY-1.05, 1.8), (TX, YY+0.15, 1.6))
cT2 = cam("T2", 28); look(cT2, (YX+0.45, YY-1.05, 1.8), (YX, YY+0.15, 1.6))
cA2 = cam("A2", 22); look(cA2, (YX+1.2, YY-1.9, 2.0), (YX+0.1, YY-0.4, 1.1))
cY = cam("Y", 24); look(cY, (TX-0.2, YY-1.5, 1.75), (TX, YY+0.1, 1.75))
cV = cam("V", 26); look(cV, (VX+0.25, VY-1.1, 1.45), (VX, VY+0.3, 1.15))
cVb = cam("Vb", 20); look(cVb, (-0.4, 0.9, 1.6), (1.6, -1.3, 0.6))
cV2 = cam("V2", 16)
for fr in range(f(T_V2), f(T_X1)+1):
    t = (fr-1)/FPS; d = max(0, t-T_LAUNCH)
    z = min(RH+2, 0.42+22*d+0.9)
    lookk(cV2, fr, (-1.8, YY-1.4, 0.75), (YX, YY+0.1, max(1.4, min(z, RH+0.6))))
cX1 = cam("X1", 24); cX2 = cam("X2", 30); cX3 = cam("X3", 26)
for fr in range(f(T_X1), f(T_X2)+1):          # beside you high up, looking down at the school
    t = (fr-1)/FPS; p = fly_pos(t)
    sch = mathutils.Vector((OX+2, SCY-2, 0.0)); tg = p.lerp(sch, 0.12)
    lookk(cX1, fr, (p.x-2.0, p.y-3.5, p.z+5.5), (p.x+0.3, p.y+1.5, p.z-12))
th_ = math.radians(-125); fwd = mathutils.Vector((math.sin(th_), -math.cos(th_), 0))
cpos = mathutils.Vector((FX-6, FY-10, 0))
look(cX2, tuple(cpos+fwd*3.2+mathutils.Vector((0.8, 0, 1.2))), (FX-6, FY-10, 1.95))
for fr in range(f(T_X3), f(T_X4)+1):          # track the cannonball down into the car
    t = (fr-1)/FPS; p = fly_pos(min(t, T_LAND))
    tgt = p.lerp(mathutils.Vector((CARX, CARY, 0.8)), 0.35)
    cpos_ = mathutils.Vector((CARX-4.5, CARY-8.5, 2.2)); lookk(cX3, fr, tuple(cpos_), tgt)
    cX3.data.lens = max(24, min(220, (p-cpos_).length*3.2)); cX3.data.keyframe_insert("lens", frame=fr)
cX4 = cam("X4", 22)
for fr in range(f(T_X4), f(T_F)+1):
    t = (fr-1)/FPS; u = min(1, max(0, (t-T_X4)/2.0))
    lookk(cX4, fr, (CARX-1.5-2.0*u, CARY-5.5-4*u, 2.0+1.6*u), (CARX-3.0*u, CARY+0.8+2.5*u, 1.0))
cF = cam("F", 32); look(cF, (WX+0.4, SCY-SD-5.0, 1.8), (WX, SCY-SD-1.0, 1.4))
cF2 = cam("F2", 40); look(cF2, (WX+0.15, SCY-SD-3.2, 1.75), (WX, SCY-SD-1.2, 1.75))
shots = [(0, cA), (T_P, cP), (T_T, cT), (T_T2, cT2), (T_A2, cA2), (T_Y, cY), (T_V, cV), (T_DIVE-0.45, cVb), (T_V2, cV2),
         (T_X1, cX1), (T_X2, cX2), (T_X3, cX3), (T_X4, cX4), (T_F, cF), (T_F2, cF2)]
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
json.dump({"NF": NF, "T_END": T_END, "T_BLOW": T_BLOW, "T_LAUNCH": T_LAUNCH, "T_LAND": T_LAND, "T_DUMP": T_DUMP,
           "T_RUN": T_RUN, "T_DIVE": T_DIVE, "T_V": T_V, "T_X1": T_X1, "T_F": T_F}, open(D+"ev.json", "w"))
args = [a for a in sys.argv[1:] if a != "--"]
if args and args[0] == "stills":
    for tt_ in [float(x) for x in args[1:]]:
        sc.frame_set(f(tt_)); sc.render.filepath = D+f"still_{tt_:05.2f}.png"
        bpy.ops.render.render(write_still=True)
elif args and args[0] == "range":
    sc.frame_start = int(args[1]); sc.frame_end = int(args[2]); bpy.ops.render.render(animation=True)
