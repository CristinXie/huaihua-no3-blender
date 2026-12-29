# SPDX-License-Identifier: GPL-3.0-or-later
"""Lecture room access, folded seat volumes, source-linked slides and lighting."""
from pathlib import Path
root=Path(__file__).resolve().parents[1]
audit=root/'upgrade'/'verify.py'
base=audit.read_text(encoding='utf8').split('def routes():')[0]
base=base.replace("print('ROUTE'","print('FORUM'").replace("in (77,87,100)","in (118,120)").replace("01   教学楼","04   图书馆")
base=base.replace('if hi[1]<119. or lo[1]>164. or hi[2]<2. or lo[2]>29. or (lo[0]>-78. and hi[0]<4.):continue','if hi[0]<20 or lo[0]>54 or hi[1]<87 or lo[1]>113 or hi[2]<.7 or lo[2]>13:continue')
base=base.replace('  yield o','  if not o.hide_render:yield o')
exec(compile(base,str(audit),'exec'),globals())
HX=43.462;HY=105.032;HZ=4.781;R=1.032
def one(k):
 a=[o for o in s.objects if o.name.startswith(k)]
 assert len(a)==1,(k,len(a));return a[0]
controller=one('00   学术报告厅操作台')
pans={o['报告厅座面']:o for o in s.objects if '报告厅座面'in o}
backs={o['报告厅椅背']:o for o in s.objects if '报告厅椅背'in o}
assert pans.keys()==backs.keys()==set(a*100+b for a in range(1,10) for b in range(1,17))
slides=[o for o in s.objects if '学术厅画面'in o]
assert len(slides)==3 and one('舞台 · 地形剖面').data==one('210 · 地理投影').data
moveboard=one('舞台 · 移动粉笔板')
lights=[o.data for o in s.objects if o.type=='LIGHT' and o.name.startswith('报告厅 ·') and '参考功率'in o.data]
assert len(lights)>=30,len(lights)
fields=sorted(q for q in controller.keys()if q[:2].isnumeric())
assert len(fields)==6,fields
def clean():
 for i,(o,lo,hi)in enumerate(objects):
  if '报告厅座面'in o:
   trees.pop(o,None)
   b=np.asarray([(o.matrix_world@Vector(q))[:]for q in o.bound_box])
   objects[i]=(o,b.min(0),b.max(0))
def operate(t=109,demo=0,page=1,fold=0,dimmer=100,stage=100,board=1):
 for val,k in zip((demo,page,fold,dimmer,stage,board),fields):controller[k]=float(val)
 controller.update_tag();s.frame_set(t);c.view_layer.update();clean()
 for o in pans.values():
  assert abs(o.rotation_euler.x-(1.276 if demo and t==116 else .01276*fold))<.000003
 for o in slides:
  visible=(2 if demo and t==114 else page)==o['学术厅画面']
  assert o.hide_viewport==o.hide_render!=visible
 assert moveboard.hide_render==moveboard.hide_viewport==bool((demo and t==110)or board==0)
 for d in lights:
  ratio=d.energy/d['参考功率']*100
  if '随屏幕'in d:
   assert abs(ratio-(stage if page or demo and t==114 else 0))<.00017,(d.name,ratio,stage)
  else:assert min(abs(ratio-dimmer),abs(ratio-stage))<.00017
 counts['controls']+=1
def check_room(k,n,x0,x1,y0,y1,z=0.,**kw):
 check(k,n,HX+y0,HX+y1,HY-x1,HY-x0,HZ+z,**kw)
