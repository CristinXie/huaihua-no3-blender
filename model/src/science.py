# SPDX-License-Identifier: GPL-3.0-or-later
# South edge of the teaching square. The different grades are joined through a portico.
def radome(x,y,z):
 with frame(x,y,z):
  cyl(0,0,0,3.827,.36,'steps',56)
  cyl(0,0,.351,3.62,2.64,'tile',64)
  for k in range(8):ring(0,0,.501+k*.319,3.624,.028,'tile2',0,360,64,.038)
  cyl(0,0,2.954,3.641,.177,'titanium',64,3.581)
  # individually plated geodesic shell
  pts,faces=icoForms(3)
  vs=[(a*3.636,b*3.636,3.536+c*3.636)for a,b,c in pts]
  fs=[f for f in faces if max(vs[j][2]for j in f)>2.92]
  geom(vs,fs,[pick(('radome','radome','frost','radome2','radome'))for f in fs])
  ribs=set()
  for f in fs:
   for a,b in zip(f,f[1:]+f[:1]):
    if (b,a)in ribs:continue
    ribs.add((a,b));rod(vs[a],vs[b],.021,'frost',6)
  for i,(a,b,c)in enumerate(vs):
   if c>2.89:orb(a,b,c,.039,.039,.039,'titanium',1)
  for s in [-1,1]:
   for t in [-1,1]:
    xx=s*4.077;yy=t*3.97
    box(xx,yy,0,.653,.622,4.592,'tile2')
    for k in [-1,0,1]:
     box(xx+.201*k,yy+.31*t,.013,.076,.116,4.561,'milk')
     box(xx+.332*s,yy+k*.206,.017,.072,.072,4.529,'milk')
    box(xx,yy,4.582,.681,.648,.078,'frost')
    for i in [-1,1]:
     for j in [-1,1]:cyl(xx+i*.162,yy+j*.167,4.657,.073,.052,'black',9)
    rod((xx+.231,yy-t*.531,z*0),(xx+.231,yy-t*.531,4.529),.061,'chrome',8)
    cyl(xx+.231,yy-t*.531,4.529,.032,3.429,'titanium',6,.009)
  for k in [-1,1]:
   cyl(k*4.561,0,0,.137,2.68,'milk',10)
   cyl(k*4.561,0,2.673,.09,1.953,'titanium',9)
