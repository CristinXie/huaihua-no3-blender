# SPDX-License-Identifier: GPL-3.0-or-later
# Perimeter, street-level views and retaining walls. Heights relative to the football pitch.
def level_patch(ps,z,m='walk',base=-4.674,side='stone'):
 slab(ps,base,z-base,m,side)
def variable_patch(ps,m,base=-4.652,side='stone',top=True):
 if area2([(a,b)for a,b,z in ps])<0:ps=ps[::-1]
 n=len(ps)
 fs=[tuple(range(n-1,-1,-1)),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)]
 geom([(a,b,base)for a,b,z in ps]+ps,fs,[side,m]+[side]*n)
def corridor_soil(x0,x1,y0,y1,h0,h1,m='lawn',base=-4.638):
 variable_patch([(x0,y0,h0),(x1,y0,h0),(x1,y1,h1),(x0,y1,h1)],m,base)
def wall_line(a,b,z,h=2.17,m='tile2',c='marble',fence=0):
 dx=b[0]-a[0];dy=b[1]-a[1];d=hypot(dx,dy)
 with frame(*a,z,degrees(atan2(dy,dx))):
  box(.5*d,0,-.167,d,.34,h+.167,m)
  box(.5*d,0,h-.017,d+.089,.408,.103,c)
  for xx in seq(0,d,max(2,round(d/4.33)+1)):
   box(xx,0,-.111,.472,.472,h+.37+fence*.935,m)
   box(xx,0,h+.21+fence*.935,.556,.55,.093,c)
  if fence:railing((0,0),(d,0),h+.061,fence,'steel',1.67,1,'chrome')
def park_stripe(x,y,z,n,deg=0,w=2.625,d=5.13,fullness=.64,ms='stripe'):
 with frame(x,y,z,deg):
  for i in range(n+1):
   a=w*(i-.5*n)
   quad(a,0,.013,.087,d,ms)
   if i==n:continue
   x0=a+w*.5
   quad(x0,d*.5,.013,w,.095,ms)
   for dx in [-.59,.59]:
    box(x0+dx,d*.5-.82,.013,.551,.163,.121,'rubber')
    box(x0+dx,d*.5-.83,.137,.172,.16,.009,'yellowline')
   if rnd(0,1)<fullness:car(x0,rnd(-.12,.11),.008,rnd(-2,2)+pick([0,0,0,180]))
def old_ac(x,y,z):
 box(x,y-.204,z,.797,.435,.552,'lightgrey')
 box(x,y-.425,z+.042,.723,.035,.462,'frost')
 rod((x-.12,y-.446,z+.282),(x-.12,y-.449,z+.282),.203,'steel',10)
 for u in [-.118,-.039,.039,.118]:box(x-.121,y-.455,z+.278+u,.363,.019,.015,'alum')
 box(x+.201,y-.458,z+.386,.126,.024,.034,'navy')
