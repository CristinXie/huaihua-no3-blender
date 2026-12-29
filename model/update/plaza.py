# SPDX-License-Identifier: GPL-3.0-or-later
"""West end of the main plaza. The red pedestrian strip descends beside the stone steps."""
def flower_hedge(x,y,z,w,d,h):
 box(x,y,z-.019,w,d,.233,'pavegrey')
 box(x,y,z+.189,w-.191,d-.191,h*.628,'hedge')
 for i in [-1,1]:
  for ty in seq(y-.5*d+.47,y+.5*d-.47,ceil(d/.819)):
   hedge(x+i*w*.202,ty,z+.397,w*.589,rnd(.548,.739)*h,.891)
def solar_post(x,y,z,h,deg=-18):
 with frame(x,y,z,deg):
  cyl(0,0,0,.197,.285,'granite',14)
  cyl(0,0,.239,.118,.126,'oldWhite',16)
  cyl(0,0,.349,.067,h-.333,'oldWhite',10,.048)
  beam((0,.056,h),(.384,.06,h+.083),.063,.059,'oldWhite')
  box(.619,.044,h-.037,.532,.217,.106,'oldWhite')
  box(.627,.045,h-.049,.476,.18,.019,'lamp')
  if h>4:
   beam((0,0,h-.858),(.119,.0,h-.699),.055,.055,'silverTrim')
   ramp(-.617,.611,-.398,.398,h-.685,h-1.143,.059,'silverTrim')
   for i in range(9):
    for j in range(6):
     x0=-.588+j*.197;y0=-.373+i*.083
     ramp(x0,x0+.188,y0,y0+.077,h-.905-.5754*y0,h-.905-.5754*(y0+.077),.012,'solarBlue')
   for y0 in [-.037,.096]:box(0,y0,h-1.899,.187,.091,.519,'silverTrim')
