# Shrinks a Sketchfab glTF into a small GLB for the game.
# Run: blender -b -P convert.py -- <in.gltf> <out.glb> <target_tris> <tex_size> [keep_action ...]
import bpy, sys

args = sys.argv[sys.argv.index("--") + 1:]
src, dst, target, tex = args[0], args[1], int(args[2]), int(args[3])
keep = set(args[4:])

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src, guess_original_bind_pose=False, bone_heuristic="TEMPERANCE")

# Actions: keep only the ones asked for (match on the part after "|")
if keep:
    for a in list(bpy.data.actions):
        short = a.name.split("|")[-1]
        if short not in keep:
            bpy.data.actions.remove(a)
        else:
            a.name = short
            a.use_fake_user = True
    for ob in bpy.data.objects:
        if ob.animation_data:
            ob.animation_data.action = None
        if ob.type == "MESH" and ob.data.shape_keys and ob.data.shape_keys.animation_data:
            ob.data.shape_keys.animation_data_clear()
else:
    for a in list(bpy.data.actions):
        bpy.data.actions.remove(a)

meshes = [o for o in bpy.data.objects if o.type == "MESH"]
total = sum(len(o.data.polygons) for o in meshes)
ratio = min(1.0, target / max(1, total))
print("TRIS before", total, "ratio", ratio)
if ratio < 1.0:
    for ob in meshes:
        # shape keys block applying modifiers
        if ob.data.shape_keys:
            ob.shape_key_clear()
        if ob.data.users > 1:
            ob.data = ob.data.copy()
        m = ob.modifiers.new("dec", "DECIMATE")
        m.ratio = ratio
        bpy.context.view_layer.objects.active = ob
        bpy.ops.object.modifier_move_to_index(modifier="dec", index=0)
        bpy.ops.object.modifier_apply(modifier="dec")
print("TRIS after", sum(len(o.data.polygons) for o in meshes))

for img in bpy.data.images:
    if img.size[0] > tex:
        h = max(1, int(img.size[1] * tex / img.size[0]))
        img.scale(tex, h)

bpy.ops.export_scene.gltf(
    filepath=dst, export_format="GLB",
    export_animations=bool(keep), export_animation_mode="ACTIONS",
    export_image_format="AUTO",
)
print("DONE", dst)