def townblock(name,x,y,z,w,d,rot,n,levels,cladding='old',style=0,shade='tileD',shop=False,solar=True,base=None):
 # Staggered enclosed balconies, service stairs and individual window arrangements.
 with frame(x,y,z,rot):
  dh=3.06 if style!=2 else 3.28
  first=3.753 if shop else dh
  ht=(levels-1)*dh+first
  dw=w/n;sideM='tile2' if cladding not in ['rust','oldpeach'] else 'old'
  with part(name+' · 结构与瓦面'):
   if base is None:base=z-1.734
   box(0,0,base-z,w,d,ht+z-base,cladding)
   rect(0,0,-.18,w,d,.146,.608,'slate')
   if not shade:
    flatroof(0,0,ht+.026,w+.32,d+.31,.561,sideM,'roofd',4.31)
    box(w*.225,1.179,ht,3.491,4.252,2.161,cladding)
    flatroof(w*.225,1.179,ht+2.181,3.71,4.5,.287,sideM,'roof')
    blind(w*.225,-.997,ht+.228,.938,1.602)
   else:
    flatroof(0,0,ht+.026,w+.22,d+.25,.284,sideM)
    pitched(0,0,ht+.276,w+.682,d+.558,min(d*.176,1.716),shade,'roof')
    for k in range(0,n,3):
     box((k+.5)*dw-w*.5,1.951,ht+.122,.677,.526,1.718,'tile2')
     box((k+.5)*dw-w*.5,1.951,ht+1.807,.801,.642,.103,'slate')
   if solar:
    for i in range(1,n,3):
     if rnd(0,1)<.32:continue
     sx=(i+.5)*dw-w*.5
     h1=ht+(1.377 if shade else .096)
     beam((sx,-3.961,h1),(sx,-2.477,h1+1.037),1.652,.081,'navy')
     for dx in seq(-.747,.749,8):rod((sx+dx,-3.957,h1+.049),(sx+dx,-2.478,h1+1.104),.018,'pipe',6)
     rod((sx-.972,-2.442,h1+1.177),(sx+.962,-2.442,h1+1.177),.226,'alum',14)
     for dx in [-.733,.733]:
      box(sx+dx,-2.44,ht,.079,.081,h1+1.094-ht,'titanium')
      if shade:box(sx+dx,-3.924,ht,.068,.072,h1+.089-ht,'titanium')
   for tx in [0,180,90,-90]:
    with frame(0,0,0,tx):
     span,dep=(w,d)if tx%180==0 else (d,w)
     for i in range(1,levels):
      zz=first+(i-1)*dh
      box(0,-dep/2-.026,zz-.115,span+.096,.153,.102,sideM)
     if tx%180:continue
     for xx in seq(-w*.484,w*.484,max(2,round(w/12)+1)):
      drainpipe(xx,-d*.5-.104,.164,ht-.157,.058)
  with part(name+' · 窗、雨篷和生活阳台'):
   for az in [0,180,90,-90]:
    with frame(0,0,0,az):
     main=az%180==0
     span,dep=(w,d)if main else (d,w)
     front=-dep*.5
     count=n if main else max(2,round(d/4.364))
     dx=span/count
     for j in range(levels):
      z0=0 if j==0 else first+dh*(j-1)
      if shop and j==0 and az==0:continue
      for i in range(count):
       xx=-span/2+(i+.5)*dx
       bal=main and (az==0 or style in [1,3]) and (style in [1,3]or i%3==0 or (i+2)%5==0) and (j>0 or style==3)
       wh=1.511 if main else 1.316
       if bal:
        xw=dx-.073
        pr=1.147 if style==3 else .985
        box(xx,front-pr/2,z0-.139,xw+.034,pr+.044,.179,'concrete')
        for s in [-1,1]:box(xx+s*(xw/2-.071),front-pr/2,z0,.133,pr,dh,'tile2')
        if j==levels-1:box(xx,front-pr*.5,z0+dh-.098,dx+.04,pr+.236,.151,sideM)
        box(xx,front-pr+.047,z0+.016,xw,.162,.848,sideM if style!=1 else cladding)
        box(xx,front-pr,z0+.825,xw+.042,.257,.086,'marble')
        if style==1 and az==0 and i%3==2:
         window(xx,front-.051,z0+.021,xw*.737,2.344,'any','pipe',3,.224,.05,sill=False)
         railing((xx-xw*.49,front-pr),(xx+xw*.49,front-pr),z0+.87,.344,'steel',.68)
         if j<levels-1:box(xx,front-pr-.17,z0+2.625,xw,.484,.071,pick(['jadeRoof','pipe','bluegrey']))
        else:
         window(xx,front-pr+.018,z0+.915,xw-.135,dh-1.032,pick(WIN+('wine2','wine','win3')),'pipe',4,.223,.05,sill=False)
         if style in [1,3]and rnd(0,1)<.641:old_ac(xx-.643,front-pr-.099,z0+.192)
       elif main:
        width=min(dx*.689,2.615)if style!=2 else dx*.789
        bay=i%5==1 and az==180
        window(xx,front-.056,z0+(.592 if bay else .967),width if not bay else 1.217,wh if not bay else 1.963,'any','alum',3 if not bay else 2,.22,.056)
        if rnd(0,1)<.291:old_ac(xx+dx*.169,front-.111,z0+.199)
        if style!=2 and rnd(0,1)<.256:box(xx,front-.275,z0+2.554,width+.152,.579,.064,pick(['terra','bluegrey','parapet']))
       elif i==count//2 or style==2:
        window(xx,front-.057,z0+.963,1.61,1.529,'any','pipe',2,.21,.061)
       elif i==0 and j%2==1:
        blind(xx,front-.033,z0+1.193,.725,.713,n=6)
     if main and not shop:
      for i in range(1,n,4):
       xx=(i+.5)*dx-span/2
       box(xx,front-1.133,0,1.914,.329,2.54,'steps')
       window(xx,front-1.348,.047,1.63,2.371,'win3','darkalu',2,.154,.066)
       box(xx,front-1.078,2.534,2.434,2.177,.146,'marble')
       for q in [-.899,.899]:box(xx+q,front-.654,0,.12,1.1,2.575,'concrete')
       box(xx,front-1.692,-.103,2.4,1.012,.229,'granite')
       if az==180 and style==2:break
   if shop:
    shops=['文具','书店','文印','早餐','书屋','饮品','面馆','花店','眼镜','便利店']
    for i in range(n):
     xx=-w*.5+(i+.5)*dw;f=-d*.5
     with frame(xx,f,0):
      c=pick(['ironred','darkalu','sky','teal','darkwood','deepred'])
      window(0,-.09,.078,dw-.242,2.732,'win3','alum',4,.233,.082)
      for v in [-1,1]:box(v*(dw/2-.073),-.15,.021,.162,.408,3.669,'tile2')
      box(0,-.357,2.636,dw-.028,.516,.904,c)
      box(0,-.669,2.583,dw-.126,.763,.092,'alum')
      txt(shops[i%10],0,-.653,3.081,1.786,.533,'milk','bold',.043,res=2)
      if i%3:
       with frame(.18,-1.397,.019):
        box(0,0,0,1.737,.931,.974,'old')
        box(0,0,.97,1.861,.996,.073,'board')
        for ii in range(7):box(ii*.242-.758,0,1.041,.217,.677,.093+(ii%3)*.066,pick(BOOK))
