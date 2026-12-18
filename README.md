# Capture and AI 3D

**Gaussian splats, photogrammetry, LiDAR and AI 3D generators turned into production assets, with intake, splat-inspection and shoot-planning scripts and licence checks.**

A [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview)
(3D capture and AI). Built from current primary sources — standards bodies, official documentation,
peer-reviewed research and recognised practitioners — and checked in December 2026.
Time-sensitive facts are dated inside the files; re-verify anything you rely on.

Scripts tested against Blender 5.2 LTS. Generator and licence facts dated December 2026; re-check before relying on them.

## What's inside

```
capture-ai-3d/
├── SKILL.md        # when to use it, method, rules (loaded first)
├── scripts/        # small standard-library Python calculators (run with --help)
└── references/     # detailed reference files, loaded only when needed
```

| File | Contents |
|---|---|
| `references/ai-3d-generators.md` | AI 3D generators (checked December 2026 — this space changes monthly) |
| `references/ai-licensing.md` | AI 3D licensing and consent (educational, not legal advice) |
| `references/gaussian-splats.md` | Gaussian splats (checked December 2026) |
| `references/photogrammetry.md` | Photogrammetry and LiDAR |
| `references/sources.md` | Sources |
| `references/text-to-motion.md` | AI mocap and text-to-motion (checked December 2026) |

| Script | What it does |
|---|---|
| `scripts/ai_mesh_intake.py` | Normalise an AI-generated or scanned mesh in Blender: scale to a real-world size, apply |
| `scripts/capture_planner.py` | Photogrammetry/splat shoot planner: images per ring for a target overlap given the lens FOV, |
| `scripts/splat_inspect.py` | Inspect a PLY header (no full read): is it a Gaussian splat or an ordinary mesh/point cloud? |

Every script uses only the Python standard library, makes no network calls and has a `--selftest` flag.

## Install

**Claude Code (all projects)**
```bash
git clone https://github.com/SaifMHAlrefay/capture-ai-3d ~/.claude/skills/capture-ai-3d
```

**Claude Code (one project)**
```bash
git clone https://github.com/SaifMHAlrefay/capture-ai-3d .claude/skills/capture-ai-3d
```

**Claude.ai / Claude desktop app**: download [`dist/capture-ai-3d.skill`](dist/capture-ai-3d.skill) (a ready-made
skill package) and upload it under Settings → Capabilities → Skills (the exact menu may change).

## Example prompts

> Clean up this AI-generated mesh to 20k triangles at real scale.

> Is this PLY a Gaussian splat? How do I import it?

> How many photos do I need to scan this object?

> Can I sell models made with this AI generator?

## Sources

Every claim traces to `references/sources.md`. Corrections and updates are welcome via issues
or pull requests.

## License

MIT © 2026 Saif Alrefay
