# AI mocap and text-to-motion (checked December 2026)

- Video-to-mocap tools (e.g. Move.ai, Rokoko Vision, DeepMotion) and engine features (MetaHuman
  Markerless Motion Capture — Beta in UE 5.9: one performer, static camera, Windows) produce raw motion.
- Text-to-motion: UE 5.9 Experimental GaiA / Guided Animation in Sequencer (NVIDIA Kimodo first generator).
- Status of third-party tools changes; verify before relying on one.
- Always clean: foot plants, root and floor alignment, jitter filtering, retargeting, contact fixes
  (see `character-animation`).
