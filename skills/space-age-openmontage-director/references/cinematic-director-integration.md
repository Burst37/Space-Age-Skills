# Cinematic Director v4.1 integration

Source: user's `SPACE-AGE-CINEMATIC-DIRECTOR-v4.1-CONSOLIDATED.md`, created 2026-09-29, read in full on 2026-10-03. Incorporate its decision logic and physical prompt compiler. Do not treat historical equipment specs or broad model capability statements as fresh API documentation. Verify those claims against manufacturers/providers when relevant. Preserve the existing source file unchanged.

## Intent before equipment
Follow this order: audience information state → emotional/dramatic beat → viewpoint → information priority → blocking → Frame A and Frame B → camera station/height → movement or stillness → optics/focus → motivated lighting → material response → coherent look anchor → actual adapter syntax.
Ask internally what the viewer must feel, notice and understand, what changes, and what must remain invariant. Choose movement only when the end frame reveals geography, emotion, scale, power or relationship that the start frame withheld. A locked frame with strong blocking may beat an elaborate camera move.
Compare three internal designs: robust, expressive and experimental. Reject editorial, physical, optical, temporal or execution contradictions. Select the strongest communication at the lowest sufficient complexity; frontier quality does not mean the busiest shot.

## House look policy
Begin premium shot design with the user's Blackmagic URSA Cine 17K 65 aesthetic root, and ARRI ALEXA LF as complementary B-camera/coverage or look reference. Assign one capture/look identity per shot. Substitute a different body only for a concrete creative/technical reason. Pair one lens family with stated optical behavior, not prestige alone. Keep Blackmagic/BRAW, ARRI, Sony or RED capture terminology coherent instead of stacking them. For AI imagery, these describe visual intent; they are not evidence of actual sensor capture, native color transforms or guaranteed rendering internals.
Do not inherit unsupported lens/sensor combinations. Verify actual physical equipment compatibility when planning real capture. The v4.1 source explicitly excludes Leitz HUGO with URSA Cine 17K 65; retain that exclusion pending primary-source verification if physical capture is involved.

## Frame A → Frame B contract
Specify start size, subject placement, foreground/subject/background depth planes, and withheld information. Specify final composition, new information and editorial payoff. Then solve the path: support → start station/height → orientation → translation/rotation → distance/arc → speed/acceleration → target → stabilization/inertia → parallax/occlusion → focus → endpoint → transition/loop consequence.
Dolly/truck/orbit/crane translate the camera; pan/tilt rotate it; zoom changes magnification at a fixed station; rack focus shifts the focus plane. Do not describe a locked-off camera as creating translational parallax. Distinguish an intentional dolly zoom from contradictory push-in/zoom language.

## Blocking and focus
Define marks, gaze, gesture peak, hand occupancy, prop state, crossings, entrances/exits and settle. Reduce simultaneous actions until the essential beat is readable. Select wide/normal/tele/macro by spatial function. Focal length alone does not determine perspective; camera position matters. Specify focus behavior and visual consequence: tracked eyes, deliberate rack, deep staging, zone focus, or macro plane. Avoid ultra-shallow depth plus chaotic movement plus every plane sharp. Large arcs in small rooms or close macro with uncontrolled translation need redesign.

## Motivated light and materials
Specify source motivation → direction → size/quality → warm/cool relationship → contrast/fill → separation → atmosphere → exposure priority. Ensure the setup remains plausible during camera travel. Book light, negative fill, practical depth and skin-friendly rolloff are useful when they serve the scene. Atmosphere needs a medium and plausible directional illumination; do not add volumetric haze by default.
For skin: pores, fine hair, natural lip texture, catchlights and contact shadows. For fabric: weave, seams, compression and settling. For products: controlled edge reflections, material roughness, faithful controls/logo/geometry. Apply plausible imperfections rather than sharpening everything. Protect temporal texture stability during compression and generation.

## Sequence direction
Assign one editorial job per shot: master geography, two-shot relationship, close-up thought, insert fact, gesture action, POV information, moving reveal, hero payoff. Use deliberate shot size/lens progression, contrast movement with stillness, and preserve eyelines/action direction unless deliberately crossing the line. Motivate transitions by action, occlusion, graphic match, light/dark, or direction.
Website hero default from v4.1: 8–15 seconds with 2–4 intentional beats; section clip default: 5–8 seconds. Keep quick comprehension, muted storytelling, text-safe negative space, responsive subject-safe framing and compression-aware texture. These defaults yield to the actual user brief.
A forward dolly is not automatically a seamless loop. For a true loop, return camera/subject/prop/lighting states or use an intentional editorial bridge. Irreversible actions (pouring, opening, walking away) need a reset, different edit or nonlooping endpoint. Inspect the actual seam; do not infer it from a prompt.

