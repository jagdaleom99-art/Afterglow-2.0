# AFTERGLOW — Pune × Solapur
## Game design and implementation blueprint

### Product vision
A mobile-first, browser-based, shared-world romantic life simulator inspired by the freedom of open-world games and the social depth of life simulators. The target is polished, AAA-inspired presentation within realistic browser and Android performance limits.

### Core pillars
1. Explore a Pune × Solapur-inspired shared city.
2. Meet and play with other people in one public world, without invite codes.
3. Build a personal character and take part in everyday activities.
4. Create shared stories through cooperative activities, interactions and memories.
5. Keep progress across sessions.

### Core gameplay loop
Join the public world → explore or travel → discover an activity → interact with players/NPCs → earn rewards or memories → customize character/home/vehicle → return to explore.

### Feature scope and priorities

#### Phase 0 — Reliable playable foundation (P0)
- Stable load, clear loading/error states and reconnect handling.
- Third-person camera with touch camera rotation.
- Responsive mobile joystick; jump, crouch, sprint and interact.
- Character movement with collision against world geometry.
- Performance settings for low, medium and high devices.
- Basic accessibility: readable UI, adjustable sensitivity and control hints.

#### Phase 1 — Public multiplayer (P0)
- Public default world; no room-code flow.
- Server-authoritative player identity, movement validation and state snapshots.
- Player list, nearby-player visibility and disconnect/reconnect handling.
- Rate limits and input validation.
- Clear privacy controls: mute, block and report.
- Presence and chat safeguards; no public sharing of personal contact details.
- Deploy a persistent WebSocket backend separately from the static Vercel frontend.

#### Phase 2 — First city district (P1)
- One compact, carefully optimized district inspired by Pune and Solapur.
- Walkable streets, recognizable landmarks, park, café, shops and residential area.
- Day/night lighting cycle, sky, ambient audio and limited weather.
- Enterable interiors only for selected buildings.
- NPCs with simple schedules and ambient behavior.

#### Phase 3 — Character and social life (P1)
- Selectable outfits, hairstyles and accessories.
- Emotes: wave, sit, dance and friendly greetings.
- Photo mode with camera framing and safe screenshot controls.
- Café visits, sightseeing, cooperative mini-activities and collectibles.
- Player profiles with privacy-conscious display names.

#### Phase 4 — Vehicles and mobility (P2)
- Start with one scooter and one car.
- Mobile steering, throttle, brake and camera modes.
- Basic vehicle physics, passenger seating and garage customization.
- Traffic only after driving and network synchronization are stable.

#### Phase 5 — Homes, progression and stories (P2)
- Personal home instance and simple decoration.
- Save character, owned cosmetics, home and activity progress.
- Optional story missions and cooperative activities.
- Shared memory scrapbook with user-controlled visibility.
- Rewards earned through play; avoid pay-to-win mechanics.

#### Phase 6 — Visual and audio polish (P2)
- Optimized PBR materials, baked lighting where appropriate, shadows and reflections used selectively.
- Consistent character rig and animation blending.
- Spatial ambience, footsteps, vehicle audio and original soundtrack.
- Graphics presets and asset streaming for mobile data/performance.

### Technical architecture
- Frontend: Three.js/WebGL, modular ES modules, responsive HTML/CSS UI.
- Hosting: Vercel for static frontend.
- Multiplayer: Node.js WebSocket service on a WebSocket-capable host.
- Persistence: database-backed player profiles and progress; in-memory rooms alone are not persistent.
- Networking: server-authoritative movement, interpolation for remote players, bounded update rates and reconnect snapshots.
- Assets: compressed textures, GLB models, level-of-detail and lazy loading.
- Observability: health endpoint, structured server logs and client error reporting without collecting unnecessary personal data.

### Acceptance criteria before calling the first public alpha playable
- Opens on Android Chrome without a blank screen.
- One player can move, rotate camera, jump and interact reliably.
- Two separate devices can enter the same public world without a room code.
- Both devices see synchronized player movement with acceptable latency.
- Disconnect/reconnect does not corrupt the world.
- The server health check and Vercel deployment are verified.
- Low-end Android performance is tested before adding large maps or high-cost effects.

### Explicit non-goals for the first alpha
- Photorealistic console-scale graphics.
- Huge seamless city map.
- Large player counts before load testing.
- Complex combat, economy or elaborate NPC AI.
- Unverified claims of AAA quality.

### Immediate build order
1. Verify and stabilize the current frontend and WebSocket server.
2. Replace private room creation/joining with one public world.
3. Add mobile camera look and robust touch controls.
4. Test two real devices simultaneously.
5. Build the first small city district and polish it.
6. Add character customization and a few social activities.
