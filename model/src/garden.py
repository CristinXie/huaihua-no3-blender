# SPDX-License-Identifier: GPL-3.0-or-later
def hillcourts():
 zone(H+'/H5   林顶运动场')
 with frame(HCT[0],HCT[1],HCZ,HCT[2]):
  with part('林顶 · 篮球场地坪与运动器械区'):
   box(0,0,-1.86,62.662,34.409,1.842,'stone')
   box(0,0,-.024,62.714,34.477,.038,'courtred')
   box(-41.561,-.903,-1.722,20.495,24.691,1.734,'concrete')
   rect(0,0,-.017,62.51,34.274,.232,.158,'granite')
   rect(-41.336,-.952,-.02,20.387,24.416,.239,.158,'steps')
   for xx in [-19.577,.0,19.577]:
    with frame(xx,0,0,90):
     quad(0,0,.019,32.087,17.569,'brickEdge')
     basketball(0,0,.025,0,False,'courtred')
     for xs in [-1,1]:
      quad(xs*11.089,0,.0261,5.793,4.805,'passblue')
   for x in [-29.938,-9.789,9.789,29.938]:
    for y in [-16.42,16.436]:
     cyl(x,y,.015,.098,7.586,'alum',8,.069)
     box(x,y,7.419,1.549,.149,.128,'titanium')
     for dx in [-.456,.456]:
      beam((x+dx,y,7.419),(x+dx,y-.239*(1 if y>0 else -1),7.243),.413,.083,'titanium')
      box(x+dx,y-.152*(1 if y>0 else -1),7.211,.386,.234,.056,'lamp')
   for x in [-28.778,-9.842,9.814,28.795]:
    for y in [-6.664,6.774]:gardenbench(x,y,.027,90)
   for a,b in [((-31.11,16.993),(31.122,16.993)),((-31.11,-17.03),(31.11,-17.03)),((31.128,-17.003),(31.128,1.592)),((31.128,6.327),(31.128,17.041)),((-51.679,11.184),(-31.13,11.206)),((-51.622,-13.167),(-31.073,-13.167))]:
    n=max(1,round(math.dist(a,b)/3.761))
    for j in range(n+1):
     x=a[0]+(b[0]-a[0])*j/n;y=a[1]+(b[1]-a[1])*j/n
     cyl(x,y,.071,.067,3.927,'steel',7)
    for z in seq(.184,3.907,13):seg(a,b,z,.019,.017,'steel')
   for x,y in [(-46.254,-.764),(-37.117,-.851)]:
    quad(x,y,.019,7.678,15.515,'courtgr')
    rectline(x,y,.024,6.1,13.41,.064,'stripe')
    for sign in [-1,1]:
     xx=x+3.05*sign
     quad(xx-sign*.463,y,.024,.061,13.241,'stripe')
     quad(x,y+sign*1.975,.024,6.061,.058,'stripe')
     quad(x,y+sign*4.429,.024,.057,4.944,'stripe')
     cyl(xx,y,.025,.042,1.54,'alum',10)
     box(xx,y,.018,.169,.457,.157,'steel')
    for k in range(21):box(x,y,.819+k*.037,6.17,.012,.014,'iron')
    for xx in seq(x-3.043,x+3.043,37):box(xx,y,.821,.012,.012,.738,'iron')
    box(x,y,1.541,6.246,.041,.053,'stripe')
   for x in [-48.516,-44.693,-40.88,-37.121,-33.518]:
    gardenbench(x,9.204,.024)
   for y in [-9.231,2.337,9.329]:
    tree(-53.494,y,-.628,rnd(9.273,11.436),'plane',.795,'后山体育区')
   for x in seq(-48,29,14):
    y=-15.384 if x<-30 else -18.529
    tree(x,y,-.741,rnd(6.25,10.51),'osmanthus',.751,'后山体育区')
   for x in seq(-22.343,30.19,9):
    tree(x,18.174,-.547,rnd(7.844,10.316),'camphor',.888,'后山体育区')