def trials():
 # Start at the lower library plaza, follow the two existing flights.
 for n,run,l,h,base,label in [(14,4.51,0,2.103,1.02,'lower'),(11,3.573,6.228,1.62,3.123,'upper')]:
  for i in range(n):
   xp=21.452+l+run*(i+.5)/n;z=base+h*(i+1)/n
   check('library steps',i,xp-.111,xp+.111,97.139,97.703,z)
   tread((label,i),xp,97.41,z)
 check('porch',1,25.98,27.59,97.122,97.812,3.123)
 check('threshold','library',31.27,33.711,97.12,97.802,HZ)
 check('entrance','foyer',33.167,33.869,96.971,99.209,HZ)
 for i in range(6):
  y=99.313+2.193*(i+.5)/6;z=HZ+.003+R*(i+1)/6
  check('foyer steps',i,33.127,33.897,y-.139,y+.139,z,t=1.97)
  tread(('foyer',i),33.497,y,z)
 check('upper lobby','turn',33.21,33.82,101.658,103.281,HZ+R)
 check('rear entry','doors',33.504,36.054,102.754,103.426,HZ+R)
 check_room('rear','crossing',-3.891,3.791,-7.518,-6.976,R,t=1.903)
 for side in [-1,1]:
  for i in range(9):
   y=1.492-i*.994;z=.129*i;x=3.544*side
   check_room('hall aisle',(side,i),x-.327,x+.327,y-.43,y+.43,z)
   tread(('aisle',side,i),HX+y,HY-x,HZ+z+.001)
  xp=side*5.831
  check_room('stage entry',(side,'across'),3.435*side,5.955*side,2.871,3.487,0)
  check_room('stage entry',(side,'opening'),xp-.266,xp+.266,2.921,5.421,0)
  for i in range(4):
   yy=4.221+1.317+(i+.5)*1.279/4;z=.002+.568*(i+1)/4
   check_room('stage stairs',(side,i),xp-.321,xp+.321,yy-.123,yy+.123,z)
   tread(('stage',side,i),HX+yy,HY-xp,HZ+z)
  check_room('stage entry',(side,'upper'),xp-.318,xp+.318,6.912,7.667,.57)
  check_room('stage turn',(side,'threshold'),xp,side*3.346,7.018,7.658,.57,t=2.031,f=.021)
  check_room('stage turn',(side,'rear'),side*3.799,side*.493,6.917,7.632,.57)
  for dist in [5.558,5.041,4.443,3.356,2.631,.873]:
   tread(('stage floor',side,dist),HX+7.291,HY-dist*side,HZ+.57)
 check_room('front lip','across',-4.786,4.785,2.759,3.421)
 check_room('stage','front',-1.996,1.996,4.444,7.778,.57)
 for i,o in backs.items():
  row=i//100-1;x=o.location.x;y=o.location.y;z=HZ+row*.129
  center,name,pt=ray((x,y,z+.033),(0,0,-1),.08)
  if not pt or abs(pt.z-z)>.006:issue('chair support',i,name,pt)
  counts['seat support']+=1
def flip():
 # Test detailed contact around the rear seat, the left end, the aisle,
 # both front writing-table joints and side columns. Remote repeated chairs
 # share this mesh. Their matrices and floor contact are verified separately.
 keys=sorted(pans)if '--all'in sys.argv else [101,102,103,104,106,109,113,114,116,201,304,306,407,509,604,816,901,904,911,916]
 n=10 if '--fast'not in sys.argv else 2
 for j in range(n+1):
  operate(page=j%3,fold=j*100/n,dimmer=15+j*10,stage=115-8*j,board=j%2)
  for no in keys:
   o=pans[no];m=tree(o)
   lo,hi=next((a,b)for obj,a,b in objects if obj==o)
   for other in local(lo,hi):
    if other==o:continue
    ov=m.overlap(tree(other))
    if not ov:continue
    # Contact at the steel pivot and crossbar is intentional.
    if '椅背'in other.name or '扶手'in other.name:
     hits=[]
     for i,k in ov:
      p=o.data.loop_triangles[i].center
      if math.hypot(p.y,p.z)>.059:hits.append((i,k))
     if not hits:continue
     ov=hits
    a,b=ov[0];p=o.matrix_world@o.data.loop_triangles[a].center
    issue('seat movement',(j,no),other.name,len(ov),rounded(p))
   counts['pan sweep']+=1
def views():
 for k in sorted(s.timeline_markers,key=lambda k:k.frame):
  if k.frame<109:continue
  operate(t=k.frame,demo=1)
  o=k.camera;p=o.location.copy();d=o.rotation_euler.to_quaternion()@Vector((0.,0.,-1.))
  check('camera',k.frame,p.x-.042,p.x+.042,p.y-.042,p.y+.042,p.z-.06,t=.117,f=.003)
  v,hit,q=ray(p,d,35.)
  log('VIEW',k.frame,round(v,3),hit)
  if v<.205:issue('obstructed',k.frame,hit,q)
operate();trials();views();flip()
log('SUMMARY',dict(counts),len(errors),'conflicts',len(trees),'mesh trees')
if strict:assert not errors,errors[:3]
log('COMPLETE',sum(counts.values()),'checks',len(errors),'issues')
