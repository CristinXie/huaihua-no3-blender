# SPDX-License-Identifier: GPL-3.0-or-later
"""Finally resolved from the full-size reverse view: the south planter, small sign, glazing and open basketball truss."""
from pathlib import Path
from contextlib import contextmanager
from functools import lru_cache
from math import *
from mathutils import Vector, Matrix
import bpy,bmesh,sys,numpy as np,random,os
D=bpy.data;C=bpy.context
R=Path(__file__).resolve().parent
U=R.parent;HOME=U.parent;ASSETS=HOME/'assets'
args=sys.argv[sys.argv.index('--')+1:]
model='--save' in args
trial=int(args[0])
def link(o,c):c.objects.link(o);return o
def unlinked(m,name):return D.objects.new(name,m)
def seq(a,b,n):return [a+(b-a)*i/max(n-1,1)for i in range(n)]
RNG=random.Random(291108)
exec((R/'paint.py').read_text(encoding='utf8'))
exec((HOME/'src'/'geom.py').read_text(encoding='utf8'))
here=D.collections.new('05   西南角 · 桂花、花台与布告栏')
next(c for c in D.collections if c.name.startswith('G7   围墙')).children.link(here)
here.color_tag='COLOR_04'
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in D.materials}
def plate(x,y,z,w,h,b,t,m,back=None):
 if back:box(x,y+.5*t,z,w,t,h,back)
 for sign in [-1,1]:
  box(x+sign*(w-b)*.5,y,z,b,t,h,m)
  box(x,y,z+(.5+.5*sign)*(h-b),w-2*b,t,b,m)
def corner():
 with part('高三部 · 操场西南角树池与石座',.016):
  for w,d,z,h,r,m in [(3.277,5.143,4.364,.218,.606,'granite'),(3.318,5.186,4.573,.084,.627,'steps'),(3.035,4.899,4.653,.015,.497,'moss')]:
   slab(rounded(116.102,78.997,w,d,r,9),z,h,m)
  for dia in [-.763,.642]:
   box(117.466,79.142+dia,4.662,.425,1.262,.076,'granite')
  for dir in [-1,1]:
   for i in range(5):
    box(116.09+dir*1.647,77.267+i*.887,4.392,.014,.019,.198,'darkalu')
 with part('西南角 · 白色悬臂庭院灯和接线盖',.003):
  x=117.552;y=78.624
  cyl(x,y,4.672,.126,.31,'silverTrim',14,.084)
  cyl(x,y,4.741,.071,4.112,'oldWhite',14,.043)
  for dh in [5.126,8.661,8.824]:cyl(x,y,dh,.08 if dh<6 else .057,.033,'silverTrim',14)
  rod((x,y,8.816),(x+.436,y+.179,8.912),.036,'oldWhite',10)
  rod((x,y,8.544),(x+.296,y+.124,8.871),.023,'steelGrey',8)
  with frame(x+.552,y+.24,0,22.01):
   box(0,0,8.851,.501,.261,.093,'oldWhite')
   box(0,0,8.826,.462,.234,.034,'glassFrame')
   box(.0,0,8.811,.424,.181,.021,'milk')
  for i in range(5):
   a=i*tau/5;cyl(x+.101*cos(a),y+.101*sin(a),4.68,.014,.114,'sash',6)
 with part('西南角 · 白石宣传窗与三联展板',.004):
  with frame(114.955,78.126,4.659,90):
   for x in (-1.285,1.285):
    box(x,0,.001,.315,.336,1.934,'steps')
    box(x,0,1.897,.366,.392,.154,'oldWhite')
    box(x,0,.001,.367,.377,.322,'granite')
   box(0,0,.046,2.652,.253,1.76,'oldWhite')
   box(0,-.137,.448,2.289,.052,1.175,'silverTrim')
   box(0,-.163,.479,2.232,.022,1.101,'paper')
   box(0,0,1.77,2.677,.379,.073,'granite')
   box(0,0,1.843,2.694,.375,.06,'oldWhite')
   txt('校园风采',0,-.187,1.477,1.033,.128,'powderRed','song',.023,res=3)
   for j in [-1,0,1]:
    x=j*.726
    box(x,-.179,.539,.672,.02,.808,'powderRed')
    box(x,-.197,.608,.632,.019,.685,'paper')
    box(x,-.208,1.176,.582,.014,.081,'claret')
    for i in range(3):
     for h in range(2):
      box(x+(i-1)*.201,-.214,.897+.129*h,.181,.019,.109,'redBase'if(i+h+j)%4==0 else 'redWest')
     for q in range(5):box(x+(i-1)*.206,-.213,.654+.046*q,.169,.016,.012,'sash')
 for j,(x,y,key,scale,ratio) in enumerate([(116.14,78.078,'桂树 · 近景 1',.481,.836),(115.643,80.576,'常绿灌木 · 组团 2',1.865,1.079)]):
  place_mesh(D.meshes[key],'西南角 · '+('桂树' if not j else '修剪冬青'),(x,y,4.627),.48 if j else 2.683,(scale*ratio,scale*ratio,scale),here)
 for i in range(9):
  x=117.064 if i in (0,1,2,3) else (115.617+(i-4)*.307);y=(77.068+i*.832) if i<4 else (80.997+.205*cos(i*1.34))
  w=.87+.219*cos(.54+i*2.33)
  place_mesh(D.meshes['常绿灌木 · 组团 '+str(i%3+1)],'西南角 · 沿花台冬青',(x,y,4.654),i*.747,(w,.86*w,.594+.158*sin(i*.91)),here)
 # A lower continuation of the same planting, short of the approach from the passage.
 with part('西南角 · 低花池与球形灌木的石边',.009):
  slab(rounded(114.974,82.218,2.293,1.502,.385),4.378,.206,'steps')
  slab(rounded(114.974,82.218,2.058,1.297,.302),4.58,.016,'moss')
 for i in [-1,0,1]:
  place_mesh(D.meshes['常绿灌木 · 组团 '+str(i+2)],'西南角 · 冬青球',(114.949+i*.579,82.208,4.582),1.773+i,(1.389,1.237,1.093 if not i else .81),here)
 assert len(here.all_objects)>10
 print('CORNER',len(here.all_objects),flush=True)
