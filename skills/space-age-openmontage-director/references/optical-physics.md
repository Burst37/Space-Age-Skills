# Optical physics planning

Treat focal length, camera position, aperture, focus distance, breathing, distortion and flare as observable visual consequences rather than prestige tokens. Perspective is governed primarily by camera position; focal length changes field of view for a fixed format. A wide lens close to a subject and a telephoto lens farther away produce materially different spatial relationships.

Optional `optical_physics` fields: `lens_family`, `focal_length_mm`, `aperture_t`/`aperture_f`, `focus_distance_m`, `breathing`, `flare`. The compiler converts these into planning notes. It does not calculate exact depth of field because sensor format/circle of confusion and physical capture state are not guaranteed in AI generation.

Use lens families as coherent look references. Do not stack incompatible mounts/formats as if prompt tokens prove physical compatibility.
