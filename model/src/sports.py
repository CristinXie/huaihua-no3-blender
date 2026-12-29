# SPDX-License-Identifier: GPL-3.0-or-later
# Reusable court markings, boards, rims and spectator seats.
GX=137.91;GY=2.823;GANG=15.3;GBASE=.318;GDECK=3.497
def basketball_court(x,y,z,turn=0,field='courtgr',key='courtkey',accent='stripe',ball=False):
 with frame(x,y,z,turn):
  if field:quad(0,0,.0001,29.963,15.787,field)
  rectline(0,0,.0013,28.,15.,.056,accent)
  quad(0,0,.0014,.056,15.,accent)
  disk(0,0,.0008,1.798,key,52)
  ring(0,0,.0015,1.8,.055,accent,n=48)
  for s in [-1,1]:
   with frame(14*s,0,0,90 if s>0 else -90):
    quad(0,2.897,.0006,4.901,5.8,key)
    for e in [-1,1]:
     quad(e*2.447,2.898,.0016,.054,5.8,accent)
     quad(e*6.598,1.496,.0016,.052,2.997,accent)
     for y in [1.779,2.679,3.09,3.984,4.877]:quad(e*2.595,y,.0017,.251,.058,accent)
     quad(e*1.295,1.355,.0018,.059,.466,accent)
    quad(0,5.779,.0017,4.94,.055,accent)
    ring(0,5.775,.0015,1.796,.058,accent,0,180,39)
    for j in range(14):ring(0,5.775,.0018,1.794,.055,accent,j*12.856+180,j*12.856+187,4)
    ring(0,1.575,.0017,1.299,.051,accent,0,180,33)
    ring(0,1.575,.0019,6.751,.054,accent,12.219,167.781,59)
    if ball:disk(0,1.575,.0016,.064,'red')
def hoop_unit(indoor=False):
 # Court lies towards -Y. Baseline at y=0
 m='azur' if indoor else 'green'
 if indoor:
  box(0,2.021,.02,1.027,1.891,.953,'navy')
  box(0,1.103,.074,.991,.154,1.772,'azur')
  for sx in [-.4,.4]:
   for yy in [1.349,2.731]:rod((sx-.052,yy,.141),(sx+.052,yy,.141),.144,'rubber',14)
  for s in [-1,1]:
   beam((s*.267,2.66,.827),(s*.267,1.282,3.246),.136,.137,'alum')
   beam((s*.267,1.196,.718),(s*.267,1.461,3.257),.152,.112,'alum')
   beam((s*.267,1.787,2.29),(s*.267,.214,3.232),.104,.105,'alum')
   beam((s*.267,.12,3.246),(s*.65,-1.161,3.616),.067,.081,'alum')
  box(0,.168,3.161,.744,2.728,.16,'alum')
 else:
  box(0,1.128,0,.712,.781,.252,'granite')
  cyl(0,1.148,.203,.155,2.822,m,12,.13)
  box(0,1.128,.081,.401,.428,1.795,'jade')
  beam((0,1.14,2.89),(0,-1.119,3.143),.162,.189,m)
  for s in [-1,1]:
   beam((0,1.148,2.526),(s*.572,-1.082,3.242),.082,.102,m)
   beam((0,.342,2.98),(s*.444,-1.189,3.858),.08,.08,m)
 # board
 box(0,-1.195,2.899,1.809,.032,1.055,'clear'if indoor else 'gg')
 for sx in [-.89,.89]:box(sx,-1.204,2.889,.047,.079,1.08,'milk')
 for zz in [2.88,3.922]:box(0,-1.2,zz,1.838,.076,.063,'milk')
 box(0,-1.23,2.868,1.859,.093,.068,m)
 for sx in [-.294,.294]:box(sx,-1.223,3.056,.042,.012,.451,'chalk')
 for zz in [3.069,3.499]:box(0,-1.223,zz,.614,.015,.045,'chalk')
 box(0,-1.308,3.02,.183,.198,.064,'hoop')
 ring(0,-1.578,3.031,.227,.025,'hoop',0,360,37,.026)
 for i in range(12):
  th=tau*i/12
  for s in [-1,1]:
   pts=[(r*cos(th+s*dt),-1.578+r*sin(th+s*dt),zz)for r,zz,dt in [(.23,3.03,0),(.185,2.855,.528),(.141,2.711,1.046),(.137,2.62,1.57)]]
   polyline(pts,.0042,'stripe',4)
 ring(0,-1.578,2.616,.136,.009,'stripe',0,360,20,.008)
