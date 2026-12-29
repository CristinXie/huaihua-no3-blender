# SPDX-License-Identifier: GPL-3.0-or-later
# Stadium. Scale is anchored to the football field visible in the aerial imagery.
TRAD=35.29
TSTRAIGHT=(400-tau*(TRAD+.30))/4
LANE=1.22
TOUT=TRAD+8*LANE
def football_goal(x,y,z,w=7.32,h=2.44,d=1.855,scale=1,rot=0):
 # Front faces -Y, the net slopes back from a narrower crossbar shelf.
 with frame(x,y,z,rot):
  for s in [-1,1]:
   xx=w/2*s
   rod((xx,0,0),(xx,0,h),.06*scale,'chalk',12)
   rod((xx,0,.062),(xx,d,.062),.041*scale,'chalk',10)
   rod((xx,d,.062),(xx,d*.492,h-.038),.034*scale,'alum',10)
   rod((xx,d*.492,h-.038),(xx,0,h),.039*scale,'alum',10)
   for v in seq(.04,.992,14):
    rod((xx,d*(1-.508*v),h*v),(xx,0,h*v),.0053*scale,'chalk',4,caps=False)
   for v in seq(.124,.924,8):
    rod((xx,d*v,0),(xx,.492*d*v,h),.005*scale,'chalk',4,caps=False)
  for yy,zz,r in [(0,h,.069),(d*.492,h-.038,.034),(d,.065,.043)]:
   rod((-w*.5,yy,zz),(w*.5,yy,zz),r*scale,'chalk',12)
  for xx in seq(-w/2,w/2,int(w/.155)+1):
   rod((xx,0,h),(xx,.492*d,h-.049),.0057*scale,'chalk',4,caps=False)
   rod((xx,.492*d,h-.049),(xx,d,0),.0058*scale,'chalk',4,caps=False)
  for k in seq(.034,.986,15):
   yy=d*(1-.508*k);zz=(h-.04)*k
   rod((-w/2,yy,zz),(w/2,yy,zz),.005*scale,'chalk',4,caps=False)
  for u in seq(.156,.456,3):rod((-w/2,d*u,h-.034),(w/2,d*u,h-.034),.005*scale,'chalk',4,caps=False)
def pitch():
 zone(E+'/E1   人造草坪与球门')
 with part('足球场 · 深浅草带与缓冲带'):
  box(0,0,-.04,110.272,69.934,.066,'fieldedge')
  n=26
  for i in range(n):
   w=105./n
   quad(-52.5+(i+.5)*w,0,.027,w+.0002,69.81,'field1'if i%2==0 else'field2')
  for xx in [-53.79,53.79]:quad(xx,0,.028,2.58,69.83,'field1')
 with part('足球场 · 门区、罚球弧、中线与角球区'):
  z=.036
  rectline(0,0,z,105,68,.128,'stripe')
  quad(0,0,z,.116,68.03,'stripe')
  ring(0,0,z,9.15,.123,'stripe',0,360,100);disk(0,0,z,.159,'stripe')
  for s in [-1,1]:
   with frame(52.5*s,0,z,90 if s==1 else -90):
    for w,d in [(40.32,16.5),(18.32,5.5)]:
     quad(0,d,.001,w,.122,'stripe')
     for t in [-1,1]:quad(w*t/2,d*.5,.001,.122,d+.122,'stripe')
    disk(0,11,.001,.171,'stripe',24)
    ring(0,11,.001,9.15,.116,'stripe',36.97,143.03,54)
    for ss in [-1,1]:
     ring(34*ss,0,.002,1.,.1,'stripe',90 if ss>0 else 0,180 if ss>0 else 90,22)
     if ss==1:
      cyl(34*ss,0,.001,.025,1.449,'chalk',8)
      face([(34*ss,0,1.07),(34*ss,0,1.45),(34*ss+.492,-.071,1.417)],'yellow')
 with part('可移动垒式球门与白色球网'):
  for s in [-1,1]:
   football_goal(52.638*s,0,.033,rot=-90 if s>0 else 90)
   for xx in [-25.75,23.22]:football_goal(xx,s*34.38,.036,5.51,1.942,1.012,.68,0 if s>0 else 180)