def science_shell():
 zone(C+'/C1   架空层与实验楼')
 with part('科教楼 · 室外铺地与基座'):
  slab([(-89.4,52.46),(-24.62,52.46),(-18.19,59.62),(-5.71,59.62),(-5.32,85.19),(-78.,85.),(-79.98,64.69),(-89.4,64.06)],-.348,.529,'tarmac')
  box(-42.,64.56,.182,55.,4.11,.138,'walk')
  for xx in [-62.16,-45.18]:
   ramp(xx-.119,xx+.119,54.7,61.54,.189,.199,.043,'stripe')
  for x in [-63.94,-66.74,-69.54,-72.34,-75.14,-77.94,-80.74]:
   quad(x,55.17,.188,.082,5.111,'stripe')
  quad(-72.32,52.684,.188,16.93,.079,'stripe')
  for x in [-65.34,-68.14,-73.74,-76.54,-79.34]:car(x,55.22,.188,rnd(-5,5))
  for s in [-1,1]:
   if s<0:a,b=-66.97,-49.17
   else:a,b=-42.91,-20.74
   box((a+b)*.5,72.741,.16,b-a,20.131,3.382,'tile2')
   box((a+b)*.5,62.599,.21,b-a,.223,.619,'granite')
   for xx in seq(a+1.69,b-1.81,round((b-a)/3.68)):
    blind(xx,62.519,1.44,2.321,1.364,'steel',12)
   for xx in seq(a+.24,b-.24,4):band_pier(xx,62.38,.273,.533,.718,3.28,'tile')
  for i in range(2):
   roundband(-71.131,76.91,.158+i*3.37,9.63,13.82,.185 if i else 3.37,1.84,'tile2')
   roundband(-14.41,72.86,.155+i*3.37,15.92,21.579,.186 if i else 3.37,4.17,'tile2')
  cyl(-70.16,68.08,.156,3.742,3.411,'tile2',35)
  box(-70.168,70.326,.156,6.027,5.661,3.39,'tile2')
  for xx in [-59.7,-55.31,-37.43,-34.32,-30.,-25.5,-22.08]:
   with frame(xx,61.899,.316):
    planted(0,0,0,2.754,1.431,'lawn','steps',.23)
    bush(0,0,.218,1.923,1.439)
  for xx in [-45.95,-45.54]:quad(xx,58.5,.195,.051,8.17,'yellowline')
  # Staff and student passage, rear stairs rise from the track service lane
  stair(-46.04,62.422,.185,6.19,7.73,3.355,22,'granite','steps')
  box(-46.04,76.465,3.306,6.27,12.83,.234,'chip')
  for x in [-48.83,-43.193]:railing((x,62.474),(x,70.18),.309,.88,'steel',1.37,1,'chrome',3.615)
  for x in [-48.995,-43.074]:
   box(x,75.15,3.542,.26,10.862,3.797,'tile')
   for yy in seq(70.492,81.502,4):band_pier(x,yy,3.54,.504,.593,3.896,'tile2')
   with frame(x+.158*(1 if x<-44 else -1),75.749,3.545,90 if x<-44 else -90):
    box(0,0,.808,6.411,.142,1.774,'alum');box(0,-.071,.844,6.334,.058,1.701,'paper')
    for j in range(6):poster(-2.65+1.062*j,-.115,1.686,.893,1.458,'paper','azur','',rows=12)
  for yy in [65.24,70.079,75.181,79.076,81.713]:fluoro(-46.04,yy,7.186,1.53,.028)
 # Shallow projecting bays, a south laboratory with interior and two rounded end pavilions.
 for j in range(5):
  z=3.54+j*3.84
  with part(f'科教楼 · {j+1} 层实验室窗带与连廊'):
   with frame(0,0,z):
    if j:
     box(-44.327,71.264,-.215,45.54,17.14,.215,'floor')
    else:
     for x,wid in [(-58.07,17.79),(-32.19,21.356)]:box(x,71.262,-.21,wid,17.14,.21,'floor')
    for xx in [-67.,-54.33,-49.183,-42.98,-23.94,-21.607]:
     box(xx,71.248,0,.242,17.16,3.679,'whitewall')
    for xx in [-67.,-54.33,-42.98,-23.928]:
     box(xx,62.559,0,.522,.433,3.846,'tile')
    for a,b,n in [(-66.84,-54.36,3),(-54.36,-49.182,1),(-49.182,-42.98,1),(-42.98,-23.939,3),(-23.94,-21.36,1)]:
     if a==-49.182 and j==0:continue
     span=(b-a)/n
     pos=[a+(i+.5)*span for i in range(n)]
     ops=[(x,span*(.87 if span>6 else .67),.944,1.892)for x in pos]
     opening_wall(a,b,62.779,0,3.71,.314,ops,'tile')
     for x,wd,t,ht in ops:
      real=(a==-42.98 and j==1)
      window(x,62.761,t,wd,ht,'glass' if real else ('wine2'if j==4 and a>-50 else pick(['navy','win3','win3','win2'])),'darkalu',max(2,round(wd/.875)),.28,.064)
      if not real and j==0:iron_grille(x,62.537,t,wd,ht)
      if not real and j>0 and (j+x*3)%4<.8:ac(x+wd*.29,62.605,.273,.911,.78)
     if not (real or (a==-42.98 and j==4) or (a==-66.84 and j==1)):box((a+b)/2,66.412,.023,b-a-.062,6.58,3.634,'tile2')
    if True:
     for l,r in [(-67.,-49.16),(-42.94,-21.56)]:
      box((l+r)*.5,62.571,0,r-l,.184,.179,'tile2')
    if j:box(-46.04,62.571,0,6.35,.184,.179,'tile2')
    for a,b in [(-67.,-49.16),(-42.94,-21.56)]:
     width=b-a;xc=(a+b)/2
     box(xc,78.864,.02,width,1.882,3.72,'tile2')
     box(xc,80.04,.014,width,.614,3.81,'tile')
     for xv in seq(a+.211,b-.196,4):
      box(xv,80.37,0,.496,.492,3.85,'tile')
     with frame(xc,80.416,0,180):
      for x in [-(width/3),0.,width/3]:
       window(x,0,1.,width/3-.628,2.1,pick(['navy','win3','win2']),'darkalu',round(width/3.5),.29,.057)
       if j==0:iron_grille(x,-.098,1,width/3-.64,2.109)
      box(0,-.092,.981,width,.268,.068,'marble')
      box(0,-.074,3.081,width,.25,.06,'tile2')
    # Western stair pavilion with curved south projection
    roundband(-71.321,77.022,0,9.357,13.5,3.84,1.756,'tile')
    box(-70.15,70.711,0,6.177,5.175,3.84,'tile')
    cyl(-70.16,68.08,0,3.782,3.839,'tile',35)
    for x,y,w,rot in [(-71.23,83.846,7.08,180),(-76.049,76.958,8.532,-90)]:
     with frame(x,y,0,rot):
      for k in [-1,0,1]:window(k*w*.324,0,.968,w*.229,1.91,'win3','darkalu',2,.234,.058)
      box(0,.017,.789,w+.21,.173,.12,'tile2')
    curved_windows(-70.16,68.08,.823,3.856,135,249,4,2.059,'win3','darkalu',2)
    ring(-70.16,68.08,.723,3.837,.227,'marble',134,251,22,.107)
    # East end has a taller, rounded rectangular stair tower
    roundband(-12.826,76.387,0,12.509,14.094,3.84,1.919,'tile')
    box(-17.5,69.728,0,8.445,14.16,3.84,'tile')
    cyl(-17.516,67.243,-.02,5.122,3.86,'tile',46)
    box(-17.354,67.521,0,8.933,4.438,3.84,'tile')
    for k in [-1.32,1.32]:window(-18.34+k,62.016,1.023,1.685,1.779,'win3','darkalu',2)
    for x,y,wd,a in [(-12.88,83.559,9.418,180),(-6.429,76.53,10.601,90)]:
     with frame(x,y,0,a):
      for dx in [-.333,0,.333]:
       window(dx*wd,0,.961,wd*.179,1.912,'win3','darkalu',2)
      box(0,0,.853,wd+.16,.174,.101,'tile2')
    for xx in [-9.946,-8.916]:window(xx,69.296,.898,.762,2.03,'sead','darkalu',1)
    curved_windows(-17.516,67.243,.949,5.264,290,373,4,1.948,'win3','darkalu',2)
    ring(-17.516,67.243,.829,5.22,.29,'tile2',289,373,21,.128)
    box(-14.05,67.52,0,1.117,3.24,3.837,'tile')
 zone(C+'/C2   科教楼正门与弧形窗')
 with part('通廊入口 · 宽阶、金色柱与门联'):
  with frame(-46.04,85.416,PZ,180):
   stair(0,-2.932,0,13.704,2.847,1.22,8,'granite','steps')
   box(0,2.951,-.067,13.704,6.328,1.285,'tile2')
   box(0,2.951,1.203,13.719,6.328,.017,'chip')
   for e in [-1,1]:
    for p in [.598,3.631]:
     x=e*4.382
     cyl(x,p,1.22,.438,.139,'bronze',24)
     cyl(x,p,1.347,.357,3.583,'brass',32)
     for k in range(16):
      t=tau*k/16
      cyl(x+.354*cos(t),p+.354*sin(t),1.364,.021,3.559,'sign',7)
     for zz in [1.43,4.788]:cyl(x,p,zz,.43,.086,'gold',26)
     if p<1:
      box(x,p-.364,1.365,.451,.115,3.413,'reddark')
      txt('求知明理'if e<0 else'笃行致远',x,p-.443,3.064,.302,2.79,'textgold','kai',.043,vert=True)
    for xv in [6.74]:
     box(e*xv,1.039,0,.31,3.559,1.636,'granite')
     box(e*xv,1.039,1.601,.36,3.583,.083,'marble')
    box(e*5.811,4.99,1.22,5.21,.322,3.826,'tile')
    box(e*3.13,8.412,-.02,.274,8.304,4.912,'tile')
   for x in [-6.13,-2.224,2.224,6.13]:
    for y in [1.212,3.907]:soffit_light(x,y,4.81,.143)
   # Rounded bow window over the through passage
   roundband(0,2.217,4.819,14.81,6.873,.591,2.1,'oldpeach',12)
   roundband(0,2.206,5.399,14.672,6.797,1.287,2.076,'tile')
   window(0,-1.181,6.682,10.48,2.35,'seas','darkalu',11,.292,.072)
   for k,xv in enumerate([-5.21,5.21]):
    curved_windows(xv,.911,6.682,2.112,180+90*k,270+90*k,5,2.35,SEA,'darkalu',1,.292)
    with frame((-1 if k==0 else 1)*7.315,3.046,0,-90 if k==0 else 90):window(0,0,6.682,4.377,2.35,'sead','darkalu',4)
   roundband(0,2.206,9.008,14.672,6.797,1.169,2.076,'tile')
   roundband(0,2.206,10.17,14.802,6.867,.12,2.03,'parapet')
   for k in [-1,1]:
    box(k*5.389,4.657,10.26,.372,.476,10.694,'tile')
   box(0,4.962,10.273,10.61,.632,10.377,'tile2')
   box(0,4.528,10.594,10.14,.305,6.373,'black')
   box(0,4.344,10.719,9.854,.137,6.14,'screen')
   for x in seq(-4.365,4.365,4):box(x,4.269,10.725,.031,.034,6.097,'iron')
   signrow('科教楼',0,4.312,18.805,2.01,1.319,'sign','kai',.16)
  for x,wid in [(-61.808,11.728),(-29.848,15.763)]:
   box(x,82.113,PZ-.18,wid,3.495,1.404,'tile')
   planted(x,84.77,PZ,wid-.25,4.148,'lawn','granite',.256)
   for xx in seq(x-.426*wid,x+.426*wid,5):
    bush(xx,84.017,PZ+.237,2.33,rnd(.8,1.142))
   for xx in seq(x-wid*.338,x+wid*.338,3):tree(xx,84.577,PZ+.21,rnd(3.6,5.936),'osmanthus',.91,'科教楼')
   for s in [-1,1]:bush(x+.386*wid*s,85.724,PZ+.212,1.962,1.,'flower')
 for x,ss in [(-60.87,'书声琅琅'),(-30.79,'朝气蓬勃')]:
  with part('科教楼 · 文化题字与侧门'):
   with frame(x,80.769,0,180):
    signrow(ss,0,0,15.362,2.412,.897,'red','song',.084)
   with frame(x+(-5.62 if x<-40 else 6.451),84.6,3.54,180):
    roundband(0,2.026,3.026,6.624,4.612,.482,1.253,'oldpeach')
    box(0,3.142,0,5.764,2.37,3.195,'tile')
    archwin(0,1.88,.007,2.056,2.677,'win3','board')
 zone(C+'/C3   屋面与天文观测圆顶')
 with part('圆顶部 · 七层机房及金属雨篷'):
  # The silvery central roof is folded over the facade at the edge
  z=22.74
  for a,b in [(-76.1,-67.),(-67.,-53.899),(-53.899,-23.426),(-23.426,-12.35)]:
   x=(a+b)/2;w=b-a
   if a<-75:
    roundband(-71.367,76.996,z-.156,9.414,13.694,.211,1.769,'roof')
    cyl(-70.16,68.08,z-.161,3.782,.255,'roof',36)
    continue
   if b>-22:
    roundband(-12.826,76.387,z-.219,12.551,14.23,.28,1.923,'roofd')
    flatroof(x,71.755,z,w,18.55,.435,'tile','roofd')
    cyl(-17.516,67.243,z-.117,5.128,.128,'roofd',46)
    ring(-17.516,67.243,z,5.075,.196,'tile',286,390,23,.54)
    ac_bank(-18.71,73.44,z,3)
    continue
   flatroof(x,71.343,z,w,17.837,.53,'tile','roof')
  box(-60.45,71.388,z,13.039,14.936,3.89,'tile')
  for dx in [-4.21,0.,4.21]:
   window(-60.45+dx,63.803,z+.863,2.293,2.309,'win3','darkalu',3)
   with frame(-60.45+dx,78.964,z,180):window(0,0,.882,2.321,2.275,'win2','darkalu',3)
  flatroof(-60.45,71.388,z+3.97,13.136,15.016,.596,'tile','roofd')
  roofrails(-60.45,71.38,z+4.636,12.969,14.802)
  for s in [-1,1]:
   for y in [66.12,69.617,73.122,76.677]:
    with frame(-60.45+s*6.58,y,z,s*90):window(0,0,.922,1.61,2.259,'win2','darkalu',2)
  box(-39.027,71.293,z,28.133,15.556,.528,'tile2')
  x0=-53.87;x1=-24.077
  def edgepoint(t):
   return (62.477+1.42*(1-cos(t)),22.413+1.419*sin(t))
  for i in range(12):
   aa=i*pi/24;bb=(i+1)*pi/24
   y0,z0=edgepoint(aa);y1,z1=edgepoint(bb)
   face([(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)],'bluegrey')
  beam((x0,63.895,23.825),(x1,63.895,23.825),.116,.128,'titanium')
  ramp(x0,x1,63.897,71.718,23.825,24.224,.188,'bluegrey')
  ramp(x0,x1,71.718,80.174,24.224,23.711,.185,'bluegrey')
  for y in seq(64,80,14):
   zz=24.227-abs(y-71.721)*(.051 if y<71.72 else .059)
   box((x0+x1)/2,y,zz,x1-x0,.071,.059,'frost')
  for x in seq(x0,x1,25):
   tubepts([(x,*edgepoint(t))for t in seq(0,pi/2,10)],.034,'frost',7)
   beam((x,63.901,23.838),(x,71.722,24.247),.032,.057,'titanium')
   beam((x,71.722,24.247),(x,80.154,23.731),.032,.059,'titanium')
  for x in [x0,x1]:box(x,71.369,z+.382,.223,16.936,1.203,'tile')
  for x in seq(-52,-26,6):cyl(x,72.012,24.22,.111,.239,'storm',8)
  for x in [-66.94,-54.332,-42.972,-23.952]:
   drainpipe(x,62.17,1.04,21.85,.091,'alum')
  for x in [-66.8,-55.7,-36.541,-24.078,-18.631]:
   with frame(x,80.778,.87,180):drainpipe(0,0,0,21.938,.075,'alum')
 with part('天文圆顶 · 三角形银色蒙皮、环带与角柱'):
  radome(-60.326,71.228,26.714)