def paved_square():
 surface('marblePts','广场石材 · 灰带','9D9C94','A4A5A0','827F77',.617,.617,.007,0,.294,.003,smooth=.592,offset=0,stone=True)
 surface('pinkTile','广场石材 · 红边','9D5856','955450','71443B',.727,.693,.004,0,.352,.0027,smooth=.534,offset=0,stone=True)
 for i,(c1,c2)in enumerate([('D0C2AB','B6AC9B'),('C7BCB0','BFAE9E'),('C9BFB6','BEAFA6'),('BFB8B1','B7AAA2'),('CEBFB0','B8ADA5'),('D5CBC3','BEB9A7')]):
  material('walkP'+str(i),'广场石卵 · '+str(i),c1,.533,noise=(2.293,c2),bump=(58,.0016,.39))
 # Preserve the existing upper terrace boundary. Only the flat support below the stone pavement is lowered.
 geo=db.objects['教学平台 · 广场与门厅'];rel=geo.matrix_world
 for v in geo.data.vertices:
  if (rel@v.co).z>2.03:v.co.z-=.738
 geo.data.update()
 material('walkP6','广场石卵 · 新补浅石','D8D0C9',.529,noise=(4.13,'D1CEC4'),bump=(76,.0028,.391))
 material('walkP7','广场石卵 · 裸色旧石','AA9E98',.643,noise=(4.318,'B3A6A2'),bump=(83,.0026,.421))
 for name in ['浅米与暖灰 · 错色石板','同心方框拼花 · 铁红石与灰麻','广场 · 板底与分段排水']:discard(name)
 zone(B+'/广场石材铺装')
 with part('广场 · 排水、基座和板中分缝'):
  slab([(-90.3,83.08),(11.8,83.08),(11.8,151.294),(-90.3,151.294),(-90.3,144.086),(-76.744,144.086),(-76.744,91.899),(-90.3,91.899)],PZ-.895,.882,'pavegrey')
  box(-35.32,84.42,PZ-.202,77.,3.83,.203,'pave2')
  box(-30.,153.76,PZ-.186,88,5.34,.18,'walk')
  box(-76.641,117.998,PZ-.76,.201,52.165,.736,'granite')
  for x in [-76.576,8.94]:
   box(x,117.42,PZ-.031,.142,62,.033,'storm')
   for j in range(190):box(x,87.201+.319*j,PZ+.002,.148,.036,.008,'steelGrey')
 with part('中心广场 · 浅米灰花岗石板与修补色差'):
  for i in range(169):
   for j in range(113):
    x=-89.645+i*.6;y=83.201+j*.6
    if x<-76.74 and 91.89<y<144.094:continue
    k=pick([0,1,1,1,2,2,2,3,4,4,5])
    patch=sin(x*1.014+y*.131)+.95*sin(x*.613+y*2.637+sin(x*1.563))+.78*cos(y*1.713+x*.894)
    if patch>1.524 and k in [0,1,2,5]:k=6
    elif patch<-1.789 and k in [1,2,3]:k=7
    quad(x,y,PZ,.591,.591,'walkP'+str(k))
 with part('中心广场 · 暗红方框与通长灰带'):
  for x in [-75.612+i*9.60 for i in range(10)]:quad(x,117.563,PZ+.003,.582,65.366,'marblePts')
  for j in range(8):
   y=85.12+9.60*j
   quad(-32.183,y,PZ+.004,87.642,.591,'marblePts')
  for i in range(7):
   xx=-70.82+i*9.6
   for j in range(7):
    yy=89.92+9.60*j
    rectline(xx,yy,PZ+.006,7.291,7.286,.171,'pinkTile')
    if (i*19+j*23)%10==1:
     for s,t in [(1,1),(1,-1),(-1,-1),(-1,1)]:quad(xx+s*4.631,yy+t*4.63,PZ+.008,.318,.314,'walkP4')
  for xx in [-7.931,1.32,9.119]:
   for yy in seq(89.912,147.512,7):rectline(xx,yy,PZ+.0045,4.795,4.795,.414,'pavegrey')
  for xx in [-66.32,-54.11,-27.61,-4.03]:
   for yy in [94.027,113.54,128.064]:
    grate(xx,yy,PZ-.018,.616,.601,'steelGrey')
  for y in [103.86,132.91]:quad(-2.46,y,PZ+.005,26.3,.162,'pavered')
  for x,y in [(-59.912,111.744),(-46.889,91.82),(-68.193,129.791)]:
   slab([(x-.487,y-.138),(x+.092,y-.138),(x+.092,y-.307),(x+.579,y),(x+.092,y+.307),(x+.092,y+.138),(x-.487,y+.138)],PZ+.011,.002,'lineGym')
def update_planting():
 # Remove pots, not only their canopies. Keep the unobstructed mature trees shown in the photographs.
 rings=[(-67.02,138.243),(-61.21,142.13),(-62.8,136.9),(-57.2,138.69),(-76.42,112.92),(-84.43,97.284),(-80.18,97.284),(-75.9,97.284),(-71.14,97.284),(-67.98,97.284)]
 def hits(x,y,z):
  if -88.347<x<-76.885 and 100.77<y<142.668:return True
  return any(hypot(x-a,y-b)<1.724 for a,b in rings)
 global plaza_hits
 plaza_hits=hits
 for n in ['庭院 · 树池、花台与沿廊绿篱','教学楼前 · 两翼香樟与桂花']:strip_mesh(db.objects[n],hits)
 for ob in list(sc.objects):
  if not ob.name.startswith(('常绿灌木','樟树','桂树','悬铃木','红花檵木')):continue
  x,y,z=ob.location
  if -90<x<-51 and 93<y<147 and hits(x,y,z):discard(ob);continue
  if ob.name.startswith('樟树')and -72<x<-70 and abs(y-112.92)<.11:ob.scale*=1.135
 zone(B+'/庭荫与照明/01   三株香樟与半月池旁的树荫')
 with part('广场西侧 · 铁红矮座与圆形树池'):
  for x,y,h,scale in [(-75.23,112.92,11.53,1.06),(-65.392,112.92,11.736,.936),(-75.064,97.252,12.606,1.09),(-70.979,97.296,11.298,1.063),(-66.981,97.29,9.898,.973),(-54.366,140.658,11.775,.913)]:
   rim_planter(x,y,PZ+.011,1.142,.305,'redBase','granite')
   disk(x,y,PZ+.33,.995,'treeLawn')
   plant(x,y,PZ+.33,h,'樟树',scale,True,'广场 · 香樟')
   for a,b in wheel(14):disk(x+.794*a,y+.794*b,PZ+.335,.063,'blackSoil',8)
  for x,y,h in [(-22.458,109.377,8.966),(-23.248,120.632,9.537)]:
   rim_planter(x,y,PZ+.015,1.116,.236,'granite','steps')
   plant(x,y,PZ+.249,h,'桂树',.991,True,'半月池 · 桂树')