def roundgarden():
 zone(H+'/H6   环形小园')
 with frame(-29.501,289.66,11.575):
  with part('后山 · 八角休憩亭与环道'):
   cyl(0,0,-2.43,8.833,2.44,'walk',64)
   for r in [4.172,5.67,8.461]:
    ring(0,0,.011,r,.183,'pavered',n=64,h=.013)
   for i in range(32):
    a=i*2*pi/32.
    line(cos(a)*3.712,sin(a)*3.712,cos(a)*8.592,sin(a)*8.592,.013,.026,'pavegrey')
   for i in range(3):cyl(0,0,.012+.164*i,3.859-.282*i,.167,'steps',8)
   cyl(0,0,.502,3.064,.093,'floor',8)
   # Eight gently curved roof facets, raised hips and narrow barge tiles
   def pt(a,t,q=0.):
    r=.18+3.858*t
    return(r*cos(a),r*sin(a),6.373-2.506*t+.396*t*t+.367*t**7+q)
   for i in range(8):
    a=(i+.5)*pi/4;b=a+pi/4.
    for t,u in zip(seq(0,1,9),seq(0,1,9)[1:]):
     p0=pt(a,t);p1=pt(a,u);q1=pt(b,u);q0=pt(b,t)
     face([p0,p1,q1,q0],'tileD')
     beam(pt(a,t,.094),pt(a,u,.094),.159,.212,'slate')
     for j in range(1,9):
      p=Vector(p0).lerp(Vector(q0),j/9);q=Vector(p1).lerp(Vector(q1),j/9)
      rod(p,q,.036,'bluegrey',6)
    beam(pt(a,1,-.062),pt(b,1,-.062),.208,.242,'darkwood')
    beam(pt(a,1,.036),pt(b,1,.036),.251,.083,'tileD')
    p=(2.776*cos(a),2.776*sin(a));q=(2.776*cos(b),2.776*sin(b))
    cyl(*p,.581,.139,3.571,'ironred',12)
    cyl(*p,.494,.193,.267,'slate',12)
    cyl(*p,3.747,.196,.213,'darkwood',12,.296)
    seg(p,q,3.863,.312,.478,'ironred')
    seg(p,q,4.294,.341,.162,'darkwood')
    if i%2==0:
     seg(p,q,1.001,.418,.121,'darkwood')
     seg(p,q,1.533,.117,.091,'ironred')
     for j in range(7):
      f=(j+.5)/7.
      cyl(p[0]+f*(q[0]-p[0]),p[1]+f*(q[1]-p[1]),1.115,.021,.479,'ironred',8)
   cyl(0,0,6.288,.236,.677,'slate',16,.063)
   orb(0,0,6.704,.149,.149,.161,'brass',2)
   cyl(0,0,.578,.311,.749,'granite',16,.176)
   cyl(0,0,1.32,.752,.11,'marble',32)
   for a,b in wheel(4):cyl(a*1.22,b*1.22,.588,.21,.467,'granite',16,.27)
   for a in [12,39,61,80,121,143,167,202,239,310,343]:
    t=radians(a)
    gardenbench(7.47*cos(t),7.47*sin(t),.027,a-90)
def pinery():
 zone(H+'/H7   林木与坡顶树阵')
 # spacing variation with a separate random stream
 g=random.Random(104)
 def forest(n,bbox,interval,pred=lambda x,y:True,near=False):
  ps=[]
  for trial in range(n*26):
   x=g.uniform(bbox[0],bbox[2]);y=g.uniform(bbox[1],bbox[3])
   if y<hill_foot(x)+1.623 or y>hill_top(x)-2.82:continue
   if math.dist((x,y),(-29.501,289.66))<10.89 or not pred(x,y):continue
   if any(hypot(x-a,y-b)<interval for a,b in ps):continue
   if x<-170:
    c,s=cos(radians(HCT[2])),sin(radians(HCT[2]));a=x-HCT[0];b=y-HCT[1];u=a*c+b*s;v=-a*s+b*c
    if abs(v)<20.796 and -55.149<u<34.691:continue
   if y<325 and y>305 and abs(x+110)<20:continue
   ps.append((x,y))
   if len(ps)>=n:break
  for x,y in ps:
   z=shill(x,y)
   species=g.choices(['camphor','osmanthus','ginkgo','plane','scarlet','pine'],[31,8,3,28,4,26])[0]
   ht=g.uniform(6.076,15.491)
   if species=='pine':ht+=2.124
   if species=='osmanthus':ht*=.806
   tree(x,y,z-.111,ht,species,g.uniform(.796,1.104),'后山树林')
   if g.random()<.29:bush(x+g.uniform(-1,1),y,z-.123,g.uniform(1.294,3.051),g.uniform(.933,1.951),'shrub','后山树林')
 forest(152,(-272.221,307.541,-150.417,396.514),5.77)
 forest(145,(-151.961,300.714,-35.218,362.946),5.758,lambda x,y:abs(y-302.409+.152*(x+81))>2.706)
 forest(93,(-161.232,276.32,-40.335,300.489),4.942,lambda x,y:abs(y-282.849-.114*(x+79.353))>3.091)
 forest(69,(-38.843,268.482,35.38,313.482),4.769,lambda x,y:abs(y-277.49+.574*x)>3 and abs(x+33)>3.423)
 forest(31,(6.951,245.393,32.971,267.506),4.178)
 forest(18,(28.592,196.512,35.193,243.332),4.016)
 forest(27,(-151.522,201.495,-140.697,240.981),3.891)
 for y in seq(203.4,238.2,8):tree(-91.114,y,HZ-.181,rnd(9.516,13.778),'camphor',.942,'宿舍区')
 for y in seq(205.431,235.004,6):tree(-98.215,y,HZ-.13,rnd(8.25,12.468),'plane',.84,'宿舍区')
 for x in seq(-88.362,20.354,19):
  if abs(x+38.847)<4.674:continue
  y=rnd(191.494,193.947)
  tree(x,y,HZ-.093,rnd(7.868,13.503),pick(['camphor','osmanthus','plane','plane']),.963,'宿舍区')
  for i in range(3):
   bush(x+rnd(-1.763,2.006),y-2.072+rnd(-1.251,1.872),HZ-.101,rnd(1.326,2.646),rnd(.706,1.507),'shrub','宿舍区')
 for y in [246.366,249.345,253.832,258.613,264.837,270.884]:
  for x in [-150.164,-89.318]:
   tree(x,y,shill(x,y),rnd(8.92,13.221),'camphor',1.048,'食堂')