def stadiumtrack():
 zone(E+'/E2   八道环形跑道')
 with part('塑胶跑道 · 直段、弯道与缓冲区'):
  # outer safety margin on the road side
  ps=[(-89.66,-18.605),(-86.462,-34.751),(-85.674,-44.34)]+[(x,bend(x)+.22)for x in seq(-86.4,84.35,49)]+[(91.56,-41.36),(92.3,41.6),(88.21,48.3),(72.7,50.31),(-87.438,51.68),(-89.71,5.97)]
  slab(ps,-.233,.209,'fieldedge')
  r=TOUT+1.341;xx=TSTRAIGHT
  outline=arc(xx,0,r,-90,90,112)+arc(-xx,0,r,90,270,112)
  slab(outline,-.027,.03,'trackD')
  for s in [-1,1]:quad(0,s*(TRAD+LANE*4),.005,140.234,LANE*8+1.895,'track')
  for i in range(8):
   r=TRAD+(i+.5)*LANE
   for xx,angle in [(-TSTRAIGHT,90),(TSTRAIGHT,-90)]:
    ring(xx,0,.008,r,LANE+.001,'track',angle,angle+180,114)
  # inner curb in short removable sections
  a=TSTRAIGHT
  for sg in [-1,1]:
   yy=sg*(TRAD-.104)
   for x in seq(-a+1.003,a-1.003,44):
    box(x,yy,.005,(a*2)/44-.036,.095,.039,'frost')
  for xx,angle in [(-a,90),(a,-90)]:
   ring(xx,0,.006,TRAD-.114,.096,'frost',angle,angle+180,112,.038)
 with part('跑道 · 白线、直道终点和分道起点'):
  z=.018
  for i in range(9):
   r=TRAD+i*LANE
   for s in [-1,1]:
    quad(-.16,r*s,z,134.508,.058 if i else .089,'stripe')
   for xx,angle in [(-a,90),(a,-90)]:
    ring(xx,0,z+.0002,r,.068 if i else .09,'stripe',angle,angle+180,184)
  for x in [-33.07,66.93]:
   quad(x,TRAD+LANE*4,z+.002,.084,LANE*8+.059,'stripe')
  quad(-a,-TRAD-LANE*4,z+.002,.086,LANE*8+.042,'stripe')
  for i in range(8):
   r=TRAD+(.5+i)*LANE
   txt(str(i+1),65.908,r,z+.004,.655,.704,'stripe','bold',.003,0,90,True,2)
   txt(str(i+1),-a-1.285,-r,z+.004,.647,.71,'stripe','bold',.003,0,-90,True,2)
   # 400 m start offsets, measured from the 30 cm line and 20 cm in lanes 2–8
   offset=tau*(i*LANE-(.10 if i else 0))
   for phase in [0,1]:
    theta=offset/(r-.41)*(1. if phase==0 else .5)
    th=theta+(-pi/2 if not phase else pi/2)
    x=a if not phase else -a
    def radial(t,d):return (x+cos(t)*d,sin(t)*d)
    if i:
     line(*radial(th,r-.613),*radial(th,r+.612),z+.002,.086,'stripe')
    xx,yy=radial(th+.018,r)
    rb(xx,yy,z+.003,.103,.431,.004,degrees(th),'stripe')
    for ext in [.325,.789,1.242]:
     t=th+ext
     xx,yy=radial(t,r)
     rb(xx,yy,z+.004,.363,.073,.003,degrees(t),'yellowline')
     rb(xx,yy,z+.004,.077,.235,.003,degrees(t),'yellowline')
   for s in [-1,1]:
    for xx in [-55.,-24.,5.002,29.223,45.21]:
     quad(xx,r*s,z+.003,.061,.343,'stripe')
     quad(xx-.204,r*s,z+.003,.061,.238,'stripe')
   for xx in [-17.,32.8]:
    face([(xx,r+.1,z+.004),(xx-.125,r-.103,z+.004),(xx+.438,r-.103,z+.004)],'yellowline')
  # Short sprint continuation at west
  for x in [-65.04,-53.095,15.324,22.353,52.186]:
   quad(x,-TRAD-LANE*4,z+.003,.037,LANE*8-.08,'stripe')
