<p align="center"><img src="media/hero.jpg" width="100%" alt="A red trophy truck sliding through deep snow at sunset, with a small picture of the plain toy truck it started from"></p>

<h1 align="center">Snow Rally</h1>

<p align="center"><b>Ten words that turn a red box on a grey road into this.<br>Free Claude skill, full three.js scene and 3D truck. Every frame is code.</b></p>

<p align="center">
<a href="#install-the-skill"><b>Install the skill</b></a> &nbsp;·&nbsp;
<a href="#the-ten-words"><b>See the ten words</b></a> &nbsp;·&nbsp;
<a href="https://aiuniqreate.github.io/#brief"><b>Start a project with me</b></a>
</p>

<p align="center"><img src="media/snow-rally.webp" width="100%" alt="Moving clip: the truck lands a jump, snow bursts up on both sides and it slides toward the mountain"></p>

<p align="center">⭐ <b>Star this repo</b> to keep it, and <a href="https://github.com/aiuniqreate"><b>follow @aiuniqreate</b></a> to get the next world.</p>

## Same truck, same road, same second

<p align="center"><img src="media/before-after.webp" width="100%" alt="A line sweeps across the picture: plain toy truck on one side, finished snow scene on the other"></p>

"Make it realistic" is too vague for an AI. Naming the exact upgrade is not. Each word below changes one thing you can see.

## The ten words

<table>
<tr>
<td width="50%"><img src="media/words/01.jpg" width="100%" alt="Step 1: Flat ground becomes deep snow"><br><b>1. Procedural terrain</b><br>Flat ground becomes deep snow</td>
<td width="50%"><img src="media/words/02.jpg" width="100%" alt="Step 2: A truck with real parts"><br><b>2. Hard-surface modeling</b><br>A truck with real parts</td>
</tr>
<tr>
<td width="50%"><img src="media/words/03.jpg" width="100%" alt="Step 3: The cone becomes a mountain"><br><b>3. Fractal noise</b><br>The cone becomes a mountain</td>
<td width="50%"><img src="media/words/04.jpg" width="100%" alt="Step 4: The sun comes out"><br><b>4. Golden hour lighting</b><br>The sun comes out</td>
</tr>
<tr>
<td width="50%"><img src="media/words/05.jpg" width="100%" alt="Step 5: A few trees become a forest"><br><b>5. Instancing</b><br>A few trees become a forest</td>
<td width="50%"><img src="media/words/06.jpg" width="100%" alt="Step 6: The truck sits on the snow"><br><b>6. Contact shadows</b><br>The truck sits on the snow</td>
</tr>
<tr>
<td width="50%"><img src="media/words/07.jpg" width="100%" alt="Step 7: It jumps"><br><b>7. Suspension physics</b><br>It jumps</td>
<td width="50%"><img src="media/words/08.jpg" width="100%" alt="Step 8: Every slide leaves a mark"><br><b>8. Track decals</b><br>Every slide leaves a mark</td>
</tr>
<tr>
<td width="50%"><img src="media/words/09.jpg" width="100%" alt="Step 9: Snow blasts off the tyres"><br><b>9. Particle physics</b><br>Snow blasts off the tyres</td>
<td width="50%"><img src="media/words/10.jpg" width="100%" alt="Step 10: The road blurs, the truck stays sharp"><br><b>10. Motion blur + color grade</b><br>The road blurs, the truck stays sharp</td>
</tr>
</table>

Paste them to Claude one at a time and look at the picture after each one. The full wording is in [`ten-words.md`](skills/make-3d-snow-world/references/ten-words.md).

## Install the skill

**Claude Code, one line:**

```bash
npx skills add aiuniqreate/snow-rally
```

Then open your three.js project and type:

```
Use make-3d-snow-world on this scene. Put my truck in the snow and make it jump.
```

**By hand:** [download the skill](https://github.com/aiuniqreate/snow-rally/raw/main/make-3d-snow-world.zip), unzip it, and put the `make-3d-snow-world` folder in `~/.claude/skills/`.

## Run the scene on your computer

Get the project with `git clone https://github.com/aiuniqreate/snow-rally`, open a terminal in its folder, then:

```bash
python3 skills/make-3d-snow-world/scripts/get_assets.py example/assets
python3 -m http.server 8000 --directory example
```

Open http://localhost:8000 in Chrome. Press **0** to **9** to see each step and **F** for the finished look.

The first command downloads about 200 MB of free Poly Haven scans. The scene is made for rendering video, so it is too heavy for smooth live play, and the truck drives itself.

## What is inside

| | |
|---|---|
| `skills/make-3d-snow-world` | The Claude skill: puts your own model on this mountain pass with one call |
| `example` | The full scene from the reel, with the 3D truck |
| `example/blender/truck.py` | The Blender script that builds the truck |

## Good to know

- The skill has one world. For anything else, use the ten words as a plan.
- It gives your model real surfaces and light. It cannot fix a model made of plain boxes.
- It took many rounds to build. Expect several rounds on your scene too.
- Tested with three.js r186 in Chrome on an M1 Mac. Phones and Windows were not tested.
- The pictures on this page come from the reel version of the scene, which has a closer camera and a bigger splash. The reel's sound and editing are not included.
- It is an independent skill, not made or endorsed by Anthropic.

## Used it? Give credit

Post what you made and tag [@aiuniqreate](https://instagram.com/aiuniqreate). I love seeing them. Please add this line to your post or project:

```
Made with Snow Rally by AIUNIQreate: https://github.com/aiuniqreate/snow-rally
```

If you copy the code or models, the licence says you must keep the AIUNIQreate copyright notice. The AIUNIQreate name and logo are not free to use as your own.

## More free worlds

| | |
|---|---|
| 🌋 [Volcano Rally](https://github.com/aiuniqreate/volcano-rally) | The same idea with fire and rock |
| 🏍️ [Neon Bike Ride](https://github.com/aiuniqreate/neon-bike-ride) | A rainy neon street you can ride in the browser |
| 🤖 [Make 3D look real](https://github.com/aiuniqreate/make-3d-look-real) | A lighter Claude skill for any three.js scene, runs live |
| 🐈 [One Cat, Ten Styles](https://github.com/aiuniqreate/one-cat-ten-styles) | One cat, ten art styles, one file |

New ones appear first on [Instagram @aiuniqreate](https://instagram.com/aiuniqreate).

## Want something like this for your product?

I'm Nasim, founder of AIUNIQreate. I build launch reels, playable 3D demos and custom Claude skills for brands and teams.

### [Start your project →](https://aiuniqreate.github.io/#brief)

## Licence

[MIT](LICENSE) for our code and model. Third-party parts are listed in [THIRD-PARTY.txt](THIRD-PARTY.txt).
