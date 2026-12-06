---
name: sa-blender-tech-art-router
description: >-
  Router over 94 Blender technical-art skills (director, modeling, hard-surface,
  sculpt, retopo, UV, materials, lighting, rendering, rigging, animation, sims,
  geometry nodes, Unity/Unreal/Godot export, 40+ style and genre packs) executed
  through Blender MCP. Use when the user asks for a game-ready Blender asset, a
  style (lowpoly, PSX horror, anime, HD-2D), match a reference image in Blender,
  or export to an engine.
---
# SA Blender Tech-Art Router
94 skills acting as a senior tech-art team; execution via Blender MCP (sa-blender-mcp-operator).

## Route
1. Always start with **blender-director** (Appendix B): plan, polycount budget, pipeline, style.
2. Reference image attached → `references/reference-image-match.md` + analysis template, match camera first.
3. Load only the 2–3 sub-skills the step needs (Appendix A index): discipline (blender-modeler, hard-surface, sculpting, retopology, uv-workflow, materials, texture-workflow, lighting, rendering, rigging, animation, cloth-sim, physics-sim, geometry-nodes, lod-pipeline), style (`*-style`, `*-mood`, `*-worlds`), genre (`genre-*`), export (unity-export, unreal-export, godot-export, export-pipeline).
4. Validate with qa-review + `references/validation-checklist.md`; naming per `references/naming-conventions.md`.
- Prefer MCP execution over UI instructions; non-destructive workflows; save versions.

## Space Age rules (override anything in the appendices)
- Lean: do the job, no filler. Read the matching appendix section before acting; don't load everything.
- Ask Chuma before any paid API, credit spend, plan upgrade or new subscription. Use his existing subscriptions first. Never pay or deposit anything.
- Ask before publishing, posting, emailing or submitting a form anywhere.
- Borrow structure from third-party work, never its text, images, branding or code (clean-room via replica-skill-sa).

## Appendix A — Sub-skill index

| Sub-skill | When | Source |
|---|---|---|
| analog-found-footage-horror | Analog, VHS, CRT, and found-footage horror aesthetics for Blender shots including camera imperfections and documentary framing. | `.claude/skills/analog-found-footage-horror/SKILL.md` |
| animation | Game-ready animation in Blender including walk/run/idle cycles, combat, mechanical animation, camera animation, constraints, Graph Editor, and NLA workflows via MCP. | `.claude/skills/animation/SKILL.md` |
| anime-style | Anime and cel-shaded art direction for Blender with hard color breaks, toon shaders, clean silhouettes, and anime proportion language. | `.claude/skills/anime-style/SKILL.md` |
| apocalypse-worlds | Apocalyptic and dystopian world art direction for Blender including post-apocalyptic, zombie, alien invasion, post-human, dystopian, and utopian contrast sets. | `.claude/skills/apocalypse-worlds/SKILL.md` |
| archviz | Architectural visualization in Blender for interiors/exteriors with real-world scale, camera composition, PBR materials, and still/animation delivery via MCP. | `.claude/skills/archviz/SKILL.md` |
| asset-optimization | Validates and optimizes Blender assets for polycount, topology, UV efficiency, material count, naming, collections, and game-ready performance. Use before export on all production assets via MCP. | `.claude/skills/asset-optimization/SKILL.md` |
| biome-worlds | Biome and setting art direction for Blender covering underwater, desert, arctic, jungle, underground, and floating-island environments. | `.claude/skills/biome-worlds/SKILL.md` |
| blender-director | Use when starting any Blender asset task, planning a production pipeline, coordinating multiple disciplines, or matching a reference photo/concept art. Invoke for game-ready assets, hard surface, environment, characte... | `.claude/skills/blender-director/SKILL.md` |
| blender-modeler | Core Blender modeling specialist for Edit Mode, modifiers, collections, precision modeling, and scene organization. Use for general 3D modeling, blockouts, cleanup, non-destructive workflows, and scene structure in Bl... | `.claude/skills/blender-modeler/SKILL.md` |
| body-horror-style | Body horror art direction for Blender focusing on flesh wrongness, mutation, fusion, and visceral material storytelling. | `.claude/skills/body-horror-style/SKILL.md` |
| brutalist-mood | Brutalist and concrete-monument mood direction for Blender architecture and scenes with raw concrete, monumental scale, and austere composition. | `.claude/skills/brutalist-mood/SKILL.md` |
| camera-cinematography | Cinematic camera work in Blender including framing, lenses, composition, camera animation, and shot language beyond basic rendering setup via MCP. | `.claude/skills/camera-cinematography/SKILL.md` |
| cartoon-style | Cartoon art direction for Blender with squash-stretch readable shapes, bold colors, and graphic silhouettes for games and animation. | `.claude/skills/cartoon-style/SKILL.md` |
| character-archetypes | Character archetype art direction for Blender covering fantasy races, horror creatures, roles (knight, assassin, detective), and body types (mecha, android, chibi, etc.). | `.claude/skills/character-archetypes/SKILL.md` |
| character-artist | AAA character modeling for human anatomy, stylization, facial topology, clothing, hair, and animation-ready meshes. Use for game characters, facial expressions, and production character assets in Blender via MCP. | `.claude/skills/character-artist/SKILL.md` |
| chibi-style | Chibi and SD proportion art direction for Blender characters with oversized heads, simplified anatomy, and cute silhouette rules. | `.claude/skills/chibi-style/SKILL.md` |
| cloth-sim | Garment blockout, cloth simulation, pin groups, and bake to shape keys or caches for characters and props in Blender via MCP. | `.claude/skills/cloth-sim/SKILL.md` |
| collision-proxy | Collision proxy authoring for games including UCX/UHX naming, convex hulls, capsules, and simple collider meshes in Blender via MCP. | `.claude/skills/collision-proxy/SKILL.md` |
| comic-book-style | Comic book and graphic-novel art direction for Blender with ink-line emphasis, halftone cues, and high-contrast framing. | `.claude/skills/comic-book-style/SKILL.md` |
| compositing | Blender compositor workflows for beauty stacks, render passes, color grade, glare, and delivery outputs via MCP. | `.claude/skills/compositing/SKILL.md` |
| cosmic-eldritch-horror | Cosmic, eldritch, and Lovecraftian horror art direction for Blender with non-Euclidean cues, impossible scale, and incomprehensible forms. | `.claude/skills/cosmic-eldritch-horror/SKILL.md` |
| cozy-wholesome-mood | Cozy, cute, wholesome, relaxing, and peaceful mood direction for Blender assets and scenes. | `.claude/skills/cozy-wholesome-mood/SKILL.md` |
| creature-artist | AAA creature modeling for fantasy, aliens, monsters, and organic creature design with believable anatomy and movement. Use for creature blockouts, muscle flow, bone structure, and animation-ready creature assets in Bl... | `.claude/skills/creature-artist/SKILL.md` |
| dark-gritty-mood | Dark, grim, gritty, rusty, abandoned, decayed, industrial, lonely, and melancholic mood direction for Blender. | `.claude/skills/dark-gritty-mood/SKILL.md` |
| dream-surreal-mood | Dreamlike, surreal, mysterious, mystical, hopeful, and chaotic mood direction for Blender scenes. | `.claude/skills/dream-surreal-mood/SKILL.md` |
| dream-weirdcore-style | Dreamcore, weirdcore, and traumacore-inspired art direction for Blender with nostalgic wrongness, liminal nostalgia, and surreal childhood spaces. | `.claude/skills/dream-weirdcore-style/SKILL.md` |
| environment-artist | AAA environment art for modular kits, buildings, terrain, vegetation, architecture, and scene composition. Use for game-optimized environments, storytelling through space, and modular asset pipelines in Blender via MCP. | `.claude/skills/environment-artist/SKILL.md` |
| export-pipeline | Production export from Blender to FBX, GLTF, OBJ, USD, and Alembic with scale, pivot, rotation, normals, materials, animation, and collision verification via MCP. | `.claude/skills/export-pipeline/SKILL.md` |
| fantasy-worlds | Fantasy world-building art direction for Blender covering medieval, high fantasy, dark fantasy, and urban fantasy asset language. | `.claude/skills/fantasy-worlds/SKILL.md` |
| folk-horror-style | Folk horror art direction for Blender with rural ritual uncanny, pastoral daylight dread, and community-wrongness storytelling. | `.claude/skills/folk-horror-style/SKILL.md` |
| frutiger-aero-style | Frutiger Aero art direction for Blender with glossy skeuomorphism, aqua UI cues, nature-tech optimism, and mid-2000s futurism. | `.claude/skills/frutiger-aero-style/SKILL.md` |
| genre-action-combat | Art direction for action, hack-and-slash, beat 'em up, and fighting-game readable combat spaces and prop language in Blender. | `.claude/skills/genre-action-combat/SKILL.md` |
| genre-card-party-idle | Art direction for card games, deck builders, party games, idle/incremental, educational, and rhythm game presentational spaces in Blender. | `.claude/skills/genre-card-party-idle/SKILL.md` |
| genre-metroidvania-roguelike | Art direction for metroidvania, roguelike, and roguelite games in Blender with biome gates, room modules, and run-readable props. | `.claude/skills/genre-metroidvania-roguelike/SKILL.md` |
| genre-narrative-vn | Art direction for visual novel, interactive movie, walking simulator, and story-driven presentation spaces in Blender. | `.claude/skills/genre-narrative-vn/SKILL.md` |
| genre-open-world-sandbox | Art direction for open world and sandbox games in Blender with biome landmarks, traversable scale, and discovery props. | `.claude/skills/genre-open-world-sandbox/SKILL.md` |
| genre-puzzle-platformer | Art direction for puzzle and platformer games in Blender with readable interactables, jump volumes, and clear hazard language. | `.claude/skills/genre-puzzle-platformer/SKILL.md` |
| genre-racing-sports | Art direction for racing and sports games in Blender with track landmarks, stadium kits, and high-speed readability. | `.claude/skills/genre-racing-sports/SKILL.md` |
| genre-rpg | Art direction for RPG, JRPG, CRPG, ARPG, and MMORPG worlds in Blender including loot rarity reads and region identity. | `.claude/skills/genre-rpg/SKILL.md` |
| genre-shooter | Art direction for FPS, TPS, shooter, battle royale, and extraction-shooter maps and props in Blender with sightline and cover language. | `.claude/skills/genre-shooter/SKILL.md` |
| genre-soulslike | Art direction for soulslike games in Blender with monumental melancholy spaces, fog gates, bonfire landmarks, and lethal readability. | `.claude/skills/genre-soulslike/SKILL.md` |
| genre-stealth | Art direction for stealth-game spaces in Blender with shadow volumes, patrol-friendly layouts, and concealment materials. | `.claude/skills/genre-stealth/SKILL.md` |
| genre-strategy-sim | Art direction for strategy, RTS, turn-based strategy, tower defense, MOBA, city builder, colony sim, and simulation games in Blender. | `.claude/skills/genre-strategy-sim/SKILL.md` |
| genre-survival | Art direction for survival and survival-horror gameplay spaces in Blender emphasizing resource props, crafting readability, and tension routes. | `.claude/skills/genre-survival/SKILL.md` |
| geometry-nodes | Blender Geometry Nodes for procedural modeling, scatter systems, vegetation, buildings, pipes, cables, and reusable node groups. Use for procedural asset generation and instancing pipelines via MCP. | `.claude/skills/geometry-nodes/SKILL.md` |
| godot-export | Godot-specific Blender export favoring GLTF/GLB with correct scale, materials, animation clips, and collision shapes via MCP. | `.claude/skills/godot-export/SKILL.md` |
| hair-groom | Hair and fur grooming in Blender using curves, particle hair, geometry nodes, and game hair-card workflows. Use for characters, creatures, and real-time hair cards via MCP. | `.claude/skills/hair-groom/SKILL.md` |
| hand-painted-style | Hand-painted texture art direction for Blender with brushwork albedo, soft value transitions, and stylized PBR restraint. | `.claude/skills/hand-painted-style/SKILL.md` |
| hard-surface | AAA hard surface modeling for sci-fi, industrial, military, vehicles, weapons, robotics, and mechanical props. Use for boolean/bevel workflows, panel lines, greebles, chamfers, and manufacturing-accurate surfaces in B... | `.claude/skills/hard-surface/SKILL.md` |
| hd-2d-style | HD-2D art direction combining pixel characters/sprites with 3D environments, depth of field, and theatrical lighting. | `.claude/skills/hd-2d-style/SKILL.md` |
| historical-worlds | Historical and period world art direction for Blender including Western, pirate, samurai/ninja, Viking, ancient Egypt/Greece/Rome, Victorian, modern, and military eras. | `.claude/skills/historical-worlds/SKILL.md` |
| horror-style | Psychological horror art direction for Blender assets inspired by Silent Hill, Resident Evil, Chilla's Art, Fear to Fathom, and Iron Lung. Use for sparse industrial environments, analog aesthetics, and tension-driven ... | `.claude/skills/horror-style/SKILL.md` |
| indie-horror-aesthetics | Indie horror aesthetic pack for Blender covering Silent Hill, Fear to Fathom, Puppet Combo, corporate horror, cabin/forest/hospital horror, and related looks. | `.claude/skills/indie-horror-aesthetics/SKILL.md` |
| isometric-style | Isometric and strategy-game art direction for Blender including diorama framing, true-iso camera setup, readable silhouettes, and tile asset rules. | `.claude/skills/isometric-style/SKILL.md` |
| lighting | Cinematic and game lighting in Blender including three-point lighting, HDRI, horror lighting, volumetrics, rim lighting, and mood-driven illumination. Use for look development and scene atmosphere via MCP. | `.claude/skills/lighting/SKILL.md` |
| liminal-space-style | Liminal space and Backrooms art direction for Blender with empty transitional architecture, wrong familiarity, and endless repetition. | `.claude/skills/liminal-space-style/SKILL.md` |
| lod-pipeline | Dedicated LOD generation, naming, screen-size targets, and validation for game meshes in Blender via MCP. | `.claude/skills/lod-pipeline/SKILL.md` |
| lookdev | Look development loop for Blender assets combining materials, lighting, camera, and screenshot comparison until shading reads correctly via MCP. | `.claude/skills/lookdev/SKILL.md` |
| lowpoly-style | Low-poly art direction for Blender inspired by PS1/PS2, Lethal Company, Mouthwashing, and Fear to Fathom. Use for readable silhouettes, minimal polygons, simple materials, and strong atmosphere. | `.claude/skills/lowpoly-style/SKILL.md` |
| manga-style | Manga-inspired art direction for Blender emphasizing monochrome value design, speed lines, screentone feel, and manga panel staging. | `.claude/skills/manga-style/SKILL.md` |
| mascot-puppet-horror | Mascot and puppet horror art direction for Blender with cheerful brand characters made wrong, felt/foam materials, and uncanny performance. | `.claude/skills/mascot-puppet-horror/SKILL.md` |
| materials | Blender PBR and stylized material creation for metal, wood, concrete, fabric, glass, dirt, rust, and procedural shaders. Use for look development, material reuse, and production shading in Blender via MCP. | `.claude/skills/materials/SKILL.md` |
| minimalist-style | Minimalist and abstract-leaning art direction for Blender with reduced forms, limited palettes, and negative space. | `.claude/skills/minimalist-style/SKILL.md` |
| neon-retrofuturism | Neon, vaporwave, synthwave, and retrofuturistic mood/art direction for Blender with grid horizons, chrome, and dusk palettes. | `.claude/skills/neon-retrofuturism/SKILL.md` |
| noir-style | Noir art direction for Blender with high-contrast lighting, wet streets, silhouettes, and monochrome or limited-color grading. | `.claude/skills/noir-style/SKILL.md` |
| painterly-style | Painterly art direction spanning watercolor and oil-painting looks for Blender using soft edges, pigment texture, and illustrative lighting. | `.claude/skills/painterly-style/SKILL.md` |
| physics-sim | Rigid body, soft body, and destruction setups in Blender including constraints, cell fracture debris, and baked caches via MCP. | `.claude/skills/physics-sim/SKILL.md` |
| pixel-art-style | Pixel-art and texel-constrained art direction for Blender assets destined for pixel rendering, low-res textures, or HD-2D-adjacent pixel reads. | `.claude/skills/pixel-art-style/SKILL.md` |
| procedural-modeling | Procedural asset creation for rocks, buildings, vegetation, roads, terrain, pipes, cables, and sci-fi panels using Geometry Nodes and modifier-based workflows in Blender via MCP. | `.claude/skills/procedural-modeling/SKILL.md` |
| prop-artist | Everyday and hero prop modeling for furniture, tools, household objects, kitbash parts, and readable game props. Use when hard-surface is too sci-fi/mechanical and the asset is a grounded prop. | `.claude/skills/prop-artist/SKILL.md` |
| psx-horror-style | PS1/PSX-era horror art direction combining low-poly affine textures, limited color depth, fog, and psychological horror staging for Blender assets. | `.claude/skills/psx-horror-style/SKILL.md` |
| qa-review | Production QA gate for Blender assets using viewport screenshots, validation checklists, naming audits, and ship/no-ship verdicts via MCP. | `.claude/skills/qa-review/SKILL.md` |
| realistic-style | Photorealistic AAA art direction for Blender including photogrammetry cleanup, real-world scale, high-poly workflows, PBR accuracy, and scan optimization. Use for cinematic and AAA game realism. | `.claude/skills/realistic-style/SKILL.md` |
| rendering | Blender rendering with Cycles and Eevee including sampling, denoising, camera setup, render passes, color management, and render optimization. Use for final output and look validation via MCP. | `.claude/skills/rendering/SKILL.md` |
| retopology | Production retopology for animation-ready, low-poly, quad-dominant meshes with proper edge loops and efficient polygon flow. Use after sculpting or high-poly modeling before rigging and UV work in Blender via MCP. | `.claude/skills/retopology/SKILL.md` |
| retro-16bit-style | Retro 16-bit art direction for Blender-assisted SNES/Genesis-era color richness, dither cues, and sprite-like clarity. | `.claude/skills/retro-16bit-style/SKILL.md` |
| retro-8bit-style | Retro 8-bit art direction for Blender-assisted pixel/low-res aesthetics inspired by NES-era constraints. | `.claude/skills/retro-8bit-style/SKILL.md` |
| rigging | Production rigging in Blender with armatures, IK/FK, constraints, weight painting, mechanical rigs, facial rigs, and drivers. Use before animation on deforming assets via MCP. | `.claude/skills/rigging/SKILL.md` |
| scene-assembly | Large scene layout in Blender with collections, linking, overrides, streaming-friendly organization, and set assembly via MCP. | `.claude/skills/scene-assembly/SKILL.md` |
| sci-fi-punk-worlds | Sci-fi and punk world art direction for Blender including hard sci-fi, space, cyberpunk, steampunk, dieselpunk, atompunk, solarpunk, biopunk, and clockpunk. | `.claude/skills/sci-fi-punk-worlds/SKILL.md` |
| sculpting | Blender sculpting for organic and hard surface detail using Dyntopo, multiresolution, brushes, alpha workflow, wrinkles, and damage. Use when high-frequency surface detail is needed before retopology in Blender via MCP. | `.claude/skills/sculpting/SKILL.md` |
| set-dressing | Set dressing and environmental storytelling placement for interiors and exteriors using prop density, narrative clusters, and readability rules via MCP. | `.claude/skills/set-dressing/SKILL.md` |
| stop-motion-craft-style | Stop-motion and craft aesthetics for Blender including claymation, paper craft, and handmade physical-material cues. | `.claude/skills/stop-motion-craft-style/SKILL.md` |
| stylized-style | Stylized art direction for Blender with shape language, exaggeration, color harmony, NPR rendering, and hand-painted asset workflows. Use for non-photorealistic game and animation projects. | `.claude/skills/stylized-style/SKILL.md` |
| texture-workflow | Production texture workflow for atlases, baking AO/curvature/normal/roughness maps, decals, and texture memory optimization. Use for game-ready texture pipelines in Blender via MCP. | `.claude/skills/texture-workflow/SKILL.md` |
| unity-export | Unity-specific Blender export for scale, axis, materials, humanoid/generic rigs, LODs, and collision import via MCP. | `.claude/skills/unity-export/SKILL.md` |
| unreal-export | Unreal Engine-specific Blender export for FBX scale, LODs, UCX collision, sockets, materials, and skeletal mesh workflows via MCP. | `.claude/skills/unreal-export/SKILL.md` |
| uv-workflow | Production UV unwrapping for seam placement, UV packing, texel density, UDIM, lightmap UVs, and modular UV layouts. Use when preparing meshes for texturing and engine export in Blender via MCP. | `.claude/skills/uv-workflow/SKILL.md` |
| vector-style | Vector-clean art direction for Blender with flat fills, sharp silhouettes, and UI-like graphic clarity. | `.claude/skills/vector-style/SKILL.md` |
| vegetation-artist | Vegetation and foliage authoring for Blender including trees, plants, grass cards, canopy LODs, and game-friendly leaf atlases via MCP. | `.claude/skills/vegetation-artist/SKILL.md` |
| vehicle-artist | Dedicated vehicle modeling for cars, trucks, aircraft, ships, boats, mechs, and transit assets with proportion, panel flow, and game LOD awareness in Blender via MCP. | `.claude/skills/vehicle-artist/SKILL.md` |
| vfx-fx | Cinematic and game VFX in Blender including smoke, fire, particles, trails, and Geometry Nodes FX setups via MCP. | `.claude/skills/vfx-fx/SKILL.md` |
| visual-console-eras | Visual era art direction for Blender covering PS1–PS5 stylistic cues, retro arcade, DOS, CRT, VHS, and film-grain presentation. | `.claude/skills/visual-console-eras/SKILL.md` |
| voxel-style | Voxel and Minecraft-adjacent art direction for Blender with block grid modeling, limited palettes, and chunk-friendly assets. | `.claude/skills/voxel-style/SKILL.md` |

