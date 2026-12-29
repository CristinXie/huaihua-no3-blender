# SPDX-License-Identifier: GPL-3.0-or-later
"""Upgrade the centre bay in the eastern return. Retain its actual built
openings, reveals, sill rails and window bars. Keep the other bays intact."""
BOOK=[k for k in ['bk'+str(i) for i in range(13)]if k in MAT]
definitions(ROOT/'studio/drapery.py')
def strip_bay():
 objs=[o for o in floors[2].all_objects if o.type=='MESH'and abs(o.location.x-XC)<.01 and abs(o.location.y-YC)<.01 and o.data.name.startswith(('标准教室','课桌椅 · 四组'))]
 assert len(objs)==2,[(o.name,o.location[:])for o in objs]
 for o in objs:bpy.data.objects.remove(o,do_unlink=True)
 shell=unique('东翼 · 教室与外廊',floors[2].all_objects)
 assert shell.data.users==1
 bm=bmesh.new();bm.from_mesh(shell.data);mat=shell.matrix_world;inv=mat.inverted()
 bm.transform(mat)
 for sign in (-1,1):
  cy=YC+sign*3.627
  # Restrict to wholly contained islands to leave the original jambs.
  sel={v for v in bm.verts if abs(v.co.x-10.67)<.111 and abs(v.co.y-cy)<.4631 and Z+.011<v.co.z<Z+2.121}
  sel=[v for v in sel if all(e.other_vert(v) in sel for e in v.link_edges)]
  assert len(sel)==156,len(sel)
  bmesh.ops.delete(bm,geom=sel,context='VERTS')
 bm.transform(inv);bm.to_mesh(shell.data);bm.free();shell.data.update()
 log('ROOM','opened north and south doorways')
strip_bay()
geo_zone('01  门扇、锁具与门框')
for sign in (-1,1):
 key='entry'if sign<0 else'back'
 what='前门'if sign<0 else'后门'
 source=unique('203 · 活动门扇 · '+what)
 leaf=link(unlinked(source.data,'210 · 地理课堂 · '+what))
 role(leaf,'门扇')
 leaf.location=(10.539,YC+sign*4.085,Z+.018)
 leaf.lock_location=leaf.lock_scale=(True,)*3;leaf.lock_rotation=(True,True,False)
 mod=leaf.modifiers.new('门板压边','BEVEL');mod.width=.0018;mod.segments=2;mod.limit_method='ANGLE'
 native(leaf,'rotation_euler',f'-{pi*.5:.12f}-{sign}.0*v*{pi/180:.12f}',2,v=key)
 with frame(10.67,YC+sign*3.627,Z,-90):
  with part('210 · '+what+' · 贴脸、锁舌与定位块',.0018):
   for side in (-1,1):
    for yy in [-.12,.12]:
     box(.503*side,yy,.016,.081,.025,2.192,'darkwood')
     box(.503*side,yy*1.13,.03,.021,.013,2.163,'board')
    box(side*.459,.064,.029,.013,.038,2.091,'board')
   for yy in [-.12,.12]:box(0,yy,2.136,1.104,.022,.081,'darkwood')
   for h in [.165,1.057,1.971]:
    box(-sign*.489,-.135,h-.054,.067,.013,.109,'brass')
    cyl(-sign*.458,-.132,h-.068,.011,.136,'titanium',12)
   box(.471*sign,.025,.921,.019,.121,.165,'titanium')
   box(.458*sign,.027,.967,.011,.053,.058,'iron')
   box(0,-.122,2.664,.431,.023,.162,'teal')
   ink('地理课堂',0,-.135,2.745,.321,.081,'paper','bold')
   box(-sign*.739,.132,1.263,.16,.044,.107,'porcelain')
   for xx in [-.048,.003,.054]:box(-sign*.739+xx,.163,1.283,.031,.021,.064,'milk')
   box(-sign*.739,.153,1.157,.196,.012,.052,'slate')
   with frame(-sign*.739,.161,1.18,180):ink('随手关灯',0,-.002,0,.15,.036,'chalk')