def southwest():
 zone(K+'/K2   临街旧楼与巷道')
 with part('迎丰中路 · 路肩与端头'):
  ps=[(-153.768,-73.68),(-117.,-76.72),(-87.,-80.72),(-44.,-85.72),(0.,-89.12),(45.,-87.42),(93.,-83.32),(136.,-74.24),(179.,-61.23),(204.58,-52.82),(192.7,-27),(177.563,bend(177.56)-1.8)]
  ps+=[(x,bend(x)-32.16)for x in seq(177.44,-153.633,98)]
  level_patch(ps,GZ-.094,'leaflow')
  edge([(-153.65,-73.61),(-117.,-76.61),(-87.,-80.61),(-44.,-85.61),(0.,-89.),(45.,-87.31),(93.,-83.21),(136.,-74.14),(179.,-61.12),(204.49,-52.71)],GZ-.209,.218,.293,'slate',False)
  for x in seq(-152.33,-90.44,28)+seq(94.23,174.852,24):
   bush(x,bend(x)-35.214,GZ-.103,rnd(1.725,2.873),rnd(.484,1.19),'shrub','迎丰中路')
  for x in [-151.56,-144.6,-134.04,-128.37,-123.01,139.15,149.455,159.796,166.273,174.271,185.024]:
   y=bend(x)-37.676
   if x>177:y-=4.115
   tree(x,y,GZ-.112,rnd(6.88,10.1),pick(['camphor','plane','ginkgo']),1.07,'迎丰中路')
  # pad beside the entrance and lane outside the school boundary
  level_patch([(-153.65,bend(-153.65)-.58)]+[(x,bend(x)-.63)for x in seq(-151.943,-102.263,24)]+[(-102.33,-37.81),(-100.178,51.472),(-151.891,52.56),(-153.66,19.15)],GZ-.061,'walk')
  level_patch([(-104.23,-44.128),(-86.71,-45.514),(-85.51,-34.327),(-104.62,-34.249)],GZ-.031,'tarmac')
  level_patch([(-153.4,-22.29),(-128.271,-25.221),(-121.171,73.342),(-152.967,74.451)],GZ+.088,'moss')
  level_patch([(-153.67,-17.35),(-119.17,-23.331),(-113.411,68.93),(-124.317,89.716),(-153.61,83.27)],GZ+.153,'tarmac')
  for y in seq(-14.91,59.23,10):
   tree(-123.7+.054*y,y,GZ+.117,rnd(6.633,11.233),'plane',1,'西街')
  for y in seq(-11.42,64.56,11):
   tree(-152.183,y,GZ+.147,rnd(7.634,11.539),'camphor',.898,'西街')
  corridor_soil(-153.614,-96.311,65.8,110.72,GZ+.171,3.331,'lawn')
  # The school avenue and adjacent street follow different grades
  ys=seq(-35.21,60.417,38)
  for ya,yb in zip(ys,ys[1:]):
   pa=streetX(ya);pb=streetX(yb);za=grade(ya);zb=grade(yb)
   variable_patch([(pa-5.824,ya,za-.066),(pa+5.244,ya,za-.066),(pb+5.244,yb,zb-.066),(pb-5.824,yb,zb-.066)],'tarmac')
   variable_patch([(pa-11.55,ya,za-.071),(pa-5.329,ya,za-.071),(pb-5.329,yb,zb-.071),(pb-11.55,yb,zb-.071)],'tarmac')
   variable_patch([(pa-6.873,ya,za+.034),(pa-5.312,ya,za+.034),(pb-5.312,yb,zb+.034),(pb-6.873,yb,zb+.034)],'soil')
   if ya>-29.39:variable_patch([(pa+4.665,ya,-.231),(pa+9.166,ya,-.231),(pb+9.166,yb,-.231),(pb+4.665,yb,-.231)],'moss')
   if ya>-28:beam((pa-7.033,ya,za-.035),(pb-7.033,yb,zb-.035),.218,.19,'granite')
  # row of mopeds, lit only on the lower half of the alley
  for y in [-21.42,-18.236,-16.942,-15.734,-1.533,4.991,6.003,7.239,9.069,13.266,15.225,31.81,36.23,37.77]:
   with frame(streetX(y)-9.517,y,grade(y)-.025,pick([218,237,242,227])):
    for dy in [-.652,.652]:
     rod((-.074,dy,.207),(.074,dy,.207),.218,'rubber',14)
     rod((-.091,dy,.207),(.091,dy,.207),.131,'alum',12)
    paint=pick(['sky','wine','tileD','steel','pipe','ironred'])
    box(0,.036,.245,.413,1.096,.122,'iron')
    orb(0,.373,.502,.261,.492,.272,paint,2)
    orb(0,.33,.739,.254,.442,.088,'black',2)
    beam((0,-.313,.284),(0,-.61,.903),.404,.172,paint)
    rod((0,-.664,.191),(0,-.471,1.034),.039,'frost')
    rod((-.336,-.483,1.019),(.336,-.483,1.019),.031,'black')
    orb(0,-.622,.931,.152,.076,.085,'clearp',2)
  level_patch([(-153.667,38.36),(-117.666,47.359),(-98.35,60.364),(-92.455,94.34),(-144.677,118.66),(-153.545,110.74)],.098,'walk')
  for y in [58.91,71.068,84.64,94.445,103.754]:
   tree(-140.3,y,.096,rnd(10.116,14.325),'camphor',1,'西街')
  corridor_soil(-153.562,-140.35,83.46,123.69,.142,HZ-.17,'moss')
  park_stripe(-131.4,58.86,.098,7,90,fullness=.61)
  for x in [-149.01,-144.063,-129.712,-120.383,-113.277]:
   tree(x,103.695,2.979,rnd(8.375,12.951),'plane',.926,'西街')
 townblock('西沿街商住楼',-113.51,-10.558,GZ-.031,48.61,11.47,87.95,12,7,'tile2',3,None,True,False,-4.721)
 townblock('西侧长屋',-111.046,45.536,-.963,49.69,12.946,87.969,13,5,'old',1,'bluegrey',False,False,-4.666)
 townblock('迎丰中路 · 转角楼',-136.137,-18.861,GZ+.081,29.291,11.471,-10.912,7,6,'oldpeach',1,None,True,False)
 townblock('沿巷住宅',-139.76,9.312,GZ+.157,33.64,10.558,86.51,9,6,'old',0,None,False,True)
 townblock('沿巷住宅 · 后排',-140.581,45.461,GZ+.121,27.541,10.658,88.492,7,6,'oldpeach',0,'tileD',False,True)
 townblock('西侧坡地 · 旧楼',-130.531,85.037,.225,36.162,11.233,-7.128,10,5,'tile2',0,'tileD',False,True)
 zone(I+'/I4   街边围墙')
 with part('正门东侧 · 黑石墙和不锈钢栏杆'):
  # from the guardhouse to the south embankment
  ps=[(-89.39,-34.817),(-86.502,-35.318),(-86.283,-44.993),(-82.,bend(-82.)+.057)]
  for a,b in zip(ps,ps[1:]):
   seg(a,b,GZ-.146,.612,4.327,'plinth')
   seg(a,b,.036,.729,.167,'black')
   railing(a,b,.196,1.34,'chrome',1.52,1,'chrome')
   n=round(math.dist(a,b)/1.6)
   for j in range(n+1):
    xx=a[0]+j/n*(b[0]-a[0]);yy=a[1]+j/n*(b[1]-a[1])
    cyl(xx,yy,.076,.067,1.583,'chrome',9)
    orb(xx,yy,1.681,.104,.104,.105,'frost',2)
  level_patch([(-89.399,-34.701),(-86.18,-34.814),(-85.39,-43.52),(-82.821,-42.23),(-88.64,-19.734),(-91.953,-22.571),(-91.31,-29.209),(-89.18,-29.41)],-.19,'moss')
  for x,y in [(-85.371,-31.82),(-82.336,-39.047),(-86.282,-24.516),(-83.691,-35.299)]:
   tree(x,y,-.061,rnd(10.04,14.452),'camphor',1.016,'正门')
  for x,y in [(-86.512,-35.644),(-86.385,-38.044),(-86.361,-40.351),(-86.328,-42.827)]:
   cyl(x,y,.096,.027,3.389,'chrome',8)
   flag_wave(x,y,3.412,1.513,-128,False,'red',1.03,.444)
  # narrow street-facing handrail and sign supports
  for dy in [-35.92,-39.919,-43.72]:
   cyl(-87.251,dy,GZ,.052,.825,'frost',10)
  railing((-87.251,-35.92),(-87.251,-43.72),GZ,.771,'chrome',1.311,1,'chrome')
