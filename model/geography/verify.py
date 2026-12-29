# SPDX-License-Identifier: GPL-3.0-or-later
"""Reopen without auto-run. Inspect real triangles, stair levels and 210's controls."""
from pathlib import Path
from math import pi,tau,radians,cos,sin
from mathutils import Matrix
root=Path(__file__).resolve().parents[1]
audit=root/'upgrade'/'verify.py'
# Use exactly the same clearance and winding conventions as the campus.
geom=audit.read_text(encoding='utf8').split('def routes():')[0].replace('hi[1]<119.','hi[1]<116.').replace("print('ROUTE'","print('TEST'")
exec(compile(geom,str(audit),'exec'),globals())
assert len(s.timeline_markers)in (100,118) and s.frame_end==len(s.timeline_markers)
def one(k):
 t=[o for o in s.objects if o.name.startswith(k)]
 assert len(t)==1,(k,len(t))
 return t[0]
def step(n):
 s.frame_set(n);c.view_layer.update()
def units():
 a=7.85;b=116.908;u=a+6.413;run=6.413-1.871;v=b+3.831
 for f in range(1,7):
  z=2.32 if f==1 else 6.4+3.72*(f-2)
  h=4.08 if f==1 else 3.72
  # The horizontal crossing at the top and foot of every flight.
  check('south corner',f,8.70,9.49,b+6.09,b+9.389,z)
  check('north pass',f,8.74,15.676,b+6.007,b+6.74,z)
  check('lobby',f,14.77,15.536,b+.929,b+6.547,z)
  check('washbasins',f,15.307,19.807,b+2.587,b+4.591,z)
  for x,y in [(15.158,b+5.761),(13.462,b+6.273),(9.183,b+6.24),(19.11,b+3.733)]:
   d,name,pt=ray((x,y,z+.201),(0,0,-1),.351)
   if not pt or abs(pt.z-z)>.029:issue('walkway',f,(x,y,z),name,pt)
   counts['hall surface']+=1
  if f==6:continue
  n=12 if f==1 else 11
  check('turn',f,8.393,9.42,v-1.404,v+1.324,z+h/2)
  tread((f,'platform'),8.904,v,z+h/2+.021)
  for side in (-1,1):
   for i in range(n):
    t=(i+.5)/n
    x=u-run*(t if side<0 else 1-t)
    y=v+side*.912
    height=z+.012+(h/2 if side>0 else 0.)+(i+1)*h/(2*n)
    label=(f,side,i+1)
    tread(label,x,y,height)
    check('new step',label,x-.152,x+.152,y-.348,y+.348,height)
def classpaths():
 z=6.4
 check('terrace',210,8.679,9.493,123.039,152.6,z)
 X=15.037;Y=137.645
 for d in [-1,1]:
  y=Y+3.627*d
  check('210 door',d,9.174,11.43,y-.296,y+.296,z)
  x=11.371
  check('210 aisle',d,x-.261,x+.262,137.48,y,z)
 # Front aisle is bounded by the lectern step. Test above its leading trim.
 check('front crossing',210,11.247,18.719,Y-2.538,Y-2.156,z,t=1.917,f=.128)
 check('rear crossing',210,11.431,18.621,Y+3.652,Y+4.131,z)
 check('central aisle',210,14.882,15.418,Y-2.368,Y+3.914,z)
 for i,p in enumerate([(10.671,Y-3.627),(10.671,Y+3.627),(15.131,Y-.044),(15.172,Y+3.782),(15.128,Y-2.29)]):
  d,name,pt=ray((*p,z+.19),(0,0,-1),.317)
  counts['210 floor']+=1
  if not pt or abs(pt.z-z)>.025:issue('210 floor',i,name,p)
def eyetest():
 for item in sorted(s.timeline_markers,key=lambda x:x.frame)[87:100]:
  step(item.frame);cam=s.camera
  assert cam==item.camera and abs(cam['exposure']-s.view_settings.exposure)<.0001
  eye=cam.matrix_world.translation
  for o in list(trees):
   if o.get('教学部件')in ('地貌','地球仪','等高线','吊扇'):del trees[o]
  aim=cam.matrix_world.to_quaternion()@Vector((0,0,-1))
  d,name,pt=ray(eye,aim,11.92)
  closest=(10.,'')
  for o in local(np.asarray(eye)-.739,np.asarray(eye)+.739):
   pt,no,i,dist=tree(o).find_nearest(eye)
   if pt:closest=min(closest,(dist,o.name))
  counts['210 camera']+=1
  log('CAMERA',item.frame,round(closest[0],3),closest[1][:16],round(d,3),name and name[:24])
  if closest[0]<.055 or d<.197:issue('camera',item.frame,closest[1],closest[0],d)
 step(8)