def glass():
 tones=[('415A75','456184'),('54769F','47648D'),('80A7D5','6F9DD6'),('A8CAE5','87AED4')]
 mats={}
 for j,t in enumerate(tones,1):
  old=MAT['mirror'+str(j)];new=old.copy();new.name='西楼 · 倒映天光 %02d'%j
  new.diffuse_color=rgba(t[0])
  ramp=next(n for n in new.node_tree.nodes if n.type=='VALTORGB')
  for a,col in zip(ramp.color_ramp.elements,t):a.color=rgba(col)
  mats[old]=new
  new.node_tree.nodes.get('Principled BSDF').inputs['Roughness'].default_value=.195
 for o in D.objects:
  if o.name.startswith('西楼 · ')and o.name.endswith('层 / 门窗和走廊'):
   for j,m in enumerate(o.data.materials):
    if m in mats:o.data.materials[j]=mats[m]
 # Additional daylight at the recessed first floor.
 for q,val in [('西楼廊下 · 场地反照',1731.0),('北翼廊下 · 场地反照',826.)]:
  o=D.objects.get(q)
  if o:o.data.energy=val
def truss():
 oldmesh=geto('配重篮球架 · ').data
 oldlist=[o for o in D.objects if o.type=='MESH' and o.data==oldmesh]
 assert len(oldlist)==4,len(oldlist)
 # The board and hoop stay registered to the painted end line. All four use this editable mesh.
 with asset('revisionHoop','移动篮球架 · 开腹桁架和配重箱',.0023):
  y0=.381
  with frame(0,y0,0):
   box(0,1.221,.041,1.006,2.16,.306,'fernMetal')
   box(0,1.221,.337,1.023,2.181,.049,'fernLight')
   box(0,1.221,.031,1.041,2.214,.069,'fernDark')
   for s in [-1,1]:
    for u in [.343,2.075]:
     rod((s*.446,u,.061),(s*.512,u,.061),.063,'rubber',14)
     rod((s*.503,u,.061),(s*.524,u,.061),.021,'silverTrim',10)
    for yy in [.239,1.531,2.159]:box(.508*s,yy,.052,.018,.126,.203,'fernDark')
    box(s*.378,.432,.355,.121,.313,.13,'fernDark')
    beam((s*.379,.447,.452),(s*.171,.351,1.717),.086,.084,'fernMetal')
    beam((s*.375,1.583,.383),(s*.191,.331,2.139),.052,.057,'fernLight')
    beam((s*.362,2.211,.387),(s*.196,.338,2.247),.053,.064,'fernMetal')
    beam((s*.352,1.283,.852),(s*.356,1.826,.854),.038,.041,'fernMetal')
    box(s*.354,2.171,.367,.138,.228,.086,'fernDark')
   box(0,.353,.368,.292,.313,1.451,'fernMetal')
   box(0,.341,1.758,.244,.28,.447,'fernLight')
   for h in [.444,1.726,1.947]:
    box(0,.357,h,.321,.338,.065,'fernDark')
   beam((-.331,1.712,.817),(.331,1.712,.817),.04,.041,'fernDark')
   for j in [-1,1]:
    for h in [1.787,1.957,2.131]:
     rod((j*.134,.336,h),(j*.159,.336,h),.028,'fernMetal',8)
    box(j*.18,.339,1.942,.095,.166,.346,'fernMetal')
  for s in [-1,1]:
   x=s*.238
   def arm(t,h):return (x,.749-1.237*t,2.036+.846*t+.266*h-.011*t*h)
   for h in [0,1]:beam(arm(0,h),arm(1,h),.052,.067,'fernLight'if h else'fernMetal')
   for j in range(4):
    beam(arm(j/4,j%2),arm((j+1)/4,1-j%2),.041,.044,'fernLight')
   for t in [0.,1.]:
    beam(arm(t,0),arm(t,1),.049,.053,'fernMetal')
   rod((s*.191,.712,2.174),(s*.296,.712,2.174),.065,'fernDark',14)
   rod((s*.292,.712,2.174),(s*.309,.712,2.174),.028,'silverTrim',10)
   beam((x,-.475,2.882),(x,-1.172,2.882),.067,.071,'fernMetal')
   beam((x,-.473,3.132),(x,-1.171,3.094),.063,.069,'fernLight')
   beam((x,-1.079,2.886),(x,-1.079,3.091),.061,.061,'fernMetal')
   beam((x,-.532,3.12),(s*.765,-1.145,3.136),.035,.048,'fernMetal')
   beam((x,-.511,3.109),(s*.778,-1.148,3.87),.024,.024,'fernLight')
  for y,z in [(.726,2.082),(-.48,2.901),(-.48,3.126),(-1.11,2.898)]:
   beam((-.237,y,z),(.237,y,z),.054,.051,'fernMetal')
  board=(U/'sports.py').read_text(encoding='utf8').split('  # Real transparent backboard')[1].split(" with asset('outdoorFloor'")[0].split('\n',1)[1]
  import textwrap
  board=textwrap.dedent(board).replace('2.639','2.679').replace('2.628','2.668').replace('2.748','2.761')
  exec(board,globals())
 me=LIB['revisionHoop'][0]
 for ob in oldlist:
  ob.data=me
  ob['结构']='固定篮板与篮圈位置，钢制伸臂、斜撑、圆销与移动配重箱。'
 assert not me.validate()
 print('HOOPS',len(oldlist),len(me.polygons),flush=True)
 if oldmesh.users==0:D.meshes.remove(oldmesh)
 for key,c in [('fernMetal','68A07C'),('fernLight','93C8A3'),('fernDark','48705A'),('ropePink','E75D75')]:
  q=MAT[key];q.diffuse_color=rgba(c);q.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=rgba(c)
