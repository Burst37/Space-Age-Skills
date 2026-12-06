# Cinematic Intelligence Engine v2

This layer converts a creative shot record into explicit decisions before provider syntax. It is deterministic planning, not an autonomous claim of artistic quality or real-camera simulation.

## Decision order
Audience information → emotional beat → viewpoint → blocking → Frame A/B → camera station/path → optics/focus → motivated light → materials → finishing → continuity → edit → provider requirements → visual QA.

## Outputs
`scripts/cinematic_intelligence.py` emits eight planning blocks per shot: frame contract, optical physics, movement choreography, lighting/finishing, continuity manifest, editing plan, model-routing requirements, and visual-quality gate. It also defines the production-learning evidence that should be retained.

## Complexity principle
Prefer the lowest motion complexity that communicates the beat. For short image-to-video work, one main action plus one camera move is the baseline. Add focus/environmental events only when they materially improve the shot. High complexity is flagged; it is not automatically rejected because actual provider capability varies.

## Human/artistic role
The engine makes contradictions visible and standardizes review. It does not replace a director, cinematographer, colorist, editor, or actual-media inspection.