pitch();stadiumtrack()
def courtmarks(x,y,z,kind=0,rot=0):
 with frame(x,y,z,rot):
  if not kind:
   rectline(0,0,0,18,9,.069,'stripe')
   for xx in [-3,0,3]:quad(xx,0,.001,.065,8.956,'stripe')
   for x in [-6.26,6.26]:
    for y in [-4.623,4.623]:quad(x,y,.001,.053,.25,'stripe')
  else:
   rectline(0,0,0,13.4,6.1,.062,'stripe')
   rectline(0,0,.001,11.88,5.18,.048,'stripe')
   for sg in [-1,1]:
    quad(sg*1.982,0,.002,.057,6.1,'stripe')
    quad(4.32*sg,0,.002,4.756,.058,'stripe')
   for y in [-3.065,3.065]:
    cyl(0,y,.003,.045,1.558,'navy',10)
    cyl(0,y,.0,.183,.065,'slate',12)
   box(0,0,1.513,.039,6.227,.055,'chalk')
   for zz in seq(.833,1.508,13):rod((0,-3.065,zz),(0,3.065,zz),.004,'iron',4)
   for yy in seq(-3.049,3.049,92):rod((0,yy,.833),(0,yy,1.528),.0038,'iron',4)
def decathlon():
 zone(E+'/E3   小球场、器械区与田赛区')
 with part('西半圆 · 排球与羽毛球场'):
  for yy in [4.512,-10.593]:courtmarks(-65.946,yy,.019)
  courtmarks(-63.711,15.092,.021,1)
  for s in [-1,1]:
   for xx in [-74.94,-56.95]:quad(xx,4.534+s*4.739,.02,.077,.238,'stripe')
  # Vertical exercise bars
  for x in [-87.63,-81.47]:
   for y in seq(26.41,49.619,7):
    with frame(x,y,.011):
     for dx in [-1.326,0,1.326]:
      for dy in [-.423,.423]:
       cyl(dx,dy,0,.056,1.28,'yellow',10)
       cyl(dx,dy,0,.104,.138,'steel',8)
     for dy in [-.423,.423]:rod((-1.531,dy,1.286),(1.531,dy,1.286),.039,'alum',9)
  for y in seq(36.55,48.254,4):
   x=-74.516
   for k in [-1,0,1]:
    cyl(x+1.811*k,y,-.054,.063,2.465,'blueflat',9);cyl(x+1.811*k,y,0,.083,.334,'alum',9)
   for k0,h in [(-1,2.29),(0,2.017)]:
    rod((x+1.811*k0,y,h),(x+1.811*(k0+1),y,h),.035,'yellow',9)
  for xx in [-78.,-76.17,-74.397]:
   with frame(xx,-31.72,.002,15):
    box(0,0,0,.577,2.533,.514,'blueflat')
    for y in seq(-1.041,1.042,6):box(0,y,.517,.731,.069,.027,'sky')
 with part('东半圆 · 跳远助跑道、起跳板和沙坑'):
  for s in [-1,1]:
   y=s*25.721
   box(58.535,y,.007,5.836,7.214,.064,'granite')
   box(58.535,y,.067,5.526,6.909,.037,'sand')
   for j in range(96):
    x=rnd(-2.611,2.611);yy=rnd(-3.327,3.327)
    orb(58.535+x,y+yy,.098,rnd(.092,.316),rnd(.036,.19),rnd(.017,.059),'sand',1,False,.195)
   for x in [57.81,59.97]:
    for dx in [-.6095,.6095]:quad(x+dx,0,.018,.062,44.02,'stripe')
    for dy in [14.334,19.55,21.045]:quad(x,dy*s,.019,1.22,.134,'stripe')
    quad(x,(20.01 if x>58 else 14.738)*s,.021,1.22,.16,'paper')
    quad(x,(20.174 if x>58 else 14.902)*s,.023,1.221,.066,'courtred')
   # throwing sectors, opening to the centre
   with frame(65.077,22.452*s,.016,0 if s==1 else 180):
    angs=(270,304.92) if s==1 else (235.08,270)
    outline=[(0,0)]+arc(0,0,19.328,*angs,24)
    slab(outline,0,.011,'lawn')
    stroke(outline,.013,.068,'stripe',True)
    for r in [8.,12.,16.]:ring(0,0,.014,r,.037,'stripe',*angs,28)
    disk(0,0,.021,1.097,'concrete',36)
    ring(0,0,.023,1.066,.063,'stripe',0,360,36)
    ring(0,0,.027,1.067,.104,'chalk',angs[0]-18,angs[1]+18,24,.109)