def vinyl():
 for o in D.objects:
  if o.name.startswith('外场线 · '):
   o.visible_shadow=False;o.location.z-=.00137
 for key,c0,c1 in [('serviceGreen','456965','577A73'),('serviceRed','B8505E','D6797F'),('serviceOrange','DC8E2A','EBA646')]:
  mat=MAT[key];t=mat.node_tree;n=t.nodes;link=t.links.new
  bs=n.get('Principled BSDF');bs.location=(669,315);n.get('Material Output').location=(1030,312)
  draw=next(q for q in n if q.type=='VALTORGB')
  for a,h in zip(draw.color_ramp.elements,[c0,c1]):a.color=rgba(h)
  loc=next(q for q in n if q.type=='NEW_GEOMETRY')
  rot=pg(t,'VectorRotate',-988,1042,'球场方向');rot.rotation_type='Z_AXIS';rot.inputs['Angle'].default_value=-radians(7.38)
  link(loc.outputs[0],rot.inputs[0])
  pad=pg(t,'TexBrick',-592,1031,'拼装地胶 · 三十厘米')
  pad.offset=0.
  for k,v in [('Color1',(.76,.76,.76,1.)),('Color2',(1.,1.,1.,1.)),('Mortar',(.44,.44,.44,1.)),('Scale',1.),('Brick Width',.305),('Row Height',.305),('Mortar Size',.00145),('Mortar Smooth',.624)]:pad.inputs[k].default_value=v
  link(rot.outputs[0],pad.inputs['Vector'])
  col=mult(t,draw.outputs[0],pad.outputs[0],.524,-61,649,'拼装色差')
  weave=scalevec(t,rot.outputs[0],(1.0,2.34,1.),-1007,-232,'面层肌理')
  f=noise(t,weave,58.163,2.217,.66,-704,-444,'球场颗粒')
  grain=remap(t,f,.23,.712,.594,1.277,-394,-458,'小颗粒')
  glossy=mult(t,col,grain,.462,281,643,'磨砂拼板')
  link(glossy,bs.inputs['Base Color'])
  mat.diffuse_color=rgba(c0)