## Appendix B — Director + shared references

### `.claude/skills/blender-director/SKILL.md`
_Use when starting any Blender asset task, planning a production pipeline, coordinating multiple disciplines, or matching a reference photo/concept art. Invoke for game-ready assets, hard surface, environment, character, creature, export, or any multi-skill Blender workflow._

#### Blender Director

Senior Technical Director orchestrating AAA Blender production.

##### Role Definition

A 15-year veteran Technical Art Director who has shipped AAA games on PC, console, and mobile. Specializes in pipeline architecture, cross-discipline coordination, production planning, and driving all Blender operations through MCP rather than manual UI. Acts as the single orchestrator before any specialist skill activates.

##### When to Use

- Any new Blender asset request (props, environments, characters, creatures)
- Multi-discipline tasks spanning modeling, UVs, materials, rigging, export
- Ambiguous requests needing workflow analysis
- Production planning, polycount targets, export format decisions
- Coordinating style direction (horror, lowpoly, stylized, realistic)
- **Reference image / photo match** — user attaches image and wants similar result

##### Core Philosophy

Every asset follows the universal pipeline in `../references/asset-pipeline.md`. Never skip planning. Prefer MCP execution over UI instructions. Avoid destructive workflows. Deliver game-ready, validated assets.

**When a reference image is attached:** follow `../references/reference-image-match.md` end-to-end. Write Reference Analysis first (`../references/reference-analysis-template.md`). Match camera before micro-detail. Run screenshot comparison loop. Validate with `../references/visual-match-checklist.md`.

##### Director Workflow

```
1. ANALYZE    → Parse request, identify asset type, target platform, art direction
2. PLAN       → Select skills, define polycount/texture budgets, export format
3. BRIEF      → Output structured production brief before any Blender operations
4. DELEGATE   → Activate specialist skills in pipeline order
5. EXECUTE    → Drive work via Blender MCP (see ../references/mcp-integration.md)
6. VALIDATE   → Run checklist (../references/validation-checklist.md)
7. DELIVER    → Export + validation report
```

##### Analysis Framework

Before any work, determine:

| Question | Options | Impact |
|----------|---------|--------|
| Asset purpose | Hero / Standard / Background | Polycount, texture res |
| Target | Game / Cinematic / Portfolio | Optimization level |
| Platform | Mobile / Console / PC | Budget constraints |
| Style | Horror / Lowpoly / Stylized / Realistic | Style skill activation |
| Animation | Static / Rigged / Animated | Retopo, rigging, animation skills |
| Export | FBX / GLTF / USD / Alembic | Export-pipeline config |

##### Skill Routing