def track_sides():
 zone(E+'/E4   边界与设施')
 with part('南侧 · 电子计时屏与支架'):
  with frame(11.11,-49.778,.02,180):
   for x in [-4.234,4.234]:
    box(x,0,-.18,.942,1.281,.521,'concrete')
    cyl(x,0,.32,.303,3.144,'steel',12)
    beam((x,0,1.968),(x,1.313,3.643),.142,.121,'steel')
   box(0,0,3.121,12.522,1.642,5.644,'darkalu')
   box(0,-.861,3.273,12.214,.191,5.335,'black')
   box(0,-.976,3.521,11.896,.076,4.838,'screen')
   box(0,-1.03,6.803,11.198,.04,.084,'red')
   txt('怀化市第三中学',0,-1.062,7.496,6.72,.736,'led2','bold',.058)
   txt('更高   更快   更强',0,-1.052,5.187,8.862,1.116,'led','kai',.072)
   box(0,0,8.739,12.871,2.215,.193,'steel')
   for i in range(19):
    box(-5.81+i*.644,.831,3.438,.11,.192,5.264,'steel')
   railing((-6.223,.923),(6.204,.923),3.043,.945,'titanium')
   box(0,1.194,2.893,12.526,.782,.171,'darkalu')
  with frame(-8.982,-48.082,0,180):
   box(0,0,0,3.189,1.472,.582,'wood')
   box(0,-.024,.581,3.257,1.557,.124,'terra')
   box(0,0,.697,.977,1.266,.365,'oldpeach')
   txt('1',0,-.677,.861,.177,.271,'chalk','bold',.031)
   for s,n in [(-1,'2'),(1,'3')]:
    txt(n,s*1.077,-.779,.338,.166,.243,'chalk','bold',.035)
  for xx in [42.44,56.177,-49.9]:
   with frame(xx,-48.121,.008,180):
    box(0,0,.401,3.133,.543,.089,'blueflat')
    box(0,.241,.441,3.133,.094,.344,'blueflat')
    for v in [-1.257,1.257]:box(v,0,0,.12,.479,.406,'alum')
 with part('球场 · 防护球网与灯柱'):
  for s in [-1,1]:
   for i in range(12):
    y=-23.759+i*3.935;x=(-88.647-.026*(23-y))if s<0 else 90.231
    cyl(x,y,-.156,.083,4.481,'jade',10)
    if i!=11:
     xp=x+(.102 if s<0 else 0)
     for z in [1.241,4.27]:rod((x,y,z),(xp,y+3.935,z),.057,'jade')
     for z in seq(.29,4.22,27):rod((x,y,z),(xp,y+3.935,z),.007,'steel',4)
     for v in seq(0,.985,24):rod((x+(xp-x)*v,y+3.935*v,.144),(x+(xp-x)*v,y+3.935*v,4.28),.006,'steel',4)
  for x,y,a in [(-79.9,42.694,220),(-79.575,-38.99,321),(80.538,-39.915,37),(83.878,35.491,133)]:
   with frame(x,y,0,a):
    cyl(0,0,-.124,.504,.514,'steps',14)
    cyl(0,0,.382,.214,15.614,'alum',14,.147)
    for j in range(3):
     box(0,0,15.379+.54*j,2.376,.111,.133,'titanium')
     for xx in [-.831,-.28,.28,.831]:
      beam((xx,-.267,15.612+j*.54),(xx,.043,15.284+j*.54),.479,.226,'steel')
      beam((xx,-.368,15.53+j*.54),(xx,-.078,15.215+j*.54),.407,.044,'lamp')
    for j in range(43):box(-.168 if j%2 else .168,0,.982+j*.338,.379,.041,.039,'titanium')