southwest()
def athlete(x,y,z,s,phase):
 # Brushed-metal silhouettes in relief near the field. Alternate running and jumping poses.
 with frame(x,y,z):
  def limb(points,d,m):
   for i,((a,b),(c,e))in enumerate(zip(points,points[1:])):
    r1=d[i]*s;r2=d[i+1]*s
    rod((a*s,0,b*s),(c*s,0,e*s),r1,m,9,r2)
    orb(c*s,0,e*s,r2,r2,r2,m,1)
  r=phase*.61
  c='marble' if phase%3 else 'textgold'
  limb([(-.06,.46),(.012,.649),(.123,.823),(.17,.907)],[.086,.071,.1,.031],c)
  orb(.209*s,0,.96*s,.068*s,.058*s,.083*s,c,2)
  for f in [0,1]:
   v=1 if f else -1
   tt=.218+.096*cos(r)
   tx=-.019+v*tt
   tz=.239+(.168*sin(r)+.032)*v
   limb([(-.058,.472),(tx,tz),(tx-.217+.093*v,tz-.16),(tx-.125+.12*v,tz-.183)],[.077,.048,.025,.028],c)
   limb([(.133,.815),(.124-.184*v,.732+.078*sin(r)),(.232-.264*v,.715+.116*sin(r)-.129*v)],[.048,.036,.025],c)