def trial():
 ctrl=one('00   东翼地理课操作台')
 keys={k[:2]:k for k in ctrl.keys()};original={k:ctrl[k]for k in ctrl.keys()}
 assert len(keys)==10
 def setp(vals):
  for k,v in vals.items():ctrl[keys[k]]=float(v)
  ctrl.update_tag()
 def role(k):return [o for o in s.objects if o.get('教学部件')==k]
 for k,n in [('吊扇',4),('门扇',2),('布帘',4),('课桌',56),('座位',56),('背包',12),('地貌',1),('等高线',1),('地球仪',1),('投影图',1),('投影幕',1),('配重杆',1)]:
  assert len(role(k))==n,(k,len(role(k)),n)
 relief=role('地貌')[0];iso=role('等高线')[0];world=role('地球仪')[0];print0=role('投影图')[0];canvas=role('投影幕')[0];bar=role('配重杆')[0]
 fixtures=[o for o in s.objects if o.type=='LIGHT' and o.name.startswith('210 ·')and '参考功率'in o.data]
 assert len(fixtures)==13,len(fixtures)
 sunAxis=Vector((-sin(radians(23.44)),0,cos(radians(23.44))))
 def near(v,w):assert abs(v-w)<.00003,(v,w)
 for frame,expected in [(91,1.),(92,5.45),(93,3.25),(94,3.25)]:
  step(frame)
  near(relief.scale.z,expected);near(iso.scale.z,expected)
  to_surface=world.rotation_quaternion@Vector((sin(radians(110)),-cos(radians(110)),0))
  if frame in (93,94):near(to_surface.y,1. if frame==93 else -1.)
 setp({'00':0})
 for i in range(21):
  a=i/20.
  setp({'01':1+5*a,'02':i%2,'03':-180+360*a,'04':90*a,'05':90*(1.-a),'06':110.*a,'07':100*a,'08':100*a,'09':150*a})
  step(92)
  near(relief.scale.z,1+5*a);near(iso.scale.z,1+5*a)
  assert iso.hide_render==iso.hide_viewport==bool(1-i%2)
  axis=world.rotation_quaternion@Vector((0,0,1))
  assert (axis-sunAxis).length<.000007
  ang=radians(-180+360*a)
  q=world.rotation_quaternion@Vector((sin(ang),-cos(ang),0))
  near(q.y,1.)
  for o in role('布帘'):near(o.data.shape_keys.key_blocks['闭合'].value,a)
  assert print0.hide_render==print0.hide_viewport==(a<.99995)
  near(canvas.scale.z,.001+.999*a)
  near(bar.location.z,7.405+1.6014*(1.-a))
  near(min((canvas.matrix_world@Vector(corner)).z for corner in canvas.bound_box),bar.location.z-.002)
  for o in fixtures:near(o.data.energy/o.data['参考功率'],1.5*a)
  # Sweep both hinge volumes against every nearby fixed element.
  for leaf in role('门扇'):
   measure=90.*a if leaf.name.endswith('前门')else -(1-a)*90.
   near(leaf.rotation_euler.z,radians(measure-90))
   trees.pop(leaf,None)
   bounds=np.asarray([(leaf.matrix_world@Vector(pt))[:]for pt in leaf.bound_box])
   for other in local(bounds.min(0),bounds.max(0)):
    if other==leaf or other.get('教学部件')=='门扇':continue
    ov=tree(leaf).overlap(tree(other))
    if ov:
     if other.name.startswith('210 · ')and '贴脸、锁舌'in other.name:
      # The hinge and catch plate intentionally share their contact line.
      hits=[]
      for j,k in ov:
       p=leaf.matrix_world@leaf.data.loop_triangles[j].center
       if (p.xy-leaf.location.xy).length>.055 and abs(p.z-7.418)>.11:hits.append((j,k))
      if not hits:continue
     issue('leaf vs fixed',(i,leaf.name),other.name,len(ov))
   counts['210 doors']+=1
  counts['210 mechanisms']+=1
 for k,v in original.items():ctrl[k]=v
 ctrl.update_tag();step(8)
units();classpaths();eyetest();trial()
log('SUMMARY',dict(counts),len(errors),'conflicts',len(trees),'mesh trees')
if strict:assert not errors,errors[:3]
log('COMPLETE',sum(counts.values()),'checks',len(errors),'issues')