science_shell()
# A physics teaching room in the southern facade. Furniture at real scale.
def stool(x,y,z,seat='seatcyan'):
 cyl(x,y,z+.443,.16,.053,seat,20,.151)
 cyl(x,y,z+.416,.102,.031,'titanium',16)
 cyl(x,y,z+.178,.032,.262,'chrome',10)
 cyl(x,y,z+.069,.044,.201,'darkalu',12)
 ring(x,y,z+.122,.183,.026,'chrome',0,360,20,.023)
 for i in range(4):
  u=cos(.7854+i*pi/2);v=sin(.7854+i*pi/2)
  rod((x,y,z+.229),(x+.191*u,y+.191*v,z+.03),.015,'steel',7)
  cyl(x+.191*u,y+.191*v,z,.022,.051,'rubber',8)
def lab_unit(x,y,z,length=1.743):
 w=length
 with frame(x,y,z):
  for k in [-1,1]:
   box(k*(w/2-.22),0,.07,.267,.621,.75,'milk')
   box(k*(w/2-.22),-.318,.122,.232,.029,.647,'teal')
   box(k*(w/2-.22),-.341,.646,.111,.028,.033,'chrome')
   box(k*(w/2-.22),0,0,.217,.531,.087,'darkalu')
   stool(k*.418,-.617,0)
  box(0,0,.766,w-.136,.644,.056,'alum');box(0,0,.817,w,.723,.071,'worktop')
  box(0,.244,.889,.671,.17,.15,'milk');box(0,.162,.913,.622,.036,.101,'sky')
  for x1 in [-.212,-.128,.128,.212]:
   rod((x1,.121,.962),(x1,.152,.962),.024,'red'if x1<0 else'black',10)
  box(0,.137,.934,.118,.034,.053,'black')
  box(0,.119,.94,.097,.018,.041,'green')
  # small optical rail with a lens, slit plate and scale
  box(-.139,-.044,.89,1.079,.161,.022,'darkalu')
  for k in [-1,1]:rod((-.659,-.044+.053*k,.93),(.362,-.044+.053*k,.93),.011,'alum',8)
  for k in range(24):box(-.633+.041*k,-.09,.942,.006,.023,.002,'chalk')
  for u in [-.548,-.182,.269]:
   box(u,-.048,.922,.059,.161,.035,'steel')
   cyl(u,-.044,.951,.012,.219,'chrome',8)
  box(-.548,-.044,1.038,.025,.196,.223,'black')
  for s in [-1,1]:box(-.548+s*.014,-.044,1.063,.007,.007,.174,'paper')
  box(.269,-.044,1.046,.018,.184,.211,'alum')
  with frame(-.182,-.044,1.151,90):
   hoopXZ(0,0,0,.096,.01,'iron',26)
   rod((0,-.005,0),(0,.005,0),.093,'glass',20)
   orb(0,0,0,.078,.013,.078,'gg',2)
  if rnd(0,1)<.72:
   textbook(.579,-.044,.89,.237,.282,.015,rnd(-14,17),pick(BOOK))
