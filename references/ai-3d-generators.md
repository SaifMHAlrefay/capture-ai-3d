# AI 3D generators (checked December 2026 — this space changes monthly)

| Tool | Notes |
|---|---|
| Meshy 7.1 (Sep 2026) | Text/image to 3D, texturing, remesh; Smart Topology triangle-based; paid credits |
| Tripo P2.0 | Quad-dominant output (500–25,000 faces) — still review topology |
| Hunyuan 3D 3.1 | Closed; 2.1 and earlier have open weights under a community licence that excludes the EU, UK and South Korea |
| TRELLIS.2 (Microsoft) | MIT licence; run locally (GPU) |
| Rodin (Hyper3D) | High-detail generation; paid |

**Reality check:** "A mesh can consist overwhelmingly of quads and still be poor production
topology" (Digital Production test, Sep 2026). Use AI output for blockouts, props, concepts,
background assets and sculpt bases; retopologise anything that deforms or is a hero asset.

## Intake pipeline
1. Licence and region check. 2. Import; `ai_mesh_intake.py` to set real scale and budget.
3. Inspect topology, symmetry, thin parts, hidden internal faces. 4. Retopo or remesh.
5. UV, bake from the AI mesh to your clean mesh. 6. De-light and fix seams. 7. Validate and export.
