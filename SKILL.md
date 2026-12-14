---
name: find-rings
description: Locate lost finger rings in original photographs or video using systematic visual inspection, including occluded, deformed, monochromatic and non-reflective rings.
---
# WMR — Find Rings
English is canonical; respond in the user's language. This is an agent workflow, not a trained detector.
1. Establish target profile: known material, shape, dimensions, finish, stones and reference views; leave unknowns unknown.
2. Preserve original, correct EXIF orientation, record dimensions, blur, clipping and compression. Survey foreground, middle ground, background and margins.
3. Search overlapping 4×4 sectors at native scale, 2× and 4×. Subdivide clutter. Inspect all surfaces and especially the surface immediately behind every foreground edge, seam, fold, stone, leaf and lip. Log coverage.
4. Inspect RGB, grayscale, Lab, HSV, local contrast, bright/dark morphology and gradients. Never require a shine, neutral hue, circular hole or complete outline. Enhancements are aids, not independent evidence.
5. Compare elliptical arcs, paired contours, uniform band thickness, texture interruption, contact shadow, occlusion and scale. Include edge-on, bent, open, gemstone, silicone and irregular rings.
6. Trace suspected structures to distinguish fibers, buttons, washers, leaf curls, wires, seams, reflections and compression artifacts. Compare alternative hypotheses including absence.
7. Match landmarks across views; in video inspect sharp frames and adjacent frames. Do not assume object position is unchanged.
8. Verify candidate in original coordinates. Use a purple #C832FF outline outside the target on a copy. Never use generative editing, inpainting, reshape or invented super-resolution as evidence.
9. Report likely/possible/not identifiable; confidence labels are not calibrated probabilities. Never claim physical recovery until confirmed. In a single-image challenge do not require another view; for actual loss suggest safe additional views if useful.
10. Record confirmed feedback, exclude false positives and repeat systematic search. Never claim processing not performed.
See docs/ for scientific principles, environments, case evidence and evaluation.