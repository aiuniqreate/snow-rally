#!/usr/bin/env python3
"""Fetch the scanned rock, snow, fir, metal and sky. All Poly Haven, CC0, about 200 MB.  usage: get_assets.py ./assets"""
import json,sys,os,subprocess
from concurrent.futures import ThreadPoolExecutor
MODELS=dict(namaqualand_cliff_01='2k',namaqualand_cliff_02='2k',namaqualand_boulder_02='2k',namaqualand_boulder_04='2k',rock_face_02='2k',fir_sapling_medium='1k')
TEXTURES=['asphalt_02','snow_02','green_metal_rust','rusty_metal_04'];SKY='industrial_sunset_02_puresky'
def api(p):return json.loads(subprocess.check_output(['curl','-sf','https://api.polyhaven.com/files/'+p]))
def get(j):
    u,f=j
    if not u.startswith('https://dl.polyhaven.org/') or '..' in f or f.startswith('/'):raise SystemExit('unexpected file '+u)
    if os.path.exists(f):return 0
    os.makedirs(os.path.dirname(f),exist_ok=True);return subprocess.run(['curl','-sf','--retry','2','-o',f,u]).returncode
def main(out):
    J=[]
    for m,r in MODELS.items():
        d=api(m);q=d['gltf'][r]['gltf'];J.append((q['url'],f'{out}/{m}/{m}.gltf'));J+=[(v['url'],f'{out}/{m}/{k}') for k,v in q['include'].items()]
        if 'twigs_alpha' in d:J.append((d['twigs_alpha'][r]['jpg']['url'],f'{out}/{m}/textures/alpha.jpg'))
    for t in TEXTURES:
        d=api(t)
        for key,s in(('Diffuse','d'),('nor_gl','n'),('arm','arm')):
            if key in d:J.append((d[key]['2k']['jpg']['url'],f'{out}/tex/{t}_{s}.jpg'))
    J.append((api(SKY)['hdri']['4k']['hdr']['url'],f'{out}/sky.hdr'))
    with ThreadPoolExecutor(8) as e:bad=sum(map(bool,e.map(get,J)))
    print(len(J),'files,',bad,'failed')
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else 'assets')
