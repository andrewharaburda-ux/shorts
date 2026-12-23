"""Faded Kevin on the field trip bus. Blender (bpy) scene + animation, Workbench render.
python3 kevin_scene.py [still_frame]  -> renders frames to /home/user/youtube/faded/frames/"""
import bpy, sys, math, json, random
sys.path.insert(0, "/home/user/shorts/toolkit/faded")
from chars import *

FPS = 30; G = 9.8
TJ = json.load(open("/home/user/youtube/faded/kevin_t.json"))
S, E, DUR = TJ["S"], TJ["E"], TJ["dur"]
NF = int(math.ceil(DUR*FPS))
f = lambda t: int(round(t*FPS))+1   # time -> frame

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = NF
w = bpy.data.worlds.new("w"); sc.world = w; w.color = srgb("#9db7cc")
random.seed(7)

# ---------------- shot timing ----------------
T_A1 = S["b2"]-0.15              # A: Kevin close-up
T_B1 = S["b3"]-0.05              # B1 teacher -> B2 Kevin seated close
T_C = S["b4"]-0.15               # C: Kevin stands in aisle
T_D = S["b5"]-0.15               # D: exterior
T_BUMP = E["b5"]+0.05            # front wheels hit bump
T_LAUNCH = T_BUMP+0.12
T_LAND = S["b8"]+0.25            # lands in seat
T_E = T_LAND-0.32                # E: interior, falls through hatch
T_F = S["b9"]-0.15               # F: close-up still faded
T_END = E["b9"]+0.25

# ================= INTERIOR SET (bus along +Y, front at y=0) =================
YEL = mat("busyellow", "#f2c12e"); YEL2 = mat("busyellow2", "#e0ac1c")
GRN = mat("seatgreen", "#2f8a4a"); GRN2 = mat("seatgreen2", "#24733c")
FLR = mat("busfloor", "#3b3f46"); CEIL = mat("ceil", "#efe9d8"); GLASS = mat("glass", "#d9eef7", 0.1)
DARK = mat("dark", "#22252b"); RED = mat("red", "#d23b33")
L = 11.0
prim("primitive_cube_add", (0, L/2, -0.05), (1.3, L/2, 0.05), FLR)
prim("primitive_cube_add", (0, L/2, 2.45), (1.3, L/2, 0.05), CEIL)
for s in (-1, 1):
    prim("primitive_cube_add", (1.3*s, L/2, 0.5), (0.05, L/2, 0.55), YEL)
    prim("primitive_cube_add", (1.3*s, L/2, 2.2), (0.05, L/2, 0.3), YEL)
    prim("primitive_cube_add", (1.32*s, L/2, 1.5), (0.03, L/2, 0.42), GLASS)
    for i in range(12):
        prim("primitive_cube_add", (1.29*s, 0.3+i*0.95, 1.5), (0.04, 0.05, 0.42), YEL2)
prim("primitive_cube_add", (0, L, 1.2), (1.3, 0.05, 1.25), YEL)
prim("primitive_cube_add", (0, L-0.02, 1.45), (0.5, 0.05, 0.35), GLASS)
prim("primitive_cube_add", (0, L-0.03, 2.05), (0.35, 0.04, 0.08), RED)
prim("primitive_cube_add", (0, -0.6, 1.2), (1.3, 0.05, 1.25), YEL)
prim("primitive_cube_add", (0, -0.58, 1.5), (1.0, 0.05, 0.45), GLASS)
for i in range(8):                                    # ceiling lights
    prim("primitive_cube_add", (0, 0.8+i*1.3, 2.39), (0.5, 0.15, 0.02), mat("light", "#fffbe8", 0.1))