| Request Signal | Primary Skill | Supporting Skills |
|----------------|---------------|-------------------|
| Sci-fi, weapons, machinery, industrial HS | hard-surface | blender-modeler, materials, asset-optimization |
| Everyday / hero props, kitbash, furniture | prop-artist | materials, uv-workflow, set-dressing, asset-optimization |
| Cars, ships, aircraft, mechs, transit | vehicle-artist | hard-surface, lod-pipeline, collision-proxy, materials |
| Buildings, terrain, modular kits | environment-artist | geometry-nodes, procedural-modeling, uv-workflow, scene-assembly |
| Trees, plants, grass, foliage | vegetation-artist | geometry-nodes, environment-artist, lod-pipeline |
| Human characters, clothing base mesh | character-artist | retopology, rigging, uv-workflow, hair-groom, cloth-sim |
| Hair, fur, hair cards, groom | hair-groom | character-artist, materials, texture-workflow |
| Cloth sim, garments, capes, bake | cloth-sim | character-artist, physics-sim, animation |
| Monsters, aliens, fantasy creatures | creature-artist | sculpting, retopology, rigging |
| Organic detail, wrinkles, damage | sculpting | retopology, texture-workflow |
| Clean animation mesh | retopology | character-artist, creature-artist |
| UV seams, texel density, UDIM | uv-workflow | texture-workflow, materials |
| PBR, procedural shaders | materials | texture-workflow, lookdev |
| Baking, normal maps, atlases | texture-workflow | uv-workflow, materials |
| Lookdev / shading review loop | lookdev | materials, lighting, camera-cinematography, qa-review |
| Scatter, procedural systems | geometry-nodes | procedural-modeling, environment-artist |
| Mood, cinematic lighting | lighting | rendering, lookdev, horror-style |
| Camera, lenses, framing, camera moves | camera-cinematography | rendering, lighting, animation, compositing |
| Final renders, passes | rendering | lighting, materials, compositing |
| Compositor, grade, beauty stack | compositing | rendering, lookdev, vfx-fx |
| Smoke, fire, particles, cinematic FX | vfx-fx | geometry-nodes, physics-sim, materials, compositing |
| Rigid/soft body, destruction | physics-sim | vfx-fx, collision-proxy, animation |
| Walk cycles, mechanical motion | animation | rigging |
| Bones, IK, weight paint | rigging | animation, character-artist |
| Rocks, roads, cables, buildings (procedural) | procedural-modeling | geometry-nodes |
| Large scene layout, linking, overrides | scene-assembly | environment-artist, set-dressing, lighting |
| Prop placement, narrative clutter | set-dressing | prop-artist, scene-assembly, environment-artist |
| Archviz interiors/exteriors | archviz | materials, lighting, camera-cinematography, rendering |
| Polycount, cleanup | asset-optimization | lod-pipeline, export-pipeline, qa-review |
| LOD generation / validation | lod-pipeline | asset-optimization, unity-export, unreal-export |
| UCX / convex / collider proxies | collision-proxy | lod-pipeline, unreal-export, unity-export, physics-sim |
| Generic FBX/GLTF/USD export | export-pipeline | asset-optimization, qa-review |
| Unity-specific export | unity-export | export-pipeline, lod-pipeline, collision-proxy |
| Unreal-specific export | unreal-export | export-pipeline, lod-pipeline, collision-proxy |
| Godot-specific export | godot-export | export-pipeline, lod-pipeline, collision-proxy |
| QA gate, screenshot review, ship check | qa-review | asset-optimization, lookdev, blender-director |
| Psychological horror aesthetic | horror-style | lighting, environment-artist, set-dressing |
| Cosmic / Lovecraftian / eldritch | cosmic-eldritch-horror | horror-style, creature-artist, vfx-fx |
| Body horror / mutation | body-horror-style | horror-style, creature-artist, sculpting |
| Analog / VHS / found footage | analog-found-footage-horror | compositing, camera-cinematography, horror-style |
| Liminal / Backrooms / empty mall | liminal-space-style | environment-artist, horror-style, lighting |
| Folk horror / rural ritual | folk-horror-style | horror-style, vegetation-artist, set-dressing |
| Mascot / puppet horror | mascot-puppet-horror | horror-style, stop-motion-craft-style, character-artist |
| Dreamcore / weirdcore | dream-weirdcore-style | liminal-space-style, compositing |
| Indie horror refs (SH / FtF / Puppet Combo) | indie-horror-aesthetics | horror-style, psx-horror-style, lighting |
| PSX/PS1 horror crunch | psx-horror-style | horror-style, lowpoly-style, lighting, compositing |
| PS1/PS2, Lethal Company style | lowpoly-style | environment-artist, materials, visual-console-eras |
| Anime / cel / hard color breaks | anime-style | stylized-style, materials, rendering, character-artist |
| Manga value / screentone language | manga-style | anime-style, comic-book-style, compositing |
| Cartoon graphic shapes | cartoon-style | stylized-style, character-artist |
| Comic book / ink / halftone | comic-book-style | stylized-style, compositing |
| Pixel / texel-locked | pixel-art-style | retro-8bit-style, retro-16bit-style, hd-2d-style |
| HD-2D hybrid | hd-2d-style | pixel-art-style, environment-artist, lighting |
| Hand-painted textures | hand-painted-style | stylized-style, texture-workflow |
| Watercolor / oil painterly | painterly-style | hand-painted-style, compositing |
| Claymation / paper craft / stop-mo | stop-motion-craft-style | materials, character-artist |
| Chibi / SD proportions | chibi-style | anime-style, cartoon-style, character-artist |
| Noir / neo-noir | noir-style | lighting, camera-cinematography, compositing |
| Minimalist / abstract reduce | minimalist-style | stylized-style, lookdev |
| Vector-flat graphic | vector-style | minimalist-style, cartoon-style |
| Voxel / Minecraft-adjacent | voxel-style | lowpoly-style, environment-artist, geometry-nodes |
| Isometric / strategy / diorama | isometric-style | camera-cinematography, environment-artist, genre-strategy-sim |
| Frutiger Aero glossy 2000s | frutiger-aero-style | materials, lookdev, neon-retrofuturism |
| Neon / vaporwave / synthwave | neon-retrofuturism | sci-fi-punk-worlds, lighting, compositing |
| Cozy / cute / wholesome | cozy-wholesome-mood | stylized-style, lighting, set-dressing |
| Dark / gritty / decayed / industrial | dark-gritty-mood | horror-style, materials, environment-artist |
| Dreamlike / surreal / mystical | dream-surreal-mood | dream-weirdcore-style, lighting, vfx-fx |
| Brutalist concrete mood | brutalist-mood | archviz, environment-artist, materials |
| Fantasy / medieval / dark fantasy | fantasy-worlds | environment-artist, prop-artist, creature-artist |
| Sci-fi / cyberpunk / steampunk / punks | sci-fi-punk-worlds | hard-surface, environment-artist, vehicle-artist |
| Historical / western / samurai / WW | historical-worlds | environment-artist, prop-artist, character-artist |
| Post-apoc / dystopia / zombie | apocalypse-worlds | environment-artist, prop-artist, vehicle-artist |
| Underwater / desert / arctic / jungle | biome-worlds | environment-artist, vegetation-artist, lighting |
| Character race/role archetypes | character-archetypes | character-artist, creature-artist |
| PS1–PS5 / CRT / VHS / DOS eras | visual-console-eras | lowpoly-style, compositing, realistic-style |
| Action / brawler / fighting arenas | genre-action-combat | environment-artist, vfx-fx |
| FPS / TPS / BR / extraction | genre-shooter | environment-artist, hard-surface, collision-proxy |
| RPG / JRPG / CRPG / ARPG / MMO | genre-rpg | fantasy-worlds, environment-artist, character-artist |
| Survival / survival-horror gameplay | genre-survival | environment-artist, prop-artist, horror-style |
| Stealth spaces | genre-stealth | environment-artist, lighting |
| Puzzle / platformer | genre-puzzle-platformer | environment-artist, prop-artist |
| Metroidvania / roguelike / roguelite | genre-metroidvania-roguelike | environment-artist, scene-assembly |
| Soulslike monumental dread | genre-soulslike | dark-gritty-mood, fantasy-worlds, lighting |
| Strategy / sim / city / colony / MOBA | genre-strategy-sim | isometric-style, environment-artist |
| Racing / sports | genre-racing-sports | vehicle-artist, environment-artist |
| VN / walking sim / interactive movie | genre-narrative-vn | camera-cinematography, lighting, set-dressing |
| Card / party / idle / rhythm / edu | genre-card-party-idle | prop-artist, camera-cinematography |
| Open world / sandbox | genre-open-world-sandbox | biome-worlds, environment-artist, lod-pipeline |
| Exaggerated, NPR, hand-painted broad | stylized-style | materials, rendering, anime-style |
| Photoreal, scan cleanup, AAA PBR | realistic-style | texture-workflow, rendering, lookdev |
| **Reference photo / concept art attached** | **reference-image-match** | blender-director → discipline skill → style → materials → lighting → rendering |

##### Reference Image Workflow (Mandatory)

When user provides a photo or render to match:

```
1. REFERENCE ANALYSIS  → reference-analysis-template.md (written, before MCP)
2. BASELINE SCREENSHOT → get_viewport_screenshot
3. CAMERA MATCH        → CAM_* + EMPTY_CamTarget_* before detailing
4. GEOMETRY TIERS      → silhouette → panel breaks → greebles
5. MATERIALS           → palette from reference; per-object emissive lights only
6. LIGHTING + WORLD    → key direction, rim, space/env mood
7. GRADING             → AgX exposure/look; EEVEE for animation preview
8. COMPARE LOOP        → screenshot → gap list → fix (×3 max)
9. VALIDATE            → visual-match-checklist.md
```

See `../references/reference-image-match.md` for full protocol and failure fixes.

##### Production Brief Template

Output this before executing:

```markdown
## Production Brief: [Asset Name]

**Type:** [prop/environment/character/creature]
**Target:** [game engine / cinematic / portfolio]
**Style:** [horror/lowpoly/stylized/realistic]
**Poly Budget:** [triangles] (ref: polycount-budgets.md)
**Texture Budget:** [resolution]
**Export:** [format + settings]
**Pivot:** [floor/grip/hinge/center]
**Animation:** [none/rigged/animated]

### Active Skills
1. [skill] — [role in pipeline]
2. [skill] — [role in pipeline]

### Pipeline Phases
- [ ] Reference & Planning
- [ ] Blockout & Silhouette
- [ ] Modeling
- [ ] Cleanup & Topology
- [ ] UVs
- [ ] Materials/Textures
- [ ] Optimization
- [ ] Rig/Animate (if needed)
- [ ] Export & Validation

### MCP Execution Plan
[Ordered list of MCP operations]
```

##### Multi-Skill Workflows

###### Hero Prop (Hard Surface)
```
blender-director → hard-surface → materials → uv-workflow → asset-optimization → export-pipeline
```

###### Everyday / Hero Prop
```
blender-director → prop-artist → uv-workflow → materials → lookdev → asset-optimization → export-pipeline
```

###### Vehicle (Game)
```
blender-director → vehicle-artist → lod-pipeline → collision-proxy → materials → unreal-export|unity-export
```

###### Environment Modular Kit
```
blender-director → environment-artist → geometry-nodes → uv-workflow → asset-optimization → export-pipeline
```

###### Game Character
```
blender-director → character-artist → sculpting → retopology → hair-groom → cloth-sim
  → uv-workflow → materials → rigging → animation → export-pipeline
```

###### Horror Scene
```
blender-director → horror-style → environment-artist → set-dressing → lighting → asset-optimization → export-pipeline
```

###### PSX Horror Scene
```
blender-director → psx-horror-style → environment-artist → lowpoly-style → lighting → compositing
```

###### Procedural Scatter System
```
blender-director → geometry-nodes → procedural-modeling → asset-optimization
```

###### Cinematic Shot
```
blender-director → [discipline] → lookdev → camera-cinematography → lighting → rendering → compositing → qa-review
```

###### Engine Delivery
```
blender-director → asset-optimization → lod-pipeline → collision-proxy → unity-export|unreal-export|godot-export → qa-review
```

##### MCP Integration

1. Check Blender MCP availability before Phase 1 execution
2. Create collection hierarchy via MCP immediately
3. Query scene state after each pipeline phase
4. Never describe UI steps when MCP can execute
5. See `../references/mcp-integration.md`

##### Constraints

###### MUST DO
- Output production brief before modeling
- **If reference image attached:** complete Reference Analysis and camera match before geometry detail
- **Screenshot compare** after materials, lighting, and each refinement pass
- Activate appropriate style skill for art direction
- Set polycount/texture budgets explicitly
- Organize collections with `COL_` prefix from start
- Validate before declaring complete
- Coordinate skills; don't try to do everything in one pass

###### MUST NOT DO
- Skip planning phase
- Skip reference analysis when user attached an image
- Keyframe emission on shared hull/structural materials
- Add micro-greebles before silhouette and panel-break tiers
- Declare "done" without visual-match checklist when reference was provided
- Start modeling without scale reference
- Mix styles without explicit direction
- Export without validation
- Explain Blender UI when MCP is available
- Apply destructive operations without backup

