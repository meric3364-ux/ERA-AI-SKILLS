---
name: era-cinema-interchange
description: Define and test OpenEXR, OpenColorIO, OpenVDB and OpenTimelineIO interchange for an ERA Cinema shot and editorial handoff.
---

# Era Cinema Interchange

1. Write shot ID, frame rate, handles, color-space, alpha convention, raster and channel manifest before creating derivatives.
2. Compare OpenEXR plate/comp frames with the intended OCIO view and verify unclipped highlights, channel names, metadata and alpha edges.
3. For OpenVDB, test named grids, units, transform, frame numbering and reference visibility on the actual renderer.
4. Round-trip a small OTIO edit with cuts, handles, external media and one transition. Compare timecodes, durations and frame rate. OTIO references media; package it separately and flag effects or relinking the chosen adapter cannot preserve.

Use the [pinned source and rights inventory](../../../catalog/CINEMA-VFX-AUDIO.md). Do not install, activate paid services or deploy without separate authorization.