hillcourts();roundgarden();pinery()
def academic_bust(style):
 # Generic bronze bust, names on the reference plinths are not legible
 m='statue'
 def loft(rings):
  vs=[];fs=[];n=24
  for i,(z,rx,ry,fy) in enumerate(rings):
   for j,(c,s)in enumerate(wheel(n)):
    vs.append((rx*c,fy+ry*s,z))
    if i:
     k=(i-1)*n+j;l=(i-1)*n+(j+1)%n
     fs.append((k,l,l+n,k+n))
  fs.append(tuple(range(n-1,-1,-1)));fs.append(tuple(range(len(vs)-n,len(vs))))
  geom(vs,fs,m,True)
 loft([(0,.269,.141,.0),(.037,.329,.156,.012),(.067,.407,.185,.011),(.176,.39,.19,.011),(.213,.345,.181,.014),(.264,.209,.138,.024),(.282,.142,.108,.025),(.308,.1,.093,.023),(.436,.104,.109,.018)])
 loft([(.346,.053,.059,-.063),(.363,.088,.099,-.036),(.402,.109,.13,-.014),(.488,.126,.134,-.003),(.56,.129,.144,.003),(.634,.121,.131,.009),(.678,.097,.102,.021),(.704,.048,.066,.026),(.721,.009,.016,.031)])
 # shallow hammered relief
 for s in [-1,1]:
  orb(.128*s,.004,.461,.023,.029,.047,m,2,True,.034)
  orb(.051*s,-.121,.493,.034,.014,.011,'bronze',2)
  orb(.051*s,-.127,.493,.012,.011,.009,'statue',2)
  polyline([(.017*s,-.147,.525),(.064*s,-.14,.524),(.096*s,-.113,.514)],.007,m,6)
  polyline([(.024*s,-.142,.492),(.053*s,-.139,.501),(.083*s,-.118,.492)],.004,m,6)
  if style==0:hoopXZ(.057*s,-.148,.492,.039,.0032,'brass',24)
  # lapel
  points=[(.1*s,-.094,.303),(.274*s,-.112,.248),(.187*s,-.156,.213),(.231*s,-.148,.19),(.044*s,-.19,.044)]
  face(points,m);polyline(points,.009,m,6)
  rod((.101*s,-.086,.301),(.044*s,-.19,.046),.012,m,7)
  for t in [.04,.145,.252]:
   beam((.277*s,-.103-.12*t,.227-.1*t),((.22+t*.09)*s,-.153,.07+.044*t),.023,.012,m)
 if style==0:rod((-.017,-.151,.494),(.017,-.151,.494),.0034,'brass',7)
 rod((0,-.132,.536),(0,-.161,.449),.011,m,8,.022)
 orb(0,-.155,.451,.025,.023,.013,m,2)
 polyline([(-.041,-.132,.413),(-.021,-.145,.414),(0,-.152,.411),(.024,-.145,.412),(.043,-.131,.415)],.0058,'bronze')
 orb(0,-.139,.399,.034,.014,.01,m,2)
 for i in range(13 if style!=2 else 8):
  xx=-.124+i*.0205
  z=.629-.039*(xx/.127)**2
  orb(xx,-.024,z,.035,.105,.088+.023*sin(i*.55),m,2,True,.082)
  for j in range(2):
   tubepts([(xx+.012*j,-.136,.581+.019*sin(i*.31)),(xx+.02,-.106,z+.05),(xx*.93+.021,-.056,z+.091),(xx*.87,.071,z+.052)],.009,m,6)
 if style==1:
  orb(0,-.137,.432,.05,.015,.013,m,2)
  orb(0,-.121,.352,.051,.026,.03,m,2)
 if style==2:
  orb(0,.087,.551,.13,.101,.21,m,2)
  cyl(0,.025,.634,.153,.085,m,24,.179)
  cyl(0,.021,.718,.184,.022,m,24,.181)
