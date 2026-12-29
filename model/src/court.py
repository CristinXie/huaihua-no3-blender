# SPDX-License-Identifier: GPL-3.0-or-later
# Central square, D-shaped garden pond and flanking tree pits
zone(B+'/广场石材铺装')
with part('广场 · 板底与分段排水'):
 box(-39.2,117.74,PZ-.157,102.2,67.98,.142,'pavegrey')
 box(-35.32,84.42,PZ-.202,77.,3.83,.203,'pave2')
 box(-30.,153.76,PZ-.156,88,5.34,.152,'walk')
 for xx in [-79.8,8.94]:
  box(xx,117.42,PZ-.015,.17,62,.023,'storm')
  for j in range(190):box(xx,87.20+.319*j,PZ+.008,.157,.042,.007,'titanium')
with part('浅米与暖灰 · 错色石板'):
 # Square modules measured from the central square of the aerial panorama.
 for i in range(127):
  for j in range(85):
   xx=-89.544+i*.8;yy=83.392+j*.8
   mat=pick(['pave2','pave2','pave','pave','pave4','pave4','pave3','pave2'])
   quad(xx,yy,PZ,.793,.793,mat)
with part('同心方框拼花 · 铁红石与灰麻'):
 for i in range(8):
  xx=-80.42+i*9.60
  for j in range(7):
   yy=89.92+9.60*j
   rectline(xx,yy,PZ+.0025,6.98,6.98,.176,'pavered')
   rectline(xx,yy,PZ+.002,9.204,9.204,.088,'pavegrey')
   for k in [-1,1]:
    for t in [-1,1]:quad(xx+4.336*k,yy+4.336*t,PZ+.003,.498,.498,'pavegrey')
 for xx in [-8.28,1.32,10.92]:
  for yy in seq(89.912,147.512,7):rectline(xx,yy,PZ+.0045,4.795,4.795,.414,'pavegrey')
 for xx in [-75.72,-53.39,-27.61,-4.03]:
  for yy in [94.,113.,134.]:
   box(xx,yy,PZ+.003,.494,.51,.024,'storm')
   for u in seq(-.214,.214,11):box(xx+u,yy,PZ+.027,.013,.478,.005,'steel')
 for y in [103.86,132.91]:quad(-2.46,y,PZ+.005,26.3,.162,'pavered')
 for x in [3.51,-43.27,-24.13]:quad(x,118.24,PZ+.007,.045,63.86,'pavegrey')
zone(B+'/半月池与文化景墙')
PX=-8.49;PY=120.78;PR=10.92
with part('半月池 · 四层弧形台阶、花岗岩池壁'):
 for i in range(4):
  r=PR+4.21-i*.411
  ps=arc(PX,PY,r,90,270,90)
  slab(ps,PZ-.02+i*.154,.159,'granite' if i%2 else 'steps')
  ring(PX,PY,PZ+.122+i*.154,r-.062,.128,'marble',90,270,90,.038)
  box(PX+1.414-i*.412,PY,PZ-.018+i*.154,.47,2*r,.151,'granite')
 box(PX-.538,PY,PZ,3.121,2*PR+.88,.611,'steps')
 ring(PX,PY,PZ+.58,PR+1.66,2.805,'soil',90,270,72,.23)
 for r in [PR+.041,PR+3.117]:
  ring(PX,PY,PZ+.60,r,.342,'pavered',90,270,87,.337)
  ring(PX,PY,PZ+.915,r,.399,'marble',90,270,87,.076)
 box(PX-.059,PY,PZ+.612,.382,2*PR+.737,.389,'marble')
with part('池水 · 细波与睡莲'):
 face([(x,y,PZ+.803)for x,y in arc(PX-.26,PY,PR-.354,90,270,95)],'water')
 for j in range(24):
  th=rnd(1.78,4.42);rr=rnd(7.99,10.08)
  xx=PX+cos(th)*rr;yy=PY+sin(th)*rr
  for k in range(5):
   x=xx+rnd(-.4,.4);y=yy+rnd(-.4,.4)
   disk(x,y,PZ+.814+.002*k,rnd(.098,.235),pick(['grass3','leaflow','grass4','hedge']),10)
  if j%3==0:
   for ang in range(0,360,45):
    with frame(xx,yy,PZ+.827,ang):orb(.063,0,.055,.094,.047,.055,'petal',1)
   orb(xx,yy,PZ+.882,.049,.045,.05,'flower',1)
with part('花带、景石与水岸'):
 for j,(r,y0,y1) in enumerate([(PR+.84,95,264),(PR+1.829,103,264),(PR+2.58,98,258)]):
  for x,y in arc(PX,PY,r,y0,y1,44):
   if abs(y-PY)>8.7 and x>-11.5:continue
   bush(x,y,PZ+.786,rnd(.971,1.311),rnd(.36,.76),'flower' if j!=1 else 'shrub')
 for i in range(45):
  t=rnd(1.638,4.654);rr=PR-.08
  orb(PX+cos(t)*rr,PY+sin(t)*rr,PZ+1.017,rnd(.195,.487),rnd(.224,.558),rnd(.203,.537),pick(['stone','pebble','granite']),2,False,.176)
