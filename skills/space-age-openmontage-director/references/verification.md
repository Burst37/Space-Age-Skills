# Delivery sidecar validation

The helper is an additional fail-closed gate, not upstream schema validation or an automated aesthetic reviewer. Python standard library plus installed ffprobe are required. Run:
```
python scripts/validate_delivery.py contract.json delivery.json --root /absolute/project
```

Contract fields: duration_seconds (>0), width/height (positive integers), fps (>0), audio (`silent` or `required`), min_motion_ratio (0..1), duration_tolerance_seconds (default .15).
Delivery fields: output (project-relative path), timeline (ordered, gap-free list).
Each timeline entry: start/end seconds, asset (project-relative), sha256 (actual file hash), motion_kind (`scene_motion`, `still`, or `graphic`), inspection (`passed`), evidence (nonempty inspector notes/timecodes), reviewer (nonempty identifier). A declared scene_motion entry requires an actual video stream with enough duration. Animated graphic typography stays graphic; a Ken Burns pan of a still stays still. Genuine bespoke animation may count as scene_motion after visual evidence.

Require complete rendering/playback evidence. Inspector judgment is explicit and can be wrong; the helper checks presence and consistency, not truth. It does not compute optical flow, recognize products, or authenticate the reviewer. Supply the actual review notes, not stock placeholder statements. Probe video-stream dimensions/fps/duration and audio stream intent. Missing video-stream duration fails closed rather than trusting a potentially longer audio/container duration. fps permits .02 tolerance for rounded rational rates; use actual expected fps, e.g. 30000/1001, when applicable.

Count real-motion occupancy by duration, not number of cuts. Require a gap-free sequential timeline; complex crossfades/overlaps need a flattened equivalent occupancy sidecar, with actual source trim references documented in evidence. This first helper does not validate full edit overlap semantics or source in/out offsets. It conservatively requires motion asset duration at least the occupied duration. Paths resolving outside --root are rejected, including escaping symlinks. A corrupt asset, unavailable probe, malformed input, NaN, missing review, hash mismatch or unsupported field value fails rather than defaults to pass.

Supplement with canonical upstream schema validation, decoded-frame/continuous playback checks, audio listening, copyright/source provenance and actual integration checks. Audio absence is a technical check; intelligibility, loudness, silence pockets, lip sync and music licensing require separate evidence. Website loop seams, mobile usability and reduced-motion handling require browser checks when integration is in scope.