def schoolgarden():
 material('statue','人物胸像铜锈','675D4D',.448,.612,noise=(14.5,'9B876F'),bump=(149,.0012,.216))
 zone(H+'/H8   后庭 · 博雅园')
 with part('博雅园 · 林下甬道和反光车挡'):
  for a,b in [(-87.676,-42.424),(-35.668,24.343)]:
   box(.5*(a+b),194.261,HZ-.21,b-a,3.179,.219,'walk')
   box(.5*(a+b),192.72,HZ-.116,b-a,.162,.204,'granite')
   for x in seq(a,b,round((b-a)/1.373)):quad(x,194.271,HZ+.01,.018,3.063,'pavegrey')
   for x in [a+.2,b-.206]:
    for y in [193.378,195.185]:cyl(x,y,HZ+.012,.086,.766,'steel',12)
  for x in [-84.631,-59.439,-42.814,-33.46,-16.462,3.657,19.613]:
   gardenpath([(x,182.994),(x,193.786)],HZ+.011,1.623,'pave2','steps',.043)
  for x in [-25.901,-71.612,-19.821]:
   for j in range(16):
    box(x,176.426+j*.365,HZ+.008,.351,.345,.047,'yellowline'if j%2 else'black')
 with part('博雅 · 校园文化石和花台'):
  with frame(-69.221,184.084,HZ+.04):
   box(0,.287,-.24,3.082,1.909,.213,'granite')
   box(0,.233,-.026,2.374,1.114,.139,'black')
   box(0,.222,.096,2.327,1.043,.43,'plinth')
   box(0,.232,.531,2.389,1.1,.068,'iron')
   ps=[(-.691,.559),(-.477,1.546),(-.542,1.728),(-.329,2.085),(.311,2.467),(.463,2.446),(.652,2.109),(.598,1.751),(.713,.622)]
   extrudeXZ(ps,.173,.574,'stone')
   for i,((x,z),(u,v))in enumerate(zip(ps,ps[1:])):
    face([(x,-.111,z),(u,-.111,v),(u*.798,-.182,(v-.59)*.893+.59),(x*.802,-.182,(z-.59)*.893+.59)],'slate')
   extrudeXZ([(x*.799,(z-.59)*.894+.59)for x,z in ps],-.179,.019,'tileD')
   txt('博雅',.103,-.23,1.474,.433,1.292,'deepred','kai',.076,vert=True,res=5)
   for i in range(62):orb(rnd(-1.458,1.466),rnd(-.636,-.349),-.011,rnd(.022,.077),rnd(.034,.066),.032,'marble',1)
 for j,x in enumerate([-79.73,-74.322,-64.227,-47.714,-11.997,-5.252,9.728,15.681]):
  with part('石质基座与人物胸像 %02d'%(j+1)):
   with frame(x,184.077,HZ+.023):
    box(0,0,-.213,1.527,1.314,.228,'steps')
    box(0,0,.004,1.127,.793,.132,'iron')
    box(0,0,.123,.984,.707,1.141,'plinth')
    box(0,0,1.248,1.074,.778,.108,'slate')
    box(0,-.367,.235,.706,.046,.893,'brass')
    box(0,-.393,.257,.669,.017,.843,'goldstone')
    for zz in seq(.395,.766,6):box(-.015,-.404,zz,.456,.008,.009,'bronze')
    box(0,-.401,.918,.241,.011,.027,'bronze')
    with frame(0,.041,1.355,rnd(-12,12)):academic_bust(j%3)
 for i,xx in enumerate([-88.773,-81.618,-70.231,-55.179,-47.357,-21.48,7.825,16.216]):
  with part('博雅园 · 树池 %02d'%i):
   with frame(xx,189.168,HZ-.092):
    cyl(0,0,-.061,1.903,.277,'lawn',32)
    ring(0,0,.021,1.932,.195,'granite',n=48,h=.369)
    ring(0,0,.375,1.924,.305,'steps',n=48,h=.098)
    tree(0,0,.199,rnd(8.661,14.336),'camphor',1,'主楼后庭')
    for a,b in wheel(9):bush(1.493*a,1.483*b,.204,.831,rnd(.437,.887),'flower'if i%3==0 else 'shrub','博雅园')
schoolgarden()