## Continuity ledger
Track character/face, wardrobe, accessories, props and hand occupancy, product geometry, location architecture, daylight/practical direction, time/weather, lens family, grade, screen/travel direction and final object state. Hash source references. Validate incoming shot states against the preceding endpoint; record intentional discontinuities explicitly.

## Complexity and model compilation
L1: subject only. L2: one camera move plus primary action. L3: add restrained environment. L4: staged choreography. L5: complex multi-phase transition. Use the lowest level that expresses the beat. For 4–8 seconds keep one main move/action and optional focus event; longer durations permit staged development only if the chosen adapter supports it.
Compile a model-agnostic plan first, then syntax:
- MiniMax/Hailuo: concise physical subject action → camera path → secondary motion → invariants. Avoid burying motion under gear metadata.
- Runway: positive motion language; source defines appearance.
- Seedance/Kling: explicit timed shot blocks when that version supports multi-shot; start/end framing and transitions.
- Veo: structured camera/action; separate dialogue/audio. Verify reference/end-frame controls for the actual API version.
- Image models: identity, material and composition first, look anchor second; preserve constraints for edits.
Resolve exact MiniMax, Grok, Seedance, GPT image and Nano Banana names from available tools; never invent a currently unavailable API ID. Read the adapter's Layer 3 skills before compiling provider parameters.

## Twelve-point creative gate
Require: (1) explicit intent, (2) stable identity, (3) framing serves purpose, (4) possible camera path, (5) optics match space, (6) coherent focus, (7) motivated light, (8) coherent exposure/grade, (9) plausible material response, (10) bounded motion hierarchy, (11) actual model syntax, (12) no speculative token guarantees. Retain timecoded actual-media review alongside this pre-generation plan check.

## Repair one failure class at a time
Face drift: reduce occlusion/rotation, shorten path, keep landmarks visible. Geometry warp: reduce orbit/secondary motion, strengthen rigid depth cues. Fake aerial float: specify altitude, acceleration, clearance and target. Dolly rendered as zoom: define translation and parallax. Plastic skin: reduce smoothing/HDR language, add restrained skin response. Random flare: motivate bright source relative to lens. Cinematic soup: reduce to one coherent shot package. Preserve the approved dramatic beat while simplifying execution.

## Operational integration
Run `scripts/compile_shots.py` against [shot-plan.example.json](../assets/shot-plan.example.json) or the real plan. It emits an intermediate semantic package, not provider API JSON. It catches a small set of structural contradictions; it does not validate equipment physically or certify a shot is possible. Complete the twelve-point gate and compile through the actual adapter before generation. Save compiled output as a sidecar, preserving upstream canonical scene-plan schema.

## Map direction into OpenMontage stages

| Pipeline stage | Cinematic Director responsibility | Artifact handoff |
|---|---|---|
| research | Extract observed reference grammar and audience objective | research_brief plus observation-modality sidecar |
| proposal | Compare robust/expressive/experimental directions; choose look and motion feasibility | proposal_packet and appended decision_log |
| script | Define information/emotional beats and each shot's editorial job | script beat map |
| scene_plan | Solve Frame A/B, blocking, physical path, optics, motivated light and invariants | schema-valid scene_plan plus structured shot sidecar |
| assets | Compile for the actual adapter; freeze references; preserve identity through bounded retries | asset_manifest plus job/continuity records |
| edit | Preserve screen direction, match action, lens rhythm, graded continuity and loop logic | edit_decisions plus flattened motion-occupancy timeline |
| compose | Preserve runtime/authoring-mode lock, grade and temporal intent | render_report plus technical delivery sidecar |
| final review / publish | Apply twelve-point gate to actual media, delivery checks, crops and export purpose | final_review and publish_log with review evidence |

This mapping is enforced by skill instructions when invoked; it does not automatically modify upstream manifests or inject code hooks. During integration into another harness, explicitly invoke this skill at those stages and retain schema-valid upstream artifacts.
