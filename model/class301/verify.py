# SPDX-License-Identifier: GPL-3.0-or-later
"""Read-only integration checks after the classroom-dressing pass.
Run with Blender --disable-autoexec in classroom, campus and five-scene builds."""
import bpy,sys,time,math,numpy as np
from collections import Counter
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import degrees
s=bpy.context.scene;d=bpy.data;c=bpy.context
tic=time.monotonic()
def out(*args):print('ROOM301',round(time.monotonic()-tic,2),*args,flush=True)
def one(prefix,pool=None):
 hits=[o for o in (s.objects if pool is None else pool)if o.name.startswith(prefix)]
 assert len(hits)==1,(prefix,len(hits));return hits[0]
def close(a,b,eps=.0001):assert abs(a-b)<eps,(a,b)
def update(*objects):
 for ob in objects:ob.update_tag()
 c.view_layer.update()
def mpos(ob):return ob.matrix_world.translation.copy()
def xyz(x):return [round(a,4)for a in x]
assert not bpy.app.autoexec_fail
mark={m.frame:m.camera for m in s.timeline_markers if m.camera}
assert len(mark)in(144,146,188,190)
for i in range(125,137 if 135 in mark else 135):assert mark[i]['对应房间']==301
assert mark[301]['课堂']=='语文 · 短歌行'
assert any('2019年秋季高一招生简章'in t.as_string() and '第 133 帧'in t.as_string()for t in d.texts)
assert not any('301      物理 · 匀速运动'in t.as_string()for t in d.texts)
ctl=one('00   301 语文课堂')
panels=[o for o in s.objects if o.get('窗侧')in('北窗','廊窗')and o.get('课堂')=='301']
assert Counter(p['窗侧'] for p in panels)=={'北窗':4,'廊窗':2}
energies={one('301 · '+name,(o for o in s.objects if o.type=='LIGHT')):en for name,en in [('黑板灯',45.2),('顶棚反射',181.),('北窗透光',127.)]}
def expected(north,gallery,level):
 for o in panels:
  k=o.data.shape_keys.key_blocks['合帘'];v=north if o['窗侧']=='北窗' else gallery
  close(k.value,v)
  assert len(k.data)>1400 and len(o.data.shape_keys.key_blocks)==2
 for l,en in energies.items():close(l.data.energy,en*level,.002)
def setscene(f):s.frame_set(f);update();assert s.camera==mark[f]
setscene(125);expected(.973,.583,1.)
setscene(126);expected(0.,0.,1.)
setscene(301);expected(.76,.13,1.)
for f,a,b,h in [(125,0,100,170),(126,100,0,0),(129,36,57,35),(130,74,33,152),(131,100,100,85),(132,0,0,33),(133,50,50,71),(134,76,13,100)]:
 for idx,x in enumerate((0,a,b,h)):ctl[sorted(k for k in ctl.keys() if k[:2].isdigit())[idx]]=float(x)
 update(ctl);setscene(f)
 expected(a*.01,b*.01,h*.01)
ctl['00  机位预设']=1.;update(ctl)
out('CURTAINS',len(panels),'LIGHTS',len(energies),'11 states')
if 135 in mark:
 ids=sorted(k for k in ctl.keys()if k[:2].isdigit())
 assert len(ids)==9 and '第 135 帧' in next(t.as_string()for t in d.texts if '301 与走廊自习桌'in t.name)
 moving=[ob for ob in s.objects if ob.get('教室')==301 and ob.get('动作')=='平移']
 fans=[ob for ob in s.objects if ob.get('教室')==301 and ob.get('动作')=='旋转']
 hands=[ob for ob in s.objects if ob.get('周期（秒）')in(43200.,3600.,60.)]
 assert (len(moving),len(fans),len(hands))==(2,4,3)
 assert sorted(ob['行程']for ob in moving)==[-1.149,1.149]
 def panel_tree(obj):
  me=obj.data;mt=obj.matrix_world
  return BVHTree.FromPolygons([mt@v.co for v in me.vertices],[tuple(p.vertices)for p in me.polygons])
 static={ob.name:panel_tree(ob) for ob in s.objects if ob.name.startswith(('301 · 内嵌教学屏','301 · 江天明月','301 · 短歌行  /','301 · 左侧定板','301 · 右侧定板'))}
 assert len(static)==7,len(static)
 def motion(fr,preset,level,speed,h,m,rate):
  for i,v in [(0,preset),(4,level),(5,speed),(6,h),(7,m),(8,rate)]:ctl[ids[i]]=float(v)
  update(ctl);s.frame_set(fr);update()
  for o in fans:close(o.rotation_euler.z,o['初始方位']-(fr-1)*speed*math.tau*o['相对转速']/(60*24),.00017)
  for o in hands:close(o.rotation_euler.y,(3600*h+60*m+rate*(fr-1)/24)*math.tau/o['周期（秒）'],.00095)
  extra={}
  for o in moving:
   frac=1. if fr==135 and preset else level/100.
   close(mpos(o).y,o['初始纵坐标']+o['行程']*frac,.000028)
   bvh=panel_tree(o)
   for other,tree in {**extra,**static}.items():assert not tree.overlap(bvh),(fr,level,other,o.name)
   extra[o.name]=bvh
 for args in [(1,1,0,52,10,26,1),(125,1,0,52,10,26,1),(135,1,0,52,10,26,1),(136,1,0,52,10,26,1),(135,0,0,0,0,0,0),(611,0,100,180,23,59,120)]:motion(*args)
 for u in range(0,101,5):motion(135,0,u,u,9,34,0.)
 motion(134,1,0,52,10,26,1)
 out('EQUIPMENT','28 states, 2 runners over 7 fixed parts, 4 rotors, 3 driven hands')