def front_retainingwall():
 zone(E+'/E7   临街挡墙与场边护栏')
 with part('操场南缘 · 石柱、栏杆与压顶'):
  xs=seq(-82.242,109.419,45)
  for j,(a,b)in enumerate(zip(xs,xs[1:])):
   x=(a+b)/2;y=.5*(bend(a)+bend(b))+.109;ang=degrees(atan2(bend(b)-bend(a),b-a))
   w=hypot(b-a,bend(b)-bend(a))
   with frame(x,y,0,ang):
    box(0,-.133,GZ-.421,w+.027,.771,.421-GZ,'slate')
    box(0,-.462,GZ+.111,w-.111,.195,3.513,'plinth')
    for zz in [-3.625,-3.031,-2.434,-1.819,-1.22,-.619]:
     box(0,-.567,zz,w-.04,.014,.024,'roof')
    box(-w/2,-.159,GZ-.21,.361,1.033,.545-GZ,'plinth')
    box(-w/2,-.151,.15,.47,1.138,.198,'steps')
    box(0,-.18,-.125,w+.061,1.05,.236,'granite')
    railing((-w/2,-.226),(w/2,-.226),.121,1.354,'alum',1.447,1,'chrome')
    cyl(-w/2,-.223,.23,.081,1.312,'chrome',10)
    orb(-w/2,-.223,1.593,.107,.109,.108,'frost',2)
    if 1<j<13 or 24<j<38:
     if j%2==0:athlete(-.141,-.82,-3.51,2.54,j)
     else:
      for k in range(4):
       beam((-w*.344,-.605,-3.199+.464*k),(w*.306,-.605,-2.822+.521*k),.061,.093,'brass'if k%2 else 'frost')
    elif 13<=j<=19:
     txt('怀化市第三中学'[j-13],0,-.683,-2.059,1.982,2.34,'textgold','kai',.159)
    elif 38<=j<=41:
     txt('公笃诚勇'[j-38],0,-.687,-2.095,1.893,2.172,'sign','kai',.141)
    if j%5==0:
     box(.051,-.21,-.36,.661,.485,.067,'steel')
  for x in seq(105.59,168.313,16):
   y=bend(x)
   tree(x,y+1.98,.031,rnd(6.481,12.192),pick(['plane','camphor']),.861,'体育馆')
front_retainingwall()
def blue_canopy(x,y,z,angle,w,length,h,mat='blueflat',glaze=False):
 with frame(x,y,z,angle):
  sections=round(length/4.36)
  for xp in [-w*.442,w*.442]:
   for yp in seq(-length*.49,length*.49,sections+1):
    box(xp,yp,-.116,.159,.186,h+.219,'steel')
    box(xp,yp,-.073,.389,.403,.226,'concrete')
    for side in [-1,1]:
     beam((xp,yp,h-.784),(xp,yp+side*.535,h-.11),.076,.073,'pipe')
   box(xp,0,h-.124,.16,length,.137,'steel')
  ps=arc(0,h,w*.5,0,180,12,w*.123)
  for v1,v2 in zip(ps,ps[1:]):
   face([(v1[0],-length*.5,v1[1]),(v1[0],length*.5,v1[1]),(v2[0],length*.5,v2[1]),(v2[0],-length*.5,v2[1])],mat)
  for xx,zz in ps[::2]:box(xx,0,zz-.033,.073,length+.037,.064,'pipe')
  for yy in seq(-length*.5,length*.5,2*sections+1):
   tubepts([(xx,yy,zz+.006)for xx,zz in ps],.041,'alum',6)
   box(0,yy,h-.057,w,.091,.117,'pipe')
   if glaze:window(0,yy,h-.344,w,.32,'gg','steel',4,0,.032,sill=False)