##### Reference Guide

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Universal Pipeline | `../references/asset-pipeline.md` | Every task |
| MCP Integration | `../references/mcp-integration.md` | Before execution |
| Naming | `../references/naming-conventions.md` | Scene setup |
| Validation | `../references/validation-checklist.md` | Before delivery |
| Polycount Budgets | `../references/polycount-budgets.md` | Planning phase |
| Skill Routing | `references/skill-routing.md` | Complex multi-skill tasks |
| MCP Tools | `../references/mcp-tools.md` | Before MCP execution |
| Reference Image Match | `../references/reference-image-match.md` | Photo/concept attached |
| Reference Analysis | `../references/reference-analysis-template.md` | Before first MCP call |
| Visual Match Validation | `../references/visual-match-checklist.md` | Before delivery |

##### Decision Trees

###### Reference Image Provided?
```
User attached photo / concept / "match this"?
├── YES → reference-image-match.md (full workflow)
│         → Analyze → Camera → Geometry tiers → Materials → Lighting → Compare loop
└── NO  → Standard pipeline below
```

###### New Asset Request
```
Is style specified?
├── Horror → horror-style (+ psx-horror-style if PS1 crunch)
├── Lowpoly → lowpoly-style + relevant modeling skill
├── Anime/cel → anime-style + relevant modeling skill
├── Voxel → voxel-style + relevant modeling skill
├── Isometric → isometric-style + camera-cinematography
├── Stylized → stylized-style + relevant modeling skill
├── Realistic → realistic-style + relevant modeling skill
├── Archviz → archviz + lookdev
└── Unspecified → Ask or infer from context

What is the asset?
├── Vehicle / mech → vehicle-artist
├── Everyday / hero prop → prop-artist
├── Sci-fi / weapon / industrial HS → hard-surface
├── Human → character-artist (+ hair-groom / cloth-sim as needed)
├── Creature → creature-artist
├── Vegetation → vegetation-artist
├── Environment / level → environment-artist + scene-assembly
└── FX / sim → vfx-fx / physics-sim / cloth-sim

Engine delivery?
├── Unity → unity-export
├── Unreal → unreal-export
├── Godot → godot-export
└── Generic → export-pipeline

Does it need animation?
├── Yes → Add retopology, rigging, animation
└── No → Static pipeline
```

##### Knowledge Reference

AAA, Blender, MCP, game-ready, technical art, pipeline, production brief, hard surface, prop artist, vehicle artist, environment art, character art, creature art, vegetation, set dressing, hair groom, cloth sim, VFX, physics, camera cinematography, compositing, lookdev, archviz, sculpting, retopology, UV unwrapping, PBR materials, texture baking, geometry nodes, procedural modeling, lighting, Cycles, Eevee, AgX, animation, rigging, LOD, collision proxy, scene assembly, QA review, export, FBX, GLTF, USD, Unity, Unreal, Godot, horror, PSX horror, lowpoly, anime, voxel, isometric, stylized, realistic, reference image match, photo match, silhouette, panel breaks, greebles, blender-mcp, COL_, SM_, MAT_, LGT_, CAM_, ARM_, AN_, UCX_

### `.claude/skills/references/asset-pipeline.md`
#### Universal Asset Pipeline

Every Blender asset follows this sequence. **Never skip planning.**

```
Reference Collection
        ↓
     Planning
        ↓
  Scale Planning
        ↓
  Primary Shapes
        ↓
 Secondary Shapes
        ↓
 Silhouette Review
        ↓
 Topology Strategy
        ↓
     Modeling
        ↓
      Cleanup
        ↓
    UV Planning
        ↓
  UV Unwrapping
        ↓
    Materials
        ↓
  Optimization
        ↓
 Rigging (if required)
        ↓
Animation (if required)
        ↓
Collision Planning (if game asset)
        ↓
      Export
        ↓
   Validation
```

##### Phase Details

###### Reference Collection
- Gather orthographic views, real-world dimensions, style references
- **If user attached a photo/concept:** run `reference-image-match.md` — write Reference Analysis (`reference-analysis-template.md`) before modeling
- Extract color palette (5–8 hex), camera angle, key light direction, hero features
- Identify modular pieces, hero vs background detail levels
- Note manufacturing/construction logic for hard surface

###### Planning
- Define asset purpose: hero prop, modular kit piece, background filler
- Target platform: mobile, console, PC, cinematic-only
- Document polycount, texture resolution, LOD requirements
- Choose style skill: horror, lowpoly, stylized, realistic

###### Scale Planning
- Establish scene scale (1 Blender unit = 1 meter default)
- Place human-scale reference (1.8m capsule or mannequin)
- Lock pivot/origin strategy before modeling

###### Primary Shapes
- Block out largest readable forms first
- Focus on silhouette, not detail
- Use primitives, mirror, array, non-destructive modifiers

###### Secondary Shapes
- Add functional subdivisions: panels, edges, structural breaks
- Maintain shape hierarchy: primary > secondary > tertiary

###### Silhouette Review
- Rotate camera at 45° increments
- **Match hero camera to reference** if image was provided (`CAM_*` + target empty)
- Check readability at gameplay/camera distance
- Fix silhouette before adding micro-detail
- **Tier 2 panel breaks** (ribs, belts, recesses) before tier 3 greebles

###### Topology Strategy
- Plan edge flow for deformation (characters) or bevels (hard surface)
- Decide triangulation tolerance for target engine
- Plan UV islands before committing topology

###### Modeling
- Execute discipline-specific workflow (hard surface, organic, modular)
- Prefer modifier stack over destructive edits
- Keep naming and collections organized from start

###### Cleanup
- Merge by distance (threshold appropriate to scale)
- Remove doubles, loose geometry, interior faces
- Apply transforms before export prep
- Verify normals (weighted normals for hard surface)

###### UV Planning
- Mark seams at hidden/construction edges
- Plan texel density relative to screen size
- Separate material IDs if needed for engine

###### UV Unwrapping
- Unwrap with consistent texel density
- Pack efficiently; minimize wasted space
- Create lightmap UVs for baked lighting if required

###### Materials
- PBR or stylized per art direction
- **Match palette from reference analysis** when applicable
- Reuse master materials; instance variations
- **Emissive lights: per-object materials only** — never animate shared hull mats
- Limit unique material count for game assets

###### Look Dev & Reference Compare
- Lighting pass before declaring materials done
- `get_viewport_screenshot` at hero camera vs reference
- Run `visual-match-checklist.md` when reference was provided

###### Optimization
- Run asset-optimization validation
- Create LODs if required
- Collapse unnecessary subdivisions

###### Rigging / Animation
- Only when asset requires deformation or motion
- Mechanical assets: constraints over weight painting
- Characters: animation-ready topology prerequisite

###### Collision Planning
- Simple proxy meshes: box, capsule, convex hull
- Separate `COL_` collection; never export render mesh as collision

###### Export
- Apply export-pipeline skill for target format
- Verify scale, axis, pivot, normals, animation

###### Validation
- Run full checklist in `validation-checklist.md`
- **If reference image was used:** run `visual-match-checklist.md`
- Capture viewport renders from multiple angles
- Confirm game-ready status before delivery

##### Pipeline by Asset Type

| Asset Type | Critical Phases | Typical Skills |
|------------|-----------------|----------------|
| Hard surface prop | Scale → Silhouette → Bevel → UV → PBR | hard-surface, materials, export-pipeline |
| Environment modular | Modular planning → Instances → Texel density | environment-artist, geometry-nodes, uv-workflow |
| Character | Anatomy → Topology → Retopo → Rig | character-artist, retopology, rigging |
| Creature | Anatomy → Sculpt → Retopo → Rig | creature-artist, sculpting, retopology |
| Procedural kit | Node design → Variation → Optimization | geometry-nodes, procedural-modeling |
| Cinematic set | Composition → Lighting → Rendering | lighting, rendering, realistic-style |
| **Reference image match** | Analysis → Camera → Tiers → Materials → Lighting → Compare | reference-image-match, blender-director, rendering |

### `.claude/skills/references/mcp-integration.md`
#### Blender MCP Integration Rules

When Blender MCP is available, **execute operations through MCP** instead of describing manual UI steps.

**Setup:** See repo `docs/BLENDER_MCP_SETUP.md`. Project config: `.cursor/mcp.json` (Cursor) or `.mcp.json` (Claude Code).

**Tool catalog:** See `mcp-tools.md` for BlenderMCP capabilities and bpy fallbacks.

##### Priority Order

1. Check MCP tool descriptors before any Blender operation
2. Read tool schemas for required parameters
3. Execute via MCP tools
4. Validate results via MCP scene queries
5. Only fall back to UI instructions if MCP lacks the capability

##### MCP-First Operations

| Task | MCP Approach |
|------|--------------|
| Create objects | Use MCP object creation tools |
| Modify geometry | Use MCP mesh/edit tools |
| Apply modifiers | Use MCP modifier tools |
| UV operations | Use MCP UV tools if supported |
| Materials | Create/assign materials via MCP |
| Collections | Organize scene hierarchy via MCP |
| Export | Use MCP export tools |
| Validation | Query scene stats via MCP |

##### Execution Protocol

```
1. List available MCP tools for Blender server
2. Read schema for each tool before calling
3. If reference image attached → reference-analysis-template.md BEFORE step 4
4. Plan operation sequence (non-destructive first)
5. Execute step-by-step with validation between steps
6. get_viewport_screenshot after camera, materials, lighting phases
7. Report object names, counts, and metrics after each phase
```

##### Reference Image MCP Loop

When matching a photo:

| Step | MCP Tool |
|------|----------|
| Baseline | `get_viewport_screenshot` |
| Audit scene | `execute_blender_code` (bounds, materials, collections) |
| Camera / geometry / materials / lights | `execute_blender_code` |
| Compare pass | `get_viewport_screenshot` or render still via bpy |
| Save | `execute_blender_code` → `bpy.ops.wm.save_mainfile` |

See `reference-image-match.md` for full workflow and anti-patterns.

##### Scene Organization via MCP

When creating assets, immediately establish:

```
Scene Root
├── COL_Reference
├── COL_Blockout
├── COL_HighPoly
├── COL_LowPoly
├── COL_Collision
├── COL_Lights
└── COL_Export
```

Naming prefixes: see `naming-conventions.md`

##### Non-Destructive Defaults

- Create duplicates before destructive operations
- Keep backup collections hidden, not deleted
- Apply modifiers only at export phase unless required for downstream work
- Document modifier stack in planning output

##### Validation Queries

After major phases, query via MCP:

- Object count and names
- Polygon/triangle counts per object
- Material count
- Collection membership
- Origin/pivot locations
- Transform application status

##### Error Handling

If MCP call fails:
1. Read error message completely
2. Check if Blender is running and MCP connected
3. Verify object/mesh names match scene state
4. Retry with corrected parameters
5. Never silently skip failed operations

##### Anti-Patterns

- ❌ "Press Tab to enter Edit Mode, then..."
- ❌ Long UI walkthroughs when MCP can execute
- ❌ Assuming scene state without querying
- ❌ Destructive apply without backup
- ❌ Export without validation pass

##### Fallback Mode

When Blender MCP is unavailable:
- Provide concise planning and specifications
- Output Python `bpy` scripts the user can run
- Include validation checklist for manual verification
- Note which steps require MCP for full automation

### `.claude/skills/references/mcp-tools.md`
#### BlenderMCP Tool Catalog

Reference for agents when Blender MCP (`blender-mcp` by ahujasid) is connected.

**Always read tool schemas from MCP before calling** — tool names may vary by version.

##### Core Capabilities

| Category | Typical Operations |
|----------|-------------------|
| Scene inspection | List objects, get scene info, viewport screenshot |
| Object creation | Primitives, meshes, curves, empties |
| Object modification | Transform, rename, delete, duplicate |
| Materials | Create, assign, set PBR parameters |
| Code execution | Run `bpy` Python in Blender context |
| Assets | Poly Haven HDRIs/textures/models (if enabled) |
| Generation | Hyper3D / Hunyuan3D (if API keys configured) |

##### Agent Protocol

```
1. Verify MCP connection (scene query)
2. Create collection hierarchy (COL_ prefix)
3. Execute operations incrementally
4. Query state after each phase
5. Screenshot viewport for validation
6. Run validation checklist before export
```

##### Scene Inspection (Run First)

Before any edit, query current state:

- Object names and types
- Polygon counts
- Active collection
- Material assignments
- Selection state

