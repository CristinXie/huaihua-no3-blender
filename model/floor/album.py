# SPDX-License-Identifier: GPL-3.0-or-later
"""Render individual illustrations, or a short sequence, for the four modules."""
from pathlib import Path
import bpy,os,sys,time,json
r=Path(__file__).resolve().parents[1];sc=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:] if '--'in sys.argv else []
def arg(k,d):return args[args.index(k)+1] if k in args else d
def valid(path):
 if not path.exists() or path.stat().st_size<1024:return False
 with path.open('rb')as f:
  f.seek(-8,2);return f.read()==bytes.fromhex('49454e44ae426082')
out=Path(arg('--dir',r/'output/floor'));out.mkdir(exist_ok=True,parents=True)
width=int(arg('--width','0'));spp=int(arg('--samples','0'));frames={q.camera['view_id']:q.frame for q in sc.timeline_markers if q.camera}
assert len(frames)==16
sc.render.resolution_percentage=100;sc.render.use_persistent_data=True
sc.render.image_settings.color_depth='8';sc.render.image_settings.compression=21
sc.cycles.use_denoising=True;sc.cycles.max_bounces=5
if '--lite'in args:sc.cycles.max_bounces=3;sc.cycles.diffuse_bounces=2;sc.cycles.glossy_bounces=1
if '--motion'in args:
 first,last,step=map(int,arg('--motion','16,255,1').split(','))
 shots=[('t%04d'%n,n)for n in range(first,last+1,step)]
else:
 shots=[(k,frames[k] if k in frames else int(k[1:]))for k in arg('--keys',','.join(list(frames)[:-1])).split(',')]
for key,n in shots:
 path=out/(key+'.png')
 if valid(path)and '--overwrite'not in args:continue
 start=time.monotonic();t0=time.process_time()
 sc.frame_set(n);bpy.context.view_layer.update()
 primary=n in (1,4,8)
 w=width or (2400 if primary else 1760)
 sc.render.resolution_x=w;sc.render.resolution_y=int(arg('--height',str(round(w*.625))))
 sc.cycles.samples=spp or (20 if primary else 14)
 sc.cycles.adaptive_threshold=.032 if primary else .036
 sc.render.filepath=str(path)
 bpy.ops.render.render(write_still=True)
 assert valid(path)
 rec=dict(name=key,frame=n,width=w,height=sc.render.resolution_y,spp=sc.cycles.samples,cpu_seconds=round(time.process_time()-t0,3),duration=round(time.monotonic()-start,2))
 with (out/'stats.jsonl').open('a')as f:f.write(json.dumps(rec)+'\n')
 print('DONE',json.dumps(rec),flush=True)
