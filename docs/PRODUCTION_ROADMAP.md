# AFTERGLOW 2.0 — Production Roadmap

AFTERGLOW is an original third-person co-op open-world action-adventure for Android and browser. This document separates shipped prototype systems from the work required for a production-quality game.

## Creative direction

- Responsive third-person traversal and camera inspired by modern action games.
- Tactical, readable encounters and objective design; original non-franchise setting, characters, weapons and art.
- Exploration, environmental storytelling, relationship moments and cinematic chapter missions.
- Pune × Solapur-inspired fictional districts, not a claim of a 1:1 geospatial city simulation.
- Local two-device co-op first; online networking only after authoritative state, reconnect and abuse controls are stable.
- Offline Android build with assets bundled locally.

## Current playable foundation (test branch)

- Three.js third-person scene, touch joystick and drag camera.
- Procedural human placeholder rigs and simple NPC crowds.
- PBR texture loading from Poly Haven CC0 material maps.
- Atmospheric fog, directional shadows and mobile texture-resolution scaling.
- Early physics: acceleration/deceleration, gravity jump arc, stamina-limited sprint, dodge impulse, building/tree/fountain collision.
- Early action loop: aim, pulse projectile, reload, hostile scout AI, health, respawn.
- First chapter mission chain: signal marker → hostile scouts → reunion at fountain → companion escort to gate.
- Versioned offline checkpoint persistence: mission stage, player position, health, stamina, ammunition, score and relationship bond; autosave every 10 seconds, on mission transitions and on page hide.
- Android WebView asset bundling and local Wi-Fi co-op foundation.

## Production milestones

### 1. Core gameplay vertical slice
- Replace prototype movement with a tested character controller: fixed-step physics, capsule collision, slope handling, step-up, ledge detection, fall damage, crouch clearance and camera obstruction.
- Add input buffering, coyote time, jump apex tuning, sprint drain/recovery and accessibility controls.
- Add mission state persistence, checkpoint save/load, objective markers, fail/retry, rewards and co-op synchronization.
- Add interaction prompts, contextual animation states and reliable NPC follow/stop behaviour.
- Add combat feedback: recoil, impact response, hit reactions, enemy telegraphs, cover checks, reload state and readable enemy health.

### 2. Character and animation production
- Commission or select licensed, rigged humanoid GLB assets with verified commercial/game redistribution rights.
- Retarget idle, walk, run, sprint, start/stop, turn-in-place, jump, land, crouch, aim, fire, reload, hit, dodge, interact, hug and conversation clips.
- Use animation blending, foot IK, upper/lower-body layers, root-motion validation and LODs.
- Add facial expressions and cinematic dialogue only after identity/rig quality is stable.

### 3. World production
- Build modular Pune/Solapur-inspired neighbourhood kits, interiors, roads, vegetation, landmarks and traversal spaces.
- Add PBR material variants, decals, weather, day/night cycle, local audio zones, ambient traffic and crowd schedules.
- Add occlusion, frustum culling, instancing, baked lighting where useful, texture atlases and level streaming.
- Keep offline asset licensing and credits in the repository.

### 4. Mission and narrative production
- Author a chapter campaign with branching objectives, companion states, side stories, collectibles and replayable encounters.
- Add cinematic camera tracks, dialogue/subtitle system, mission staging, save checkpoints and co-op shared rewards.
- Avoid copying PUBG, Counter-Strike or Genshin Impact maps, characters, animation files, UI or other protected content.

### 5. Co-op and backend hardening
- Move combat, mission completion, inventory and player movement authority to a server for online play.
- Add prediction/reconciliation, interpolation, reconnect, session lifecycle, validation and anti-cheat boundaries.
- Keep LAN co-op as a separately testable mode.
- Test packet loss, latency, disconnects and two-device mission progression.

### 6. Android performance and release
- Profile on low-, mid- and high-tier Android devices; set 30/60 FPS quality tiers.
- Use ASTC/ETC2 texture variants, compressed geometry, audio streaming, LODs and memory budgets.
- Test thermal throttling, battery use, loading, suspend/resume, touch ergonomics and APK/AAB installation.
- Produce signed release builds only after device QA, crash checks and license review.

## Quality gates

A feature is not considered complete merely because it compiles. Each milestone needs:
1. JavaScript/build validation.
2. Playable acceptance checks for keyboard/mouse and touch where relevant.
3. Two-device LAN co-op test when networked state is affected.
4. Android performance/memory measurements.
5. Asset provenance and license verification.
6. No regressions to the untouched production branch.

## Current limitations

The current build is a lightweight prototype, not a finished AAA game. Human rigs and animation are procedural placeholders; mission and enemy systems are early gameplay scaffolding; world geometry is not a full real-world city; and the physics controller is not a full rigid-body simulation. The next major content requirement is licensed rigged character models and animation sets, followed by modular environment kits and device QA.
