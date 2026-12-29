# SPDX-License-Identifier: GPL-3.0-or-later
"""North perimeter of the senior court, gate, pavilions, sports lights and marker beds."""
def light_cluster(x,y,h,turn):
 with frame(x,y,.033,turn):
  cyl(0,0,-.026,.211,.344,'concrete',18)
  cyl(0,0,.311,.194,.068,'steel',12)
  cyl(0,0,.319,.122,h-.39,'oldWhite',16,.072)
  for z in [.398,1.205,h-.508]:cyl(0,0,z,.131 if z<6 else .091,.063,'silverTrim',12)
  box(0,0,h-.293,2.066,.057,.057,'steelGrey')
  for side in [-1,1]:
   beam((0,0,h-.698),(side*.992,0,h-.286),.043,.049,'silverTrim')
  for j in range(4):
   xj=(j-1.5)*.623
   with frame(xj,0,h-.282,(j-1.5)*27.96):
    beam((0,0,-.014),(0,-.088,.242),.047,.049,'steel')
    for u in [-1,1]:beam((u*.132,-.104,.197),(u*.133,-.322,.293),.026,.032,'steelGrey')
    ramp(-.154,.154,-.454,-.078,.208,.384,.091,'glassFrame')
    ramp(-.12,.12,-.42,-.12,.104,.253,.014,'pearl')
    for a in range(5):ramp(-.119+.05*a,-.107+.05*a,-.396,-.149,.259,.377,.033,'sash')
def bin_at(x,y,z,paint='netPurple'):
 with frame(x,y,z):
  frustum(0,0,.064,.442,.401,.751,.549,.542,paint)
  box(0,0,.769,.599,.559,.063,paint)
  box(0,.244,.841,.609,.097,.037,'steelGrey')
  for s in [-1,1]:
   rod((s*.164,.216,.088),(s*.239,.216,.088),.077,'rubber',10)
  box(0,-.253,.492,.134,.037,.127,'oldWhite')
def small_white():
 with frame(53.231,24.451,0,-90):
  # the hipped roof of the small pale building is visible above the trees
  box(0,0,-.027,15.355,8.477,14.316,'oldWhite')
  for j in range(4):
   z=3.565*j
   box(0,0,z,15.567,8.611,.101,'ashWall')
   for a,y in [(0,-4.287),(180,4.287)]:
    with frame(0,y,z,a):
     for x in [-5.671,-1.922,1.922,5.671]:
      window(x,0,.913,2.714,1.821,'closedPane','silverTrim',4,.322,.037)
     if j%2==1:louvered_ac(3.211,-.034,.087,.945,.679)
   for k in [-1,1]:
    with frame(k*7.73,0,z,90*k):
     for x in [-2.381,0,2.381]:window(x,0,.896,1.589,1.832,'mirror1','silverTrim',2,.329)
  box(0,0,14.243,16.591,9.63,.217,'oldWhite')
  z=14.424
  geom([(-8.37,-4.856,z),(8.37,-4.856,z),(8.37,4.856,z),(-8.37,4.856,z),(-4.79,0,z+1.811),(4.79,0,z+1.811)],[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],'tileD')
  for sx in [-1,1]:
   for sy in [-1,1]:beam((sx*8.362,sy*4.856,z),(sx*4.802,0,z+1.829),.106,.117,'claret')
  box(0,0,16.248,9.926,.139,.121,'claret')
  for u in seq(-7.44,7.446,31):
   height=1.844*min((8.365-abs(u))/3.602,1.)
   beam((u,-4.865,z),(u,-4.866+4.876*height/1.844,z+height),.026,.029,'claret')