with asset('net0','室外篮球架 · 透明篮板'):hoop_unit(False)
with asset('net1','比赛篮球架 · 移动底座与篮网',.0021):hoop_unit(True)
def basketball(x,y,z,rot=0,indoor=False,color='courtgr',accent='stripe'):
 basketball_court(x,y,z,rot,None if indoor else color,'floorblue'if indoor else 'courtred',accent)
 with frame(x,y,z,rot):
  for sign in [-1,1]:
   inst('net1' if indoor else 'net0',14*sign,0,.015,-90 if sign>0 else 90)
def sport_ball(x,y,z,c='dOrange'):
 orb(x,y,z,.124,.124,.124,c,3)
 hoopXZ(x,y,z,.124,.0036,'iron',24)
 with frame(x,y,z,90):hoopXZ(0,0,0,.124,.003,'iron',24)
 ring(x,y,z,.124,.0038,'iron',0,360,28,.0048)
def spectator_row(n,key,shade):
 with asset(key,'看台 · 一排 '+str(n)+' 片座椅'):
  for j in range(n):
   x=(j-(n-1)*.5)*.538
   box(x,0,0,.198,.244,.291,'darkalu')
   box(x,.009,.206,.432,.319,.098,'steel')
   roundband(x,-.043,.312,.461,.438,.084,.063,shade,3)
   for sign in [-1,1]:
    box(x+sign*.213,.009,.343,.033,.331,.117,shade)
   beam((x,.144,.356),(x,.246,.758),.461,.054,shade)
   box(x,.23,.711,.435,.057,.072,shade)
   box(x,.191,.662,.128,.015,.054,'chalk')
   box(x,.182,.678,.065,.004,.013,'black')