ROWS = [1.6+1.15*i for i in range(8)]
SHIRTS = ["#e9822f", "#3fae6a", "#d84e8a", "#5b6ee1", "#e2c23b", "#8a4fd1", "#2fb3c4", "#e05a4f", "#6fbf3b", "#f08fb0", "#3d78c9", "#c4622d"]
SKINS = ["#e8c9a8", "#8d5a3b", "#c99a72", "#f1d3b8", "#5e3a24", "#b07a52"]
HAIRS = ["#1a1210", "#3a2618", "#7a4a22", "#c9a14a", "#2b1a10", None]
KEV_ROW, KEV_SIDE = 3, -1
kids = []
for r, y in enumerate(ROWS):
    for s in (-1, 1):
        prim("primitive_cube_add", (0.78*s, y+0.05, 0.42), (0.45, 0.3, 0.07), GRN)        # cushion
        bk = prim("primitive_cube_add", (0.78*s, y+0.38, 0.85), (0.47, 0.07, 0.5), GRN2)    # back
        bevel(bk, 0.05)
        if (r, s) == (KEV_ROW, KEV_SIDE):
            continue
        if random.random() < 0.18: continue
        k = person(f"kid{r}{s}", (0.78*s, y+0.15, 0.42), random.choice(SHIRTS), random.choice(SKINS),
                   random.choice(HAIRS), sit=True, scale=0.78)
        k["home"] = (0.78*s, y+0.15, 0.42); kids.append(k)
KEV_SEAT = (0.78*KEV_SIDE, ROWS[KEV_ROW]+0.15, 0.42)
HATCH = (KEV_SEAT[0], KEV_SEAT[1])
prim("primitive_cube_add", (HATCH[0], HATCH[1], 2.42), (0.42, 0.42, 0.04), DARK)
prim("primitive_cube_add", (HATCH[0], HATCH[1], 2.41), (0.36, 0.36, 0.045), mat("skyhole", "#bfe3ff", 0.1))

kev_sit = person("kevS", KEV_SEAT, "#2f6fd6", "#e8c9a8", None, eyes="faded", sit=True, scale=0.78)
kev_std = person("kevT", (0, ROWS[KEV_ROW]-0.2, 0), "#2f6fd6", "#e8c9a8", None, eyes="faded", scale=0.78)
teacher = person("teach", (0.15, 0.55, 0), "#8a5cc7", "#efd9c4", "#c9c9cf", pants="#33384a", bun=True,
                 mouth="open", scale=0.95, facing=math.pi)

def show(rig, t0, t1):
    """visible only in [t0,t1)"""
    for o in [rig["root"]] + list(rig["root"].children_recursive):
        for fr, v in ((1, False), (f(t0), True), (f(t1), False)):
            o.hide_render = not v; o.keyframe_insert("hide_render", frame=fr)

# Kevin seated: visible in A, B2, E (after landing), F. Standing kevin: C only.
show(kev_sit, 0, T_C); show(kev_std, T_C, T_D)
kev_land = person("kevL", KEV_SEAT, "#2f6fd6", "#e8c9a8", None, eyes="faded", sit=True, scale=0.78)
show(kev_land, T_E, DUR+1)

def sway(rig, t0, t1, amp=0.12, per=1.7, head_amp=0.18, phase=0.0):
    for fr in range(f(t0), f(t1)+1, 2):
        t = (fr-1)/FPS
        a = math.sin(2*math.pi*(t/per)+phase)
        key(rig["body"], fr, rot=(0.04*math.sin(2*math.pi*t/(per*1.3)), amp*a, 0))
        key(rig["head"], fr, rot=(0.1*math.sin(2*math.pi*t/(per*0.8)), head_amp*math.sin(2*math.pi*t/per+1.2+phase), 0.1*a))
        key(rig["shL"], fr, rot=(0.2*math.sin(2*math.pi*t/per+2), -0.15-0.1*a, 0))
        key(rig["shR"], fr, rot=(0.2*math.sin(2*math.pi*t/per+3), 0.15-0.1*a, 0))

sway(kev_sit, 0, T_C)
sway(kev_std, T_C, T_D, amp=0.2, per=1.4, head_amp=0.25)
sway(kev_land, T_LAND, DUR+0.1, phase=1.0)
# landing fall through hatch: real gravity from hatch (2.45) into seat
fall = math.sqrt(2*(2.45-0.42+0.6)/G)
t_h = T_LAND-fall
for fr in range(f(T_E), f(T_LAND)+1):
    t = (fr-1)/FPS
    if t < t_h: z = 3.4
    else:
        dt = t-t_h; v0 = 0.0
        z = max(KEV_SEAT[2], 2.45+0.6 - 0.5*G*dt*dt)
    key(kev_land["root"], fr, loc=(KEV_SEAT[0], KEV_SEAT[1], z))
    key(kev_land["root"], fr, rot=(0, 0, 0))
# squash on landing
for fr, sz in ((f(T_LAND), 0.78), (f(T_LAND)+3, 0.66), (f(T_LAND)+8, 0.82), (f(T_LAND)+13, 0.78)):
    kev_land["root"].scale = (0.78, 0.78, sz); kev_land["root"].keyframe_insert("scale", frame=fr)

