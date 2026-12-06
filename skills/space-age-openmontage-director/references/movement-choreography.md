# Camera and subject movement choreography

Separate camera translation, camera rotation, optical zoom, focus changes, subject action and environmental movement. Define support, start station, path, acceleration, visual consequence and end state. Translational moves should specify parallax consequences; pans/tilts should not claim translational parallax.

Optional `movement_choreography`: `subject_actions[]`, `focus_events[]`, `environmental_motion[]`, `acceleration`. The planner assigns an execution-complexity level and warns when a short shot carries excessive simultaneous motion.

For image-to-video, preserve a dominant hierarchy: primary subject action → primary camera path → restrained secondary motion. Repair a failure by simplifying one class at a time.