def gym_shell():
 zone(F+'/F1   首层与场馆外围')
 with frame(GX,GY,GBASE,GANG):
  with part('多功能馆 · 台地与外部台阶'):
   slab([(-33.,-22.73),(-27.22,-28.84),(27.01,-28.84),(30.635,-23.71),(30.635,22.48),(-33.37,22.48)],-5.01,5.01,'walk','stone')
   box(.04,0,.0,49.97,38.364,GDECK-.158,'tile2')
   for x,y,w,a in [(0,-19.252,49.85,0),(0,19.252,49.85,180),(-25.065,0,38.378,-90),(25.065,0,38.378,90)]:
    with frame(x,y,0,a):
     box(0,-.013,.07,w,.151,.693,'granite')
     for xx in seq(-w*.487,w*.487,int(w/3.658)+1):
      band_pier(xx,-.136,.031,.336,.318,GDECK-.11,'tile','concrete')
     for i,xx in enumerate(seq(-w*.458,w*.458,int(w/3.66))):
      if abs(xx)<5.7:
       window(xx,-.273,.027,2.84,2.827,'seas','darkalu',3,.265,sill=False)
      else:
       window(xx,-.232,1.263,2.653,1.418,'win3','alum',3)
       iron_grille(xx,-.291,1.266,2.659,1.448)
     box(0,-.157,GDECK-.456,w+.359,.569,.233,'tile')
     box(0,-.163,GDECK-.249,w+.372,.638,.162,'graymark')
   box(0,0,GDECK-.168,50.681,38.992,.157,'floor')
   for yy in [-12.236,11.965]:
    with frame(-32.63,yy,.016,-90):
     stair(0,0,0,5.022,6.011,GDECK-.016,21,'granite','pave2')
     box(0,6.793,GDECK-.339,5.14,1.929,.337,'granite')
     for xx in [-2.479,2.479]:
      railing((xx,.12),(xx,6.036),.112,.913,'steel',1.,1,'chrome',GDECK)
      railing((xx,6.035),(xx,7.873),GDECK,.916,'steel',1.,1,'chrome')
   for xx in [-12.223,12.223]:
    with frame(xx,-26.96,0):
     stair(0,0,.006,5.741,6.165,GDECK,21,'granite','pave2')
     box(0,6.944,GDECK-.316,5.977,1.736,.318,'steps')
     for a in [-2.879,2.879]:
      railing((a,.02),(a,6.233),.098,1,'steel',1.18,1,'chrome',GDECK)
     porch_roof(0,6.51,GDECK+3.548,6.102,2.683,'gg')
  zone(F+'/F2   波浪屋檐与高窗')
  def roofz(x,y):
   # Broad wave to the eave, shallow ridge above the span
   return 12.981+.863*sin((x-1)*pi/25.84)-.271*cos(x*pi/12.87)+.45*cos(y*pi/19.548)+.847*(1-(y/19.93)**2)
  with frame(0,0,GDECK):
   with part('波浪檐下 · 竖向肋板、百叶和落地长窗'):
    for x,y,w,a,n in [(0,-19.116,50.,0,14),(0,19.116,50.,180,14),(-24.961,0,38.267,-90,12),(24.961,0,38.267,90,12)]:
     def elev(x0):
      if not a:return roofz(x0,-19.166)
      if a==180:return roofz(-x0,19.166)
      return roofz(x,x0)
     with frame(x,y,0,a):
      for i in range(n):
       xx=(i+.5)*w/n-w/2;wd=w/n
       hh=elev(xx)
       if (a in (-90,0,90) and abs(abs(xx)-12.2)<2.0):
        # Paired entrance doors through to the main deck
        for u in [-1,1]:door(xx+u*(wd-.46)/4,0,.02,(wd-.46)/2,2.463,'azur','alum',0,1,True)
        window(xx,0,2.493,wd-.436,2.485,'gg','alum',3,.375,sill=False)
       else:
        box(xx,0,0,wd,.237,1.112,'tile')
        window(xx,0,1.105,wd-.38,3.932,'gg','darkalu',4,.271,.059)
       box(xx,0,4.968,wd,.267,1.449,'tile2')
       window(xx,0,6.411,wd-.374,4.433,'gg','darkalu',4,.312,.058)
       box(xx,0,10.827,wd,.284,.347,'tile')
       z0=elev(xx-wd*.5);z1=elev(xx+wd*.5)
       extrudeXZ([(xx-wd*.5,11.13),(xx+wd*.5,11.13),(xx+wd*.5,z1),(xx-wd*.5,z0)],0,.228,'tile2')
       if i%3==0:
        with frame(xx,.226,0,180):
         for s in [-1,1]:drape(s*(wd*.41),0,6.352,.641,4.516,6,'mint',s)
        box(xx,-.103,5.328,wd-.899,.085,.396,'seas')
       if i in (0,n-1):drainpipe(xx,-.459,0,hh-.15)
      for xx in seq(-w*.5,w*.5,n+1):
       hh=elev(xx)
       box(xx,-.127,0,.478,.577,hh-.172,'tile')
       box(xx,-.437,.047,.376,.142,hh-.141,'tile2')
       box(xx,.123,0,.394,.191,hh-.141,'tile2')
       box(xx,-.415,.035,.446,.29,.666,'granite')
      for zz in [5.16,6.178,10.912]:box(0,-.152,zz,w,.193,.071,'frost')
      for q in seq(-w*.5,w*.5,41)[:-1]:
       c=w/40
       for dh,t,wd,m in [(-.09,.455,1.671,'tile2'),(.289,.223,1.8,'marble'),(-.337,.194,1.348,'darkalu')]:
        extrudeXZ([(q,elev(q)+dh),(q+c,elev(q+c)+dh),(q+c,elev(q+c)+dh+t),(q,elev(q)+dh+t)],-.291,wd,m)
   with part('体育馆 · 面向操场的竖肋门廊与校徽'):
    with frame(-25.321,0,0,-90):
     box(0,-.051,3.729,5.467,.259,8.153,'sead')
     for xx in seq(-2.673,2.673,11):box(xx,-.287,3.615,.142,.392,8.391,'alum')
     box(0,-.482,9.215,2.574,.236,2.497,'bronze')
     emblem(0,-.615,10.469,1.032,.0)
     porch_roof(0,-1.471,3.372,7.694,3.041,'gg','darkalu')
     box(0,-3.056,3.166,7.835,.265,.646,'slate')
     signrow('体育馆',0,-3.218,3.509,1.375,.515,'textgold','kai',.09)
   with part('屋盖 · 白色立边咬合屋面与检修线'):
    nx=48;ny=36;w=52.227;d=40.392
    vs=[(p,q,roofz(p,q)+.183)for q in seq(-d/2,d/2,ny+1)for p in seq(-w/2,w/2,nx+1)]
    k=nx+1
    fs=[(j*k+i,j*k+i+1,j*k+i+1+k,j*k+i+k)for j in range(ny)for i in range(nx)]
    geom(vs,fs,'frost',True)
    geom([(x,y,v-.184)for x,y,v in vs],[f[::-1]for f in fs],'whitewall',True)
    for a0,b0 in [(0,1),(0,k),(ny*k,1),(nx,k)]:
     for j in range(ny if b0==k else nx):
      a=vs[a0+j*b0];b=vs[a0+(j+1)*b0]
      face([a,b,(b[0],b[1],b[2]-.2),(a[0],a[1],a[2]-.2)],'alum')
    for y in seq(-19.645,19.645,57):
     pts=[(x,y,roofz(x,y)+.192)for x in seq(-25.851,25.851,25)]
     polyline(pts,.023,'alum',5)
    for s in [-1,1]:
     for u in [-1,1]:
      pts=[(s*(2.992+t*20.581),u*18.102*t)for t in seq(0,1,18)]
      linepts=[(x,y,roofz(x,y)+.216)for x,y in pts]
      for a,b in zip(linepts,linepts[1:]):beam(a,b,.178,.097,'steel')
    for x0 in seq(-3,3,6)[:-1]:
     beam((x0,0,roofz(x0,0)+.236),(x0+1.2,0,roofz(x0+1.2,0)+.236),.167,.115,'steel')
    for s in [-1,1]:
     for t in seq(-24.56,24.56,18):
      cyl(t,18.91*s,roofz(t,18.91*s)+.135,.035,1.252,'titanium',6)
     tubepts([(x,18.91*s,roofz(x,18.91*s)+1.365)for x in seq(-24.56,24.56,36)],.03,'alum',7)
   zone(F+'/F3   桁架与比赛灯光')
   with part('屋盖 · 曲面钢桁架与横向系杆'):
    for x in seq(-23.221,23.221,11):
     for j in range(18):
      y0=-18.934+37.868*j/18
      y1=-18.934+37.868*(j+1)/18
      a=(x,y0,roofz(x,y0)-.25)
      b=(x,y1,roofz(x,y1)-.25)
      c=(x,y0,roofz(x,y0)-1.576)
      d=(x,y1,roofz(x,y1)-1.576)
      beam(a,b,.16,.186,'alum');beam(c,d,.138,.156,'alum')
      rod(a if j%2 else c,d if j%2 else b,.06,'steel',8)
      rod(a,c,.043,'titanium',7)
      if j in [4,9,14]:rod(a,(x,y0,9.991),.019,'darkalu',7)
    for y in seq(-18.91,18.91,9):
     for x in seq(-23.221,23.221,11)[:-1]:
      beam((x,y,roofz(x,y)-.197),(x+4.6442,y,roofz(x+4.6442,y)-.197),.108,.163,'steel')
   with part('球场 · 铝制高棚灯阵'):
    for x in seq(-20.346,20.311,8):
     for y in seq(-13.68,13.68,5):
      z=9.98
      cyl(x,y,z+.3,.015,roofz(x,y)-z-.308,'steel',6)
      cyl(x,y,z+.263,.176,.316,'darkalu',14)
      cyl(x,y,z+.073,.465,.204,'alum',24,.173)
      cyl(x,y,z+.039,.452,.05,'tube',24)
    for x in [-16.042,-8.,0.,8.,16.04]:
     for y in [-9.414,0.,9.414]:area_light('体育馆 · 球场阵列照明',(x,y,9.881),(x,y,0),311.,5.711,4.2,'FFF6E9',M+'/体育馆')
    area_light('体育馆 · 天花反射',(0,0,8.382),(0,0,13.212),1412.,24.,22.4,'FFEFDC',M+'/体育馆')
