# Photogrammetry and LiDAR

## Shooting (common heuristics; confirm with your software's guide)
- 60–80% overlap between neighbouring images; 3 rings (low, mid, high) plus a top pass.
- Diffuse light (overcast or softboxes); avoid harsh shadows and moving light.
- Manual exposure, fixed ISO, fixed white balance, f/8–f/11 for depth of field, sharp images (tripod).
- Include a scale bar or known dimension; markers help alignment.
- Avoid shiny, transparent and featureless surfaces (cross-polarisation or scanning spray helps).

## Processing
Align → dense cloud → mesh → texture → decimate → retopology/bake to a clean low-poly → de-light.
RealityScan (Epic) and RealityCapture, Metashape, Meshroom (free) are common.

## Phone LiDAR
Good for room dimensions and layout (Polycam, Scaniverse, RoomPlan on iOS); accuracy of
centimetres; not for fine detail. Check key dimensions against a tape measure.
