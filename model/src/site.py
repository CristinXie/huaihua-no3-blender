# SPDX-License-Identifier: GPL-3.0-or-later
# Ground model. +X runs along the pitch, rotated about 11.3 degrees to true east.
PZ=2.32
GZ=-4.18
SZ=4.35
LIBZ=1.02
HZ=3.6
AZ=PZ+4.08
LEVEL=3.72
def grade(y):
 t=min(1,max(0,(y+31.)/91.))
 return GZ+(t*t*(3-2*t))*(.18-GZ)
def streetX(y):return -96.55+(y+35)*.036
def bend(x):return -53.25+.001075*(x-3)**2
def shill(x,y):
 # Mild hillside behind the residential terraces
 t=max(0,min(1,(y-233)/80.));t=t*t*(3-2*t)
 return HZ+8.65*t+t*(1.25*sin(.038*x+.03*y)+.38*cos(.05*x-.034*y))
def rearline(x):return 303.9-.381*x
def xwest(y):return -147-(y-249)*.987 if y>=249 else -147
def ymain(x):return PZ
zone(TOP+'/模型底盘')
WALL=[(-154,-74),(-117,-77),(-87,-81),(-44,-86),(0,-89.4),(45,-87.7),(93,-83.6),(136,-74.5),(179,-61.5),(205,-53),(193,-27),(175,36),(180,48.8),(188,57),(244,72),(249,84),(242,145),(228,161),(78,164),(73,140),(38,140),(37,291),(42,298),(-254,411),(-279,387),(-161,265),(-154,247)]
with part('01  展台 · 切边底座',.09):
 slab(WALL,-11.5,1.68,'plinth')
 slab(WALL,-9.82,.17,'brass')
 slab(WALL,-9.65,4.87,'plinth')
with part('02  基底 · 城市路面'):
 slab([(x*.9998,y*.9998)for x,y in WALL],-4.80,.215,'tarmac')
zone(N+'/摄影棚 · 渲染时显示')
with part('柔光接影台')as studio:quad(0,100,-11.58,2300,2300,'ground')
studio.o.hide_set(True)
zone(TOP+'/平台与挡墙')
def platform(name,ps,z,m):
 with part(name):
  slab(ps,-4.715,z+4.715,m,'stone')
platform('操场高台 · 南侧挡土墙',[(-89.218,-21.47),(-86.282,-34.317),(-85.817,-44.4)]+[(x,bend(x))for x in seq(-86,88,39)]+[(108,-42),(93,40),(88,61),(-26,61),(-40,52.4),(-87.69,52.4),(-88.95,6.35)],-.18,'fieldedge')
platform('教学平台 · 广场与门厅',[(-89,90),(-75,82.6),(-21,81.3),(12,82),(12,172),(-92,172),(-98,142)],PZ-.145,'walk')
platform('主路 · 后山下层台地',[(-144,109),(-102,90),(-99,68),(11,54),(31,64),(32,180),(-146,192)],.14,'walk')
platform('图书馆台地',[(13,60.6),(85,60.6),(87,118),(13,119)],LIBZ-.1,'walk')
platform('东院 · 台地挡墙',[(85.318,58.897),(100.993,54.921),(239,83),(231,154),(83,154),(83,88.16),(85.318,88.16)],SZ-.18,'stone')
platform('生活区 · 林下台地',[(-146,109),(-97,128),(-94.5,174),(30,174),(29,257),(-146,257)],HZ-.21,'moss')
TREES=[];BUSHES=[];CARS=[];SCENERY=[]
def tree(x,y,z,h=9,kind='camphor',w=1.,sector='中心广场'):
 TREES.append((*local((x,y,z)),h,kind,w,sector))
def bush(x,y,z,w=1.,h=.77,kind='shrub',sector='花坛'):
 BUSHES.append((*local((x,y,z)),w,h,kind,sector))
def car(x,y,z,a=0,c=None):
 CARS.append((*local((x,y,z)),a+degrees(direction()),c))
def planted(x,y,z,w,d,m='lawn',curb='steps',ht=.18):
 box(x,y,z-.03,w,d,ht+.021,m)
 rect(x,y,z-.02,w-.092,d-.092,.134,ht+.063,curb)
def plantedpath(ps,z,w=.7,h=.49,m='hedge',closed=False,density=.81):
 for a,b in zip(ps,ps[1:]+([ps[0]]if closed else [])):
  seg(a,b,z,w,h*.775,m)
  n=max(1,ceil(math.dist(a,b)/(density*w)))
  for j in range(n):
   t=(j+.5)/n;xx=a[0]+(b[0]-a[0])*t;yy=a[1]+(b[1]-a[1])*t
   bush(xx,yy,z+h*.354,w*1.16,h*.82,('shrub' if m=='hedge' else 'flower'))