def west_border():
 zone(B+'/广场出入口/01   西侧步道、石阶和太阳能庭院灯')
 with part('西侧高差 · 红色步行带、慢车道和场边排水'):
  low=PZ-.694
  box(-83.67,117.996,low-.237,13.917,52.31,.219,'granite')
  for a,b,za,zb in [(91.88,100.45,PZ+.006,low),(100.45,135.035,low,low),(135.035,144.13,low,PZ+.006)]:
   for x0,x1,dh,m in [(-90.42,-82.041,.0,'tarmac'),(-82.18,-81.903,.137,'granite'),(-81.919,-78.16,.113,'footRed'),(-78.162,-76.707,.096,'steps')]:
    ramp(x0,x1,a,b,za+dh,zb+dh,.187,m)
   for x in [-82.539,-89.346]:
    ramp(x-.08,x+.08,a,b,za+.015,zb+.015,.015,'oldWhite')
  for y in [102.271,116.672,127.749,134.92]:
   box(-80.053,y,low+.113,3.679,.279,.018,'tileStone')
  box(-80.026,132.211,low+.108,1.652,1.021,.037,'steelGrey')
  rect(-80.026,132.211,low+.143,1.636,1.017,.048,.009,'iron')
  for y in [107.219,116.307,126.357,132.241]:
   with frame(-78.671,y,low+.107,-90):
    w=5.474 if y<110 else 3.754
    stair(0,0,0,w,1.914,.587,5,'granite','steps')
    for sign in [-1,1]:
     xx=(w/2-.093)*sign
     railing((xx,.028),(xx,1.891),.129,.791,'silverTrim',.949,0,'chrome',.635)
     rod((xx,0,.916),(xx,-.321,.916),.036,'chrome')
     cyl(xx,-.321,.053,.028,.868,'chrome',8)
  for y,d in [(102.54,3.507),(112.243,4.19),(121.28,6.021),(129.199,1.938),(134.594,1.631)]:
   flower_hedge(-77.814,y,PZ-.584,1.763,d,.994)
  for y in [105.751,117.52,138.446]:
   solar_post(-76.493 if y!=138.446 else -70.973,y,PZ+.011,5.27,-8.683)
  for y in [98.721,105.167,112.086,118.279,123.182,128.506,135.156,140.161]:
   z=low+(.694*max(0.,100.45-y)/8.57+.694*max(0,y-135.035)/9.095)
   x=-82.909
   rim_planter(x,y,z+.018,1.027,.269,'redBase','granite')
   plant(x,y,z+.29,rnd(10.98,13.217),'樟树',rnd(1.081,1.262),True,'西侧道 · 樟树')
  for y in [111.229,119.475,127.291,132.711]:grate(-82.564,y,low-.014,.469,.797,'steelGrey')
paved_square()
update_planting()
west_border()