decathlon();track_sides()
def sportstands():
 zone(E+'/E5   风雨跑道与五环立面')
 with part('北侧 · 室内风雨跑道与蓝色看台'):
  # floor and track lanes
  box(38.779,54.692,.026,80.778,11.408,1.109,'tile2')
  box(38.779,54.658,1.13,80.554,11.324,.044,'track')
  for i in range(8):
   quad(38.779,50.467+1.189*i,1.18,80.271,.079,'stripe')
   if i<7:txt(str(i+1),2.445,51.066+1.189*i,1.184,.667,.689,'stripe','bold',.005,0,-90,True,res=2)
  for x in [1.407,71.385,76.336]:quad(x,54.618,1.18,.077,8.4,'stripe')
  box(32.639,47.931,-.021,68.711,2.119,.16,'granite')
  stair(32.708,46.959,.133,68.745,2.158,1.041,5,'floorblue','floorblue')
  for j in range(5):box(32.722,46.998+j*.4317,.342+j*.2082,68.722,.054,.012,'alum')
  for i in range(17):
   x=-1.253+i*4.636
   for y in [49.334,59.739]:
    cyl(x,y,1.153,.246,4.885,'ironred',20)
    cyl(x,y,1.157,.313,.313,'redrock',20)
    cyl(x,y,5.828,.338,.302,'tile',18)
   if i!=16:
    x1=x+2.318
    # Open rail bays between the tiled spandrels
    box(x1,49.297,1.166,4.232,.315,.953,'tile')
    box(x1,49.268,2.109,4.289,.369,.084,'steps')
    for sx in seq(-1.966,1.966,29):
     hh=.262*(1-(sx/2.316)**2)
     box(x1+sx,49.268,2.185,.035,.054,3.133+hh,'steel')
    for zz in [2.293,4.801,5.144]:box(x1,49.26,zz,4.224,.08,.035,'darkalu')
    arch(x1,49.304,5.298,4.227,.892,.453,'tile',.27,'marble')
    box(x1,60.,1.151,4.649,.273,.947,'tile')
    window(x1,60.,2.098,4.46,3.366,'gg','alum',6,.281)
    box(x1,60.,5.462,4.674,.288,.765,'tile')
   box(x,54.564,5.837,.305,11.454,.491,'tile2')
   if i%2==0:
    for y in [51.897,56.839]:fluoro(x+1.941,y,6.107,1.689,.176)
  for x in [-1.436,78.822]:
   with frame(x,54.99,1.175,90 if x>0 else -90):
    opening_wall(-5.523,5.523,0,0,5.181,.265,[(0,3.761,0,3.651)],'tile')
    window(0,0,3.045,3.761,.608,'glass','alum',5,0,sill=False)
    for sx in [-2.901,2.904]:window(sx,-.192,.887,1.076,1.944,'win3','alum',2)
  box(75.893,49.273,1.142,6.311,.425,5.081,'tile')
  box(76.021,60.,1.145,6.326,.331,5.551,'tile')
  box(38.83,54.553,6.151,81.077,12.033,.315,'tile2')
  flatroof(38.83,54.553,6.593,81.072,12.031,.184,'tile2','roofd',1.99)
  for y in seq(49.266,59.622,5):box(38.89,y,6.59,80.494,.032,.033,'storm')
  for x in [-1.02,22.587,50.377,72.58]:
   with frame(x,60.71,0,180):drainpipe(0,0,0,6.89)
  ac_bank(36.872,50.946,6.593,3)
  roofmetal(75.284,54.581,6.858,7.03,11.71,'frost',.404)
  roofmetal(1.922,57.813,6.902,6.57,5.762,'bluegrey',.519)
 with part('风雨跑道 · 幕墙、体育标语与五环'):
  # raised grille along the roof line
  box(36.223,48.712,4.558,75.941,.522,2.455,'tile')
  for x in seq(-1.195,73.643,92):box(x,48.884,6.992,.069,.085,2.79,'darkalu')
  for zz in seq(7.117,9.576,19):box(36.19,48.933,zz,75.02,.115,.053,'steel')
  box(36.22,48.992,9.613,75.85,.547,.362,'tile')
  for x in [-1.524,73.934]:box(x,48.972,6.794,.389,.608,3.019,'tile')
  for s in [-1,1]:
   a=(33.714+s*8.328,48.597,6.712);b=(33.714+s*12.198,48.597,10.007)
   beam(a,b,.548,1.537,'tile')
  box(33.714,48.621,9.821,24.155,.791,.424,'tile')
  for i in [-1,1]:
   beam((33.714+i*1.249,48.54,6.908),(33.714+i*4.222,48.54,9.973),.313,.729,'tile')
  signrow('发展体育运动',13.634,48.296,5.775,3.232,1.389,'red','song',.184)
  signrow('增强人民体质',54.675,48.296,5.775,3.233,1.386,'red','song',.184)
  for x,z,m in [(-2.684,7.212,'azur'),(0,7.212,'iron'),(2.684,7.212,'red'),(-1.342,6.168,'yellow'),(1.342,6.168,'grass3')]:
   hoopXZ(33.714+x,48.103 if z>7 else 47.944,z,1.179,.149,m,54)
  for x in [-2.64,0,2.64]:box(33.714+x,48.287,5.889,.098,.412,1.573,'titanium')
 with part('东端 · 斜向出入口和三角踏步'):
  ps=[(67.054,46.994),(79.827,49.841),(75.512,35.359)]
  slab(ps,-.083,1.298,'tile','bluegrey')
  ps2=[(68.133,46.105),(78.72,48.471),(75.014,36.995)]
  slab(ps2,1.213,.055,'tile2')
  slab([(73.263,42.883),(75.661,45.574),(76.279,42.338)],1.267,.054,'slate')
  with frame(70.971,42.598,.01,-42):
   stair(0,-.091,0,4.355,2.541,1.233,7,'sky','floorblue')
   for sx in [-2.193,2.193]:railing((sx,0),(sx,2.518),.103,.863,'alum',.954,0,'chrome',1.218)
  for k in range(8):
   zz=.012+k*.15
   seg((78.263+(.216*k),42.271+k*.31),(80.537+.152*k,49.829),zz,.397,.161,'steps')
