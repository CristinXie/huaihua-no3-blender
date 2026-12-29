# SPDX-License-Identifier: GPL-3.0-or-later
"""Geometry-based tests for the main block. Sweep 102 door leaves through
their full angles, check stairs, room thresholds and paths. No scene edits saved."""
from pathlib import Path
from math import radians
root=Path(__file__).resolve().parents[1]
audit=root/'upgrade'/'verify.py'
geom=audit.read_text(encoding='utf8').split('def routes():')[0]
geom=geom.replace("print('ROUTE'","print('DOOR'").replace("in (77,87,100)","in (100,108,116,118,120)").replace(" or (lo[0]>-78. and hi[0]<4.)","")
exec(compile(geom,str(audit),'exec'),globals())
def one(k):
 a=[o for o in s.objects if o.name.startswith(k)];assert len(a)==1,(k,len(a))
 return a[0]
controller=one('00   普通教室操作台')
leaves=[o for o in s.objects if '普通教室'in o]
leaves.sort(key=lambda o:o.name)
assert len(leaves)==102
assert set(o['普通教室'] for o in leaves)==set(f*100+i for f in range(2,7) for i in range(1,12))-{202,203,204,210}
home={o:o['01  本门开角']for o in leaves}
fields=sorted(q for q in controller.keys()if q[:2].isnumeric())
assert len(fields)>=6
def setlink(mode=1,f=0,n=0,front=90,rear=90,demo=0,t=8):
 for k,val in zip(fields,[mode,f,n,front,rear,demo]):controller[k]=float(val)
 controller.update_tag();s.frame_set(t);c.view_layer.update()
 for o in leaves:
  e=o['普通教室']
  selected=n==e if n else f==0 or f==(e//100)
  sg=1 if o['门位']=='前门'else -1
  angle=((front if sg>0 else rear)if mode and selected else (90 if not mode and demo and 101<=t<=108 and e in (304,305,610) else home[o]))
  ang=radians((-90 if e%100>=9 else 0)+sg*angle)
  assert abs(o.rotation_euler.z-ang)<.0000025,(o.name,mode,t,angle,o.rotation_euler.z)
  assert (o.matrix_world.translation-o.location).length<.00004
  trees.pop(o,None)
 counts['selection states']+=1
def positions():
 setlink(0)
 for f in range(2,7):setlink(1,f,0,44,87)
 for n in [201,202,203,204,205,209,210,305,311,504,608,611]:setlink(1,4,n,89,46)
 if s.frame_end>100:
  for f in (100,101,104,108,109):setlink(0,demo=1,t=f)
 for i,o in enumerate(leaves):
  v=i%90+.125;home[o]=o['01  本门开角']=v;o.update_tag()
 setlink(0)
def sweep():
 around={}
 for o in leaves:
  p=np.asarray(o.location)
  around[o]=list(local(p-[1.,1.,.021],p+[1.,1.,2.124]))
 log('CANDIDATES',len(objects),'bodies',sum(map(len,around.values())),'neighbours')
 steps=20 if '--fast'not in sys.argv else 3
 for i in range(steps+1):
  v=90.*i/steps
  setlink(front=v,rear=v)
  for o in leaves:
   m=tree(o)
   for other in around[o]:
    if other==o:continue
    ov=m.overlap(tree(other))
    if ov:
     # Hinge screws enter the post, and the fixed strike touches the latch.
     if '门套、合页和插座'in other.name:
      hits=[]
      for j,k in ov:
       p=o.matrix_world@o.data.loop_triangles[j].center
       if (p.xy-o.location.xy).length>.071 and abs(p.z-o.location.z-1.0)>.12:hits.append((j,k))
      if not hits:continue
     a,b=ov[0]
     p=o.matrix_world@o.data.loop_triangles[a].center
     r=other.matrix_world@other.data.loop_triangles[b].center
     issue('hinge sweep',(i,o.name),other.name,len(ov),rounded(p),rounded(r))
   counts['leaf sweep']+=1
  if i in (0,4,10,16,steps):log('PROGRESS',i,'of',steps,len(errors))
def passages():
 setlink()
 # Locate the clear width at handle height. The handle projects 129 mm
 # away from the hinge and travels with the door. Update moving bounds.
 for i,(ob,lo,hi) in enumerate(objects):
  if ob in home:
   box=np.asarray([(ob.matrix_world@Vector(p))[:]for p in ob.bound_box])
   objects[i]=(ob,box.min(0),box.max(0))
 for o in leaves:
  n=o['普通教室'];sg=1 if o['门位']=='前门'else -1;east=n%100>=9
  x,y,z=o.location;z-=.018
  if east:
   y+=sg*.458;x+=.131
   check('entry',n,x-1.174,x+.531,y+sg*.064-.371,y+sg*.064+.371,z)
   check('entry cross',n,x-1.429,x-.505,y+sg*.064-.371,y+sg*.064+.371,z)
  else:
   y+=.131;x-=sg*.458
   check('entry',n,x-sg*.064-.371,x-sg*.064+.371,y-1.179,y+.517,z)
   check('entry cross',n,x-sg*.064-.371,x-sg*.064+.371,y-1.477,y-.652,z)
  d,name,pt=ray((x,y,z+.126),(0,0,-1),.219)
  if not pt or not z-.012<pt.z<z+.034:issue('sill',n,name,pt)
  counts['threshold']+=1
 for f in range(2,7):
  z=6.4+(f-2)*3.72
  check('south hall',f,-81.75,-43.511,152.327,153.196,z)
  check('south hall',f,-27.591,10.162,152.327,153.196,z)
  check('east wing',f,8.691,9.556,123.089,152.606,z)
 for k in list(s.timeline_markers):
  if 100<k.frame<=108:
   vp=k.camera;eye=vp.location
   pt,hit,ob=ray(eye,vp.rotation_euler.to_quaternion()@Vector((0,0,-1)),36)
   if pt<.205:issue('camera',k.frame,hit,ob)
   check('camera eye',k.frame,eye.x-.056,eye.x+.056,eye.y-.056,eye.y+.056,eye.z-.097,.201,.002)
   log('VIEW',k.frame,round(pt,3),hit)
def core_steps():
 for wing in (-1,1):
  x=-35.5+wing*(7.38+2*9.12+3.45*.5)
  for level in range(1,7):
   h=4.08 if level==1 else 3.72
   a=2.32 if level==1 else 6.4+3.72*(level-2)
   ns=12 if level==1 else 11
   check('internal landing',(wing,level),x-1.165,x+1.165,160.939,161.682,a+.5*h,t=1.968)
   for side in (-1,1):
    xp=x+side*.817
    for i in range(ns):
     z=a+(.5*h if side>0 else 0)+(i+1)*(.5*h/ns)
     t=(i+.5)/ns
     y=155.64+5.03*(t if side<0 else 1.-t)
     key=(wing,level,side,i)
     check('internal tread',key,xp-.308,xp+.308,y-.162,y+.162,z,t=1.964)
     tread(key,xp,y,z)
    a0=a if side<0 else a+h
    check('internal thresholds',(wing,level,side),xp-.298,xp+.298,154.533,155.575,a0,t=1.958)
   for ab in [-.792,.0,.792]:tread((wing,level,'landing'),x+ab,161.339,a+h*.5)
if '--core'in sys.argv:core_steps()
else:positions();sweep();passages();core_steps()
log('SUMMARY',dict(counts),len(errors),'conflicts',len(trees),'mesh trees')
if strict:assert not errors,errors[:3]
log('COMPLETE',sum(counts.values()),'checks',len(errors),'issues')