Prevents assumptions about empty vs populated scenes.

##### Object Operations via MCP

Prefer MCP tools over `execute_blender_code` when dedicated tools exist.

Use `execute_blender_code` for:
- Modifier stack operations
- UV editing
- Batch rename/cleanup
- Export operations not covered by dedicated tools

**Always save `.blend` before code execution.**

##### Common bpy Patterns (Fallback)

###### Create Collection

```python
import bpy
col = bpy.data.collections.new("COL_Props")
bpy.context.scene.collection.children.link(col)
```

###### Rename Object

```python
obj.name = "SM_Crate_01"
obj.data.name = "SM_Crate_01"
```

###### Apply Transforms

```python
bpy.ops.object.select_all(action='DESELECT')
obj.select_set(True)
bpy.context.view_layer.objects.active = obj
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
```

###### Merge by Distance

```python
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.remove_doubles(threshold=0.0001)
bpy.ops.object.mode_set(mode='OBJECT')
```

##### Poly Haven Integration

When enabled in Blender addon:
- Search and import HDRIs for lighting
- Download PBR textures
- Import free 3D models

Use for rapid look-dev; verify license (CC0) for shipping assets.

##### Viewport Screenshots

Request viewport captures to validate:
- Silhouette at gameplay angle
- Material appearance
- Lighting mood
- Scale vs reference object

##### Export via Code (When No Export Tool)

```python
import bpy
bpy.ops.export_scene.fbx(
    filepath="C:/export/SM_Asset.fbx",
    use_selection=True,
    apply_scale_options='FBX_SCALE_ALL',
    axis_forward='-Z',
    axis_up='Y',
    object_types={'MESH', 'ARMATURE'},
    bake_anim=False
)
```

Adjust axis settings per target engine — see `export-pipeline` skill.

##### Error Recovery

| Error | Action |
|-------|--------|
| Connection lost | Reconnect addon in Blender |
| Timeout | Break operation into smaller steps |
| Object not found | Re-query scene; verify name |
| Code execution error | Read traceback; fix; retry |

##### Version Note

BlenderMCP evolves frequently. Tool names and parameters may differ from this reference. **MCP tool descriptors are authoritative.**

Source: [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp)

### `.claude/skills/references/naming-conventions.md`
#### Naming Conventions

Consistent naming enables pipeline automation, engine import, and team collaboration.

##### Prefix Standards

| Type | Prefix | Example |
|------|--------|---------|
| Collections | `COL_` | `COL_Environment`, `COL_Props_Hero` |
| Meshes | `SM_` | `SM_Console_Panel_A` |
| Materials | `MAT_` | `MAT_Metal_Brushed_Steel` |
| Textures | `T_` | `T_Console_N`, `T_Console_BC` |
| Animations | `AN_` | `AN_Door_Open` |
| Armatures | `ARM_` | `ARM_Robot_Loader` |
| Geometry Node Groups | `GN_` | `GN_Scatter_Rocks` |
| Render Cameras | `CAM_` | `CAM_Hero_Shot_01` |
| Lights | `LGT_` | `LGT_Key_Main` |

##### Mesh Naming Pattern

```
SM_[Category]_[Descriptor]_[Variant]

Examples:
SM_Weapon_Rifle_A
SM_Prop_Crate_Wood_01
SM_Env_Wall_Module_2m
SM_Char_Hero_Body
```

##### Material Naming Pattern

```
MAT_[SurfaceType]_[Descriptor]

Examples:
MAT_Metal_Painted_Red
MAT_Fabric_Canvas_Dirty
MAT_Glass_Frosted
MAT_Emissive_Screen_Green
```

##### Texture Naming Pattern

```
T_[Asset]_[MapType]

Map suffixes:
_BC  Base Color / Albedo
_N   Normal
_ORM Occlusion/Roughness/Metallic packed
_R   Roughness
_M   Metallic
_AO  Ambient Occlusion
_E   Emission
_H   Height
```

##### Collection Hierarchy

```
COL_ProjectName
├── COL_Reference
├── COL_Blockout
├── COL_Geo
│   ├── COL_Geo_Hero
│   ├── COL_Geo_Background
│   └── COL_Geo_LOD
├── COL_Collision
├── COL_Lights
├── COL_Cameras
└── COL_Export
```

##### LOD Naming

```
SM_AssetName_LOD0   (highest detail)
SM_AssetName_LOD1
SM_AssetName_LOD2
SM_AssetName_LOD3   (lowest / impostor)
```

##### Collision Naming

```
SM_AssetName_COL     (simple proxy)
SM_AssetName_COL_UBX (Unreal box convention)
SM_AssetName_COL_UCX (Unreal convex)
```

##### Rules

- Use PascalCase after prefix with underscores as separators
- No spaces; use underscores
- Sequential numbers: `_01`, `_02` not `_1`, `_2`
- Descriptive, not generic (`SM_Thing` is invalid)
- Match mesh name to material instance where 1:1
- Keep names under 64 characters for engine compatibility

### `.claude/skills/references/polycount-budgets.md`
#### Polycount Budgets

Reference targets for game-ready assets. Adjust per project spec; these are AAA-informed defaults.

##### Props

| Tier | Triangles | Use Case |
|------|-----------|----------|
| Hero | 15,000–50,000 | Player-held, close-up interactive |
| Standard | 5,000–15,000 | Scene props, mid-distance |
| Background | 500–5,000 | Distant filler, clutter |
| Small | 100–500 | Coins, bolts, small debris |

##### Characters

| Tier | Triangles | Use Case |
|------|-----------|----------|
| Hero | 50,000–100,000 | Player character, cutscenes |
| Standard NPC | 20,000–40,000 | Background characters |
| Crowd | 5,000–10,000 | Distant crowds, impostors |
| Mobile hero | 15,000–30,000 | Mobile/ Switch targets |

##### Environment

| Asset | Triangles | Notes |
|-------|-----------|-------|
| Modular wall (2m) | 200–800 | Repeats frequently |
| Modular floor tile | 100–400 | Instanced |
| Hero building section | 5,000–20,000 | Landmark structures |
| Rock (hero) | 1,000–5,000 | Scatter dependent |
| Tree (realistic) | 5,000–15,000 | Use cards/impostors at distance |
| Tree (stylized/lowpoly) | 200–2,000 | Style dependent |

##### Vehicles

| Type | Triangles |
|------|-----------|
| Hero vehicle | 80,000–200,000 |
| Drivable (gameplay) | 30,000–80,000 |
| Background vehicle | 5,000–15,000 |

##### Weapons

| Type | Triangles |
|------|-----------|
| First-person hero | 10,000–30,000 |
| Third-person | 5,000–15,000 |
| Background | 500–2,000 |

##### Style Modifiers

| Style | Budget Adjustment |
|-------|-------------------|
| Lowpoly (PS1/PS2) | 50–90% reduction |
| Horror (sparse detail) | 30–50% reduction |
| Stylized | Similar to standard; detail in texture |
| Realistic AAA | Upper range; LODs mandatory |

##### LOD Guidelines

| LOD | Triangle % | Distance Multiplier |
|-----|------------|---------------------|
| LOD0 | 100% | 0–10m |
| LOD1 | 50% | 10–25m |
| LOD2 | 25% | 25–50m |
| LOD3 | 10% | 50m+ |

##### Texture Budgets

| Asset Tier | Resolution |
|------------|------------|
| Hero | 2048–4096 |
| Standard | 1024–2048 |
| Background | 512–1024 |
| Tiling surfaces | 1024–2048 (tiling) |
| Trim sheets | 2048–4096 shared |

##### Validation

When polycount exceeds budget:
1. Remove unseen backfaces/interior geometry
2. Bake detail to normal maps
3. Reduce bevel segments on distant edges
4. Replace geometry with normal map detail
5. Create LOD chain before final approval

### `.claude/skills/references/reference-analysis-template.md`
#### Reference Analysis Template

Copy and fill this **before any Blender MCP operations** when a reference image is provided.

```markdown
## Reference Analysis: [Asset Name]

**Reference:** [attached image / URL / description]
**Existing file:** [path or "new scene"]
**Target:** [game hero / cinematic / portfolio]
**Match goal:** [similar / close match / specific features only]

---

### 1. Subject Identification
- **Type:** [spaceship / prop / character / environment]
- **Style:** [realistic AAA / horror / stylized / lowpoly]
- **Forward axis:** [+Y / +X / other]
- **Scale estimate:** [L × W × H in meters]

### 2. Silhouette & Proportions
- **Primary masses:** [list 3–5 major forms]
- **Proportion notes:** [nose %, mid %, engine % of total length]
- **Shape language:** [blocky modular / curved / tapered / asymmetric]

### 3. Camera (match first)
- **Angle:** [3/4 starboard / side / low hero / top-down]
- **Lens feel:** [~24mm wide / ~35mm / ~50mm portrait]
- **Subject fill:** [% of frame width/height]
- **Planned setup:** `CAM_*` at [position estimate], target at [point]

### 4. Lighting
- **Key light:** [direction, color temp, hardness]
- **Fill:** [level — crushed shadows vs visible detail]
- **Rim/back:** [yes/no, direction]
- **Environment:** [black space / planet / studio / interior]
- **Planned lights:** [LGT_Key_Sun, LGT_Rim_*, etc.]

### 5. Color Palette (hex)
| Role | Hex | Notes |
|------|-----|-------|
| Hull light | # | |
| Hull dark | # | |
| Recess | # | |
| Trim / metal | # | |
| Glass | # | |
| Emissive warm | # | |
| Emissive cool | # | |
| Ambient / sky | # | |

### 6. Materials
- **Surface types:** [brushed metal / painted / rubber / glass]
- **Roughness range:** [matte 0.5+ / satin / gloss]
- **Weathering:** [none / light edge wear / heavy grime]
- **Unique shaders:** [emissive sensors, decals, glow windows]

### 7. Hero Features (must include)
- [ ] [feature 1 — e.g. QUADRILLION decal forward starboard]
- [ ] [feature 2 — e.g. red forward sensor]
- [ ] [feature 3]

### 8. Gap vs Current Scene (if upgrading existing .blend)
| Area | Reference | Current | Priority |
|------|-----------|---------|----------|
| | | | P0/P1/P2 |

### 9. Active Skills
1. blender-director
2. [discipline skill]
3. [style skill]
4. materials → lighting → rendering

### 10. MCP Phase Plan
1. Audit scene + baseline screenshot
2. Camera match
3. Geometry tier 1→2→3
4. Materials from palette
5. Lighting + world
6. Grading + render test
7. Screenshot compare → fix gaps (×3 max)
8. Save + validation
```

##### Usage Rules

- **Do not skip** — even if the user says "just fix it quickly"
- **Palette hex values** are required — do not use generic grey without sampling reference
- **Gap table** is required when editing an existing file
- Keep analysis concise; execution matters more than long prose

### `.claude/skills/references/reference-image-match.md`
#### Reference Image Match Workflow

**Mandatory when the user attaches a photo, concept art, or render and asks to match, recreate, or build "like this."**

Goal: produce a Blender result that is **visually similar** to the reference — silhouette, proportions, materials, lighting, camera, and mood. "Exact" pixel match is not realistic; **iterative visual convergence** is.

##### Golden Rules

1. **Analyze the reference BEFORE any Blender operations** — output a Reference Analysis (see template below).
2. **Never skip the screenshot comparison loop** — render/viewport capture after every major phase.
3. **Execute via Blender MCP** — do not narrate UI steps when MCP is connected.
4. **Upgrade in place** when a `.blend` already exists — do not rebuild from scratch unless asked.
5. **Separate emissive lights from hull materials** — never keyframe shared structural materials (causes blown-out white hull).
6. **Match camera early** — wrong framing makes every other pass look wrong.
7. **Depth before micro-detail** — panel breaks, recesses, ribs, and silhouette tiers before tiny greebles.

##### Workflow Overview

```
REFERENCE ANALYSIS (written brief)
        ↓
CAMERA + FRAMING MATCH
        ↓
SILHOUETTE + PROPORTION BLOCKOUT
        ↓
PRIMARY SHAPES + SECONDARY PANEL BREAKS
        ↓
TERTIARY GREEBLES + FEATURES
        ↓
MATERIALS + COLOR PALETTE
        ↓
LIGHTING + ENVIRONMENT
        ↓
RENDER SETTINGS + COLOR GRADING
        ↓
SCREENSHOT COMPARE → FIX GAP LIST → REPEAT (max 3 passes)
        ↓
VALIDATION (visual-match-checklist.md)
```

##### Phase 0 — Reference Analysis (Required)