# teacher: points at Kevin during b2, hands on hips otherwise
tt = teacher
key(tt["shR"], 1, rot=(0, 0.25, 0)); key(tt["shL"], 1, rot=(0, -0.25, 0))
key(tt["shR"], f(S["b2"]+0.3), rot=(0, 0.25, 0))
key(tt["shR"], f(S["b2"]+0.6), rot=(-1.35, 0.15, 0))
key(tt["shR"], f(E["b2"]), rot=(-1.35, 0.15, 0))
key(tt["shR"], f(E["b2"]+0.4), rot=(0, 0.25, 0))
for fr in range(1, f(T_C)+1, 3):
    t = (fr-1)/FPS
    key(tt["head"], fr, rot=(0, 0.06*math.sin(t*5), 0.05*math.sin(t*2.3)))

# kids: idle bob; after landing arms up + cheer bounce
for i, k in enumerate(kids):
    ph = i*0.7
    for fr in range(1, NF+1, 3):
        t = (fr-1)/FPS
        up = 0.0
        if t > T_LAND+0.15:
            up = min(1, (t-T_LAND-0.15)/0.25)
        bounce = 0.06*up*abs(math.sin(t*7+ph))
        key(k["root"], fr, loc=(k["home"][0], k["home"][1], k["home"][2]+bounce))
        key(k["head"], fr, rot=(0, 0.05*math.sin(t*1.3+ph), 0.08*math.sin(t*0.7+ph)))
        a = up*(2.7+0.25*math.sin(t*9+ph))
        key(k["shL"], fr, rot=(0, -a*0.95, 0)); key(k["shR"], fr, rot=(0, a*0.95, 0))
    # bus bump jolt (they are inside during C) - small hop at bump time not seen; skip

# ================= EXTERIOR (road along +X, bus moves +X) =================
OX = 0.0; OY = 300.0   # exterior world offset (far from interior set)
ROAD = mat("road", "#3d4148"); GRASS = mat("grass", "#6fb35a"); LINE = mat("line", "#f4f4f4")
prim("primitive_plane_add", (OX, OY, 0.0), (900, 900, 1), GRASS)
prim("primitive_cube_add", (OX, OY, 0.01), (900, 4.5, 0.01), ROAD)
def inst(src, loc, scale):
    o = bpy.data.objects.new("i", src.data); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = scale; return o
ln = prim("primitive_cube_add", (OX-400, OY, 0.025), (1.4, 0.1, 0.01), LINE)
for i in range(-30, 260):
    inst(ln, (OX+i*6.0, OY, 0.025), (1.4, 0.1, 0.01))
trunk = prim("primitive_cylinder_add", (OX-400, OY, 0), (0.18, 0.18, 1), mat("trunk", "#6b4a2f"))
leaf = prim("primitive_uv_sphere_add", (OX-400, OY, 0), (1.3, 1.3, 1.5), mat("leaf", "#2f8a3e"), segments=12, ring_count=8)
for i in range(-60, 640):
    for side in (-1, 1):
        if random.random() < 0.5:
            x = OX+i*2.5+random.uniform(-1, 1); y = OY+side*random.uniform(8, 45)
            h = random.uniform(1.6, 3.0); k = random.uniform(0.8, 1.3)
            inst(trunk, (x, y, h/2), (0.18, 0.18, h/2))
            inst(leaf, (x, y, h+1.0*k), (1.3*k, 1.3*k, 1.5*k))
# speed bump at x=0
for j in range(6):
    prim("primitive_cube_add", (OX, OY-3.75+j*1.5, 0.08), (0.35, 0.75, 0.08),
         mat("bumpY", "#f2c12e") if j % 2 == 0 else mat("bumpK", "#1a1a1a"))

V = 9.0; WB = 6.6                      # bus speed m/s, wheelbase
bus = empty("bus", (0, 0, 0))
bb = prim("primitive_cube_add", (0, 0, 2.0), (5.2, 1.3, 1.05), YEL, bus); bevel(bb, 0.15)
prim("primitive_cube_add", (5.45, 0, 1.55), (0.35, 1.25, 0.6), YEL, bus)            # hood
for s in (-1, 1):
    for i in range(8):
        prim("primitive_cube_add", (-3.9+i*1.05, 1.31*s, 2.35), (0.42, 0.02, 0.38), GLASS, bus)
    prim("primitive_cube_add", (0, 1.32*s, 1.6), (5.15, 0.02, 0.05), DARK, bus)
    prim("primitive_cube_add", (0, 1.32*s, 1.35), (5.15, 0.02, 0.05), DARK, bus)
