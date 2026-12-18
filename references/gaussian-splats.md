# Gaussian splats (checked December 2026)

- A splat scene is millions of 3D Gaussians (position, scale, rotation, opacity, colour as
  spherical harmonics). Great for photoreal viewing; not a mesh, hard to edit or relight.
- **Capture:** like photogrammetry but more images and full coverage; video frames work; avoid motion blur.
- **Train:** Postshot, Nerfstudio/gsplat, Polycam, Luma, RealityScan-class tools, Scaniverse (phone).
- **Blender 5.3:** imports PLY/SPZ (SPZ up to v4); renders in Workbench, EEVEE and Cycles; **no
  export**; assumes splats trained in sRGB; **Apply Transform corrupts splats** — move/scale the object only.
- **Unreal 5.9:** PLY/SPZ import (Experimental) with Niagara integration.
- **glTF:** `KHR_gaussian_splatting` ratified by Khronos (2026) for web delivery.
- **Size:** uncompressed PLY ~ 248 bytes per splat at SH degree 3; SPZ compresses roughly 10×.
- Clean floaters by cropping boxes and opacity thresholds before delivery.
