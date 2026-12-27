// snow-world.js: one call that puts a vehicle on a snowy mountain pass at golden hour.
//   const snow = await makeSnowWorld({ renderer, scene, camera, hero, assets:'assets' });
//   snow.frame(seconds);         // instead of renderer.render()
//   snow.frame(seconds, 4);      // the same second at step 4 of the ten words (0 = toy, 10 = finished)
// hero: any model, 1 unit = 1 metre, wheels on y=0, facing -Z. Groups named wheel_* turn, wheel_f* also steer.
import {makeReal} from './real.js';import {LAPS} from './laps.js';import world from './snow.js';
export async function makeSnowWorld({assets='assets',axle=[1.55,.93],shot={},look={},...o}){
 return makeReal({assets,axle,ext:world,follow:.7,dx:-.42,drift:37,drive:1,length:LAPS.at(-1)*20+120,near:3000,gr:[.01,.72,1.14,.6],wheelRadius:.52,...o,
  shot:{back:13,up:1.75,aim:3,side:.2,ahead:9,look:-.2,...shot},look:{skyFile:assets+'/sky.hdr',...look}});
}
