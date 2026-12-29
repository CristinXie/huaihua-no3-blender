# SPDX-License-Identifier: GPL-3.0-or-later
# Supplement the rooms and side corridors revealed by the new openings.
def staff(f,s,detail):
 name=('西端'if s<0 else '东端')+' · %dF '%f
 tag0=str(f)+'/'+('西端 · 采光厅与楼梯'if s<0 else'东端 · 转角连廊与楼梯')
 zone(tag0+'/备课室 · 示意')
 x=AX+s*(ENDX+4.16)-s*2.226
 with frame(x,159.125,fz(f)+.009):
  with part(name+'备课桌、文件柜和木椅',.0025,segments=2):
   # Desks are paired in two islands. A clear passage follows the door side.
   for i,y0 in enumerate([-1.397,1.548]):
    with frame(s*.46,y0):
     for dx in (-1,1):
      for dy in (-1,1):box(.695*dx,.523*dy,0,.047,.049,.701,'steel')
      box(dx*.691,0,.609,.056,1.118,.092,'steel')
     box(0,0,.021,1.37,.06,.681,'cream')
     for j in [-1,1]:
      box(0,j*.319,.692,1.537,.634,.053,'honey')
      box(0,j*.638,.709,1.538,.01,.026,'wood2')
      px=.526*s
      box(px,j*.321,.042,.393,.522,.605,'cream')
      box(px,j*.321,.014,.327,.475,.044,'slate')
      for u in range(3):
       box(px,j*.607,.059+u*.189,.377,.048,.179,'linen')
       box(px,j*.64,.187+u*.189,.128,.023,.018,'darkalu')
      if detail:chair(-.141*s,j*1.012,.002,180 if j>0 else 0,'wood2','darkalu',True)
     box(0,0,.746,1.518,.034,.303,'teal')
     box(0,0,1.048,1.536,.038,.017,'alum')
     for xx in (-.744,.744):box(xx,0,.746,.037,.042,.305,'alum')
   for yy in [-1.432,1.542]:
    with frame(s*1.586,yy,0,-90*s):
     box(0,0,.039,2.229,.394,1.97,'cream')
     for j in range(4):
      dx=(j-1.5)*.553
      box(dx,-.204,.061,.541,.026,.698,'linen')
      box(dx,-.204,.769,.541,.026,1.204,'paper')
      for zz in (.632,1.851):
       box(dx,-.224,zz,.139,.014,.059,'steel')
       box(dx,-.235,zz+.012,.118,.014,.033,'paper')
      for zz in (.421,1.181):
       box(dx-.203,-.234,zz,.023,.037,.112,'slate')
   if detail:
    indoor_plant(-s*1.341,3.117,0,1.474,'ivory',37)
    for xx in seq(-1.701,1.746,7):box(xx,0,.002,.006,7.51,.002,'grout')
    for yy in seq(-3.82,3.637,14):box(0,yy,.002,3.434,.006,.002,'grout')
  if not detail:return
  with part(name+'备课资料与教案'):
   for i,yy in enumerate([-1.397,1.548]):
    for j in [-1,1]:computer_set(s*.416,yy+j*.326,.746,180 if j>0 else 0,i*2+(j+1)//2)
   low_shelf(-s*1.559,-.024,0,1.418,3,90*s,True,'wood2')
   with frame(-s*1.744,0,0,90*s):
    framed_board(0,-.032,2.045,2.774,1.424,'linen','wood2')
    box(0,-.071,2.46,2.605,.015,.2,'teal')
    ink('教学研讨',0,-.079,2.555,1.013,.135,'paper')
    for j in range(5):
     x0=(j-2)*.451
     box(x0,-.074,1.615,.358,.006,.593,'paper')
     for jj in range(16):box(x0,-.078,1.67+jj*.028,.29 if jj%5 else .191,.002,.005,'slate')
     box(x0,-.084,2.128,.19,.003,.028,'teal')
     pin(x0,-.082,2.191,'brickEdge')
    ink('学而不厌   诲人不倦',0,-.081,2.326,1.718,.105,'navy')
   for q in [1,-1]:
    with frame(0,q*.592):
     for i in range(3):volume(-s*1.513,.0,1.033+i*.023,a=90+rnd(-4,7))
   with frame(0,3.661,0,180):
    box(.0,-.013,.041,3.527,.068,.076,'slate')
    for t in (-1,1):
     box(t*1.311,.069,.381,.101,.039,2.482,'teal')
  # Soft light through the rear windows, with a corresponding night state.
  area_light(name+'后窗天光',(.031,3.667,2.084),(.031,1.083,1.226),75,1.521,1.505,'E1F1FF')
def return_corridor(f):
 z=fz(f)
 zone(str(f)+'/东翼 · 走廊细部')
 with frame(7.85,151.36,z,-90):
  with part('东翼 · %dF 灰缝、外廊栏板和管线'%f,.0019):
   box(13.742,2.69,.009,27.387,.035,.117,'slate')
   box(13.67,.191,.012,27.333,.065,.118,'slate')
   for xx in (3.017,12.151,21.283):
    for dx in [-1.384,1.384]:box(xx+dx+1.547,2.716,.91,2.396,.03,.038,'porcelain')
   for yy in seq(.287,2.623,5):box(13.666,yy,.0028,27.317,.007,.003,'pavegrey')
   for xx in seq(.271,27.183,47):box(xx,1.426,.003,.0059,2.556,.0027,'pavegrey')
   for zz,r in ((3.117,.039),(3.21,.022)):
    rod((.0,2.533,zz),(27.485,2.533,zz),r,'cream',11)
   if f<=3:
    for zz in seq(.084,1.014,6):box(13.74,.143,zz,27.417,.004,.004,'grout')
    for xx in seq(.189,27.29,91):box(xx,.143,.037,.005,.004,.991,'grout')
   for k in range(3):
    c=4.573+9.142*k
    for shift in (-2.41,2.321):pendant(c+shift,1.317,3.511,0,24 if f in (2,3)else 0)
    with frame(c-2.69,2.336):
     box(0,.0,2.703,.051,.579,.363,'navy')
     box(0,0,2.691,.061,.589,.054,'teal')
     if f<=3:
      for sign in [-1,1]:txt(str(f*100+9+k),sign*.027,0,2.892,.343,.161,'paper','bold',.006,sign*90,res=2)
    for xx in (c-1.372,c+1.382):box(xx,2.639,.872,2.485,.207,.067,'marble')
    if f<=3:
     for dx in (.61,1.445,2.363):indoor_plant(c+dx,2.598,.94,.442,pick(['ivory','brickEdge']),17)
     if k<2:indoor_plant(c+3.685,.541,.006,.932,'ivory',32)
    with frame(c+2.943,2.659):
     framed_board(0,0,1.73,.43,.672,'paper','alum')
     for zz in range(6):box(0,-.038,1.49+.073*zz,.346,.003,.014,'slate')
     if f<=3:ink('课程表',0,-.039,1.986,.261,.077,'teal')
for f in range(1,7):
 for s in (-1,1):staff(f,s,f==2)
 if f>=2:return_corridor(f)
for light in list(getcol(M).all_objects):
 if light.type=='LIGHT' and any(q in light.name for q in ('天光','漫射')):
  original=light.data.energy
  for n,t in [(1,1),(56,1),(57,.66),(58,.66),(59,.03),(65,.03),(66,1)]:
   light.data.energy=original*t
   light.data.keyframe_insert(data_path='energy',frame=n)
  for fc in light.data.animation_data.action.fcurves:
   for k in fc.keyframe_points:k.interpolation='CONSTANT'

def align_upper():
 # The uprights of the original roof shell were closer together than the two
 # new end stairs. Align all four with the same grid used by the floors below.
 ob=unique('顶层 · 高窗、女儿墙与通行边带',floors[7].all_objects)
 m=ob.matrix_world.copy();inv=m.inverted();changes=0
 if ob.data.users>1:ob.data=ob.data.copy()
 for v in ob.data.vertices:
  q=m@v.co
  if min(abs(q[2]-25.),abs(q[2]-28.461))>.00029:continue
  if min(abs(q[1]-154.34),abs(q[1]-163.12))>.00029:continue
  for s in [-1,1]:
   x0=AX+s*(ENDX+4.16);u=(q[0]-x0)*s
   for before,after in [(3.303,3.976),(.137,-.312)]:
    if abs(abs(u-before)-.0755)<.00028:
     q.x+=s*(after-before)
     v.co=inv@q;changes+=1
 assert changes==32,changes
 ob.data.update()
 log('ROOF',changes,'corners on the new grid')
align_upper()