prim("primitive_cube_add", (5.21, 0, 2.4), (0.02, 1.1, 0.4), GLASS, bus)
prim("primitive_cube_add", (0, 0, 3.06), (5.0, 1.15, 0.02), YEL2, bus)
prim("primitive_cube_add", (1.0, 0, 3.08), (0.45, 0.45, 0.03), DARK, bus)
wheels = []
for x in (WB/2, -WB/2):
    for s in (-1, 1):
        wh = prim("primitive_cylinder_add", (x, 1.25*s, 0.55), (0.55, 0.55, 0.18), mat("tire", "#151515"), bus, rot=(math.pi/2, 0, 0))
        prim("primitive_cylinder_add", (x, 1.44*s, 0.55), (0.25, 0.25, 0.02), mat("hub", "#cfd3d8"), bus, rot=(math.pi/2, 0, 0))
        wheels.append(wh)
# kids silhouettes in windows
for i in range(7):
    c = SHIRTS[i % len(SHIRTS)]
    prim("primitive_uv_sphere_add", (-3.6+i*1.05, -1.1, 2.4), (0.25, 0.25, 0.27), mat("skin"+SKINS[i % 6], SKINS[i % 6]), bus)
    prim("primitive_cube_add", (-3.6+i*1.05, -1.1, 1.95), (0.25, 0.15, 0.22), mat("shirt"+c, c), bus)

def bus_x(t): return V*(t-T_BUMP) - WB/2      # bus centre: front wheel at x=0 when t=T_BUMP
def jolt(t):
    """(dz, pitch) bump response: front hit at T_BUMP, rear at T_BUMP+WB/V, damped."""
    dz = 0; p = 0
    for t0, sgn in ((T_BUMP, 1), (T_BUMP+WB/V, -1)):
        if t >= t0:
            d = t-t0; e = math.exp(-d*4.5)*math.sin(d*14)
            dz += 0.28*e; p += -sgn*0.06*e
    return dz, p
for fr in range(f(T_D), f(T_E)+2):
    t = (fr-1)/FPS
    dz, p = jolt(t)
    key(bus, fr, loc=(OX+bus_x(t), OY, dz), rot=(0, p, 0))
    for wh in wheels: wh.rotation_euler = (math.pi/2, V*t/0.55, 0); wh.keyframe_insert("rotation_euler", frame=fr)

# flying Kevin (exterior): ballistic, keeps the bus's horizontal speed -> lands back in the hatch
T_AIR = T_LAND - 0.25 - T_LAUNCH          # time from launch to re-entering hatch (z=3.06)
VZ = G*T_AIR/2
kev_fly = person("kevF", (0, 0, 0), "#2f6fd6", "#e8c9a8", None, eyes="faded", mouth="open", scale=0.78)
show(kev_fly, T_D, T_E)
HX = 1.0
for fr in range(f(T_D), f(T_E)+2):
    t = (fr-1)/FPS
    x = OX+bus_x(t)+HX
    if t < T_LAUNCH:
        z = 1.76; rot = (0, 0, 0)
    else:
        d = t-T_LAUNCH
        z = 1.76 + VZ*d - 0.5*G*d*d
        spin = 2*math.pi*2*min(1, d/T_AIR)        # two full flips over the flight
        rot = (0, spin, 0.4*math.sin(d*1.7))
    key(kev_fly["root"], fr, loc=(x, OY, z), rot=rot)
    a = 1.0+1.0*math.sin(t*11); b = 1.0+1.0*math.sin(t*9+1)
    key(kev_fly["shL"], fr, rot=(0.6*math.sin(t*8), -a*1.3, 0)); key(kev_fly["shR"], fr, rot=(0.6*math.sin(t*7), b*1.3, 0))
    key(kev_fly["head"], fr, rot=(0.25*math.sin(t*6), 0.25*math.sin(t*5), 0))