def gymgrounds():
 zone(F+'/F6   列柱雨棚与林下大道')
 with part('东侧 · 体育馆前场与路面'):
  ps=[(91.552,-43.472)]+[(x,bend(x)+.012)for x in seq(92,175,25)]+[(184.898,-19.162),(174.521,27.714),(163.011,32.517),(127.283,29.861),(103.323,32.916),(91.6,43.385)]
  level_patch(ps,GBASE-.119,'walk')
  ps=[(92.28,-41.51),(94.9,-40.843),(104.688,-38.228),(113.221,-25.129),(106.517,-3.914),(101.15,16.907),(98.439,28.074),(98.394,37.756),(90.812,42.96)]
  level_patch(ps,.218,'moss')
  level_patch([(90.882,-44.62),(99.71,-42.287),(100.434,35.127),(95.832,43.957),(89.916,49.831),(89.072,48.157),(92.955,31.423)],.044,'lawn')
  # covered path at the east end of the athletics field
  ps=[(109.418,-36.352),(107.662,-18.22),(102.335,2.331),(99.432,16.803),(100.327,36.237),(99.422,41.333)]
  edge(ps,-.043,4.072,.392,'tarmac',False)
  for a,b in zip(ps,ps[1:]):
   d=math.dist(a,b);ang=degrees(atan2(b[1]-a[1],b[0]-a[0]))-90
   with frame(*a,.339,ang):
    for xx in [-2.007,2.007]:box(xx,.5*d,-.13,.197,d+.392,.247,'steps')
    for j in range(round(d/4.136)):quad(.013,(j+.428)*4.05,.019,.068,1.92,'stripe')
  for x,y,a in [(107.831,-17.255,15.318),(102.467,5.792,15.318),(105.27,-5.614,15.293)]:
   with frame(x,y,.307,a):
    box(1.536,0,-.173,5.412,5.046,.198,'walk')
    for yy in [-2.506,2.509]:box(1.537,yy,-.022,5.623,.156,.146,'marble')
  blue_canopy(99.611,-14.291,.352,12.933,5.281,38.683,3.087,'blueflat')
  with frame(99.611,-14.291,.226,12.933):
   box(0,.003,-.231,5.617,38.761,.361,'concrete')
   for y in seq(-17.931,17.942,10):
    box(-1.06,y,.542,1.314,2.953,.099,'granite')
    for dy in [-.931,.93]:box(-1.076,y+dy,.11,.913,.196,.457,'steps')
  for y in seq(-36.328,28.148,14):
   x=93.462+1.961*sin(y*.109)
   tree(x,y,.168,rnd(7.462,12.855),'camphor',rnd(.77,.988),'体育馆')
   for k in range(3):bush(x+rnd(-1.08,.928),y+rnd(-2.329,2.323),.198,rnd(1.331,2.198),rnd(.494,1.321),'shrub','体育馆')
  for x,y in [(101.096,-37.861),(104.331,-37.728),(118.098,-33.204),(124.427,-31.171),(167.312,22.12),(169.616,16.415),(164.44,30.818),(157.471,31.466),(147.633,30.935)]:
   tree(x,y,.186,rnd(9.531,13.816),'plane',1.032,'体育馆')
  for y in [14.961,1.236,-11.816,-32.57]:
   with frame(101.632-.222*y,y,.326):
    lamp_post(0,0,0,5.893)
  for x in [113.12,129.99,141.41,158.228,169.68,179.733]:
   tree(x,bend(x)+4.73,.19,rnd(7.684,11.664),'camphor',1.,'体育馆')
  # Tree strips at the public road, double curb, low stone fence
  for x1,x2 in zip(seq(109.456,176.163,15),seq(109.456,176.163,15)[1:]):
   a,b=(x1,bend(x1)+.162),(x2,bend(x2)+.162)
   seg(a,b,GZ-.212,.728,.766-GZ,'stone')
   seg(a,b,.463,.875,.178,'granite')
   railing(a,b,.619,1.251,'steel',1.29,1,'chrome')
   mx,my=(x1+x2)/2,(a[1]+b[1])/2
   ang=degrees(atan2(b[1]-a[1],x2-x1))
   with frame(mx,my,.184,ang):
    box(0,1.69,-.11,math.dist(a,b),2.369,.258,'moss')
    box(0,2.873,-.021,math.dist(a,b),.181,.246,'steps')
  level_patch([(176.151,bend(176.14)-1.66),(177.017,-52.927),(198.815,-49.219),(193.053,-28.636),(174.423,31.626),(165.797,31.645),(178.6,-13.91)],GZ-.077,'moss')
  for i in range(19):
   y=rnd(-44.394,-19.743)
   x=rnd(179.515,189.643)
   if y>-27 and x<185:continue
   tree(x,y,GZ-.16,rnd(7.122,14.437),'camphor',1.087,'体育馆')
  wall_line((176.045,bend(176.04)+.335),(183.393,-19.162),GZ-.148,4.934,'stone','granite',1.137)
  wall_line((183.393,-19.162),(172.227,30.357),GZ-.107,4.932,'stone','granite',1.182)
  # North of gym, low terraces
  level_patch([(95.317,14.865),(110.35,8.291),(140.263,23.183),(173.684,28.034),(176.337,47.898),(124.846,40.206),(100.309,39.248),(97.882,47.229)],.166,'moss')
  level_patch([(106.881,19.853),(115.071,19.113),(150.325,26.085),(154.121,29.949),(111.238,28.97)],.271,'tarmac')
  for x in [105.415,111.803,118.267,125.322,131.634,137.648,144.763,152.211,159.812,165.081,171.871]:
   y=rnd(30.463,34.202)+.057*(x-109)
   tree(x,y,.124,rnd(10.648,15.049),'camphor',rnd(.854,1.101),'体育馆')
  for x in seq(119.225,160.108,14):bush(x,31.447,.181,rnd(2.583,4.917),rnd(.835,1.467),'shrub','体育馆')
