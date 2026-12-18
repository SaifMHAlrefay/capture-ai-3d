#!/usr/bin/env python3
"""Photogrammetry/splat shoot planner: images per ring for a target overlap given the lens FOV,
number of rings, and a checklist. Heuristics — confirm with your software's capture guide.

    python capture_planner.py --hfov 65 --overlap 0.7 --rings 3 --top 4
    python capture_planner.py --selftest
"""
import argparse
import math
import sys


def images_per_ring(hfov_deg, overlap, object_fill=0.7):
    """Angular step so consecutive frames share `overlap` of the object's width.
    Approximation: the object spans object_fill of the frame; step = fov*fill*(1-overlap)."""
    step = hfov_deg * object_fill * (1 - overlap)
    step = max(step, 1.0)
    return math.ceil(360 / step), round(360 / math.ceil(360 / step), 2)


def plan(hfov=65, overlap=0.7, rings=3, top=4, splat=False):
    n, step = images_per_ring(hfov, overlap)
    if splat:
        n = math.ceil(n * 1.5)
    total = n * rings + top
    return {"images_per_ring": n, "degrees_between_shots": round(360 / n, 2), "rings": rings,
            "top_shots": top, "total_images": total,
            "ring_heights": ["low (~15° up)", "mid (~35°)", "high (~60°)"][:rings],
            "checklist": ["manual exposure, fixed ISO and white balance", "f/8–f/11, sharp, tripod or fast shutter",
                          "diffuse light, no moving shadows", "scale bar or known dimension in shot",
                          "matte spray or cross-polarisation for shiny parts", "never move the object mid-ring"]}


def selftest():
    n, _ = images_per_ring(65, 0.7)
    assert 24 <= n <= 30, n
    p = plan(rings=3, top=4)
    assert p["total_images"] == p["images_per_ring"] * 3 + 4
    assert plan(splat=True)["images_per_ring"] > n
    print(f"selftest ok: 65° lens at 70% overlap -> {n} images per ring")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--hfov", type=float, default=65)
    ap.add_argument("--overlap", type=float, default=0.7)
    ap.add_argument("--rings", type=int, default=3)
    ap.add_argument("--top", type=int, default=4)
    ap.add_argument("--splat", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args()
    if a.selftest:
        return selftest()
    import json
    print(json.dumps(plan(a.hfov, a.overlap, a.rings, a.top, a.splat), indent=2))


if __name__ == "__main__":
    sys.exit(main())