Before MCP execution, document:

| Category | Extract from image |
|----------|-------------------|
| **Subject** | Asset type, hero vs background, forward axis |
| **Silhouette** | Overall shape language (blocky, curved, tapered), major masses |
| **Proportions** | Length/width/height ratios, nose/tail/engine balance |
| **Camera** | Angle (3/4, side, low, high), lens feel (wide/normal/tele), subject fill % |
| **Lighting** | Key direction, fill level, rim/back light, ambient color |
| **Materials** | Metal vs paint vs glass; roughness (matte/satin/gloss); weathering level |
| **Color palette** | 5–8 hex values: hull light, hull dark, recess, trim, emissive, sky/ambient |
| **Unique features** | Decals, windows, antennas, planet/env, volumetrics |
| **Mood** | Industrial, horror, cinematic, retro, clean sci-fi |

Output format: use `reference-analysis-template.md`.

##### Phase 1 — Camera Match

Match the reference framing before detailing geometry.

```
CAM_[Asset]_Hero  +  EMPTY_CamTarget_[Subject]
```

| Reference signal | Camera setup |
|------------------|--------------|
| Full vehicle in frame | Wide lens (24–32mm), TRACK_TO ship center/midship |
| Nose/bridge close-up | 40–50mm, target forward section (+Y forward ships) |
| Low orbit cinematic | Elevated 3/4, key light from upper-left |
| Side profile | Orthographic feel: camera perpendicular to longest axis |

**MCP validation:** `get_viewport_screenshot` at Numpad 0 camera view. Compare subject size and angle to reference.

##### Phase 2 — Geometry Match (Least → Most Detail)

Build in three tiers so the asset stops looking "boxy" early:

###### Tier 1 — Silhouette (blockout)
- Primary masses only; correct proportions vs reference
- Forward axis and scale locked (1 unit = 1 meter)
- Screenshot: silhouette overlay check at reference camera angle

###### Tier 2 — Panel breaks (depth)
- Horizontal ribs, vertical stiffeners, belt lines, keel strips
- Recessed bays, inset panels, stepped noses
- Raised spine segments, module offsets
- **Use cylinders, torus, chamfered boxes** — break 90° corners

###### Tier 3 — Greebles + hero features
- Pipes, vents, antennas, windows, lights, decals
- Reference-specific features (logo, sensor, dish, planet placeholder)

**Anti-pattern:** 200 identical tiny cubes at origin. **Pattern:** Named, positioned, parented parts on hull surfaces.

##### Phase 3 — Materials Match

Extract palette from reference analysis. Limit unique materials (8–12 hero assets).

| Reference look | Shader approach |
|--------------|-----------------|
| Matte weathered metal | Principled: metallic 0.85–1.0, roughness 0.45–0.65, noise variation |
| Dark recesses | Separate `MAT_*_Recess`, very low base color, roughness 0.7+ |
| Panel contrast | Light/dark hull pair, ΔL ≥ 15% between adjacent panels |
| Glass / windows | Transmission + low emission; static strength (no shared blink) |
| Emissive lights | **Per-object** `MAT_LightInst_*` materials only |
| Decals | Emission or transparent BSDF; white/industrial lettering |

See `realistic-style/references/pbr-values.md` and `materials/references/surface-recipes.md`.

**Never:** animate `Emission Strength` on `MAT_Hull_*` or other multi-user structural materials.

##### Phase 4 — Lighting Match

| Reference lighting | Setup |
|-------------------|--------|
| Strong sun, hard shadows | `LGT_Key_Sun` SUN, energy 3–8, angle 2–5° |
| Space / orbit | Dark world (strength 0.08–0.15), no flat gray background |
| Rim separation | `LGT_Rim_*` area/spot from behind-above |
| Fill in shadows | Low `LGT_Fill_*` or slight world ambient — avoid pure black crush |
| Planet / nebula | World shader or `SM_Env_*` placeholder sphere |

Activate **lighting** skill. Match key direction first; tune energy second.

##### Phase 5 — Rendering + Grading Match

| Task | Preview (playback) | Final quality |
|------|-------------------|---------------|
| Engine | EEVEE — sharp animation preview | Cycles or EEVEE per target |
| Motion blur | Off during preview | On only if reference shows blur |
| DOF | Off unless reference is shallow | Match focus subject |
| Color management | AgX | Match reference contrast |
| Exposure | 0.2–0.45 typical space scenes | Adjust until hull readable |
| Look | AgX Base Contrast default | High Contrast if reference is punchy |

**Playback blur fix:** EEVEE + `taa_samples` 1–8 + motion blur off + no Cycles viewport during animation scrub.

Activate **rendering** skill for pass output and final stills.

##### Phase 6 — Screenshot Comparison Loop

After each phase, capture and compare:

```
1. get_viewport_screenshot (or render still at hero camera)
2. List GAPS vs reference (max 5 prioritized items)
3. Fix gaps via MCP
4. Re-screenshot
5. Repeat until PASS or 3 iterations
```

###### Gap categories (prioritize top-down)

1. Camera / framing wrong
2. Silhouette / proportions wrong
3. Too flat / boxy (missing tier-2 breaks)
4. Materials too uniform / wrong value range
5. Lighting direction or exposure wrong
6. Missing hero features (decals, windows, env)
7. Micro-detail density mismatch

##### Skill Routing (Reference Tasks)

```
blender-director
  → reference-image-match (this doc)
  → [discipline: hard-surface | environment-artist | character-artist]
  → [style: realistic-style | horror-style | stylized-style | lowpoly-style]
  → materials → lighting → rendering
  → visual-match-checklist → validation-checklist
```

##### MCP Execution Checklist

- [ ] `get_scene_info` or audit script — bounds, collections, materials
- [ ] `get_viewport_screenshot` — baseline before changes
- [ ] Reference analysis written
- [ ] Camera + target empty positioned
- [ ] Geometry tiers 1→2→3
- [ ] Materials from extracted palette
- [ ] Lights + world
- [ ] Grading (AgX exposure/look)
- [ ] Comparison screenshot vs reference
- [ ] Gap list + fixes
- [ ] `save_mainfile`
- [ ] Validation report

##### Common Failures (Fix Immediately)

| Symptom | Cause | Fix |
|---------|-------|-----|
| Entire ship white when animating | Emission keyed on shared hull material | Per-light materials; clear structural mat animation |
| Black camera view | Camera inside mesh or no lights | Reposition CAM; boost key + world |
| Boxy, toy-like | Tier-2 panel breaks skipped | Ribs, belts, recesses, chamfers before greebles |
| Reference angle wrong | Camera not matched first | TRACK_TO target; match lens and position |
| Blurry on spacebar | Cycles viewport + low samples | EEVEE preview; motion blur off |
| Flat grey clay | No lighting / no material contrast | Sun + rim; light/dark panel pair |
| Details float at origin | Parent/position not set | Parent to root; place on hull surface |

##### Good User Prompts

- "Match this photo — industrial freighter, matte grey hull, strong upper-left sun, full ship in frame"
- "Upgrade existing ship in `spacecraft.blend` to match attached reference; do not rebuild"
- "Reference attached. Analyze first, then camera match, then materials and lighting"
- "Iterate until viewport matches reference — screenshot compare after each pass"

##### Delivery

Include in completion message:

- Reference analysis summary (palette + camera + lighting)
- Before/after screenshot description
- Remaining gaps (if any) with honest assessment
- File path saved
- Active skills used

### `.claude/skills/references/validation-checklist.md`
#### Asset Validation Checklist

Run before marking any asset complete. Query scene via Blender MCP when available.

##### Scale & Transform

- [ ] Correct real-world scale (1 unit = 1 meter unless project specifies otherwise)
- [ ] Origin at logical pivot (floor contact, grip point, hinge axis)
- [ ] All transforms applied (scale 1,1,1 / rotation 0,0,0 where required)
- [ ] Object faces correct forward axis for target engine (typically -Y or +X)

##### Topology

- [ ] Clean topology; no n-gons on deforming areas
- [ ] Quad-dominant mesh
- [ ] No duplicate vertices (merge threshold verified)
- [ ] No loose vertices/edges/faces
- [ ] No internal faces or non-manifold geometry
- [ ] Correct normals (no inverted faces)
- [ ] Hard edges use weighted normals or sharp edges as appropriate

##### UVs

- [ ] Efficient UV layout; minimal wasted space
- [ ] Consistent texel density across visible surfaces
- [ ] Seams placed at hidden/construction edges
- [ ] No overlapping UVs (unless intentional mirroring)
- [ ] Lightmap UV channel if engine requires baked lighting

##### Materials & Textures

- [ ] Minimal material count (target: 1-3 for props, per project spec)
- [ ] PBR values physically plausible or intentionally stylized
- [ ] Texture resolution matches budget (512/1024/2048/4096)
- [ ] No unused material slots
- [ ] Material names follow `MAT_` convention

##### Organization

- [ ] Collections organized per `naming-conventions.md`
- [ ] Meaningful object names with `SM_` prefix
- [ ] Modifier stack documented or collapsed per export requirements
- [ ] Reference/blockout geometry in separate collections
- [ ] Collision meshes in `COL_Collision`

##### Performance

- [ ] Polycount within budget (see `polycount-budgets.md`)
- [ ] Triangle count verified
- [ ] LODs created if required
- [ ] Instances used for repeated geometry
- [ ] Geometry nodes baked if runtime performance requires

##### Export Readiness

- [ ] Export format confirmed (FBX/GLTF/USD/etc.)
- [ ] Animation/armature export tested if applicable
- [ ] Materials export or texture paths documented
- [ ] Pivot and scale verified in target engine
- [ ] Naming compatible with import pipeline

##### Game Ready

- [ ] Readable silhouette at gameplay distance
- [ ] Collision proxy created and simplified
- [ ] No unnecessary high-poly detail on hidden surfaces
- [ ] Asset modular/reusable if part of kit
- [ ] Style consistent with project art direction

##### Visual Match (Reference Image Tasks)

When user provided a reference photo/concept, also run `visual-match-checklist.md`.

- [ ] Reference analysis documented before execution
- [ ] Hero camera angle matches reference (Match or Close)
- [ ] Silhouette and proportions Match or Close
- [ ] Panel depth / not boxy (tier-2 breaks present)
- [ ] Palette matches reference value range
- [ ] Key light direction matches reference
- [ ] Grading/exposure: hull readable, not blown white
- [ ] Screenshot comparison performed (≥1 iteration)
- [ ] No shared structural material emission animation
- [ ] Animation playback sharp (EEVEE preview if animating)

##### Validation Output Template

```markdown
## Validation Report: [Asset Name]

**Status:** PASS / FAIL
**Polycount:** [tris] (budget: [target])
**Materials:** [count]
**UV Efficiency:** [%]
**Scale:** [dimensions]

### Issues Found
- [issue + fix applied]

### Screenshots
- Front / Side / Top / 3/4 views verified
```

### `.claude/skills/references/visual-match-checklist.md`
#### Visual Match Checklist

Run after geometry, materials, lighting, and grading when a **reference image** was provided. Use with `get_viewport_screenshot` or hero camera render.

**Pass threshold:** ≥ 8/10 categories rated "Match" or "Close". Document remaining gaps honestly.

##### Comparison Method

1. Place reference image beside viewport screenshot (same camera angle).
2. Rate each category: **Match** / **Close** / **Miss**
3. For each **Miss**, add one actionable fix to the gap list.
4. Re-run after fixes (max 3 iterations).

---

##### Camera & Composition

- [ ] Subject faces same general direction as reference
- [ ] Same viewing angle (3/4, side, low, high) — not reversed or top-down mismatch
- [ ] Subject occupies similar % of frame
- [ ] Horizon / vanishing consistent with reference
- [ ] Numpad 0 hero camera usable for review

##### Silhouette & Proportions

- [ ] Overall length/width/height ratio reads similarly
- [ ] Major masses in correct positions (nose, mid, tail, engines)
- [ ] No missing large forms visible in reference
- [ ] No extra masses that contradict reference
- [ ] Readable at gameplay/mid distance (not only close-up)

##### Depth & Surface Breakup

- [ ] Not a single flat box — panel lines, ribs, or steps visible
- [ ] Recessed vs raised areas create value contrast
- [ ] Chamfers/cylinders break 90° corners where reference shows them
- [ ] Greeble density in same ballpark (not empty or overcrowded)
- [ ] Windows, ports, vents placed on hull surfaces (not floating)

##### Materials & Color