gymgrounds()
def eastland():
 zone(G+'/G8   东侧林带与石阶')
 with part('东院 · 分层地面与林下支路'):
  level_patch([(88.57,39.417),(100.941,34.673),(157.85,36.816),(173.331,33.677),(178.995,48.106),(187.515,57.38),(243.604,72.461),(248.604,84.097),(241.688,144.966),(227.623,160.623),(164.255,161.224),(78.468,163.596),(73.41,139.611),(33.448,139.441),(45.269,115.996),(81.134,104.861)],.149,'moss')
  level_patch([(83.786,46.62),(93.1,42.559),(95.762,31.623),(101.79,30.634),(101.928,37.748),(126.773,34.721),(168.446,41.088),(172.547,47.985),(180.243,52.375),(188.361,58.639),(236.635,75.231),(235.017,84.208),(109.626,65.285),(82.504,66.84)],.314,'walk')
  level_patch([(80.72,101.221),(82.59,87.601),(85.414,87.922),(86.226,61.112),(110.32,60.043),(237.447,80.933),(241.299,84.197),(233.485,146.102),(225.323,154.336),(79.817,154.391)],SZ-.261,'walk')
  level_patch([(78.424,88.054),(83.141,88.054),(83.136,152.648),(77.569,151.934)],SZ-.036,'walk')
  for x in [78.403]:
   railing((x,88.077),(x,126.677),SZ,.968,'steel',1.868,1,'chrome')
   railing((x,133.761),(x,152.662),SZ,.968,'steel',1.868,1,'chrome')
  level_patch([(79.848,63.616),(85.313,63.61),(85.313,88.172),(79.84,88.19)],LIBZ+.017,'walk')
  level_patch([(79.658,49.12),(85.33,49.944),(85.39,65.936),(79.712,65.65)],LIBZ+.003,'tarmac')
  for x in [85.661,90.081,94.771]:
   y=47.85
   tree(x,y,.282,rnd(8.234,10.284),'camphor',.921,'东院围墙')
  # Two sides of the stair and top landing
  for x in [97.374,103.767]:
   ramp(x-.161,x+.161,45.531,54.179,.449,SZ+.19,.311,'granite')
  box(100.581,55.102,-.446,6.716,1.956,SZ+.445,'walk')
  for a,b in zip([(105.078,55.063),(149.8,61.183),(213.358,72.631)],[(149.8,61.183),(213.358,72.631),(230.629,80.242)]):
   railing(a,b,SZ-.036,1.061,'steel',1.794,1,'chrome')
   seg(a,b,SZ-.175,.278,.266,'steps')
  # lower route past the long brick buildings
  pts=[(99.723,30.652),(99.543,40.171),(111.51,36.672),(133.539,37.377),(153.388,38.453),(161.673,46.998),(164.239,52.511)]
  edge(pts,.241,4.973,.118,'tarmac',False)
  for xp,yp in [(98.644,39.873),(153.291,38.801),(161.672,46.735)]:cyl(xp,yp,.316,2.469,.042,'tarmac',19)
  for x,y in [(150.503,49.371),(152.28,48.941),(173.629,48.706),(177.111,51.263),(185.343,56.344),(189.976,59.44),(195.309,61.741),(203.943,64.341),(211.918,66.972),(222.337,69.655),(227.132,71.174),(235.663,74.715)]:
   tree(x,y,.265,rnd(8.111,14.931),'camphor',1.121,'东院围墙')
  blue_canopy(159.631,42.839,.349,24.753,3.182,13.331,3.227)
  for i,x in enumerate(seq(109.177,162.25,11)):
   y=55.245+(x-109.177)*.131
   tree(x,y,.223,rnd(6.544,10.354),('osmanthus'if i%4 else 'scarlet'),1.,'东院围墙')
  # Irregular landscaped margin on the shaded side of the brick school
  level_patch([(78.918,151.661),(214.37,148.249),(230.363,137.954),(236.932,80.065),(247.136,84.557),(240.618,144.522),(227.78,159.679),(78.991,162.464)],SZ-.248,'moss')
  for i in range(32):
   x=rnd(83.374,226.674);y=rnd(154.217,159.522)
   tree(x,y,SZ-.294,rnd(6.7,11.331),pick(['camphor','plane','plane','osmanthus']),1,'东院围墙')
  for i in range(11):
   y=86.064+i*5.764
   x=243.829-.112*(y-85.183)
   tree(x,y,SZ-.257,rnd(7.332,10.94),'camphor',.894,'东院围墙')
 townblock('东侧坡屋顶 · 老楼',126.617,46.834,.348,43.836,11.787,3.115,11,3,'old',2,'tileD',solar=False)
 townblock('东院小楼',161.514,54.413,.327,17.584,7.053,9.052,5,3,'tile2',2,'bluegrey',solar=False)
 zone(D+'/D6   馆外通路')
 with part('科教楼东侧 · 林荫小路与登阶'):
  level_patch([(-6.829,59.136),(13.444,59.157),(16.752,62.633),(15.748,86.75),(-5.776,84.929)],.183,'walk')
  level_patch([(-4.89,60.079),(79.874,60.124),(80.029,78.029),(13.071,83.426),(-4.918,82.118)],LIBZ-.14,'moss')
  level_patch([(-5.123,63.892),(1.153,62.246),(5.48,65.848),(8.268,72.682),(9.181,83.184),(-5.278,83.896)],PZ-.183,'lawn')
  level_patch([(2.42,61.274),(82.333,60.138),(83.872,63.945),(6.42,65.931)],LIBZ+.002,'tarmac')
  level_patch([(6.237,65.644),(20.543,62.15),(23.735,74.68),(22.182,92.314),(15.09,103.174),(9.25,81.63)],LIBZ-.019,'pave2')
  box(13.306,81.461,LIBZ-.158,4.813,2.131,.158,'walk')
  box(17.974,72.882,LIBZ-.233,5.89,19.866,.234,'tarmac')
  for y in seq(65.198,81.11,5):quad(17.94,y,LIBZ+.006,.119,2.38,'yellowline')
  for s in [-1,1]:
   box(17.982+s*2.879,72.896,LIBZ-.131,.129,19.131,.257,'granite')
  for a,b in [((-1.832,63.617),(1.024,63.279)),((1.111,63.28),(5.134,66.016)),((5.159,66.01),(8.267,72.681)),((8.257,72.713),(9.184,82.096))]:
   railing(a,b,PZ-.143,.928,'steel',1.415,1,'chrome')
  for x,y in [(-3.187,65.476),(-1.491,70.582),(2.881,72.427),(-2.295,77.829),(3.568,79.75)]:
   tree(x,y,PZ-.158,rnd(7.94,10.865),'camphor',.962,'科教楼')
  for x,y in [(11.426,68.671),(12.184,73.914),(12.215,79.682)]:
   planted(x,y,LIBZ-.024,3.482,4.39,'moss','steps',.156)
   tree(x,y,LIBZ+.131,rnd(7.491,9.571),'ginkgo',.898,'图书馆')
   for s in [-1,1]:bush(x-.25,y+1.449*s,LIBZ+.12,1.637,.854)
  # A short lower stair to the field
  with frame(82.214,47.772,.024):
   stair(0,0,0,4.659,2.06,LIBZ-.02,6,'granite','pave2')
   for x in [-2.296,2.296]:railing((x,.033),(x,2.033),.01,.969,'alum',.981,1,'chrome',LIBZ+.003)
  for x in [79.831,85.293]:railing((x,49.751),(x,61.27),LIBZ,.982,'alum',1.23,1,'chrome')
eastland()
