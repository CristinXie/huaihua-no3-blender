# SPDX-License-Identifier: GPL-3.0-or-later
"""Fit the crest of the gate road to the new asphalt outside Tonglin. Use real, broad speed-bump feet."""
import bpy, math
from math import sin,cos,radians,copysign
D=bpy.data
def grade(y):
 t=min(1,max(0,(y+31.)/91.))
 return -4.18+(t*t*(3-2*t))*4.36
def streetX(y):return -96.55+(y+35)*.036
def roadline(y):
 # Cubic Hermite at both ends. A small crossfall remains at the junction.
 y0=45.172;y1=54.481
 if y<=y0:return grade(y)+.012
 if y>y1:return .214
 t=min(1.,(y-y0)/(y1-y0));h=y1-y0
 return ((2*t-3)*t*t+1)*(grade(y0)+.012)+((t-2)*t+1)*t*h*.03932+(-2*t+3)*t*t*.214+(t-1)*t*t*h*.003
def crest():
 bpy.context.view_layer.update()
 o=D.objects['入校路 · 上坡地面与人行带']
 W=o.matrix_world.copy();I=W.inverted_safe();m=o.data
 keys={vi:m.materials[p.material_index].name.rsplit('  ·  ',1)[-1]for p in m.polygons for vi in p.vertices}
 count=0;hits=0;theta=radians(-2.061)
 for v in m.vertices:
  p=W@v.co;x,y,z=p;k=keys.get(v.index)
  if k in ('black','yellowline'):
   found=False
   for cy in (-21.702,11.623,42.867):
    dz=z-grade(cy)
    if abs(y-cy)>.28 or min(abs(dz-.046),abs(dz-.087))>.00035:continue
    lateral=(y-cy)*cos(theta)-(x-streetX(cy))*sin(theta)
    assert abs(abs(lateral)-.1315)<.0001
    delta=copysign(.076 if dz>.06 else .158,lateral)-lateral
    p.x-=sin(theta)*delta;p.y+=cos(theta)*delta
    p.z=grade(p.y)+.012+(.043 if dz>.06 else -.006)
    v.co=I@p;hits+=1;found=True;break
   if found:continue
  if not 45.18<y<54.:continue
  if min(abs(y-val) for val in [47.348,47.933,49.523,51.699,53.874])>.002:continue
  height=roadline(y)-grade(y)-.012
  p.z+=height;count+=1
  v.co=I@p
 assert hits==384 and count>70,(hits,count)
 m.update();assert not m.validate()
 o['入口坡顶']='车行面在书屋旁接入平坡，减速带下缘与路面相接。'
 print('GRADE',o.name,'surface',count,'speed cushions',hits,flush=True)
 # Short taper between the two surveyed pavement meshes. The fork slab is kept below this overlay.
 a=-35.322+41*95.723/44;b=54.481
 p=roadline(a);q=.214
 x0=streetX(a)-3.22;x1=streetX(a)+3.216
 X0=-99.245+(60.42-b)*.078+(55.763-b)*1.681+.083
 X1=-91.065+min(.952,(60.42-b)*.159)
 xy=[(x0,a,p),(x1,a,p),(X1,b,q),(X0,b,q)]
 vs=[(x,y,z-.069)for x,y,z in xy]+xy
 faces=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
 for i,(ua,ub,wa,wb) in enumerate([(x0+.248,x0+.325,X0+.154,X0+.264),(x1-.269,x1-.192,X1-.382,X1-.294)]):
  n=len(vs)
  vs.extend([(ua,a,p+.013),(ub,a,p+.013),(wb,b,q+.011),(wa,b,q+.011)])
  faces.append(tuple(range(n,n+4)))
 me=D.meshes.new('入校路 · 坡顶找平层和边线')
 me.from_pydata([(x-streetX(a),y-a,z-p)for x,y,z in vs],[],faces)
 me.materials.append(next(x for x in m.materials if x.name.endswith('  ·  tarmac')))
 me.materials.append(next(x for x in m.materials if x.name.endswith('  ·  stripe')))
 for f in list(me.polygons)[-2:]:f.material_index=1
 me.update();assert not me.validate()
 patch=D.objects.new('入校路 · 坡顶沥青与侧线接缝',me)
 patch.location=(streetX(a),a,p)
 o.users_collection[0].objects.link(patch)
 bpy.context.view_layer.update()