# Enclosure and terrazzo setting-out
geo_zone('02  墙地面与窗台')
with room():
 with part('210 · 水磨石、踢脚线、灯槽和窗边挡台'):
  box(-.093,0,.0001,8.665,8.824,.0029,'floor')
  for x in seq(-4.169,3.997,15):box(x,0,.003, .0041,8.825,.0012,'pavegrey')
  for y in seq(-4.074,4.074,15):box(-.09,y,.003,8.655,.0041,.0012,'pavegrey')
  for sign in (-1,1):
   box(-.082,sign*4.386,.008,8.658,.038,.118,'slate')
   box(-.08,sign*4.295,3.23,8.68,.213,.286,'whitewall')
   box(-.082,sign*4.173,3.23,8.66,.046,.052,'cream')
   box(-.088,sign*4.279,.117,8.529,.017,.028,'whitewall')
   for u in [-4.296,4.141]:
    box(u,sign*4.193,.011,.20,.208,3.31,'tile')
    box(u,sign*4.193,.012,.221,.23,.121,'slate')
  for x in [-4.313,4.163]:
   box(x,0,3.194,.188,8.806,.328,'whitewall')
   for h in (3.133,3.174):rod((x,-4.194,h),(x,4.194,h),.013,'cream',9)
  box(-4.399,0,.009,.039,8.794,.117,'slate')
  box(4.228,0,.011,.022,6.145,.116,'slate')
  for side in (-1,1):
   box(-4.369,side*2.04,.871,.193,3.371,.049,'marble')
   box(-4.353,side*2.04,.863,.147,3.384,.017,'whitewall')
   box(4.191,side*1.338,.891,.193,2.554,.043,'marble')
   for j in range(3):
    box(-4.303,side*2.04+(j-1)*.74,.78,.064,.025,.103,'steel')
   box(-4.418,side*1.741,.253,.045,.093,.104,'porcelain')
   for y0 in (-.018,.018):
    for zz in (.294,.318):box(-4.392,side*1.741+y0,zz,.011,.009,.009,'iron')
  for k in range(2):
   box(.0,-.812+k*1.748,3.487,8.64,.126,.037,'tile')
 # Adjustable paired curtains. The track matches the spacing of the east windows.
 knob('drape','08  东窗合帘',24,0,100,'控制两组窗布和四扇挂环。')
 geo_zone('03  东窗 · 遮阳帘与挂环')
 with part('210 · 两组铝杆、支座与限位器'):
  for j in [-1,1]:
   rod((-4.212,j*2.04-1.839,3.073),(-4.212,j*2.04+1.839,3.073),.019,'chrome',14)
   for di in [-1,1]:
    y0=j*2.04+di*1.784
    rod((-4.422,y0,3.073),(-4.209,y0,3.073),.015,'steel',8)
    rod((-4.212,y0-.043,3.073),(-4.212,y0+.043,3.073),.027,'steel',12)
    rod((-4.438,y0,3.073),(-4.416,y0,3.073),.047,'alum',12)
 def pair(k,side):
  global ACTIVE
  with frame(-.15,k*.088,0):
   with part('210 · 东窗布帘 %d'%((k+1)+(side+1)//2+1)) as temp:drape_panel(203,k,side,0)
   prev=ACTIVE
   try:
    dst=MeshSet('合帘');ACTIVE=dst;drape_panel(203,k,side,1)
   finally:ACTIVE=prev
  o=role(temp.o,'布帘')
  o.shape_key_add(name='敞开',from_mix=False);m=o.shape_key_add(name='闭合',from_mix=False)
  m.data.foreach_set('co',np.asarray(np.asarray(dst.v)-np.array(o.location[:]),dtype='f').ravel())
  native(m,'value','a*0.01',a='drape')
  mod=o.modifiers.new('细布包边','SOLIDIFY');mod.thickness=.0014;mod.offset=0.
 for j in [-1,1]:
  for di in [-1,1]:pair(j,di)
# Lighting, four ceiling fans with individually driven blades.
geo_zone('04  灯具与吊扇')
def lamp(name,pos,aim,power,w,h,color='FFF5E1',window=False):
 o=area_light('210 · '+name,pos,aim,power,w,h,color)
 o.data['参考功率']=power
 # Dim sky fill in the existing evening poses.
 native(o.data,'energy',f'{power:.5f}*b*0.01*(0.04 if frame>=59 and frame<=65 else 1)' if window else f'{power:.5f}*b*0.01',b='light')
 return o
knob('light','09  课室照明',100,0,155,'独立调整东翼地理课的顶灯、黑板灯与窗边反射，单位为初值百分比。')
with room():
 with part('210 · 灯架、黑板洗墙灯、烟感和风扇电机',.0012):
  for x in [-2.63,0.,2.63]:
   for y in (-2.66,.0,2.58):
    fluoro(x,y,3.515,1.338,.163)
    lamp('双管教室灯',(x,y,3.205),(x,y,.32),26.,1.313,.243)
  for x in [-1.512,1.512]:
   fluoro(x,3.584,3.451,1.694,.246)
   lamp('板书洗光',(x,3.553,3.067),(x,4.211,1.354),13.,1.631,.196)
  lamp('天花反射',(-.311,-.61,2.746),(-.311,-.61,3.65),91.,5.75,5.61)
  lamp('漫射天光',(-4.126,.0,2.08),(-.35,.0,1.05),96.,1.707,5.612,'E4EDFF',True)
  for y in (-1.412,1.559):
   cyl(0,y,3.453,.093,.058,'cream',22)
   cyl(0,y,3.436,.066,.02,'porcelain',21)
   for j in range(11):
    with frame(0,y,3.456,j*360/11):box(.093,0,0,.01,.009,.032,'slate')
  for x in (-1.397,1.397):
   for y in (-1.478,1.476):
    with frame(x,y,3.507):
     rod((0,0,0),(0,0,-.399),.016,'steel',10)
     cyl(0,0,-.059,.079,.059,'porcelain',17,.109)
     cyl(0,0,-.432,.093,.111,'alum',20)
     cyl(0,0,-.463,.057,.044,'steel',16,.094)
 for j,(x,y)in enumerate(((-1.397,-1.478),(1.397,-1.478),(-1.397,1.476),(1.397,1.476))):
  src=unique('203 · 吊扇叶 0'+str(j+1))
  o=role(link(unlinked(src.data,'210 · 吊扇叶 0'+str(j+1))),'吊扇')
  o.location=local((x,y,3.115))
  mod=o.modifiers.new('叶片压边','BEVEL');mod.width=.0019;mod.segments=2
  native(o,'rotation_euler',f'{j*.64:.4f}-(frame-1)*q*{tau*(.966+j*.022)/1440:.13f}',2,q='fans')
# The first model had a single uninterrupted strip of skirting along the
# gallery under the fixed doors. Return it to the jambs on both sides.
def interrupted(f):
 o=unique('东翼 · %dF 灰缝、外廊栏板和管线'%f,floors[f].all_objects)
 bm=bmesh.new();bm.from_mesh(o.data)
 tr=Matrix.Rotation(radians(90),4,'Z')@Matrix.Translation(Vector((-7.85,-151.36,-fz(f))))@o.matrix_world
 bm.transform(tr)
 a0=13.742-27.387*.5;a1=13.742+27.387*.5
 ends=[v for v in bm.verts if abs(v.co.y-2.69)<.018 and .008<v.co.z<.1265 and min(abs(v.co.x-a0),abs(v.co.x-a1))<.00038]
 assert len(ends)==8,(f,len(ends))
 index=ends[0].link_faces[0].material_index
 bmesh.ops.delete(bm,geom=ends,context='VERTS')
 bounds=[a0]+[4.573+9.142*k+3.627*j+.567*m for k in range(3) for j in (-1,1)for m in (-1,1)]+[a1]
 for l,r in zip(bounds[::2],bounds[1::2]):
  assert r>l
  nodes=[bm.verts.new((u,v,z))for z in (.009,.126)for u,v in ((l,2.6725),(r,2.6725),(r,2.7075),(l,2.7075))]
  for face0 in BOXF:bm.faces.new(tuple(nodes[j]for j in face0)).material_index=index
 if f in (2,3):
  # Relocate the potted plants from the door line to the solid pier.
  for j in range(2):
   x0=4.573+9.142*j+3.685
   vertices={v for v in bm.verts if abs(v.co.x-x0)<.475 and .081<v.co.y<.996 and .0051<v.co.z<1.148}
   subset=[v for v in vertices if all(e.other_vert(v) in vertices for e in v.link_edges)]
   # Only move completely self-contained pieces of the planter.
   islands=[];used=set()
   for start in subset:
    if start in used:continue
    visited={start};alpha=[start]
    while alpha:
     for e in alpha.pop().link_edges:
      for v in e.verts:
       if v not in visited:visited.add(v);alpha.append(v)
    if visited<=vertices:
     islands.extend(list(visited))
    used.update(visited)
   assert len(islands)>400,len(islands)
   for v in islands:
    v.co.x-=1.857;v.co.y=.409+(v.co.y-.541)*.899
 bm.transform(tr.inverted());bm.normal_update();bm.to_mesh(o.data);bm.free();o.data.update()
for f in range(2,7):interrupted(f)
