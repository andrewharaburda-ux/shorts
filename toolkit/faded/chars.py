import bpy, math

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i+2], 16)/255 for i in (0, 2, 4)]
    return tuple(((x+0.055)/1.055)**2.4 if x > 0.04045 else x/12.92 for x in c)

def mat(name, hexcol, rough=0.6):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name)
    rgb = srgb(hexcol)
    m.diffuse_color = (*rgb, 1); m.roughness = rough
    return m

def link(o, parent):
    o.parent = parent
    o.matrix_parent_inverse = parent.matrix_world.inverted()

def prim(kind, loc, scale, m, parent=None, rot=(0, 0, 0), smooth=None, **kw):
    getattr(bpy.ops.mesh, kind)(location=loc, rotation=rot, **kw)
    o = bpy.context.object; o.scale = scale
    if m: o.data.materials.append(m)
    if smooth or (smooth is None and kind in ("primitive_uv_sphere_add", "primitive_cylinder_add")):
        bpy.ops.object.shade_smooth()
    if parent: link(o, parent)
    return o

def bevel(o, w=0.06):
    md = o.modifiers.new("b", "BEVEL"); md.width = w; md.segments = 3

def empty(name, loc, parent=None):
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e)
    e.location = loc
    bpy.context.view_layer.update()
    if parent: link(e, parent)
    return e

def person(name, loc, shirt, skin="#e8c9a8", hair="#3a2618", pants="#2b3550",
           eyes="normal", sit=False, bun=False, mouth="closed", scale=1.0, facing=0.0):
    """Blocky character facing -Y. Returns dict of rig empties: root, body, head, shL, shR."""
    root = empty(name, (0, 0, 0))
    S = mat("skin"+skin, skin); T = mat("shirt"+shirt, shirt); P = mat("pants"+pants, pants)
    H = mat("hair"+hair, hair) if hair else None
    W = mat("white", "#f2f2f2", 0.3); K = mat("black", "#0a0a0a", 0.3)
    hz = 0.0 if not sit else -0.2
    body = empty(name+"_body", (0, 0, 0.7+hz), root)   # pivot at hips
    torso = prim("primitive_cube_add", (0, 0, 1.05+hz), (0.32, 0.2, 0.36), T, body); bevel(torso, 0.08)
    head = empty(name+"_head", (0, 0, 1.45+hz), body)  # pivot at neck
    prim("primitive_uv_sphere_add", (0, 0, 1.75+hz), (0.34, 0.32, 0.36), S, head)
    if hair:
        prim("primitive_uv_sphere_add", (0, 0.03, 1.86+hz), (0.36, 0.34, 0.27), H, head)
        if bun: prim("primitive_uv_sphere_add", (0, 0.12, 2.15+hz), (0.16, 0.16, 0.16), H, head)
    ez = 1.78+hz
    for s in (-1, 1):
        prim("primitive_uv_sphere_add", (0.12*s, -0.29, ez), (0.09, 0.05, 0.09), W, head)
        if eyes == "faded":
            for r in (0.065, 0.038):
                o = prim("primitive_torus_add", (0.12*s, -0.335, ez), (1, 1, 1), mat("swirl", "#c0397a", 0.4), head,
                         rot=(math.pi/2, 0, 0), smooth=True, major_radius=r, minor_radius=0.009)
            prim("primitive_cube_add", (0.12*s, -0.31, ez+0.07), (0.1, 0.03, 0.035), S, head)
        else:
            prim("primitive_uv_sphere_add", (0.12*s, -0.33, ez), (0.04, 0.02, 0.04), K, head)
    if mouth == "open":
        prim("primitive_cube_add", (0, -0.32, 1.6+hz), (0.08, 0.02, 0.06), K, head)
    else:
        prim("primitive_cube_add", (0, -0.32, 1.6+hz), (0.07, 0.02, 0.022), K, head)
    rig = {"root": root, "body": body, "head": head}
    for s, nm in ((-1, "shL"), (1, "shR")):
        sh = empty(name+"_"+nm, (0.42*s, 0, 1.3+hz), body)
        prim("primitive_cylinder_add", (0.42*s, 0, 1.0+hz), (0.08, 0.08, 0.3), S, sh)
        rig[nm] = sh
        if not sit:
            l = prim("primitive_cylinder_add", (0.14*s, 0, 0.35), (0.11, 0.11, 0.36), P, root)
            prim("primitive_cube_add", (0.14*s, -0.06, 0.03), (0.12, 0.18, 0.05), W, root)
            rig["leg"+nm[-1]] = l
        else:
            prim("primitive_cylinder_add", (0.14*s, -0.3, 0.55), (0.11, 0.11, 0.3), P, root, rot=(math.pi/2, 0, 0))
            prim("primitive_cylinder_add", (0.14*s, -0.6, 0.27), (0.1, 0.1, 0.25), P, root)
            prim("primitive_cube_add", (0.14*s, -0.66, 0.03), (0.12, 0.18, 0.05), W, root)
    root.scale = (scale,)*3
    root.location = loc
    root.rotation_euler = (0, 0, facing)
    return rig

def key(obj, frame, loc=None, rot=None):
    if loc is not None:
        obj.location = loc; obj.keyframe_insert("location", frame=frame)
    if rot is not None:
        obj.rotation_euler = rot; obj.keyframe_insert("rotation_euler", frame=frame)