def bleachers(x,y,z,deg,nsets,cols,start,rows,delta,stepbase,model,skip=None):
 # +Y looks up the tier
 with frame(x,y,z,deg):
  bayw=cols*.538+1.224
  width=bayw*nsets
  for j in range(rows):
   zz=j*delta;yy=start+j*.831
   box(0,yy,zz-.327,width,.831,.327,'concrete')
   box(0,yy-.378,zz-.007,width,.087,.022,'yellowline')
   for i in range(nsets):
    bx=(i-(nsets-1)*.5)*bayw
    if not skip or i not in skip:inst(model,bx,yy+.044,zz,rnd(-.14,.14))
   if j>0:
    for bx in seq(-width/2,width/2,nsets+1):
     box(bx,yy-.623,zz-delta-.009,1.102,.431,delta*.5+.009,'pave2')
     box(bx,yy-.82,zz-delta/2,.996,.044,.015,'yellowline')
  y0=start-.413;y1=start+(rows-.501)*.831
  ramp(-width*.5,width*.5,y0,y1,-.322,rows*delta-.322,.193,'tile2')
  if stepbase:
   box(0,start-.403,-stepbase,width,.215,stepbase,'tile2')
   box(0,start-.369,-.167,width,.173,.188,'jade')
   railing((-width*.5,start-.433),(width*.5,start-.433),0,.941,'green',1.65,1,'steel')
  for s in [-1,1]:
   xx=s*width*.5
   railing((xx,y0),(xx,y1),.047,.892,'green',1.814,1,'green',delta*(rows-.55))
  for x0 in seq(-width*.5,width*.5,nsets+1)[1:-1]:
   railing((x0,y0+.614),(x0,y1-.274),.198,.79,'green',1.771,0,'green',delta*(rows-.68))
  box(0,y1+.544,(rows-1)*delta-.282,width,1.096,.282,'floor')