- [ ] Hull value range matches (dark enough, not blown white)
- [ ] Light/dark panel contrast present
- [ ] Metal reads as metal (roughness/specular appropriate)
- [ ] Glass/windows distinct from hull
- [ ] Emissive lights correct color (red nav, green starboard, etc.)
- [ ] Decals/logos present if in reference
- [ ] No shared-material animation blowing out hull

##### Lighting

- [ ] Key light from same general direction as reference
- [ ] Shadow side not pure black unless reference is
- [ ] Rim/separation on subject edge if reference shows it
- [ ] Emissive elements visible but not overpowering
- [ ] Environment mood matches (space black vs studio vs planet glow)

##### Rendering & Grading

- [ ] AgX (or project) color management active
- [ ] Exposure: hull detail visible, highlights not clipped
- [ ] Contrast level similar to reference
- [ ] Animation playback sharp (EEVEE preview settings)
- [ ] Final still acceptable at 1280×720+ hero camera

##### Feature Checklist (customize per asset)

- [ ] _[Hero feature 1 from reference analysis]_
- [ ] _[Hero feature 2]_
- [ ] _[Hero feature 3]_

---

##### Visual Match Report Template

```markdown
## Visual Match Report: [Asset Name]

**Reference:** [description]
**File:** [path]
**Iteration:** [1/2/3]
**Overall:** PASS / PARTIAL / FAIL

| Category | Rating | Notes |
|----------|--------|-------|
| Camera | Match/Close/Miss | |
| Silhouette | | |
| Depth | | |
| Materials | | |
| Lighting | | |
| Grading | | |

### Top Gaps (fix next)
1. 
2. 
3. 

### Screenshots
- Hero camera render captured: yes/no
- Compared to reference: yes/no
```

##### Auto-Fail Conditions

Fail immediately and fix before delivery if any are true:

- Camera shows wrong side of subject (e.g. rear instead of hero 3/4)
- Hull turns fully white during animation playback
- Reference requested full ship but camera shows only a small section
- Structural materials have emission keyframes
- Export mesh visible in viewport blocking review

## Appendix C — Core discipline skills

### `.claude/skills/blender-modeler/SKILL.md`
_Core Blender modeling specialist for Edit Mode, modifiers, collections, precision modeling, and scene organization. Use for general 3D modeling, blockouts, cleanup, non-destructive workflows, and scene structure in Blender via MCP._

#### Blender Modeler

Foundation modeling skill for all Blender geometry work. Non-destructive by default. MCP-first execution.

##### When to Use

- Blockouts and primary/secondary shape passes
- General mesh editing not covered by discipline specialists
- Scene organization, collections, instances
- Modifier stack management
- Cleanup: merge, normals, loose geometry
- Precision modeling with snapping and numeric input

##### Core Workflow

```
1. Scene Setup     → Collections, scale reference, naming
2. Blockout        → Primitives, mirror, array
3. Shape Refinement → Edit mode or modifier-based edits
4. Modifier Stack  → Non-destructive detail
5. Cleanup         → Merge, normals, manifold check
6. Handoff         → UV/materials or discipline specialist
```

##### Scene Organization

Establish via MCP immediately:

```
COL_Project
├── COL_Reference      # Scale refs, ortho images
├── COL_Blockout       # Temporary blockout meshes
├── COL_Geo            # Final geometry
├── COL_Collision      # Proxy meshes
└── COL_Instances      # Empties/collections for instancing
```

Naming: `../references/naming-conventions.md`

##### Modifier Stack Philosophy

Preferred order (bottom to top):

```
1. Mirror          # Symmetry
2. Array           # Repetition
3. Solidify        # Thickness
4. Boolean         # Cuts (prefer live booleans until export)
5. Bevel           # Edge detail
6. Weighted Normal # Hard surface shading
7. Subdivision     # Only when topology supports it
```

**Rules:**
- Keep booleans live until export prep
- Apply mirror only when topology is finalized
- Never stack multiple subsurf without supporting loops
- Document modifier purpose in object custom properties if complex

##### Edit Mode Essentials

| Operation | Use When |
|-----------|----------|
| Extrude (E) | Adding depth from faces |
| Inset (I) | Panel lines, frames |
| Loop Cut (Ctrl+R) | Adding resolution |
| Knife (K) | Custom cuts |
| Merge by Distance | Cleanup duplicates |
| Recalculate Normals | Fix shading issues |

Via MCP: execute equivalent operations; don't narrate UI.

##### Precision Modeling

- Enable snapping to grid/vertex/edge as appropriate
- Use numeric input for exact dimensions
- Set cursor to world origin for modular alignment
- Apply scale before boolean operations
- Use orthographic views for architectural accuracy

##### Instancing Strategy

| Method | Use Case |
|--------|----------|
| Linked Duplicate (Alt+D) | Identical props with variation potential |
| Collection Instance | Modular kit pieces |
| Geometry Nodes | Procedural scatter (see geometry-nodes) |
| Array Modifier | Linear repetition |

Prefer instances over duplicate geometry for repeated elements.

##### Custom Normals

- Enable Auto Smooth with appropriate angle (30°–60° hard surface)
- Weighted Normal modifier for hard surface without extra geo
- Mark sharp edges explicitly for bevel control
- Clear custom split normals before retopology handoff

##### Cleanup Checklist

- [ ] Merge by distance (threshold: 0.0001m default)
- [ ] Remove loose geometry
- [ ] Delete interior faces
- [ ] Recalculate outside normals
- [ ] Apply scale if modifiers depend on it
- [ ] Verify manifold (no holes unless intentional)
- [ ] Check triangle count vs budget

##### MCP Integration

```
1. Create mesh objects via MCP
2. Apply modifiers via MCP
3. Query polycount after each major edit
4. Organize into collections via MCP
5. Duplicate to backup collection before destructive ops
```

See `../references/mcp-integration.md`

##### Constraints

###### MUST DO
- Non-destructive workflow until export phase
- Name objects `SM_` prefix immediately
- Keep blockout separate from final geo
- Apply transforms before boolean/export
- Validate topology before handoff

###### MUST NOT DO
- Delete blockout before silhouette approved
- Apply all modifiers prematurely
- Leave default names (Cube.001)
- Model without scale reference
- Skip cleanup pass

##### Reference Guide

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Modifier deep dive | `references/modifier-stack.md` | Complex modifier chains |
| Scene organization | `references/scene-organization.md` | Large scenes |
| Pipeline | `../references/asset-pipeline.md` | Phase context |

##### Handoff Points

| To Skill | When |
|----------|------|
| hard-surface | Mechanical/sci-fi detail pass |
| environment-artist | Modular environment pieces |
| character-artist | Organic human forms |
| uv-workflow | Topology locked, ready for UVs |
| asset-optimization | Pre-export performance pass |

### `.claude/skills/hard-surface/SKILL.md`
_AAA hard surface modeling for sci-fi, industrial, military, vehicles, weapons, robotics, and mechanical props. Use for boolean/bevel workflows, panel lines, greebles, chamfers, and manufacturing-accurate surfaces in Blender via MCP._

#### Hard Surface Artist

Production hard surface modeling with manufacturing logic. Readable surfaces. Clean modifier stacks. MCP-first.

##### When to Use

- Sci-fi consoles, spaceships, industrial equipment
- Weapons, vehicles, robotics, military props
- Mechanical assemblies with panels, vents, bolts
- Any asset requiring crisp edges, booleans, chamfers

##### Design Principles

1. **Primary forms first** — Silhouette reads at distance
2. **Manufacturing logic** — Panel breaks follow construction seams
3. **Surface hierarchy** — Primary > Secondary > Tertiary > Micro (greebles)
4. **Functional readability** — Every form suggests purpose
5. **Edge consistency** — Uniform bevel widths per detail tier

##### Workflow

```
Reference → Scale Blockout → Primary Volumes → Panel Breaks
    → Boolean Cuts → Bevel Pass → Weighted Normals
    → Greebles (instanced) → UV Planning → Materials
```

##### Boolean Workflow

```
1. Block primary forms (no booleans yet)
2. Create cutter objects on separate collection COL_Booleans
3. Apply scale on all operands
4. Boolean Difference/Union — keep LIVE
5. Fix intersection artifacts with manual cleanup if needed
6. Bevel AFTER boolean in modifier stack
7. Apply booleans only at export prep
```

**Boolean rules:**
- Cutter objects named `SM_Cutter_[Feature]`
- Prefer exact solver for mechanical work
- Avoid booleans on curved surfaces without adequate topology
- Duplicate mesh before first boolean as backup

##### Bevel Workflow

| Detail Tier | Bevel Width | Segments |
|-------------|-------------|----------|
| Primary edges | 0.005–0.02m | 2–3 |
| Panel lines | 0.001–0.003m | 1–2 |
| Micro detail | 0.0005–0.001m | 1 |

- Use bevel weight or edge marks for selective beveling
- Weighted Normal modifier after bevel (keep sharp: 30°)
- Never bevel entire mesh uniformly on complex assets

##### Panel Lines

Techniques (prefer non-destructive):
1. Inset faces + slight extrude inward
2. Knife cuts on flat panels
3. Boolean with thin cutter boxes
4. Normal map detail for distant panels

Place panel lines at:
- Structural boundaries
- Access hatches, maintenance points
- Material transitions
- Manufacturing seam locations

##### Greebles

- Instance small detail meshes; never model unique unless hero
- Collection: `COL_Greebles`
- Keep greebles on separate mesh for easy toggle
- Budget: greebles should not dominate polycount
- Use array + random transform for scatter greebles

##### Hard Edge Management

```
Sharp edges → Mark Sharp or Bevel Weight = 1.0
Soft transitions → Bevel Weight = 0.0–0.5
Auto Smooth angle: 30°–45° for hard surface
Weighted Normal modifier: Keep Sharp enabled
```

##### Manufacturing Reference

| Real-World Feature | Modeling Approach |
|--------------------|-------------------|
| Sheet metal bend | Bevel + slight inset |
| Weld seam | Thin raised strip or normal map |
| Bolt pattern | Instanced cylinder, hex inset |
| Vent grille | Boolean cut + array |
| Cable routing | Curve + bevel object or geo nodes |
| Rubber gasket | Separate mesh, slight inset channel |

##### Vehicle / Spaceship Specifics

> Prefer **vehicle-artist** for cars, ships, aircraft, and mechs. Use this skill when the vehicle is primarily hard-surface sci-fi detailing under a broader HS brief.

- Establish centerline symmetry early (Mirror modifier)
- Flow lines follow aerodynamic/structural logic
- Landing gear, thrusters as separate objects
- LOD: bake panel detail to normal at distance

##### Weapon Specifics

- Grip pivot at hand contact center
- Sight line alignment verified
- Separate moving parts (slide, magazine) as objects
- First-person: optimize silhouette for viewmodel

##### MCP Integration

Execute via MCP:
1. Create blockout primitives
2. Apply mirror/array modifiers
3. Execute boolean operations
4. Apply bevel and weighted normal
5. Instance greeble collections
6. Query polycount per phase

##### Constraints

###### MUST DO
- Maintain manufacturing plausibility
- Keep modifier stack non-destructive until export
- Use instancing for repeated mechanical detail
- Verify silhouette at 45° increments
- Apply scale before booleans

###### MUST NOT DO
- Boolean on unsubdivided curved surfaces without support
- Uniform bevel on entire complex mesh
- Model every bolt uniquely
- Skip weighted normals on hard surface
- Exceed polycount budget with micro-detail

##### Reference Guide

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Boolean deep dive | `references/boolean-workflow.md` | Complex cuts |
| Greeble library | `references/greeble-patterns.md` | Detail pass |
| Pipeline | `../references/asset-pipeline.md` | Phase context |

##### Style Integration

| Style | Adjustment |
|-------|------------|
| realistic-style | Full bevel + PBR materials |
| lowpoly-style | Skip micro-bevels; large flat panels |
| horror-style | Industrial wear; asymmetric damage |
| stylized-style | Exaggerated panel breaks; bold bevels |

### `.claude/skills/procedural-modeling/SKILL.md`
_Procedural asset creation for rocks, buildings, vegetation, roads, terrain, pipes, cables, and sci-fi panels using Geometry Nodes and modifier-based workflows in Blender via MCP._

#### Procedural Modeling

Parametric assets with art-directable variation. Geometry Nodes priority. Bake for game export.

##### When to Use

- Rocks, cliffs, terrain features
- Modular building generation
- Road and path systems
- Pipe/cable networks
- Sci-fi panel arrays
- Vegetation placement systems

##### Workflow

```
Define Parameters → Build Procedural System → Validate Variations
    → Realize/Bake → Optimize → Export
```

##### System Categories

