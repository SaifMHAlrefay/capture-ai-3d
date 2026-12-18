#!/usr/bin/env python3
"""Inspect a PLY header (no full read): is it a Gaussian splat or an ordinary mesh/point cloud?
Reports element counts, spherical-harmonic degree, estimated size, and version advice.

    python splat_inspect.py scene.ply
    python splat_inspect.py --selftest
"""
import argparse
import json
import os
import sys
import tempfile

SPLAT_KEYS = {"opacity", "scale_0", "rot_0", "f_dc_0"}


def read_header(path):
    with open(path, "rb") as f:
        if f.readline().strip() != b"ply":
            raise ValueError("not a PLY file")
        lines = []
        while True:
            ln = f.readline()
            if not ln:
                raise ValueError("header not terminated")
            ln = ln.decode("ascii", "replace").strip()
            if ln == "end_header":
                break
            lines.append(ln)
    fmt, elements, cur = None, {}, None
    for ln in lines:
        p = ln.split()
        if p[0] == "format":
            fmt = p[1]
        elif p[0] == "element":
            cur = p[1]
            elements[cur] = {"count": int(p[2]), "props": []}
        elif p[0] == "property" and cur:
            elements[cur]["props"].append(p[-1])
    return fmt, elements


def inspect(path):
    fmt, el = read_header(path)
    v = el.get("vertex", {"count": 0, "props": []})
    props = set(v["props"])
    is_splat = SPLAT_KEYS <= props
    rest = len([p for p in props if p.startswith("f_rest_")])
    sh = {0: 0, 9: 1, 24: 2, 45: 3}.get(rest)
    out = {"file": os.path.basename(path), "format": fmt, "vertices": v["count"],
           "faces": el.get("face", {}).get("count", 0), "kind": "gaussian_splat" if is_splat else
           ("mesh" if el.get("face") else "point_cloud"), "size_mb": round(os.path.getsize(path) / 1e6, 2)}
    if is_splat:
        out["sh_degree"] = sh
        out["advice"] = ["Blender 5.3+ imports PLY/SPZ splats (no export); UE 5.9 imports them (Experimental).",
                         "Never Apply Transform on a splat object — move/scale the object only.",
                         "Blender assumes splats trained in sRGB.",
                         "Crop floaters and threshold low opacity before delivery; SPZ or glTF KHR_gaussian_splatting for web."]
    return out


def _write_sample(path, splat=True, n=3):
    props = ["x", "y", "z", "nx", "ny", "nz", "f_dc_0", "f_dc_1", "f_dc_2"] + [f"f_rest_{i}" for i in range(45)] + \
            ["opacity", "scale_0", "scale_1", "scale_2", "rot_0", "rot_1", "rot_2", "rot_3"] if splat else ["x", "y", "z"]
    hdr = "ply\nformat binary_little_endian 1.0\nelement vertex %d\n" % n + "".join(f"property float {p}\n" for p in props)
    if not splat:
        hdr += "element face 1\nproperty list uchar int vertex_indices\n"
    hdr += "end_header\n"
    with open(path, "wb") as f:
        f.write(hdr.encode() + b"\0" * (4 * len(props) * n))


def selftest():
    d = tempfile.mkdtemp()
    a, b = os.path.join(d, "s.ply"), os.path.join(d, "m.ply")
    _write_sample(a, True, 5); _write_sample(b, False, 3)
    ra, rb = inspect(a), inspect(b)
    assert ra["kind"] == "gaussian_splat" and ra["sh_degree"] == 3 and ra["vertices"] == 5
    assert rb["kind"] == "mesh" and rb["faces"] == 1
    print("selftest ok: splat (SH degree 3) and mesh PLY headers told apart")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("ply", nargs="?")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest or not a.ply:
        return selftest()
    print(json.dumps(inspect(a.ply), indent=2))


if __name__ == "__main__":
    sys.exit(main())