def physics():
 zone(C+'/C4   物理实验室 · 透镜与光路')
 with frame(-35.945,67.902,7.38,90):
  with part('实验室 · 分隔、门和走廊侧高窗'):
   box(0,-6.888,0,10.032,.217,3.649,'whitewall')
   box(0,6.703,0,10.042,.194,3.649,'whitewall')
   with frame(4.893,0,0,-90):
    ops=[(-5.873,1.205,0,2.75),(-3.018,3.57,.976,1.784),(1.145,3.585,.976,1.784),(5.223,1.201,0,2.75)]
    opening_wall(-6.94,6.953,0,0,3.649,.213,ops,'whitewall')
    for xx,ww,si,hh in ops:
     if si>0:window(xx,0,si,ww,hh,'glass','alum',4,.23,.051)
     else:
      door(xx,0,0,ww,2.295,'teal','alum',-64 if xx>0 else 0,1,True)
      window(xx,0,2.295,ww,.455,'glass','alum',2,0,sill=False)
    txt('物理实验室',-4.822,-.129,2.995,1.057,.171,'navy','bold',.021)
   for xx in [-4.872,4.751]:box(xx,0,0,.056,13.431,.126,'slate')
   for yy in seq(-6.44,6.261,17):line(-4.9,yy,4.811,yy,.004,.0067,'granite')
   for xx in seq(-4.777,4.777,13):line(xx,-6.77,xx,6.654,.0045,.0067,'granite')
   box(.002,0,3.574,9.845,13.884,.048,'milk')
   for xx in [-3.07,0,3.025]:
    for yy in [-4.12,-1.558,1.234,4.228]:fluoro(xx,yy,3.569,1.38,.179)
   for xx in [-1.611,1.61]:
    for yy in [-2.966,-.011,2.841]:
     cyl(xx,yy,3.439,.017,.14,'steel',8)
     inst('fan',xx,yy,3.454,rnd(0,90))
  with part('物理 · 黑板、薄透镜光路与演示讲台',.004):
   box(0,6.49,.928,6.51,.172,1.683,'boardrim')
   box(0,6.386,.976,6.402,.095,1.581,'blackboard')
   box(0,6.251,.906,6.514,.313,.067,'alum')
   for xx in [-1.49,1.49]:box(xx,6.319,.969,.048,.049,1.589,'boardrim')
   txt('凸透镜成像',-2.388,6.327,2.216,1.192,.229,'ivory','kai',.012)
   txt('物距  u',-2.414,6.327,1.805,.823,.191,'chalk','kai',.012)
   txt('像距  v',-2.414,6.327,1.426,.819,.191,'chalk','kai',.012)
   txt('1 / u   +   1 / v',2.316,6.327,2.027,1.221,.178,'chalk','kai',.012)
   txt('=   1 / f',2.336,6.327,1.585,.837,.166,'ivory','kai',.012)
   rod((-1.36,6.319,1.74),(1.36,6.319,1.74),.011,'chalk',7)
   for t in [-1,1]:
    tubepts([(t*.103*cos(u),6.318,1.74+.591*sin(u))for u in seq(-pi/2,pi/2,18)],.012,'bk7',7)
   for path in [[(-1.,2.119),(0,2.119),(.829,1.426)],[(-1.,2.119),(.829,1.426)],[(-1.,1.741),(-1.,2.119)],[(.829,1.741),(.829,1.426)]]:
    polyline([(a,6.317,b) for a,b in path],.009,'ivory')
   for xx in [-.45,.45]:
    rod((xx,6.314,1.74),(xx,6.292,1.74),.024,'chalk',9)
    txt('F',xx,6.31,1.604,.081,.106,'chalk','kai',.013)
   signrow('格物致知',0,6.494,3.021,.627,.372,'deepred','kai',.03)
   wallclock(3.691,6.586,2.898,.235)
   for k in [-1,1]:
    box(k*4.388,6.481,2.54,.383,.245,.51,'darkalu')
    poster(k*3.938,6.569,1.789,.989,1.372,'paper','sky','物理实验','darkalu',12)
   box(0,5.069,.041,4.656,.886,.835,'teal')
   box(0,4.63,.119,4.418,.061,.668,'milk')
   box(0,5.072,.874,4.782,1.074,.088,'worktop')
   txt('物 理 实 验 室',0,4.584,.455,1.852,.252,'sky','bold',.021)
   for xx in [-1.9,-1.704,-1.477]:textbook(xx,5.007,.962,.213,.303,.032,8)
   with frame(1.415,5.04,.962):
    box(0,0,0,.802,.388,.071,'darkwood')
    for s in [-1,1]:
     for t in [-1,1]:cyl(.328*s,t*.151,.074,.016,.469,'chrome')
     rod((-.342,.151*s,.542),(.342,.151*s,.542),.016,'chrome',10)
    for j in range(5):
     x=-.234+j*.117
     orb(x,0,.179,.059,.059,.059,'chrome',3)
     for e in [-1,1]:rod((x,.151*e,.539),(x,0,.179),.003,'steel',6)
   cyl(-.914,5.089,.964,.194,.047,'steel',24)
   cyl(-.914,5.089,1.01,.029,.228,'chrome')
   with frame(-.914,5.089,1.432,18):
    hoopXZ(0,0,0,.276,.015,'gold',42)
    orb(0,0,0,.221,.221,.221,'azur',3)
    for rr in [-.17,-.115,-.071,0,.071,.115,.17]:ring(0,0,rr,.223*sqrt(1-(rr/.223)**2),.008,'goldstone',0,360,40,.008)
  with part('实验台 · 四列六组、光具座及双凳',.002):
   for row,y in enumerate(seq(-4.24,3.014,6)):
    for x in [-3.353,-1.16,1.16,3.353]:lab_unit(x,y,0)
   for xx in [-3.676,-1.851,0,1.851,3.676]:
    with frame(xx,-6.376,0,180):
     box(0,.31,.06,1.765,.094,2.723,'mint')
     for sx in [-.854,.854]:box(sx,0,.06,.063,.688,2.714,'milk')
     for k in range(6):
      zh=.104+k*.521
      box(0,0,zh,1.728,.68,.056,'milk')
      if k<5:
       for t in range(6):box(-.701+.278*t,.042,zh+.056,.253,.397,.27,pick(BOOK))
     window(0,-.371,.162,1.713,2.555,'gg','alum',2,0,.046,sill=False)
  for x in [-3,0,3]:
   for y in [-4.187,-.963,2.738,5.617]:
    area_light('实验台 · 漫射',(x,y,3.178),(x,y,.71),36,2.35,.771,'FFF9EE',M+'/科教楼')
  area_light('实验室 · 反光',(0,1.139,2.871),(0,1.139,3.683),157,5.73,8.72,'FFF3E3',M+'/科教楼')
physics()