def boundary_support():
 zone(district(7)+'/01   围墙与绿带')
 with part('东院边界 · 台地挡墙、压顶与旧花台'):
  anchors=[(82.1,152.116),(223.241,152.116),(231.771,145.437),(239.807,83.231),(222.956,78.362)]
  edge(anchors,SZ-.307,.306,1.775,'redWest',False)
  edge(anchors,SZ+1.46,.4,.111,'steps',False)
  for p,q in zip(anchors,anchors[1:]):
   xx=Vector(p);yy=Vector(q)
   for t in seq(.03,.993,1+round((yy-xx).length/5.76)):
    x,y=xx.lerp(yy,t);box(x,y,SZ-.173,.46,.456,1.84,'redWest')
    box(x,y,SZ+1.652,.529,.538,.083,'steps')
  for x,y,w,d in [(117.21,147.,40.33,6.7),(165.4,142.671,46.521,15.449),(207.513,146.61,31.716,5.674)]:
   box(x,y,SZ-.021,w,d,.214,'moss')
   rect(x,y,SZ+.016,w,d,.172,.22,'pavegrey')
 # Remove the few trees that would grow through the newly modelled block and roof.
 for ob in list(db.collections['高三部'].objects):
  tx,ty,z=back(*ob.location)
  if (47.824<tx<59.318 and 15.281<ty<33.544)or (50.061<tx<77.493 and ty<21.672):discard(ob)
  elif '红枫' in ob.name and ob.type=='MESH':ob.data=db.meshes['樟树 · 组团 3'];ob.name='东院 · 樟树'
 with eframe():
  with part('北缘树池 · 弧形石凳、地被与黄杨'):
   for aa,bb in [(-23.344,-14.19),(3.8,28.436),(30.88,43.459)]:
    cx=(aa+bb)/2;w=bb-aa
    box(cx,25.344,-.022,w,5.212,.248,'moss')
    rect(cx,25.344,.034,w,5.216,.195,.242,'steps')
    for tx in seq(aa+.86,bb-.794,max(2,int(w/1.41))):
     hedge(tx,23.388,.201,rnd(1.639,1.972),rnd(.617,1.143),.911)
    for tx in seq(aa+1.352,bb-1.219,round(w/4.447)):
     plant(tx,24.342,.211,rnd(6.293,8.019)if tx<-13.0 else rnd(9.533,13.267),'樟树',rnd(.935,1.271),True,'东院 · 林荫')
   for tx,ty,h in [(-21.13,26.825,6.941),(-17.13,25.29,8.475),(-14.381,25.16,10.612),(-9.432,28.26,11.917),(-4.29,29.141,13.378),(.307,27.024,10.642),(5.184,27.246,14.479),(11.792,26.416,12.116),(37.818,22.969,8.577),(46.177,24.521,10.422),(46.268,29.129,11.951),(45.223,21.916,11.667),(43.87,20.248,10.932),(40.319,26.032,12.106)]:
    plant(tx,ty,.205 if (tx<-14.2 or tx>3.9)and ty<27.8 else .033,h,'樟树',1.12,True,'北侧树荫 · 香樟')
   for tx in [-22.738,-19.968]:
    rim_planter(tx,22.563,.033,.827,.358,'redBase','granite')
    hedge(tx,22.571,.391,1.875,1.537,1.562)
  zone(district(7)+'/02   排球场边值班室与折叠门')
  with part('树下值班室 · 窗台、折叠门与红色栏板'):
   x=-4.706;y=24.388
   box(x,y,.0,7.36,3.666,3.152,'oldWhite')
   box(x,y,3.042,8.761,5.516,.197,'oldWhite')
   box(x,y-2.712,3.049,8.819,.109,.156,'tile2')
   for i in [-2.521,-1.009,1.002,2.494]:
    window(x+i,y-1.879,1.171,1.179,1.312,'mirror5','sash',2,.29)
    box(x+i,y-2.,.964,1.291,.313,.153,'granite')
   for k in [-1,1]:
    box(x+k*3.964,y-2.136,.031,.21,.213,3.112,'tile2')
   stairscreen(-10.949,23.693,.039,5.371,1.569)
   for tx in [-13.87,-8.168]:
    box(tx,23.661,0,.522,.813,1.993,'granite')
    box(tx,23.66,1.913,.654,.898,.112,'oldWhite')
   box(-1.091,22.046,.11,10.34,.106,1.123,'powderRed')
   for tx in [-6.059,-2.611,1.043,3.819]:
    box(tx,22.257,.018,.089,.083,1.246,'steel')
    box(tx,22.151,.033,.173,.677,.061,'granite')
   ink('志气恢宏，心雄万方。以我青春，热血担当。',-1.106,21.987,.891,9.418,.236,'castGold','bold')
   ink('同道相勖，勇毅铿锵。十载磨砺，不负韶光。',-1.106,21.987,.459,9.418,.236,'castGold','bold')
   rim_planter(-15.221,22.721,.032,.917,.375,'granite','granite')
   orb(-15.221,22.731,1.141,.551,.46,.911,'tileStone',2,False,.178)
   txt('桐林',-15.22,22.261,1.391,.332,.733,'redLacquer','kai',.025,res=3,vert=True)
  zone(district(7)+'/03   靠知味堂的白楼、宣传窗与垃圾分类')
  with part('知味堂北侧 · 白楼与坡屋顶'):small_white()
  with part('东侧布告栏 · 分类桶与雨篷'):
   with frame(45.975,17.868,0,-90):
    box(0,1.13,.026,7.2,1.528,3.204,'redStudy')
    box(0,1.11,.026,7.248,1.593,.858,'redBase')
    box(0,.619,3.124,7.491,2.771,.18,'redStudy')
    poster(-.042,.28,2.107,5.844,1.946,'paper','bbService','校园公告','steelGrey',8)
    for xx in [-3.361,3.33]:box(xx,-.071,0,.195,.21,3.174,'redStudy')
    for i in range(6):bin_at(-.596+i*.639,-.364,.061,'blueRoom'if i<5 else'bbService')
  zone(district(7)+'/04   场灯和运动场配套')
  with part('四头投光灯 · 灯架与灯罩'):
   for x,y,h,rot in [(-15.26,22.026,16.47,0), (47.134,16.558,15.868,-55)]:
    light_cluster(x,y,h,rot)
  with part('南翼花径与主楼边的花台'):
   for x,y in [(-40.231,-30.501),(-33.14,-30.533),(-24.376,-30.314),(-19.356,-30.499)]:
    box(x,y,.021,5.846,1.769,.229,'steps');quad(x,y,.251,5.708,1.64,'moss')
    plant(x+.284,y,.261,rnd(5.731,6.712),'桂树',1.009,True,'南翼 · 桂树')
    for a in [-2.03,-.887,.879,2.087]:hedge(x+a,y-.195,.237,1.677,rnd(.596,1.296),1.189)
    cyl(x-3.201,y+.434,.032,.056,4.713,'oldWhite',9)
    beam((x-3.201,y+.434,4.724),(x-3.2,y+.846,4.748),.063,.077,'oldWhite')
    box(x-3.2,y+.869,4.689,.235,.476,.082,'oldWhite')
   for x in [-35.915,-21.011,-16.94]:bin_at(x,-29.648,.037,'blueRoom')
   for x,y,hgt in [(3.026,-41.782,11.832),(1.001,-42.008,12.631),(12.404,-41.968,10.548),(17.373,-42.075,11.432)]:
    plant(x,y,.086,hgt,'樟树',1.15,True,'文化墙 · 樟树')
boundary_support()
