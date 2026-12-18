#!/usr/bin/env python3
"""Normalise an AI-generated or scanned mesh in Blender: scale to a real-world size, apply
transforms, put it on the ground at the origin, merge doubles, decimate to a triangle budget,
and report manifold problems. Works on a duplicate unless in_place=True.

In Blender:  ns = {}; exec(open(PATH).read(), ns)
             print(ns["ai_mesh_intake"]("Meshy_Model", target_height=1.8, tri_budget=20000))
Check:       python ai_mesh_intake.py --selftest
"""
import sys

try:
    import bpy
    import bmesh
except ImportError:
    bpy = bmesh = None


def scale_factor(current_height, target_height):
    if current_height <= 0:
        raise ValueError("object has zero height")
    return target_height / current_height


def decimate_ratio(tris, budget):
    return 1.0 if tris <= budget else max(0.001, budget / tris)


def _tris(me):
    return sum(len(p.vertices) - 2 for p in me.polygons)


def ai_mesh_intake(name, target_height=None, target_size=None, tri_budget=None, merge_dist=1e-4, in_place=False):
    if bpy is None:
        raise RuntimeError("run inside Blender")
    src = bpy.data.objects[name]
    if src.type != "MESH":
        raise ValueError("not a mesh")
    if in_place:
        ob = src
    else:
        ob = src.copy(); ob.data = src.data.copy(); ob.name = f"{name}_intake"
        for c in src.users_collection:
            c.objects.link(ob)
    report = {"object": ob.name, "tris_before": _tris(ob.data)}
    bpy.context.view_layer.update()
    # apply transforms into mesh data
    ob.data.transform(ob.matrix_world)
    ob.matrix_world.identity()
    xs = [v.co.x for v in ob.data.vertices]; ys = [v.co.y for v in ob.data.vertices]; zs = [v.co.z for v in ob.data.vertices]
    h = max(zs) - min(zs)
    largest = max(max(xs) - min(xs), max(ys) - min(ys), h)
    k = 1.0
    if target_height:
        k = scale_factor(h, target_height)
    elif target_size:
        k = scale_factor(largest, target_size)
    cx, cy, z0 = (max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, min(zs)
    for v in ob.data.vertices:
        v.co.x, v.co.y, v.co.z = (v.co.x - cx) * k, (v.co.y - cy) * k, (v.co.z - z0) * k
    report["scale_applied"] = round(k, 5)
    bm = bmesh.new(); bm.from_mesh(ob.data)
    before = len(bm.verts)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=merge_dist)
    report["merged_verts"] = before - len(bm.verts)
    loose = [v for v in bm.verts if not v.link_edges]
    bmesh.ops.delete(bm, geom=loose, context="VERTS")
    report["loose_removed"] = len(loose)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    report["non_manifold_edges"] = sum(1 for e in bm.edges if not e.is_manifold)
    report["boundary_edges"] = sum(1 for e in bm.edges if e.is_boundary)
    bm.to_mesh(ob.data); bm.free(); ob.data.update()
    if tri_budget:
        r = decimate_ratio(_tris(ob.data), tri_budget)
        if r < 1:
            mod = ob.modifiers.new("Intake_Decimate", "DECIMATE")
            mod.ratio = r
            dg = bpy.context.evaluated_depsgraph_get()
            me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg))
            ob.modifiers.remove(mod)
            old = ob.data; ob.data = me
            if old.users == 0:
                bpy.data.meshes.remove(old)
        report["decimate_ratio"] = round(r, 4)
        zmin = min(v.co.z for v in ob.data.vertices)
        for v in ob.data.vertices:
            v.co.z -= zmin
        ob.data.update()
    bpy.context.view_layer.update()
    report["tris_after"] = _tris(ob.data)
    report["dimensions_m"] = [round(d, 3) for d in ob.dimensions]
    report["next"] = ["inspect topology; retopologise if it deforms or is seen close",
                      "UV + bake from the original", "de-light albedo", "check licence of the generator"]
    return report


def selftest():
    assert abs(scale_factor(0.5, 1.8) - 3.6) < 1e-9 and decimate_ratio(100000, 20000) == 0.2
    if bpy is None:
        print("selftest ok (pure checks; Blender checks skipped)")
        return
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=0.25, location=(3, 2, 5))
    ob = bpy.context.object; ob.name = "AI"; ob.scale = (1, 1, 2); ob.rotation_euler = (0.3, 0, 0)
    r = ai_mesh_intake("AI", target_height=1.8, tri_budget=4000)
    new = bpy.data.objects["AI_intake"]
    assert abs(new.dimensions.z - 1.8) < 1e-3, new.dimensions.z
    assert abs(min(v.co.z for v in new.data.vertices)) < 1e-4
    assert r["tris_after"] <= 4400 and r["tris_before"] > 15000, r
    assert tuple(new.scale) == (1, 1, 1) and "AI" in bpy.data.objects
    print(f"selftest ok: {r['tris_before']}->{r['tris_after']} tris, height 1.8 m, grounded, original kept — blender ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
