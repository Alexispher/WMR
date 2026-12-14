# Color, optics and visual perception
## Color representations
Use encoded sRGB for display and inverse transfer function for linear-light computations. RGB channels can reveal contrasts hidden in grayscale. XYZ is a tristimulus representation; CIELAB/LCh and CIELUV separate lightness and chromatic dimensions approximately. HSV/HSL are convenient cylindrical transforms but hue is unstable near gray. YCbCr separates luma and chroma for encoded images; inspect compression and chroma subsampling. LMS and opponent channels model aspects of visual encoding. OKLab/OKLCh and CAM02-UCS/CAM16-UCS are useful perceptual representations, not material classifiers. CIECAM02/CAM16 require viewing-condition assumptions. CMYK and subtractive color models explain print reproduction but add little to camera evidence. RYB is an artistic model, not a calibrated measurement system.
## Color theory
Consider additive/subtractive mixing, hue, saturation, value, lightness, chroma, simultaneous contrast, complementary contrast, adaptation, metamerism, color constancy, opponent processing, local induction, figure-ground separation and luminance contrast. Compare candidate with immediate surroundings rather than absolute hue. CIEDE2000 and other color distances are descriptive, not proof of identity. Do not infer spectral reflectance from three channels.
## Illumination
Metal can reflect surrounding colors, appear black, white, blue, brown or pink. Specular reflection depends on illumination, geometry, roughness and view. Diffuse reflection, Fresnel effects, microfacet BRDF, shadows, interreflection, polarization and exposure clipping can change appearance. Gray-world, white-patch, Retinex and chromatic adaptation are optional hypotheses and may fail under mixed light or dominant colors. Preserve the original; compare transformations rather than replacing evidence.
## Imaging
Consider perspective, lens distortion, motion blur, defocus, depth of field, sensor noise, demosaicing, JPEG ringing, rolling shutter and spatial sampling. Upscaling improves viewing, not captured detail. CLAHE, gamma, channel isolation, top-hat/black-hat, gradients and denoising may create misleading apparent arcs. Test all on positive and negative examples.
## Geometry
A tilted circle projects approximately as an ellipse under weak perspective; under perspective it may be another conic. Edge-on rings can be thin strokes. Noncircular, open, bent and asymmetric rings violate simple circle assumptions. Use contour continuity, paired boundaries, curvature consistency and visible arc support, not a fixed Hough score. Occlusion and T-junctions help order surfaces; search behind foreground edges. A fully hidden ring is not visually identifiable.
## Reading
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3901009/ — reflectance, illumination and color constancy.
- https://pmc.ncbi.nlm.nih.gov/articles/PMC2674079/ — camouflage and visual perception.
- https://link.springer.com/article/10.1007/s42452-025-08192-7 — color model comparison.
- https://docs.opencv.org/4.x/ — computer vision documentation.
- https://scikit-image.org/docs/stable/ — image processing reference.
- https://ocw.mit.edu/courses/9-35-perception-spring-2024/ — perception course.
These references are a starting bibliography, not a claim of exhaustive study.