def gym_floor():
 zone(F+'/F4   篮球场、看台与主席台')
 for i,m,cn in [(11,'honey','gym_low'),(11,'darkrust','gym_high'),(9,'brickEdge','gym_end')]:
  spectator_row(i,cn,m)
 with frame(GX,GY,GBASE+GDECK,GANG):
  with part('球场 · 错缝枫木企口地板'):
   box(0,0,-.065,49.642,37.813,.079,'board')
   for j in range(119):
    y=(j-59)*.195
    x=-19.81
    while x<19.807:
     l=min(19.81-x,rnd(1.082,2.617))
     quad(x+l*.5,y,.022,l-.006,.191,pick(('maple','maple','maple','maple','maple','honey','maple','maple','maple','honey','maple','wood')))
     x+=l
   for s in [-1,1]:
    quad(0,9.045*s,.0224,35.919,2.981,'floorblue')
    quad(15.992*s,0,.0226,3.92,15.211,'floorblue')
   basketball(0,0,.02216,indoor=True,accent='gymline')
   disk(0,0,.024,1.64,'navy',72)
   ring(0,0,.0245,1.481,.068,'gymline',n=72)
   txt('三中',0,0,.0252,2.14,.788,'chalk','kai',.0012,0,0,True)
   for sg in [-1,1]:
    txt('怀 化 市 第 三 中 学',0,9.309*sg,.024,11.76,.919,'chalk','bold',.001,0,0 if sg>0 else 180,True)
   sport_ball(-6.894,-4.33,.148)
   for x,y in [(12.141,-10.57),(-12.477,-10.225)]:
    with frame(x,y,0,0):
     for xx in [-.73,.73]:
      for yy in [-.201,.201]:
       cyl(xx,yy,.06,.021,.937,'alum',8)
       orb(xx,yy,.074,.046,.043,.049,'rubber',1)
     for zz in [.148,.55,.94]:
      rect(0,0,zz,1.463,.421,.033,.04,'alum')
     for k in range(8):
      sport_ball(-.536+(k%4)*.335,0,.289+(k//4)*.401)
  with part('北看台 · 木色座椅与主席台'):
   for side in [-1,1]:
    bleachers(14.398*side,12.141,.398,0,2,11,.06,6,.417,.378,'gym_low')
   bleachers(0,13.566,5.291,0,6,11,.166,5,.456,1.184,'gym_high')
   bleachers(0,-12.141,.398,180,6,11,.06,6,.417,.378,'gym_low')
   bleachers(0,-13.566,5.291,180,6,11,.166,5,.456,1.184,'gym_high')
   for e in [-1,1]:
    bleachers(20.103*e,0,4.977,-90*e,4,9,.034,4,.431,.86,'gym_end')
    box(20.474*e,0,.001,.296,24.449,4.167,'tile')
    for y in [-10.014,-5.127,5.127,10.014]:
     with frame(20.237*e,y,.028,-90*e):
      door(0,-.042,0,1.991,2.527,'teal','alum',0,1,True)
      box(0,-.183,2.685,.829,.093,.267,'green')
      txt('出口',0,-.241,2.814,.56,.157,'lamp','bold',.029)
    box(.0,e*18.125,2.349,43.394,1.494,.273,'floor')
    for x in seq(-20.363,20.363,8):
     box(x,e*17.387,.043,.411,.474,5.006,'tile2')
   with frame(0,13.527,.029):
    box(0,0,.011,13.423,4.429,.907,'redrock')
    box(0,-.014,.912,13.516,4.574,.078,'red')
    with frame(0,-2.585,0):
     box(0,2.141,.957,13.107,.247,5.084,'darkalu')
     box(0,1.942,1.123,12.842,.212,4.756,'navy')
     box(0,1.807,1.373,12.526,.083,4.26,'sky')
     emblem(0,1.736,4.691,.733,1)
     signrow('怀化市第三中学',0,1.663,3.335,1.383,.932,'chalk','kai',.09)
     txt('H U A I H U A    N O . 3    M I D D L E    S C H O O L',0,1.677,2.139,8.745,.279,'ivory','bold',.058,res=2)
    for s in [-1,1]:
     stair(s*5.437,-4.199,.04,2.312,1.932,.946,6,'redrock','red')
     railing((s*6.628,-4.177),(s*6.628,-2.237),.103,1.026,'green',.896,1,'green',.987)
     for t in [-1,1]:
      xx=s*6.144+t*.287
      box(xx,-.739,1.,.493,.443,1.081,'black')
      for zz in [1.306,1.754]:rod((xx,-.973,zz),(xx,-.992,zz),.177,'darkalu',24)
    box(0,-1.806,.998,8.468,.936,.756,'navy')
    box(0,-1.806,1.735,8.585,.999,.075,'darkwood')
    for j in range(7):
     x=(j-3)*1.131
     readingseat(x,-1.106,1.005)
     box(x,-1.964,1.841,.421,.013,.177,'red')
     box(x,-1.964,1.807,.467,.129,.041,'darkwood')
     cyl(x+.273,-1.898,1.808,.046,.179,'paper',12)
  with part('比赛显示屏、帘幕与场边横幅'):
   for e in [-1,1]:
    with frame(23.391*e,0,.554,-90*e):
     box(0,-.014,7.07,8.017,.642,3.49,'darkalu')
     box(0,-.413,7.199,7.733,.234,3.222,'screen')
     for s in [-1,1]:
      x=s*2.698
      txt('主队' if s<0 else '客队',x,-.577,9.662,1.444,.447,'chalk','bold',.04,res=3)
      txt('00',x,-.575,8.46,1.441,1.048,'led','bold',.042)
     txt('10:00',0,-.572,9.159,2.877,.894,'led2','bold',.042)
     txt('第一节',0,-.571,7.906,1.629,.43,'amber'if 'amber'in MAT else 'yellow','bold',.042)
     for yy in [-4.22,4.22]:rod((yy,0,10.172),(yy,0,12.42),.051,'steel',9)
    with frame(0,e*13.064,0,0 if e>0 else 180):
     for s in [-1,1]:
      x=14.218*s
      box(x,-.141,4.226,13.38,.162,1.102,'deepred')
      signrow('团结拼搏' if s<0 else'奋勇争先',x,-.278,4.789,1.971,.664,'textgold','song',.052)
gym_shell();gym_floor()
def gympt(x,y,z):
 t=radians(GANG)
 return (GX+x*cos(t)-y*sin(t),GY+x*sin(t)+y*cos(t),GBASE+GDECK+z)