std=one('00   普通教室操作台')
front=one('301 · 前门 · 可开启');back=one('301 · 后门 · 可开启')
def doors(a,b):
 close(degrees(front.rotation_euler.z),a);close(degrees(back.rotation_euler.z),-b)
setscene(132);doors(0,0)
setscene(133);doors(90,0)
std['05  机位演示']=0.;update(std);doors(0,0)
front['01  本门开角']=37.;back['01  本门开角']=25.;update(front,back);doors(37,25)
std['05  机位演示']=1.;update(std);doors(90,25)
std['02  指定房间']=301.;std['00  联动']=1.
for q in [0.,17.,30.,47.,59.,81.,90.]:
 std['03  普通前门']=q;std['04  普通后门']=90.-q;update(std);doors(q,90.-q)
std['02  指定房间']=303.;update(std);doors(37,25)
front['01  本门开角']=0.;back['01  本门开角']=0.
std['02  指定房间']=0.;std['00  联动']=0.;std['03  普通前门']=90.;std['04  普通后门']=90.
update(front,back,std);doors(90,0)
setscene(134);doors(0,0)
out('DOORS','personal, camera staging, room selector, 0 to 90 degrees')
desk,chair,work=[one('301 外廊 · '+a) for a in ('蓝色自习桌','书写椅','光学作图练习')]
group=(desk,chair,work)
assert chair.parent==desk and work.parent==desk and not desk.parent
a,b,w=[mpos(o)for o in group]
step=Vector((.361,-.132,.027));desk.location+=step;update(desk)
for o,v in zip(group,(a,b,w)):close((mpos(o)-v-step).length,0.)
desk.location-=step;update(desk);close((mpos(work)-w).length,0.)
out('WRITING DESK',xyz(mpos(desk)),xyz(mpos(chair)),xyz(mpos(work)))
# Use a grid around the centre of the actual camera, respecting optical
# shift. Inspect nearby objects only and ignore empties and annotations.
def inspection(frame):
 setscene(frame);cam=s.camera;campos=mpos(cam);q=cam.matrix_world.to_quaternion()
 lens=cam.data.lens;shift=cam.data.shift_y;w=cam.data.sensor_width/lens
 rays=[q@Vector((x*w,(y+shift)*w,-1.)).normalized()for y in (-.188,0.,.188)for x in (-.298,0.,.298)]
 outpoints=[];deps=c.evaluated_depsgraph_get()
 for direction in rays:
  hit,pt,normal,face,ob,matrix=s.ray_cast(deps,campos,direction,distance=65.)
  outpoints.append(((pt-campos).length,ob.name)if hit else(99.,'sky'))
 mn=min(outpoints)
 out('RAY',frame,'centre',round(outpoints[4][0],3),outpoints[4][1],'closest',round(mn[0],3),mn[1])
 return min(p[0]for p in outpoints),outpoints[4]
results={fr:inspection(fr)for fr in (301,*range(125,137 if 135 in mark else 135))}
if '--soft' not in sys.argv:
 assert all(m>.14 for m,x in results.values()),results
 assert results[133][1][0]>2.25,results[133]
 if 135 in mark:
  assert any(k in results[135][1][1] for k in ['江天明月','教学屏','读诗']),results[135]
  assert any(k in results[136][1][1] for k in ['题字','黑盘','挂钟']),results[136]
 assert '301'in results[129][1][1] and '301'in results[131][1][1]
assert not bpy.app.autoexec_fail
out('PASS')