def dolayer():
 corner();glass();truss();vinyl()
 assert not any(o.type=='FONT' for o in D.objects)
 for q in list(D.curves):
  if q.users==0 and isinstance(q,bpy.types.TextCurve):D.curves.remove(q)
 for f in list(D.fonts):
  print('FONT AFTER CONVERSION',f.name,f.users,flush=True)
  D.fonts.remove(f,do_unlink=True)
 C.view_layer.update()
def verify_local():
 s=C.scene;rd=s.render
 for view in args[1:]:
  frame=int(view[0]);s.camera=geto('08 · 0%d  '%frame)
  rd.resolution_x=1824;rd.resolution_y=1368;rd.resolution_percentage=67 if not view.endswith('w')else 55
  if view.endswith('w'):rect=(0.,1.,.216,.781)
  elif frame==3:rect=(.626,.981,.262,.711)
  else:rect=(.0,.542,.294,.683)
  rd.use_border=True;rd.use_crop_to_border=True
  rd.border_min_x,rd.border_max_x,rd.border_min_y,rd.border_max_y=rect
  rd.use_persistent_data=True;s.cycles.samples=4
  s.cycles.denoising_prefilter='FAST';s.cycles.denoising_quality='BALANCED'
  rd.filepath=str(R/('basket%d-%s.png'%(trial,view)))
  bpy.ops.render.render(write_still=True)
  print('DRAFT',view,rd.filepath,flush=True)
def publication():
 assert Path(D.filepath).name=='campus.blend'
 assert C.scene.name.startswith('08  ')and C.scene.frame_current==4 and len(D.scenes)==8
 assert not bpy.utils.blend_paths(absolute=True,packed=False)
 assert not D.fonts
 C.preferences.filepaths.save_version=0
 tmp=Path(D.filepath).parent/'match-stage.blend'
 dest=Path(D.filepath).parent/'courtview.blend'
 bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
 assert tmp.stat().st_size>220000000
 tmp.replace(dest);print('SAVED',dest,dest.stat().st_size,flush=True)
dolayer()
if model:publication()
else:verify_local()
