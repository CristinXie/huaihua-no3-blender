# SPDX-License-Identifier: GPL-3.0-or-later
# Red brick buildings around the upper school square on the east terrace
SAX=151.48;SAY=109.57;SANG=7.38
def east_at(x,y,z):
 a=radians(SANG);return(SAX+x*cos(a)-y*sin(a),SAY+x*sin(a)+y*cos(a),SZ+z)
def redwing(x,y,rot,n,levels,tag,backRoom=False,m='rust',aula=False):
 span=8.27;w=span*n;d=12.642;h=3.666
 with frame(x,y,SZ,rot):
  zone(G+'/'+tag)
  for j in range(levels):
   with frame(0,0,j*h):
    with part(tag+'  /  '+str(j+1)+' 层'):
     box(0,0,-.224,w,d,.226,'chip')
     box(0,-d/2,-.218,w+.192,.395,.209,m)
     box(0,-d/2,-.046,w+.272,.443,.078,'pavered')
     box(0,d/2-.071,-.174,w+.03,.371,.184,m)
     if j in (0,2,levels-1):
      box(0,d/2+.17,-.206,w+.311,.223,.081,'tile2')
     if j>0:
      box(0,-d/2,.017,w,.237,1.039,'terracotta')
      box(0,-d/2,1.046,w+.089,.327,.118,'parapet')
      box(0,-d/2-.143,.068,w,.057,.081,'darkrust')
     if j==levels-1 or aula:
      if not aula:box(0,-d/2,h-.794,w,.412,.654,m)
      for k in range(n):
       xx=(k+.5)*span-w/2
       if k==0:box(-w/2+.205,-d/2,1.06,.492,.354,h-1.064,m)
       box(xx+span/2-.223,-d/2,1.06,.452,.354,h-1.064,m)
       if aula:
        box(xx,-d/2,0,span,.336,.962,m)
        box(xx,-d/2,h-.645,span,.367,.534,m)
        for u in [-1,0,1]:
         window(xx+u*2.312,-d/2+.012,.94,2.035,2.17,'win3','alum',2,.269)
         box(xx+u*2.311+1.163,-d/2,.91,.254,.335,2.255,m)
     for k in range(n):
      xx=(k+.5)*span-w*.5
      real=backRoom and j==1 and k in (1,2,3)
      if not real:
       box(xx,1.495,0,span,9.595,h-.218,m)
       if not aula:box(xx,-3.321,0,span,.157,h-.21,'tile')
      else:
       for a in [-1,1]:box(xx+a*(span/2-.064),1.467,0,.128,9.637,h-.216,'whitewall')
       ops=[(xx+sg*1.951,2.94,.865,1.936)for sg in [-1,1]]
       opening_wall(xx-span/2,xx+span/2,6.194,0,h-.213,.227,ops,m)
       ops=[(xx+sg*1.376,2.136,.841,1.862)for sg in [-1,1]]+[(xx+sg*3.254,1.077,0,2.565)for sg in [-1,1]]
       opening_wall(xx-span/2,xx+span/2,-3.341,0,h-.214,.199,ops,'whitewall')
       inst('studentgroup1',xx,1.419,.008,-90,scale=(1.053,.891,.984))
       inst('regular',xx,1.419,.008,-90,scale=(1.118,.9,.971))
      if not aula:
       for s in [-1,1]:
        window(xx+s*1.376,-3.346 if real else -3.469,.841,2.136,1.862,'glass'if real else'any','alum',3)
        if real:
         window(xx+s*3.254,-3.349,2.242,1.077,.326,'glass','darkalu',2,0,sill=False)
         door(xx+s*3.254,-3.349,0,1.077,2.24,'darkwood','board',74 if s==1 and k==1 else 0,-1 if s==1 else 1)
        else:
         window(xx+s*3.254,-3.465,.009,1.075,2.577,'win3','board',1,.21,sill=False)
         box(xx+s*3.254,-3.534,.055,.882,.048,1.278,'wood2')
       box(xx,-4.906,h-.457,.176,3.129,.263,'tile2')
       box(xx,-4.797,h-.317,1.174,.192,.116,'milk')
       if j==1 and k<4:
        box(xx-2.459,-3.539,2.619,.074,.422,.383,'darkalu')
        for e in [-1,1]:txt(str(301+k),xx-2.459+e*.04,-3.591,2.814,.326,.151,'chalk','bold',.01,deg=e*90,res=2)
      with frame(xx,d/2-.125 if real else d/2+.046,0,180):
       for s in [-1,1]:
        if not real:
         box(s*1.951,-.007,.826,3.08,.025,2.091,'darkrust')
        window(s*1.951,-.034,.864,2.945,1.943,'glass'if real else'any','darkalu',4,.24)
        box(s*1.951,-.087,.766,3.129,.278,.084,'marble')
       if (k*12+j*7)%5==1:ac(.08,-.208,1.102,1.091,.841)
       if k%3==1:drainpipe(3.984,-.114,-.211,h,.072,'pipe')
       if j==0:box(0,-.024,.006,span,.21,.588,'slate')
      for t in [-1,1]:
       box(xx+t*(span/2-.141),-d/2+.178,0,.286,.603,h,m if aula else 'tile')
       box(xx+t*(span/2-.119),d/2-.032,0,.235,.423,h,'darkrust')
      if not aula and j in (2,3) and k==n//2:
       with frame(xx,-d/2-.163,.194):
        box(0,0,0,14.73,.063,.744,'red')
        txt('博 学 笃 志     切 问 近 思' if j==2 else '志 存 高 远     脚 踏 实 地',0,-.051,.398,13.442,.397,'textgold','song',.04,res=2)
     for s in [-1,1]:
      box(s*(w/2-.081),0,0,.18,d+.076,h,m)
      if j in (0,levels-1):box(s*(w/2+.014),0,-.168,.267,d,.171,'tile')
      with frame(s*(w/2+.123),-.341,0,90*s):
       if not aula:
        for k in [-1,1]:window(2.217*k,0,1.237,1.302,1.428,'win2','darkalu',2)
       if j>=1 and j%2:ac(.046,-.149,.75,.92,.808)
  with part(tag+' · 卷材屋面和檐沟'):
   z=h*levels
   box(0,0,z-.219,w+.67,d+.777,.203,m)
   flatroof(0,0,z,w+.634,d+.793,.482,m,'roof',2.53)
   if aula:
    roofmetal(0,0,z+.626,w+.64,d+.848,'bluegrey',.924)
    for xx in seq(-w/2+.32,w/2-.32,ceil(w/3.042)):
     box(xx,0,z+.712,.093,d+.806,.127,'steel')
    for yy in seq(-d/2+.034,d/2-.034,6):box(0,yy,z+.715,w+.632,.092,.139,'steel')
   else:
    box(w*.353,1.891,z,6.669,6.26,3.201,m)
    flatroof(w*.353,1.891,z+3.266,6.89,6.469,.258,m,'roofd',2.26)
    for k in [-1,1]:window(w*.353+k*1.384,-1.343,z+.74,1.889,1.683,'win1','darkalu',2)
    for j in range(max(1,n//3)):
     ac_bank(-w*.394+3.2*j,d*.282,z,2)
    for side in [-1,1]:
     for y in [-3.687,-.465,3.711]:
      cyl((w/2-.561)*side,y,z,.112,.738,'pipe',10)
      cyl((w/2-.561)*side,y,z+.722,.226,.154,'titanium',10)
  if backRoom:
   for k in [1,2,3]:
    xx=(k+.5)*span-w/2
    area_light('红楼 · 教室灯光',(xx,1.207,h+2.986),(xx,1.199,h+.364),179.,6.87,7.124,'FFFAEB',M+'/东院')
def east_center():
 zone(G+'/G1   东端红楼与黑玻璃角塔')
 # Pivot on centreline of court facing west
 with frame(*east_at(66.117,.103,0),-90+SANG):
  with part('红楼 · 七层主楼与顶部通透层'):
   w=38.619;d=13.014
   box(0,0,-.146,w,d,25.962,'darkrust')
   for j in range(7):
    z=j*3.691
    with frame(0,d*.5+.119,z,180):
     box(0,.04,-.074,w+.223,.31,.117,'tile2')
     for xx in seq(-16.777,16.777,9):
      window(xx,0,.856,2.689,2.002,'any','darkalu',3,.337)
    for s in [-1,1]:
     with frame(s*(w*.5+.078),0,z,90*s):
      for yy in [-3.872,0,3.872]:window(yy,0,.893,2.361,1.986,'any','alum',3)
      box(0,0,.043,d+.27,.192,.122,'tile2')
      if j%2==1:ac(-2.04,-.17,1.315)
     box(16.182*s,-6.828,z,3.615,.631,3.721,'darkrust')
     window(s*14.462,-6.801,z+.836,2.157,1.949,'win3','darkalu',2)
     box(15.061*s,-7.034,z,1.606,.708,3.715,'rust')
    for x in seq(-11.,11.,7):window(x,-6.632,z+.868,2.855,2.022,'win3','alum',4,.31)
   flatroof(0,0,25.847,w+.728,d+.657,.986,'darkrust','roofd',2.741)
   for s in [-1,1]:
    x=16.739*s
    box(x,-4.291,0,4.171,8.994,26.987,'darkrust')
    cyl(x,-6.704,0,2.388,27.16,'win3',36)
    curved_windows(x,-6.704,.321,2.452,142.,398.,15,26.663,'win3','darkalu',1,.0,.058)
    for zh in seq(.367,26.767,16):
     ring(x,-6.704,zh,2.434,.134,'steel',142,398,40,.064)
    ring(x,-6.704,27.119,2.522,.269,'parapet',0,360,48,.116)
    ring(x,-6.704,27.211,2.493,.129,'darkalu',0,360,48,.364)
    disk(x,-6.704,27.18,2.412,'roofd',48)
   box(0,-6.697,23.887,28.997,.829,1.723,'rust')
   box(0,-6.835,25.546,29.436,1.215,.233,'marble')
   signrow('公笃诚勇',0,-7.257,24.739,5.469,1.285,'textgold','kai',.109)
  with part('立面 · 深色中庭与线脚'):
   box(0,-9.004,.023,27.246,5.14,20.301,'rust')
   box(0,-11.719,.157,24.967,.506,18.339,'darkrust')
   curtainwall(0,-12.036,3.283,11.006,14.922,9,13,('win3','win1','navy','win3'),'darkalu',.066)
   for s in [-1,1]:
    x=8.664*s
    box(x,-12.021,.142,4.931,.395,18.029,'rust')
    for j in range(4):
     z=3.978+j*3.406
     box(x,-12.217,z-.086,2.739,.436,2.753,'marble')
     window(x,-12.474,z+.102,2.263,2.31,'win3','darkalu',3,.27)
     box(x,-12.453,z-.377,2.913,.881,.378,'tile')
    box(s*12.782,-11.891,.212,1.744,.643,18.708,'darkrust')
    box(s*12.782,-12.264,1.881,1.326,.229,16.131,'rust')
    txt('志存高远' if s<0 else '脚踏实地',s*12.782,-12.462,11.3,.835,10.153,'sign','kai',.173,vert=True,res=5)
    window(s*8.78,-12.302,.214,4.114,3.202,'win3','darkalu',3,.224)
    box(s*10.972,-12.63,0,.41,1.386,3.671,'rust')
   window(0,-12.24,.27,10.191,2.846,'sead','darkalu',8,.266)
   box(0,-12.739,3.219,11.685,2.457,.447,'tile')
   box(0,-13.977,3.167,11.767,.391,.853,'black')
   txt('怀化市第三中学    高三部',0,-14.227,3.584,10.087,.535,'led2','bold',.064,res=3)
   stair(0,-14.169,0,19.031,1.973,.326,3,'granite','steps')
   for t in [-1,1]:
    for k in [0,1]:rim_planter(t*(10.938+k*1.697),-13.813,.018,.736,.404,'granite');bush(t*(10.938+k*1.697),-13.813,.345,1.517,1.066,'flower')
   for x in seq(-11.701,11.701,11):
    rod((x,-11.116,20.292),(x,-11.116,21.473),.049,'darkalu',7)
   for z in [20.767,21.392]:box(0,-11.116,z,23.442,.093,.08,'steel')
   flatroof(0,-8.967,20.381,27.445,5.713,.439,'rust','roof')
   flatroof(3.471,1.25,27.571,6.92,5.564,.274,'rust','roofd')
   box(3.471,1.25,25.845,6.771,5.291,1.678,'rust')
   ac_bank(-11.642,1.765,25.847,5)
def upper_track():
 zone(G+'/G2   田径小场与誓师广场')
 with part('东院 · 红楼之间的铺地和上坡路'):
  slab([(82.04,88.023),(85.317,88.023),(85.317,58.43),(99.12,54.231),(150.05,60.6),(213.18,72.23),(234.33,81.49),(238.37,85.119),(233.373,140.42),(220.,152.427),(82.04,152.426)],-4.589,SZ+4.581,'walk','stone')
  slab([(82.,88.036),(85.31,88.036),(85.31,63.6),(97.416,54.59),(155.646,62.84),(215.27,76.296),(238.849,82.69),(231.42,150.68),(82.,151.134)],SZ-.237,.236,'walk')
  slab([(89.21,61.289),(100.91,53.922),(157.34,62.087),(225.51,76.792),(238.75,82.678),(240.137,92.217),(224.76,92.796),(114.66,74.358),(89.31,73.435)],SZ-.415,.416,'tarmac')
  box(82.535,60.91,LIBZ-.066,5.465,5.644,.205,'tarmac')
  ramp(79.95,85.295,63.693,88.09,LIBZ+.132,SZ+.022,2.87,'tarmac')
  for x in [80.104,85.191]:
   railing((x,63.696),(x,88.038),LIBZ+.128,.986,'alum',1.527,1,'chrome',SZ+.108)
  box(81.138,115.436,SZ-.57,5.929,54.79,.576,'tarmac')
  stair(100.575,45.611,.321,6.332,8.572,SZ-.321,24,'granite','steps')
  for sign in [-1,1]:
   x=100.575+sign*3.087
   railing((x,45.611),(x,54.146),.348,.913,'titanium',1.381,1,'chrome',SZ+.052)
  # the three-quarter enclosure sits on the edge of the upper court
 with frame(SAX,SAY,SZ,SANG):
  with part('升旗广场 · 跑道与球场'):
   slab([(-51.5,-22.255),(52.18,-22.255),(52.18,24.363),(-53.19,24.363)],.0,.028,'pave2')
   for i in range(33):
    quad(-50.947+3.18*i,.977,.031,.037,45.841,'pavegrey')
   for i in range(15):quad(.0,-21.06+3.18*i,.032,102.11,.047,'pavegrey')
   a=29.167;r=17.19;thick=4.641
   for s in [-1,1]:
    quad(.08,r*s,.043,2*a+.25,thick,'passblue')
    angle=90 if s<0 else -90
    ring(s*a,0,.043,r,thick,'passblue',angle,angle+180,85)
    for k in range(5):
     ri=r-thick/2+k*thick/4
     ring(s*a,0,.047,ri,.069,'stripe',angle,angle+180,85)
     quad(0,ri*s,.046,a*2,.064,'stripe')
   for j in range(6):
    quad(-26.096+j*1.064,-17.201,.048,.064,4.579,'stripe')
   quad(23.369,0,.051,33.422,30.74,'courtred')
   quad(23.383,0,.054,31.653,29.964,'courtgr')
   for x in [15.457,31.306]:
    # north–south courts
    basketball(x,0,.056,90,False,'courtgr')
    for y in [-11.101,11.101]:
     quad(x,y,.05681,4.774,5.677,'courtkey')
   for i in range(4):
    box(-40.506,0,.044+i*.14,4.731-.633*i,6.411-.592*i,.146,'pavered')
   box(-40.506,0,.619,2.848,4.716,.079,'redrock')
   flagstaff(-40.5,-.239,.697,14.412,3.534,58)
   for y in [-1.417,1.361]:
    box(-39.109,y,.155,.492,.727,.544,'redrock')
   for y in [-22.536,22.399]:
    for x in [-28.645,1.126,37.713]:
     with frame(x,y,0,90 if y>0 else -90):lamp_post(0,0,.013,8.738)
   for i in range(3):
    x=2.5+i*4.132
    box(x,21.863,.026,3.616,.635,.321,'tile')
    box(x,21.863,.341,3.779,.741,.113,'wood')
   for x,y in [(-31.37,-21.218),(-48.253,16.344),(44.934,12.541),(47.376,-14.11),(3.107,-22.)]:
    rim_planter(x,y,.034,1.172,.446,'granite')
    bush(x,y,.451,2.039,.829,'shrub')
    tree(x,y,.424,rnd(8.521,10.169),'osmanthus',.891,'高三部')
upper_track();east_center()
redwing(91.991,105.781,90,9,5,'G3   红楼 · 西楼',True)
redwing(111.271,136.672,0,3,5,'G4   红楼 · 北翼',False)
redwing(124.012,67.238,187.43,6,5,'G5   红楼 · 南翼',True)
redwing(187.882,77.004,190.13,7,4,'G6   东南侧红砖楼',False,'rust',True)
def east_details():
 zone(G+'/G7   围墙、乔木与休息区')
 with part('南楼山墙 · 文化牌和立体金字'):
  with frame(158.864,71.831,SZ,-79.87):
   box(0,-.385,1.334,10.364,.391,10.615,'darkrust')
   txt('公 笃 诚 勇',0,-.676,10.473,7.752,.959,'sign','kai',.121)
   for j,t in enumerate(['博学之    审问之','慎思之    明辨之','笃行之','知行合一','自强不息']):
    txt(t,0,-.639,8.72-1.384*j,7.189 if j<2 else 5.29,.796,'textgold','song',.075,res=3)
   emblem(0,-.431,13.162,.973,1)
  for x,y,a in [(99.004,76.993,90),(99.006,119.882,90),(127.043,74.731,187.43)]:
   with frame(x,y,SZ,a):
    for k in [-3.411,0,3.411]:
     window(k,0,.384,3.277,2.406,'win2','steel',2)
    porch_roof(0,-1.077,3.096,11.376,3.982,'gg')
    for k in [-3.402,3.402]:band_pier(k,-2.341,0,.391,.421,3.033,'rust')
    box(0,-3.179,2.676,11.418,.148,.712,'red')
    txt('心怀梦想     脚踏实地',0,-3.267,3.073,9.223,.424,'textgold','kai',.048)
  for x,y,w,d in [(117.21,147.,40.33,6.7),(165.4,142.671,46.521,15.449),(207.513,146.61,31.716,5.674)]:
   planted(x,y,SZ,w,d,'moss','pavegrey',.245)
   for k in range(round(w/2.674)):
    a=x+rnd(-w*.47,w*.47);b=y+rnd(-d*.385,d*.385)
    tree(a,b,SZ+.208,rnd(7.5,14.387),pick(['camphor','camphor','osmanthus','scarlet']),rnd(.76,1.112),'高三部')
  for xi in [86.136,101.493,148.457,179.893,206.592,225.152]:
   tree(xi,152.,SZ-.201,rnd(9.21,12.812),'camphor',1.061,'东院围墙')
  for x in [111.54,121.015,130.53,141.997,152.735,163.097]:
   y=125.783+.138*(x-111.54)
   if x<123:continue
   car(x,y-1.476,SZ+.033,6.712+rnd(-6.,6.))
  for x in seq(102.473,147.827,8):
   y=78.12+.137*(x-108)
   planted(x,y,SZ,3.126,2.033,'moss','steps',.182)
   tree(x,y,SZ+.194,rnd(6.9,9.123),'osmanthus',.804,'东院围墙')
   for xx in [-1.055,1.055]:bush(x+xx,y,SZ+.165,1.32,.714)
  for y in seq(90.12,137.77,9):tree(231.44-(y-90.12)*.076,y,SZ,rnd(8.,12.091),'camphor',.894,'东院围墙')
  for i in range(2):
   xx=141.5+i*17.315;yy=133.961+i*1.982
   with frame(xx,yy,SZ,7.56):
    box(0,0,0,10.647,5.548,3.518,'old')
    pitched(0,0,3.415,11.263,6.112,1.448,'tileD')
    for x in [-4.17,-2.163,2.163,4.17]:window(x,-2.832,.944,1.313,1.644,'win2','alum',2)
    window(0,-2.832,.02,1.297,2.455,'win3','darkalu',2,.224)
    porch_roof(0,-3.471,2.747,5.434,1.717,'gg')
  edge([(82.1,152.116),(223.241,152.116),(231.771,145.437),(239.807,83.231),(222.956,78.362)],SZ-.307,.306,1.775,'rust',False)
  edge([(82.1,152.116),(223.241,152.116),(231.771,145.437),(239.807,83.231),(222.956,78.362)],SZ+1.46,.4,.111,'steps',False)

east_details()
