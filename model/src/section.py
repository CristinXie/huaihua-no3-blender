# SPDX-License-Identifier: GPL-3.0-or-later
run('cutstair')
# A second, editable scene with the same furniture meshes and cut envelope.
# Built after the main scene so the master geometry is never changed.
def axon_section():
 global sc,CAMS,here
 orig=sc;osrc=CAMS;old=here;CAMS={}
 bpy.context.view_layer.update()
 sc=bpy.data.scenes.new('二层剖视 · 西段教学空间')
 sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
 sc.render.engine='CYCLES';sc.render.resolution_x=2560;sc.render.resolution_y=1600
 sc.render.resolution_percentage=100;sc.render.image_settings.file_format='PNG'
 sc.render.filepath='//renders/Wing_'
 sc.cycles.samples=48;sc.cycles.use_denoising=True;sc.cycles.max_bounces=5;sc.cycles.transparent_max_bounces=8
 sc.cycles.diffuse_bounces=3;sc.cycles.glossy_bounces=2;sc.cycles.adaptive_threshold=.021;sc.cycles.sample_clamp_indirect=3.
 sc.world=orig.world
 sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
 k='S   二层教学空间 · 剖视'
 zone(k+'/S1   外围护与结构')
 x0=AX+bay(-4)-BW/2
 x1=AX-CORE+GAP/2
 y0=150.962;y1=163.33
 cen=Vector(((x0+x1)*.5,(y0+y1)*.5,AZ))
 def bisec(bm,pt,no,cap=True):
  g=bm.verts[:]+bm.edges[:]+bm.faces[:]
  if not g:return
  r=bmesh.ops.bisect_plane(bm,geom=g,dist=.000008,plane_co=pt,plane_no=no,clear_outer=True)
  if cap:
   es=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and e.is_valid and e.is_boundary]
   if es:
    faces=bmesh.ops.holes_fill(bm,edges=es,sides=0)['faces']
    for f in faces:
     f.normal_update()
     if f.normal.dot(Vector(no))<0:f.normal_flip()
 def clipped(o):
  if o.type!='MESH' or any(t in o.name for t in ('活动门扇','廊上设备','梯间细部','南廊 · 护墙','内梯 · 休息平台','转折梯 · ','楼层号','吊灯与幕布','采光窗','后墙板报','廊侧布帘','外廊 · 排水','西廊 · 花盆')) or '西连廊' in o.users_collection[0].name:return
  bb=np.array([(o.matrix_world@Vector(p))[:]for p in o.bound_box])
  lo=bb.min(0);hi=bb.max(0)
  if hi[0]<=x0+.001 or lo[0]>=x1-.001 or hi[1]<=y0 or lo[1]>=y1:return
  h=3.096
  stairway='梯' in o.name or '层号'in o.name
  if '层间腰线'in o.name:h=1.198
  if '教室设施' in o.name:h=2.978
  if stairway:h=3.529
  if lo[2]>AZ+h or hi[2]<AZ-.213:return
  o2=o.copy();o2.name='剖 · '+o.name
  group='S1   外围护与结构'
  if '204' in o.name or '第 ' in o.name or '书包' in o.name:group='S2   204 教室'
  if '203' in o.name:group='S3   203 教室'
  if stairway:group='S4   西梯与转折平台'
  if '外廊' in o.name or '西廊' in o.name:group='S5   南向外廊'
  limits=[(0,-1,x0),(0,1,x1),(1,-1,y0),(1,1,y1),(2,-1,AZ-.216),(2,1,AZ+h)]
  if any((lo[d] if s<0 else hi[d])*s>v*s+1e-5 for d,s,v in limits):
   bm=bmesh.new();bm.from_mesh(o.data);bm.transform(o.matrix_world)
   for d,s,v in limits:
    if (lo[d] if s<0 else hi[d])*s>v*s+1e-5:
     pt=[0]*3;no=[0]*3;pt[d]=v;no[d]=s
     bisec(bm,pt,no)
   if not len(bm.faces):
    bm.free();bpy.data.objects.remove(o2);return
   bm.transform(o.matrix_world.inverted())
   m=bpy.data.meshes.new('剖切 · '+o.data.name)
   for ma in o.data.materials:m.materials.append(ma)
   bm.normal_update();bm.to_mesh(m);bm.free();m.update();o2.data=m
  o2.location-=cen
  link(o2,k+'/'+group)
 for o in list(getcol(colA(2)).all_objects):clipped(o)
 # Add only part of the previous returning flight below this floor.
 # The stair is presented as a section at the lower landing.
 zone(k+'/S1   外围护与结构')
 with frame(-cen.x,-cen.y,-cen.z):
  with part('剖面 · 外墙与北窗'):
   for q in [-4,-3]:
    x=AX+bay(q)
    ops=[(x+off,3.27,.855,1.96)for off in [-1.952,1.952]]
    opening_wall(x-4.56,x+4.56,RW,AZ,3.116,.25,ops,'whitewall')
    for xx,ww,si,hh in ops:window(xx,RW,AZ+si,ww,hh,'glass','alum',4,.294,.055)
   for x in [AX+bay(-4)+4.56,AX+bay(-3)+4.49]:
    box(x,158.73,AZ,.225,8.584,3.116,'whitewall')
    box(x,158.73,AZ,.254,8.577,.098,'slate')
    box(x,158.73,AZ+3.116,.236,8.57,.023,'cream')
   box(x0+.071,158.727,AZ,.142,8.78,.561,'whitewall')
   box(x0+.073,158.727,AZ+.561,.162,8.78,.035,'boardrim')
  with part('剖面 · 走廊与半高窗台'):
   for q in [-4,-3]:
    x=AX+bay(q)
    ops=[(x-3.612,1.075,0,2.68),(x-1.43,2.64,1.,1.575),(x+1.43,2.64,1.,1.575),(x+3.612,1.075,0,2.68)]
    if q==-3:
     opening_wall(x-4.56,x+4.56,CW,AZ,2.894,.193,ops,'whitewall')
     for xx,wd,si,hh in ops:
      if si==0:
       classroom_leaf(203,xx,CW,AZ,1 if xx<x else -1,0 if xx<x else 86,True)
       window(xx,CW,AZ+2.22,wd,.46,'glass','darkwood',2,0,.042,sill=False)
      else:
       window(xx,CW,AZ+si,wd,hh,'glass','alum',4,.30,.047)
       box(xx,CW-.105,AZ+.886,wd+.08,.222,.072,'marble')
     box(x,CW-.337,AZ+2.56,.056,.462,.327,'navy')
     for sign in [-1,1]:txt('203',x+sign*.031,CW-.36,AZ+2.733,.36,.141,'chalk','bold',.005,sign*90,res=2)
    else:
     for a,b,t in [(-4.56,-4.15,1.),(-3.07,3.07,1.),(4.15,4.56,1.)]:
      box(x+(a+b)*.5,CW,AZ,b-a,.217,t,'porcelain')
      box(x+(a+b)*.5,CW,AZ+t,b-a,.244,.041,'boardrim')
     for xx in [-3.612,3.612]:
      classroom_leaf(204,x+xx,CW,AZ,1 if xx<0 else -1,-87 if xx<0 else 86,True)
      box(x+xx,CW,AZ+2.213,1.111,.271,.026,'wood2')
     box(x-2.85,CW-.22,AZ+.06,.43,.267,.75,'red')
     box(x-2.85,CW-.358,AZ+.237,.33,.023,.47,'deepred')
     txt('灭火器',x-2.85,CW-.376,AZ+.6,.3,.081,'chalk','bold',.004,res=2)
    for a,b in [(-4.56,-4.15),(-3.07,3.07),(4.15,4.56)]:
     box(x+(a+b)*.5,CW-.116,AZ,b-a,.035,.116,'slate')
    for xx in seq(x-4.51,x+4.51,15):box(xx,152.86,AZ+.003,.01,2.61,.004,'pavegrey')
    for yy in seq(FW+.33,CW-.3,5):box(x,yy,AZ+.004,9.12,.012,.005,'pavegrey')
   for xx in [AX-26.814,AX-37.93]:indoor_plant(xx,151.938,AZ,.896,'terra')
  cutstair(AX-CORE)
  section_cladding(x0,x1)
  section_labels(x0,x1)
 zone(k+'/S6   底板与日照')
 w=x1-x0;h=y1-y0
 with part('剖视底板 · 石墨灰',.047):
  box(0,0,-.513,w+.354,h+.321,.27,'plinth')
  box(0,0,-.258,w+.311,h+.28,.052,'brass')
  box(0,0,-.21,w+.264,h+.252,.041,'slate')
 with part('接影面 · 浅色背景')as o:
  quad(0,0,-.515,250,250,'ground')
 o.o.hide_select=True
 getcol(here).objects.link(sun)
 # A large, soft studio reflector on the shaded side.
 area_light('剖视 · 反射柔光',(13.,2.,14.),(3.,1.,0.),960,13.,10.,'FFF7E9',here)
 cc=k+'/S7   观察视角'
 camera('section','二层西段 · 剖轴测',(-6.78,-24.8,28.66),(0,0,1.27),ortho=28.83,ex=-.28,col=cc)
 camera('plan','二层西段 · 平面',(0,0,63),(0,0,0),ortho=25.08,ex=-.31,col=cc)
 camera('deskplan','204 教室 · 剖轴测',(-18.49,-5.67,16.864),(-6.334,1.084,1.093),ortho=19.573,ex=-.18,col=cc)
 camera('cutstair','西梯 · 上行剖视',(18.013,-12.014,13.923),(8.268,1.027,1.994),ortho=17.769,ex=-.21,col=cc)
 camera('litplan','203 教室 · 剖轴测',(-8.844,-7.828,16.735),(2.973,1.103,1.123),ortho=19.25,ex=-.254,col=cc)
 sc.frame_start=1;sc.frame_end=len(CAMS);sc.camera=CAMS['section'];sc.frame_set(1)
 sc,CAMS,here=orig,osrc,old
axon_section()
