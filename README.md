# Snow rally: make a 3D snow world

**A free Claude skill that puts your three.js model on a snowy mountain pass at golden hour with one call. Made with Claude Opus 5.6.**

![The same truck as a toy and after the ten words](media/before-after.jpg)

"Make it realistic" is too vague for an AI. This repo holds the ten words from the SNOW reel, the skill that applies them, the full scene and the 3D truck.

### [⬇ Download everything](https://github.com/aiuniqreate/snow-rally/archive/refs/heads/main.zip)

![The ten words, one after another](media/ten-words.gif)

## The ten words

Paste them to Claude one at a time and look at the result after each one.

| | Word | What it changes |
|---|---|---|
| 1 | Procedural terrain | Flat ground becomes deep snow |
| 2 | Hard-surface modeling | A truck with real parts |
| 3 | Fractal noise | The cone becomes a mountain |
| 4 | Golden hour lighting | The sun comes out |
| 5 | Instancing | A few trees become a forest |
| 6 | Contact shadows | The truck sits on the snow |
| 7 | Suspension physics | It jumps |
| 8 | Track decals | Every slide leaves a mark |
| 9 | Particle physics | Snow blasts off the tyres |
| 10 | Motion blur + color grade | The road blurs, the truck stays sharp |

The full wording is in [`ten-words.md`](skills/make-3d-snow-world/references/ten-words.md).

## Install the skill

**Claude Code, one line:**

```bash
npx skills add aiuniqreate/snow-rally
```

**By hand:** download the zip and put the `skills/make-3d-snow-world` folder in `~/.claude/skills/`.

Then open your three.js project and type:

```
Use make-3d-snow-world on this scene. Put my truck in the snow and make it jump.
```

## See the snow scene on your computer

From the downloaded folder:

```bash
python3 skills/make-3d-snow-world/scripts/get_assets.py example/assets
python3 -m http.server 8000 --directory example
```

Then open http://localhost:8000 in Chrome. Press 0 to 9 to see each step and F for the finished look. The first command downloads about 200 MB of free Poly Haven scans. The scene is heavy: it is made for rendering video, not for smooth live play, and the truck drives itself.

## Good to know

- The skill has one world. For anything else, use the ten words as a plan.
- The skill gives your model real surfaces and light. It cannot fix a model made of plain boxes.
- It took many rounds to build. Expect several rounds on your scene too.
- Tested with three.js r186 in Chrome on an M1 Mac. Phones and Windows were not tested.
- The reel's sound and editing are not included.
- It is an independent skill, not made or endorsed by Anthropic.

Want fire instead of snow? Use [Volcano rally](https://github.com/aiuniqreate/volcano-rally).

## Licence

[MIT](LICENSE) for our code and model. Third-party parts are listed in [THIRD-PARTY.txt](THIRD-PARTY.txt).

## Made by AIUNIQreate

More free kits: [Neon Bike Ride](https://github.com/aiuniqreate/neon-bike-ride) and [@aiuniqreate on Instagram](https://instagram.com/aiuniqreate).

Need a 3D demo or a custom Claude skill for your team? [Start a project](https://aiuniqreate.apps.grok.bot/#brief).