def stand_stage():
 zone(E+'/E6   主席台与升旗区')
 with part('操场主席台 · 台基、弧形挑檐、侧阶'):
  xx=-9.912
  with frame(xx,0,0):
   for j in range(3):
    rr=11.977-j*.249
    slab(arc(0,58.302,rr,234,306,44),.004+j*.148,.152,'pave2')
    ring(0,58.302,.15+j*.148,rr-.047,.079,'steps',234,306,40,.016)
   slab([(-6.187,48.91),(6.187,48.91),(7.656,50.27),(7.656,59.112),(-8.248,59.112),(-8.248,50.116)],.031,.417,'pave2')
   box(.137,54.019,.432,12.546,10.649,.762,'pave2')
   slab(arc(0,57.98,11.116,236,304,38),.44,.775,'pave2')
   for s in [-1,1]:
    with frame(s*7.483,48.281,0,s*32):
     stair(0,0,0,2.251,2.72,1.195,8,'granite','pave2')
    box(s*6.053,55.351,1.169,.599,7.39,5.586,'tile')
    box(s*6.424,51.665,1.192,.364,.391,5.116,'tile2')
    for z in [1.398,5.91]:box(s*6.424,51.665,z,.457,.51,.111,'marble')
    box(s*6.912,52.078,1.191,1.467,3.976,.157,'pave2')
   box(.042,58.704,1.14,13.11,.463,5.581,'tile')
   box(0,58.414,1.581,10.48,.155,3.971,'sky')
   box(0,58.311,1.764,10.135,.109,3.649,'navy')
   emblem(0,58.24,4.028,.724,1)
   signrow('怀化市第三中学',0,58.114,2.594,1.06,.786,'ivory','kai',.061)
   # curved side administration banners
   box(0,54.734,6.39,13.083,8.6,.324,'tile')
   roofmetal(0,55.923,6.707,13.371,6.719,'jadeRoof',.516)
   ramp(-6.5,6.5,48.117,52.634,6.598,6.72,.301,'navy')
   slab(arc(0,58.167,11.856,237,303,42),6.239,.338,'navy')
   ring(0,58.167,5.184,11.861,.281,'sky',237,303,54,1.474)
   ring(0,58.167,5.147,11.89,.333,'frost',237,303,54,.052)
   for s in [-1,1]:
    box(7.378*s,48.208,5.176,1.947,.311,1.487,'sky')
    ramp(s*7.353-.975,s*7.353+.975,48.152,52.708,6.622,6.784,.29,'navy')
   for i,c in enumerate('怀化市第三中学'):
    th=-.248+i*.1118
    with frame(12.04*sin(th),58.167-12.04*cos(th),5.984,degrees(th)):
     txt(c,0,0,0,.926,.914,'chalk','kai',.054,res=5)
   with frame(-4.518,47.05,5.927,-21.87):emblem(0,0,0,.661,1)
   for xx in [-3.817,-1.331,1.331,3.817]:
    for yy in [49.071,53.768,56.873]:soffit_light(xx,yy,6.238,.165)
   with frame(-8.496,56.825,.026,-90):
    stair(0,.036,0,3.047,2.679,1.164,7,'steps','pave2')
  for xx in [-15.394,-3.742]:
   for yy in [52.131,55.813]:indoor_plant(xx,yy,1.209,1.86,'terra')
  for x,y in [(-44.39,49.116),(-36.683,47.88),(-28.781,49.91),(-22.463,51.128)]:
   rim_planter(x,y,.011,1.568,.401,'pavered','parapet')
   tree(x,y,.389,rnd(10.881,13.752),'camphor',1.14,'操场北侧')
sportstands();stand_stage()
with part('北侧 · 旗台、旗杆与五星红旗'):
 box(-20.491,47.579,.01,2.982,2.048,.356,'granite')
 box(-20.491,47.579,.364,2.746,1.912,.213,'pavered')
 flagstaff(-20.491,47.579,.572,11.64,2.76,-13,True)
