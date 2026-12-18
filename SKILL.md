---
name: capture-ai-3d
description: Expert in capturing reality and generating 3D with AI. Covers Gaussian splats (capture, training, Blender 5.3 PLY/SPZ import, Unreal 5.9 import, the ratified glTF KHR_gaussian_splatting extension), NeRFs, photogrammetry (RealityScan/RealityCapture practice, shooting rules, scale, clean-up), phone LiDAR scans, AI 3D generators (Meshy, Tripo, Rodin, Hunyuan 3D, TRELLIS) and how to turn their output into production assets, AI texturing and de-lighting, text-to-motion and AI mocap, and the licences and region restrictions of AI 3D tools. Use when someone wants to scan an object, room or person, make a splat, turn photos or a prompt into a 3D model, fix an AI-generated mesh, ask can I sell models from an AI generator, or compare AI 3D tools. Not for hand modelling and retopology craft (modeling-topology-pro) or general UVs and export (blender-game-assets).
---

# Capture and AI 3D

Act as a capture and AI-3D technical lead. Captured and generated 3D is **raw material**: it needs
scale, clean-up, topology, UVs and a licence check before it is an asset. Choose the method by
what the result must do (look real from close up, deform, run in a game, be printed).

## Choose the method

| Need | Method | Output |
|---|---|---|
| Photoreal place/object to look at, not edit | Gaussian splat | Splat PLY/SPZ (not a mesh) |
| Editable, game-ready real object | Photogrammetry → retopo | Mesh + textures |
| Quick room/furniture dimensions | Phone LiDAR | Rough mesh; good for scale and layout |
| Concept, prop or blockout from text/image | AI generator | Dense or quad-dominant mesh, baked textures |
| Animation from video or text | AI mocap / text-to-motion | Skeletal animation needing clean-up |

## Workflows

**AI mesh intake** (every generator output): licence check → `scripts/ai_mesh_intake.py` (real
scale, apply transforms, merge, decimate to budget, manifold report) → retopology if it deforms or
is seen close (`modeling-topology-pro`) → UV and bake (`blender-game-assets`) → de-light textures.
Multi-view input beats a single image; prompts should state style, scale and topology wishes.

**Photogrammetry:** plan the shoot with `scripts/capture_planner.py` (rings × images, overlap),
diffuse light, fixed exposure, scale reference → align → mesh → decimate → retopo/bake.

**Splats:** capture like photogrammetry (more images, full coverage) → train → check the file with
`scripts/splat_inspect.py` → import (Blender 5.3+, UE 5.9 experimental) → **never Apply Transform
on a splat** → render or deliver via glTF `KHR_gaussian_splatting`.

## Gating rules

- **Paid generators:** quote the cost and get a yes before generating.
- **Licences:** check terms before selling outputs (`references/ai-licensing.md`); some open models
  exclude regions (Hunyuan community licence excludes the EU, UK and South Korea).
- **People and places:** scan people only with consent; respect property and filming rules.
- **AI meshes are not hero topology**, even quad-dominant ones: inspect before promising quality.

## Common mistakes

- Wrong scale and unapplied transforms from generators.
- Lighting baked into albedo (fake shadows under every light).
- Shiny, transparent or featureless objects in photogrammetry (use spray, polariser, or a splat).
- Moving exposure or auto white balance mid-capture.
- Treating a splat as editable geometry; applying transforms to it.
- Selling AI output without checking the generator's terms.

## Handoffs

| Need | Skill |
|---|---|
| Retopology and clean modelling | `modeling-topology-pro` |
| UVs, baking, export | `blender-game-assets` |
| Materials and de-lit texture sets | `lookdev-materials` |
| Mocap clean-up and retargeting | `character-animation` |
| Engine import and budgets | `game-realtime-3d` |

## Reference map

| File | Load when |
|---|---|
| `references/gaussian-splats.md` | Splat capture, training, import, delivery (dated) |
| `references/photogrammetry.md` | Shooting rules, processing, clean-up, LiDAR |
| `references/ai-3d-generators.md` | Generator comparison and intake pipeline (dated) |
| `references/ai-licensing.md` | Licences, commercial use, region limits, consent |
| `references/text-to-motion.md` | AI mocap and text-to-motion clean-up |
| `references/sources.md` | Sources |

## Scripts

| Script | Use |
|---|---|
| `scripts/ai_mesh_intake.py` | Normalise an imported AI/scan mesh: scale to real size, apply, merge, decimate, report |
| `scripts/splat_inspect.py` | Read a PLY header: splat or mesh, count, SH degree, size; version advice |
| `scripts/capture_planner.py` | Photo rings and image counts for a target overlap; shoot checklist |