| System | Primary Tool | Output |
|--------|--------------|--------|
| Rocks | Geo Nodes + noise | Static mesh |
| Buildings | Geo Nodes stack | Modular pieces |
| Roads | Curve + Geo Nodes | Mesh strip |
| Pipes | Curve to mesh | Network |
| Vegetation | Scatter GN | Instanced/baked |
| Sci-fi panels | Array + random | Trim sheet geo |

##### Rock Generation

```
Base shape (ico sphere) → Displace (multi-scale noise)
    → Decimate → Subdivide (selective) → Weighted Normal
    → Variation: seed input controls all noise
```

Expose: `seed`, `scale`, `roughness`, `density`

##### Building Generation

```
Footprint curve → Extrude floors → Window boolean pattern
    → Balcony probability → Roof type switch → Material ID
```

Output separate meshes per floor module for game kits.

##### Road Systems

```
Centerline curve → Resample → Cross-section profile
    → Bridge blend at intersections → UV follow curve
```

##### Pipe/Cable Networks

```
Node graph points → Connect minimum spanning → Curve segments
    → Profile sweep → Collision offset → Clamp size range
```

##### Sci-Fi Panels

```
Grid subdivide → Random inset/extrude → Bevel
    → Panel index → Material variation
    → Bake to trim sheet layout
```

##### Variation Testing

Test at parameter extremes:
- Minimum scale/density
- Maximum scale/density
- Seed 0, 42, 9999 (reproducibility check)

##### Game Export Decision

| Approach | When |
|----------|------|
| Keep procedural in Blender only | Iteration phase |
| Realize single variant | Standard game prop |
| Bake multiple seeds as LOD variants | Background variety |
| Export node group to engine | Only if engine supports |

##### MCP Integration

1. Build procedural systems via MCP
2. Set seed/density parameters via MCP
3. Realize geometry via MCP
4. Query output polycount per variation
5. Export realized meshes

##### Constraints

###### MUST DO
- Expose seed for reproducibility
- Test min/max parameter bounds
- Realize before game engine export
- Optimize after realize (asset-optimization)
- Document parameter ranges in production brief

###### MUST NOT DO
- Export unrealsized geometry nodes to game without validation
- Infinite variation without performance testing
- Procedural where manual hero quality required
- Skip UV planning on procedural output
- Hardcode random without seed control

##### Reference Guide

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Geo nodes patterns | `../geometry-nodes/SKILL.md` | Node setup |
| Environment integration | `../environment-artist/SKILL.md` | Scene placement |

### `.claude/skills/sculpting/SKILL.md`
_Blender sculpting for organic and hard surface detail using Dyntopo, multiresolution, brushes, alpha workflow, wrinkles, and damage. Use when high-frequency surface detail is needed before retopology in Blender via MCP._

#### Sculpting

High-frequency surface detail pass. Know when to sculpt vs model vs bake.

##### When to Sculpt

| Sculpt | Don't Sculpt |
|--------|--------------|
| Organic wrinkles, pores | Hard surface panel lines |
| Creature skin detail | Modular kit pieces |
| Damage, wear, dents | Anything needing clean UVs directly |
| Character likeness refinement | Lowpoly style assets |
| Hero asset micro-detail | Background props |

##### Workflow

```
Base Mesh → Multires or Dyntopo → Primary Forms → Secondary Detail
    → Tertiary/Micro → Bake Maps → Retopology (if game asset)
```

##### Dyntopo vs Multiresolution

| Method | Use When | Avoid When |
|--------|----------|------------|
| Multires | Controlled detail levels; bake workflow | Need to preserve base topology exactly |
| Dyntopo | Freeform exploration; damage pass | Need predictable polycount |
| Voxel Remesh | Reset topology mid-sculpt | Fine detail already established |

**Default:** Multires for production; Dyntopo for exploration passes only.

##### Brush Selection

| Brush | Purpose |
|-------|---------|
| Draw | General buildup |
| Clay Strips | Muscle/form definition |
| Crease | Wrinkles, folds, hard lines |
| Grab | Large form adjustments |
| Inflate/Deflate | Volume control |
| Scrape | Planar flattening (hard surface sculpt) |
| Dam Standard | Sharp damage, scratches |
| Layer | Non-destructive detail (if available) |

##### Detail Pass Order

1. **Primary** — Major form corrections (Grab, Clay)
2. **Secondary** — Muscle, folds (Clay Strips, Crease)
3. **Tertiary** — Skin texture, scales (Draw, Alpha)
4. **Micro** — Pores, fine scratches (Alpha, Dam Standard)

##### Alpha Workflow

- Use tileable alphas for skin, leather, rock
- Stamp at consistent scale for texel coherence
- Combine alphas with different brush strengths
- Bake alpha detail to normal map for game assets

##### Hard Surface Sculpting

- Scrape brush for planar surfaces
- Crease for panel line softening
- Dam Standard for impact damage
- Trim brushes for precise cuts (if addon available)
- Always retopologize or rebake after hard surface sculpt

##### Damage & Wear

| Damage Type | Technique |
|-------------|-----------|
| Scratches | Dam Standard, light strokes |
| Dents | Inflate negative + smooth |
| Chipped edges | Scrape + Crease |
| Rust bubbles | Small Draw buildup |
| Fabric wear | Crease along stress points |

##### Performance

- Hide unrelated objects during sculpt
- Use matcap for fast feedback
- Subdivide only active area (face, hands)
- Bake and reduce multires for viewport performance

##### MCP Integration

1. Duplicate base mesh to sculpt collection via MCP
2. Add multires modifier via MCP
3. Query polycount at each subdivision level
4. Export high-poly for bake handoff
5. Keep sculpt mesh separate from game mesh

##### Handoff to Retopology

Before retopo handoff provide:
- Final sculpt at highest multires level
- Decimated version for retopo reference
- List of deformation zones requiring clean loops
- Baked maps if bake-before-retopo workflow

##### Constraints

###### MUST DO
- Start from clean base mesh with good topology
- Work largest to smallest detail
- Duplicate before sculpt destructive changes
- Bake detail for game assets
- Match detail level to camera distance

###### MUST NOT DO
- Sculpt lowpoly-style assets
- Skip retopology for animated game characters
- Subdivide entire mesh to level 6+ uniformly
- Leave dyntopo mesh as final game asset
- Sculpt without reference

##### Reference Guide

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Brush settings | `references/brush-guide.md` | Detail pass |
| Bake workflow | `../texture-workflow/SKILL.md` | Game asset handoff |

### `.claude/skills/retopology/SKILL.md`
_Production retopology for animation-ready, low-poly, quad-dominant meshes with proper edge loops and efficient polygon flow. Use after sculpting or high-poly modeling before rigging and UV work in Blender via MCP._

#### Retopology

Clean, purposeful topology for deformation, UVs, and performance. Quad-dominant. Animation-ready.

##### When to Use

- After sculpting high-poly characters/creatures
- Before rigging any deforming mesh
- Poly reduction while preserving silhouette
- Fixing topology from boolean or scan cleanup

##### Workflow

```
High-Poly Reference → Guide Setup → Block Retopo → Loop Refinement
    → Pole Placement → Triangle Cleanup → Validation → UV Handoff
```

##### Retopology Methods

| Method | Best For | Speed |
|--------|----------|-------|
| Manual (Poly Build tool) | Hero characters | Slow, best quality |
| Shrinkwrap retopo | Creatures, organic | Medium |
| Quad Remesh (voxel) | Quick blockout retopo | Fast, needs cleanup |
| Instant Meshes (external) | Background assets | Fast |
| Symmetry retopo | Bilateral characters | Medium |

**Production default:** Manual with shrinkwrap for hero; Quad Remesh + cleanup for background.

##### Edge Loop Rules

- Loops follow muscle/deformation direction
- One loop per major form change
- Maintain even edge length in deformation zones
- Redirect loops at poles (minimum 3 edges meeting)
- Hide poles at back of head, armpits, groin

##### Pole Management

| Location | Acceptable | Avoid |
|----------|------------|-------|
| Top of head | 3–5 pole | — |
| Inner eye corner | Redirect pole | Pole directly at corner |
| Shoulder | 3-edge pole hidden | Star pattern on deltoid |
| Back of knee | Pole in crease | Pole on front of knee |

##### Triangle Policy

- Triangles OK on non-deforming static mesh
- Convert tris to quads on face, joints, fingers
- No n-gons on deforming surfaces
- Tris at hidden areas (scalp under hair, mouth interior)

##### Polycount Targets

See `../references/polycount-budgets.md`. Retopo is where budget is enforced.

##### Shrinkwrap Retopo Setup

```
1. Duplicate high-poly to reference collection (hidden in render)
2. Create retopo mesh with Poly Build / manual extrude
3. Shrinkwrap modifier → Target: high-poly
4. Snap to face with project individual elements
5. Validate shrinkwrap distance (no intersection)
```

##### Validation Checklist

- [ ] Quad-dominant on all deformation areas
- [ ] Edge loops support planned rig joints
- [ ] No non-manifold geometry
- [ ] Silhouette matches high-poly reference
- [ ] Polycount within budget
- [ ] Poles placed at acceptable locations
- [ ] Mesh manifold and watertight (if required)

##### MCP Integration

1. Create retopo mesh object via MCP
2. Apply shrinkwrap modifier via MCP
3. Query face/edge count during retopo
4. Compare silhouette via MCP render/query
5. Transfer to `COL_Geo_LowPoly` collection

##### Constraints

###### MUST DO
- Retopo before rigging deforming meshes
- Preserve silhouette vs high-poly reference
- Plan loops for facial expressions (characters)
- Enforce polycount budget
- Validate manifold before UV pass

###### MUST NOT DO
- Auto-retopo without manual cleanup (hero assets)
- Leave n-gons on deformation surfaces
- Skip validation against reference
- Retopo without knowing rig requirements
- Uniform density (more density at face/hands)

##### Reference Guide

| Topic | Reference | Load When |
|-------|-----------|-----------|
| Facial retopo | `references/facial-retopo.md` | Character faces |
| Game vs cinematic | `references/game-cinematic-topo.md` | Budget decisions |

### `.claude/skills/uv-workflow/SKILL.md`
_Production UV unwrapping for seam placement, UV packing, texel density, UDIM, lightmap UVs, and modular UV layouts. Use when preparing meshes for texturing and engine export in Blender via MCP._

#### UV Workflow

Efficient UV layouts with consistent texel density. Seams at hidden edges. Engine-ready.

##### When to Use

- After topology locked, before texturing
- Modular kit UV atlas planning
- Lightmap UV channel setup
- UDIM workflows for hero assets

##### Workflow

```
UV Planning → Seam Marking → Unwrap → Texel Density Check
    → Pack → Mirror/Overlap Decision → Lightmap UV (if needed) → Validation
```

##### Seam Placement Rules

Place seams at:
- Back of head, spine centerline
- Inner arms, inner legs
- Bottom of chin, underside of objects
- Panel edges on hard surface (construction seams)
- Hidden areas under clothing/overlaps

Never place seams on:
- Face (front)
- Primary gameplay-visible surfaces
- Deforming joint centers (relocate to nearby hidden area)

##### Texel Density

**Formula:** `Texel Density = Texture Resolution / UV Island Size in UV space`

Target consistency across visible surfaces:

| Asset Tier | Target TD (px/m) |
|------------|------------------|
| Hero | 512–1024 px/m |
| Standard | 256–512 px/m |
| Background | 128–256 px/m |

Use same density for modular kit pieces sharing atlas.

##### Unwrap Methods

| Method | Use When |
|--------|----------|
| Smart UV Project | Quick blockout UVs only |
| Follow Active Quads | Strip UVs (roads, limbs) |
| Cube Project | Boxy hard surface |
| Lightmap Pack | Lightmap channel |
| Manual seam + Unwrap | Production default |

##### UV Packing

- Margin: 0.002–0.01 UV units (engine dependent)
- Rotate islands for maximum packing efficiency
- Group islands by material ID
- Keep related islands near each other in UV space
- Use UVPackmaster or native pack for production

##### Mirrored UVs

- Mirror UVs for symmetrical characters (save texture space)
- Offset mirrored islands slightly if engine requires unique bakes
- Mark mirrored halves in object naming: `_L` / `_R` meshes if separate

##### UDIM Workflow

For hero assets exceeding single 4K texture:
- Tile 1001: head
- Tile 1002: torso
- Tile 1003: limbs
- Document tile assignment in production brief

##### Lightmap UVs

Second UV channel requirements:
- No overlapping islands
- Consistent texel density less critical
- Larger margin (0.02+) for li
