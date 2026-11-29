# Converts "Iveco Daily Van 2014" (the van from the old game) into build/iveco.glb.
#  - keeps its own door animation (back doors, side door, front doors)
#  - splits the 4 wheels into their own objects (origin at the hub) so the game can spin them
#  - shrinks the textures so the file stays small
# Run: blender -b -P blender/iveco.py
import bpy, mathutils

SRC, DST = "source/iveco/scene.gltf", "build/iveco.glb"

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=SRC)
print("ACTIONS", [a.name for a in bpy.data.actions])

# --- wheels: one mesh with all four -> four objects ---
wheel = next(o for o in bpy.data.objects if o.type == "MESH" and "Wheel" in o.name)
bpy.ops.object.select_all(action="DESELECT")
wheel.select_set(True); bpy.context.view_layer.objects.active = wheel
bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.separate(type="LOOSE"); bpy.ops.object.mode_set(mode="OBJECT")
pieces = list(bpy.context.selected_objects)

def center(o):
    vs = [o.matrix_world @ v.co for v in o.data.vertices]
    return sum(vs, mathutils.Vector()) / len(vs)
allc = sum((center(o) for o in pieces), mathutils.Vector()) / len(pieces)
# the long axis of the van is whichever of x / y the wheels spread along most
spread = [max(center(o)[i] for o in pieces) - min(center(o)[i] for o in pieces) for i in (0, 1)]
long_i = 0 if spread[0] > spread[1] else 1
side_i = 1 - long_i
groups = {}
for o in pieces:
    c = center(o)
    key = (c[long_i] > allc[long_i], c[side_i] > allc[side_i])
    groups.setdefault(key, []).append(o)
print("WHEEL GROUPS", {str(k): len(v) for k, v in groups.items()})
for n, (key, objs) in enumerate(sorted(groups.items())):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1: bpy.ops.object.join()
    ob = bpy.context.view_layer.objects.active
    ob.name = "Wheel_%d" % n
    vs = [ob.matrix_world @ v.co for v in ob.data.vertices]
    mn = mathutils.Vector([min(v[i] for v in vs) for i in range(3)]); mx = mathutils.Vector([max(v[i] for v in vs) for i in range(3)])
    bpy.context.scene.cursor.location = (mn + mx) / 2
    bpy.ops.object.origin_set(type="ORIGIN_CURSOR")
    print("WHEEL", ob.name, [round(v, 2) for v in (mn + mx) / 2], [round(v, 2) for v in mx - mn])

# --- smaller textures, and drop the normal maps (they're most of the size) ---
for m in bpy.data.materials:
    if not m.use_nodes: continue
    for node in list(m.node_tree.nodes):
        if node.type == "NORMAL_MAP":
            m.node_tree.nodes.remove(node)
for img in bpy.data.images:
    lim = 1024 if "exterior" in img.name.lower() else 512
    if img.size[0] > lim: img.scale(lim, max(1, int(img.size[1] * lim / img.size[0])))

bpy.ops.export_scene.gltf(filepath=DST, export_format="GLB", export_image_format="JPEG", export_jpeg_quality=80,
                          export_animations=True, export_animation_mode="ACTIONS")
print("DONE", DST)
