---
name: make-3d-snow-world
description: Put a car, truck or other vehicle model into a ready-made snowy mountain pass at golden hour with one three.js call - carved snow, a noise-built mountain, a fir forest, real sky and sun, sprung wheels that jump, tyre tracks, thrown snow, motion blur and a film grade - for rendering video and pictures, with every step from toy to finished. Use when the user wants a vehicle in snow, ice, winter or a snowy mountain, or a winter rally jump. Not for general "make it realistic" requests, scenes without a vehicle, volcano or desert worlds, or games that must run live.
license: MIT
---

# Make a 3D snow world

## Do this, in this order
1. Screenshot the scene as it is. That is the "before".
2. `python3 scripts/get_assets.py <project>/assets`. Downloads about 200 MB from Poly Haven, all CC0. Needs `curl`.
3. Copy every `.js` file in `scripts/` into the project (three.js r186) and call it:
   ```js
   import { makeSnowWorld } from './snow-world.js';
   const snow = await makeSnowWorld({ renderer, scene, camera, hero, assets: 'assets' });
   snow.frame(seconds);      // instead of renderer.render()
   snow.frame(seconds, 4);   // the same second at word 4 of 10 (0 = toy, 10 = finished)
   ```
   No page yet? Copy `scripts/page.html` in as `index.html` and save the model as `hero.glb`. If you use your own page, give it the same `window.make`, `window.shot` and `window.ready` as that file, because step 5 needs them.
4. Prepare the hero: 1 unit = 1 metre, wheels on y = 0, facing -Z. Name wheel groups `wheel_*` (front ones `wheel_f*`, so they steer). Name materials for what they are: `paint`, `rubber`, `metal`, `chrome`, `glass`, `lamp_red`. The name picks the finish. No UVs needed.
5. Run `npm i playwright` once in the project folder and stay in that folder. Take full-size pictures with `node <this skill>/scripts/shot.mjs . out.jpg 10.1,14.85` and look at them: 10.1 is a slide, 14.85 is a jump. `STEP=3` in front of the command shows word 3.

If something is wrong, check scale, facing and material names first, before retuning the look.

For a scene that must run live, or has no vehicle, use `make-3d-look-real` instead if it is installed.

If the project is not a vehicle on open ground, use `references/ten-words.md` as the plan and apply the words one at a time by hand.

## Make a jump land on a beat
`laps.js` holds the start second of every lap. Each lap has one ramp: take-off is about 60% of the way in, landing about 1.2 s later. Change the numbers so the landing meets a drum hit or a spoken word. Laps listed in `FLAT` have no ramp.

## Options, only when needed
- `look: { sunYaw, sunUp, sunPower, sun, sky, expo }`
- `shot: { back, up, aim, side, ahead, look }` for the camera
- `flames: [{ at: [x,y,z], len, width, seed }]` for exhaust flames, +z is behind
- `wheelRadius` in metres, `axle: [halfLength, halfTrack]`, `drift` in degrees
- `rivals: [{ object, ahead, side, yaw, wheelRadius, colors }]`

## Limits
- One world: a snowy pass at golden hour. The vehicle drives itself.
- Built for rendering video and pictures on a strong computer. It is not a smooth live game as it is.
- It gives a model real surfaces and light. It cannot invent shape: a box stays a box. Say this to the user instead of promising a photo.
- Tested with three.js r186 in Chrome on an M1 Mac. Phones and Windows were not tested.
