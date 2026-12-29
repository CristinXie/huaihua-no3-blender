# SPDX-License-Identifier: GPL-3.0-or-later
"""Upper gallery, deep reveals and stair hardware. These areas continue the
materials and proportions of the second floor."""
CORE=7.38+2*BW+GAP*.5
definitions(SRC/'interior.py')
with asset('highflowers','窗台 · 绿萝与托盘'):
 for x,y,r,m in [(-.341,-.009,.359,'brickEdge'),(.349,.014,.321,'ivory')]:
  cyl(x,y,0,.089,.012,'porcelain',16)
  indoor_plant(x,y,.012,r,m,14)
with asset('notice','墙报 · 晨读与作息'):
 box(0,0,0,.824,.052,.94,'titanium')
 box(0,-.034,.024,.777,.034,.889,'teal')
 box(0,-.057,.608,.688,.021,.267,'notebook')
 ink('晨 读',0,-.072,.744,.378,.145,'mathrust','kai')
 for i,t in enumerate(['书声琅琅','窗明几净']):
  ink(t,0,-.058,.427-.169*i,.473,.112,'paper','song')
 ink('怀化三中',0,-.058,.119,.29,.063,'chalk','bold')
for f in range(3,7):
 z=fz(f);h=LEVEL
 zone(f'{f}/外廊设施 · 连续廊道与楼梯标识')
 for side in [-1,1]:
  x=AX+side*CORE
  label=('西梯'if side<0 else'东梯')+' · %d 层'%f
  with part(label+' · 楼层及去向'):
   with frame(x,CW-.172,z):
    box(0,.0,2.858,1.446,.074,.388,'teal')
    for sx in [-.707,.707]:box(sx,-.046,2.86,.021,.019,.385,'milk')
    txt('西梯'if side<0 else'东梯',.226,-.045,3.049,.516,.203,'paper','bold',.008,res=2)
    ink(str(f)+'F',-.343,-.054,3.049,.276,.197,'chalk')
    box(-.106,-.049,2.936,.012,.009,.231,'paper')
    with frame(0,0,0,180):
     for sx in [-.704,.704]:box(sx,-.046,2.861,.021,.019,.385,'milk')
     ink(str(f)+' 层',0,-.051,3.062,.467,.172,'paper')
     ink('教学南廊',0,-.054,2.912,.448,.077,'chalk')
     for xx in [-.547,.547]:
      sign=1 if xx>0 else -1
      for u,v in [(xx-.162*sign,3.045),(xx-.074*sign,3.117),(xx-.074*sign,2.973)]:rod((u,-.063,v),(xx,-.063,3.045),.011,'paper',7)
    # Keep the assembly below the underside of the beam.
    for sx in [-.552,.552]:rod((sx,0,3.241),(sx,0,3.337),.011,'titanium',8)
   if f>3:
    with frame(x,FW+.176,z,180):
     box(0,-.087,.331,1.074,.051,.466,'teal')
     ink('上下楼梯靠右行',0,-.119,.569,.888,.127,'paper')
   with frame(x,155.64,z):
    if f>3:
     box(0,6.73,h*.5-.259,1.253,.343,.054,'frost')
     for v in [-.073,.073]:rod((-.522,6.73+v,h*.5-.28),(.522,6.73+v,h*.5-.28),.023,'tube',11)
   if f==6:
    with frame(x-1.526,161.481,z+h/2,90):
     box(0,0,1.115,.769,.071,.576,'teal')
     ink('六层至顶廊',0,-.046,1.449,.581,.112,'paper')
     ink('靠右行',0,-.046,1.234,.391,.103,'chalk')
   for dx in [-1.287,1.264]:
    box(x+dx,154.328,.003+z,.431,.817,.004,'chip')
  if f==6:
   with part(label+' · 梯间细部和上口转弯'):stair_joints(x,z,h)
  if f>=4:
   area_light(label+' · 平台回光',(x,162.049,z+4.956),(x,160.734,z+2.08),55.,1.12,.388,'FAF8FF',M)
   area_light(label+' · 梯段灯',(x,154.971,z+3.108),(x,156.992,z+.783),51.,1.74,.327,'FFF5E5',M)
   area_light(label+' · 扶手间接光',(x,161.216,z+3.142),(x,162.306,z+4.67),44.,1.28,.429,'FAFAFF',M)
  with part(label+' · 线管与地面嵌条'):
   xp=AX+side*(ENDX+7.38)*.5
   if f>3:
    for xx in seq(AX+side*7.421,AX+side*ENDX,67):box(xx,152.88,z+.003,.0059,2.629,.003,'grout')
    for yy in seq(FW+.33,CW-.3,5):box(xp,yy,z+.0024,ENDX-7.38,.005,.003,'grout')
    for dz,r in [(3.113,.038),(3.218,.019)]:
     rod((AX+side*7.46,154.052,z+dz),(AX+side*47.268,154.052,z+dz),r,'cream',9)
    for xx in seq(AX+side*7.614,AX+side*(ENDX-.6),16):
     box(xx,154.105,z+3.083,.023,.097,.175,'alum')
   for p in range(1,5):
    xx=AX+bay(p*side)
    if f>3:fluoro(xx+3.036,152.859,z+h-.194,.924,.085)
    if f<6 or p%2==0:
     inst('highflowers',xx+(1.374 if p%2 else -1.412),CW-.138,z+.962,name='%dF · 窗边绿植'%f)
    area_light('%dF · 走廊'%f,(xx,152.772,z+3.117),(xx,152.905,z+.537),46.,3.676,.615,'FFF4EF',M)
    if f>3:
     # Short sections between beams, kept away from door transoms and the stair.
     for v in [-1,1]:box(xx+2.897*v,CW-.157,z+2.771,.061,.016,.034,'slate')
  with frame(AX+side*7.419,157.35,z,-90*side):
   # Central hall is visible through the stair and corridor.
   inst('notice',0,-.167,1.064,name=label+' · 小展板')
# The old ground-floor infill rose 8 cm above the lower landing. Reset just
# the two non-structural liners so they finish flush with the arcade floor.
def arcade_finish():
 ob=unique('首层 · 架空走廊、结构柱',floors[1].all_objects)
 m=ob.matrix_world.copy();bm=bmesh.new();bm.from_mesh(ob.data);bm.transform(m);seen=[]
 for island in pieces_of(bm):
  if len(island)!=8:continue
  a=np.asarray([v.co[:]for v in island])
  if not np.allclose(a.max(0)-a.min(0),[GAP,RW-CW,.08],atol=.0002):continue
  assert abs(a.mean(0)[1]-(RW+CW)/2)<.001
  for v in island:v.co.z-=.077
  seen.append(a.mean(0).tolist())
 assert len(seen)==2
 bm.transform(m.inverted());bm.to_mesh(ob.data);bm.free();ob.data.update()
 log('LINERS',seen)
arcade_finish()