with part('文化墙 · 汉阙式景框与书卷浮雕'):
 with frame(-11.517,130.847,PZ+.755,-18):
  box(0,.13,0,6.43,.499,3.132,'marble')
  box(-.212,-.155,.31,5.53,.094,2.487,'cream')
  box(.026,-.036,3.049,8.08,1.465,.319,'marble')
  box(3.794,-.076,0,.486,1.32,3.12,'marble')
  box(-3.783,-.076,0,.492,1.32,3.12,'marble')
  txt('书香',-2.104,-.228,1.803,.395,1.127,'bronze','kai',.071,vert=True)
  for k in range(13):
   x=k*.29-.965;ht=.481+.365*cos(k*.89)
   box(x,-.239,.421,.283,.176,ht,pick(['bronze','brass','jade']))
  for k in range(7):rod((1.34,-.248,.635),(1.554+k*.176,-.26,1.218+k*.136),.048,'bronze')
  orb(.343,-.249,1.959,.577,.047,.577,'goldstone',2)
  for zz in [1.886,2.149,2.47]:
   rod((-1.417,-.287,zz),(-.32,-.287,zz),.027,'brass')
# Tree pits, flower stands and Y light towers
zone(B+'/庭荫与照明')
def tower_lamp(x,y):
 with frame(x,y,PZ):
  cyl(0,0,0,.446,.263,'slate',14);cyl(0,0,.25,.328,.314,'alum',14,.262)
  for c,s in wheel(4):
   rod((c*.273,s*.273,.318),(c*.213,s*.213,11.792),.043,'alum')
  for j in range(15):
   zz=.5+j*.75
   ring(0,0,zz,.235,.041,'chrome',0,360,8,.039)
   t=j*pi/2
   for k in [0,pi]:
    rod((.237*cos(t+k),.237*sin(t+k),zz),(.237*cos(t+k+pi*.5),.237*sin(t+k+pi*.5),zz+.75),.014,'alum',5)
  for r,zz in [(.37,11.28),(.484,11.55),(.716,11.89),(.919,12.2)]:
   ring(0,0,zz,r,.054,'alum',0,360,22,.052)
  for a in range(0,360,60):
   with frame(0,0,0,a):
    rod((.178,0,11.139),(1.163,0,12.518),.054,'alum')
    beam((1.008,0,12.47),(1.432,0,12.866),.316,.133,'titanium')
    beam((1.07,0,12.411),(1.494,0,12.807),.261,.032,'lamp')
with part('双排广场灯 · 格构柱六灯头'):
 for x in [AX-13.56,AX+13.56]:tower_lamp(x,135.771)
with part('庭院 · 树池、花台与沿廊绿篱'):
 for x,y,h in [(-76.42,112.92,11.85),(-70.96,112.92,10.2),(-27.0,112.92,9.12),(-21.72,112.92,8.93),(-62.8,136.9,13.5),(-57.2,138.69,12.08),(-54.02,135.355,10.43),(-18.46,136.941,10.28),(-13.179,139.816,11.17),(-8.98,112.533,8.85),(-3.87,135.522,9.23)]:
  rim_planter(x,y,PZ,1.251,.413)
  tree(x,y,PZ+.35,h)
  for a,b in wheel(9):bush(x+.767*a,y+.767*b,PZ+.373,.665,.393,'shrub')
 for x,y in [(AX-8.72,134.85),(AX+8.72,134.85),(-8.689,96.662),(2.641,96.66)]:
  rim_planter(x,y,PZ,.992,.399,'granite','steps')
  for a,b in wheel(8):bush(x+.533*a,y+.533*b,PZ+.385,.698,.727,'flower')
  bush(x,y,PZ+.4,1.233,1.12,'shrub')
 for x in [AX-8.254,AX+8.254]:indoor_plant(x,145.701,AZ+.093,1.66,'terra')
 planted(1.491,119.832,PZ,9.234,16.56,'lawn','granite',.21)
 plantedpath([(-2.286,112.318),(5.221,112.318),(5.221,127.332),(-2.286,127.332)],PZ+.17,.759,.627,'hedge',True)
 for y in [114.59,120.07,125.028]:tree(1.448,y,PZ+.2,rnd(7.8,10.45),'scarlet'if y>119 else'camphor')
 planted(-82.111,121.666,PZ,10.071,40.7,'moss','steps',.198)
 for y in seq(104.92,139.6,7):tree(rnd(-84.65,-80.14),y,PZ+.2,rnd(10.45,15.44))
 for x in [-84.43,-80.18,-75.9,-71.14,-67.98]:
  tree(x,97.284,PZ+.01,rnd(9.5,13.5))
  rim_planter(x,97.284,PZ,1.141,.339)
 for y in [92.2,127.82]:
  with frame(6.44,y,PZ,180):lamp_post(0,0,0,5.952)
zone(B+'/广场出入口')
with part('东侧 · 图书馆方向宽阶与花钵'):
 with frame(15.063,100.03,LIBZ,90):
  stair(0,0,0,34.883,3.11,PZ-LIBZ,9,'granite','steps')
  for x in [-16.842,-6.12,7.38,16.8]:
   box(x,1.53,-.03,.81,3.29,1.612,'tile2')
   box(x,1.53,1.55,.865,3.36,.128,'marble')
   for y in [.34,1.542,2.741]:bush(x,y,1.665,1.26,.653,'flower')
 box(17.9,100.5,LIBZ-.132,5.74,38.3,.137,'tarmac')
 for y in seq(83.9,116.82,6):box(17.938,y,LIBZ+.008,.124,2.748,.005,'yellowline')
 # West sloping approach links the gate lane with the plaza
 with frame(-85.681,62.29,.18):
  ramp(-3.782,3.789,0,29.28,0,PZ-.156,.221,'tarmac')
  for s in [-1,1]:
   ramp(s*3.771-.09,s*3.771+.09,0,29.28,.13,PZ-.028,.208,'granite')
   railing((s*3.646,.03),(s*3.646,29.211),.126,1.,'alum',1.68,1,'chrome',PZ-.047)