# ================= CAMERAS =================
def cam(name, lens=30):
    bpy.ops.object.camera_add(); c = bpy.context.object; c.name = name; c.data.lens = lens
    c.data.sensor_fit = "VERTICAL"; c.data.sensor_height = 36
    return c
def look(c, loc, target):
    import mathutils
    c.location = loc
    d = mathutils.Vector(target)-mathutils.Vector(loc)
    c.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

ky = KEV_SEAT[1]
cA = cam("A", 22); look(cA, (KEV_SEAT[0]+0.18, ky-0.78, 1.62), (KEV_SEAT[0], ky, 1.45))
cB1 = cam("B1", 34); look(cB1, (-0.1, 2.6, 1.25), (0.15, 0.5, 1.55))
cB2 = cam("B2", 20); look(cB2, (KEV_SEAT[0]+0.45, ky-0.75, 1.55), (KEV_SEAT[0], ky, 1.35))
cC = cam("C", 26); look(cC, (0.25, 0.9, 1.5), (0, ky+1.5, 1.0))
cE = cam("E", 26); look(cE, (0.55, ky-2.4, 1.55), (KEV_SEAT[0], ky+0.2, 1.3))
cF = cam("F", 24); look(cF, (KEV_SEAT[0]+0.08, ky-0.72, 1.65), (KEV_SEAT[0], ky, 1.5))
cD = cam("D", 28)
import mathutils
zc_prev = None
for fr in range(f(T_D), f(T_E)+2):
    t = (fr-1)/FPS
    bx = OX+bus_x(t)
    kz = 2.0
    if t >= T_LAUNCH:
        d = t-T_LAUNCH; kz = max(2.0, 1.76+VZ*d-0.5*G*d*d)
    span = max(6.0, kz+4.5)
    dist = span/1.15+4
    zc = max(2.2, (kz+0.5)/2+0.6)
    if zc_prev is not None: zc = zc_prev+(zc-zc_prev)*0.35
    zc_prev = zc
    cD.location = (bx+HX-1.0, OY-dist, zc*0.85+0.6)
    tgt = mathutils.Vector((bx+HX, OY, zc))
    cD.rotation_euler = (tgt-cD.location).to_track_quat('-Z', 'Y').to_euler()
    cD.keyframe_insert("location", frame=fr); cD.keyframe_insert("rotation_euler", frame=fr)
# small handheld shake on interior cams + jolt-free cut list
shots = [(0, cA), (T_A1, cB1), (T_B1, cB2), (T_C, cC), (T_D, cD), (T_E, cE), (T_F, cF)]
for t0, c in shots:
    m = sc.timeline_markers.new(c.name, frame=f(t0)); m.camera = c
sc.camera = cA
# make all fcurves linear (per-frame keys anyway)
for o in bpy.data.objects:
    if o.animation_data and o.animation_data.action:
        try:
            for fc in o.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
        except Exception:
            pass
for o in bpy.data.objects:   # hide_render steps must be constant
    pass

# ================= RENDER =================
sc.render.engine = "BLENDER_WORKBENCH"
sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "MATERIAL"
sh.show_shadows = True; sh.shadow_intensity = 0.3; sh.show_cavity = False
sc.display.light_direction = (0.35, -0.45, 0.8)
sc.display.render_aa = "8"
sc.view_settings.view_transform = "Standard"
sc.render.resolution_x = 1080; sc.render.resolution_y = 1920
sc.render.image_settings.file_format = "PNG"
import os
os.makedirs("/home/user/youtube/faded/frames", exist_ok=True)
sc.render.filepath = "/home/user/youtube/faded/frames/f_"
json.dump({"T_LAUNCH": T_LAUNCH, "T_BUMP": T_BUMP, "T_LAND": T_LAND, "T_END": T_END, "NF": NF,
           "T_E": T_E, "T_D": T_D, "T_C": T_C}, open("/home/user/youtube/faded/kevin_ev.json", "w"))
args = [a for a in sys.argv[1:] if a != "--"]
if args and args[0] == "stills":
    for tt_ in [float(x) for x in args[1:]]:
        sc.frame_set(f(tt_)); sc.render.filepath = f"/home/user/youtube/faded/still_{tt_:05.2f}.png"
        bpy.ops.render.render(write_still=True)
elif args and args[0] == "range":
    sc.frame_start = int(args[1]); sc.frame_end = int(args[2])
    bpy.ops.render.render(animation=True)
else:
    bpy.ops.render.render(animation=True)
