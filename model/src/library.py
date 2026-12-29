# SPDX-License-Identifier: GPL-3.0-or-later
# The library complex. Two rectangular bars meet the arc of the reading wing around a court.
LCX=57.04;LCY=62.71;LI=17.38;LO=28.95;LA=89.62;LB=166.5
LFL=LIBZ+3.723
LFH=4.014
def lpoint(a,r,z=0):
 return (LCX+r*cos(radians(a)),LCY+r*sin(radians(a)),z)
def bookshelf(key,num):
 with asset(key,'图书馆 · 开架藏书 %02d'%num):
  box(0,0,.11,1.87,.038,2.146,'wood')
  box(0,0,.019,1.904,.566,.107,'board')
  for x in [-.91,.0,.91]:
   box(x,0,.08,.058,.617,2.247,'honey')
   box(x,-.312,.061,.039,.025,2.272,'wood2')
   box(x,.312,.061,.039,.025,2.272,'wood2')
  for j in range(7):
   z=.11+j*.362
   box(0,0,z,1.891,.61,.041,'honey')
   if j==6:break
   for s in [-1,1]:
    with frame(0,0,z+.041,180 if s>0 else 0):
     for a in [-.876,.033]:
      x=a;end=a+.839
      while x<end-.051:
       ht=rnd(.2,.316);dep=rnd(.173,.24)
       over=rnd(.001,.029)
       wd=rnd(.024,.06)
       if x+wd>end:break
       c=pick(BOOK)
       box(x+wd/2,-.051-dep/2-over,0,wd,dep,ht,c)
       if rnd(0,1)<.6:
        box(x+wd/2,-.052-dep-over,ht*.148,wd*.991,.004,.02,'paper')
       if rnd(0,1)<.29:
        box(x+wd/2,-.052-dep-over,ht*.741,wd*.49,.003,.063,'goldstone'if c!='bk0'else'navy')
       x+=wd+.0034
       if rnd(0,1)<.076:x+=rnd(.04,.12)
  box(0,0,2.319,1.961,.664,.062,'wood')
  for s in [-1,1]:
   with frame(0,.234*s,0,180 if s>0 else 0):
    box(0,0,2.38,1.031,.066,.247,'darkalu')
    txt(['文 学','历 史','自 然 科 学','地 理','哲 学','艺 术'][num%6],0,-.047,2.517,.692,.112,'ivory','song',.021,res=2)
  for xx in [-.958,.958]:
   box(xx,0,.225,.064,.678,2.129,'wood')
   box(xx+.041*(1 if xx>0 else -1),0,1.597,.025,.474,.452,'mint')
   with frame(xx+.056*(1 if xx>0 else -1),0,1.842,90 if xx>0 else -90):
    txt('0'+str(num+1),0,-.007,0,.273,.207,'navy','bold',.006,res=2)
def readingseat(x,y,z):
 with frame(x,y,z):
  for u in [-1,1]:
   for v in [-1,1]:
    beam((u*.205,v*.211,.029),(u*.181,v*.171,.457),.044,.045,'wood')
    box(u*.205,v*.211,.009,.047,.047,.039,'darkalu')
   beam((u*.191,-.19,.365),(u*.19,-.247,.887),.046,.054,'wood')
   beam((u*.178,-.182,.275),(u*.178,.182,.275),.031,.046,'honey')
  roundband(0,0,.437,.442,.465,.052,.063,'honey',4)
  roundband(0,-.013,.481,.426,.423,.028,.057,'jade',4)
  box(0,-.224,.624,.458,.054,.214,'honey')
  box(0,-.231,.828,.489,.057,.059,'wood')
def readingdesk(key,num):
 with asset(key,'阅览室 · 六席长桌与长条灯 '+str(num+1),.0034):
  for e in [-1,1]:
   for s in [-1,1]:
    box(e*1.235,s*.534,.014,.089,.092,.714,'wood')
    box(e*1.235,s*.534,.0,.103,.106,.042,'darkalu')
   box(e*1.237,0,.366,.086,1.07,.087,'wood')
  box(0,0,.629,2.571,.998,.098,'wood')
  roundband(0,0,.719,2.805,1.353,.072,.086,'maple',5)
  for k in [-1,1]:
   box(k*1.029,0,.791,.159,.189,.043,'brass')
   cyl(k*1.029,0,.834,.022,.587,'darkalu',10)
  box(0,0,1.348,2.456,.197,.071,'jade')
  box(0,0,1.337,2.352,.157,.017,'lamp')
  box(0,0,.815,2.141,.028,.321,'mint')
  for k in [-1,1]:
   for i in range(3):
    with frame((i-1)*.91,0,0,180 if k>0 else 0):
     readingseat(rnd(-.031,.032),rnd(-.977,-.84),0)
     if RNG.random()<.64:
      with frame(-.056,-.402,.797,rnd(-7,7)):
       for s in [-1,1]:
        incline(min(s*.19,0),max(s*.19,.0),-.138,.138,.038 if s<0 else .012,.038 if s>0 else .012,.012,'paper')
        for j in range(13):beam((s*.026,-.111+j*.017,.018),(s*.158,-.111+j*.017,.038),.002,.003,'steel')
     if RNG.random()<.53:
      for t in range(RNG.randint(1,4)):textbook(.279,-.228,.791+t*.029,.167,.245,.029,rnd(-11,11))
     if RNG.random()<.235:
      cyl(-.319,-.172,.791,.037,.193,'steel',10);cyl(-.319,-.172,.981,.038,.036,'honey',10)
def libcurve():
 zone(D+'/D1   弧形阅览楼')
 arcangles=seq(LA,LB,21);n=len(arcangles)-1
 for j in range(4):
  z=LIBZ+j*(LFH)
  if j>0:z=LFL+(j-1)*LFH
  ht=LFH if j else LFL-LIBZ
  reader=j==1
  with part('弧形阅览楼 · '+str(j+1)+' 层楼板与连续带窗'):
   for r in [LI,LO]:
    ring(LCX,LCY,z-.21,r,.267,'tile',LA,LB,80,1.128 if reader else 1.165)
    ring(LCX,LCY,z+.863,r,.379,'marble',LA,LB,80,.107)
    ring(LCX,LCY,z+3.08,r,.256,'tile',LA,LB,80,ht-3.076)
    ring(LCX,LCY,z+3.016,r,.383,'parapet',LA,LB,80,.087)
    ring(LCX,LCY,z-.208,r,.398,'tile2',LA,LB,80,.125)
    curved_windows(LCX,LCY,z+.948,r,LA,LB,n,2.088,
                   'glass'if reader else ('wine2','win1','win2','win4','win2','win3')if j<3 else ('sea','seas','win4'),
                   'alum',2,.273,.056,r==LI)
    for a in arcangles[::2]:
     with frame(*lpoint(a,r+(.037 if r==LI else -.041),z),a+90):
      box(0,0,0,.174,.278,ht,'tile')
   ring(LCX,LCY,z-.213,(LO+LI)/2,LO-LI,'floor',LA,LB,80,.213)
   for a in [LA,LB]:
    with frame(*lpoint(a,(LO+LI)*.5,z),a if a==LA else a+180):
     ops=[(0,2.679,0,3.11)]
     opening_wall(-5.769,5.769,0,0,ht-.18,.267,ops,'whitewall')
     for s in [-1,1]:
      door(s*.672,0,0,1.339,2.361,'wood','honey',0,1,True)
     window(0,0,2.361,2.679,.749,'glass','honey',4,.0,sill=False)
   for a in arcangles[::4]:
    with frame(*lpoint(a,(LO+LI)/2,z),a+90):
     box(0,0,ht-.519,.238,11.482,.337,'tile2')
     for rr in [-5.451,5.45]:
      box(0,rr,.001,.348,.378,ht-.128,'tile2')
   if j!=1:
    for a in seq(LA+5.41,LB-5.333,7):
     with frame(*lpoint(a,21.475,z),a+90):
      for d in [-.719,.719]:
       box(d,0,.084,.343,2.911,1.901,'wood')
       for k in range(5):box(d,0,.259+.387*k,.51,2.845,.328,pick(BOOK))
      box(0,-4.45,.764,2.616,1.3,.108,'wood')
      for x in [-1.198,1.198]:box(x,-4.45,0,.116,.839,.785,'wood')
 with part('弧形屋面 · 逐块放射拼接的铝镁锰板'):
  z=LFL+LFH*3
  ring(LCX,LCY,z-.227,(LO+LI)*.5,LO-LI+.2,'tile2',LA,LB,80,.287)
  for k in [LI,LO]:
   ring(LCX,LCY,z,k,.241,'tile',LA,LB,80,.686)
   ring(LCX,LCY,z+.676,k,.288,'slate',LA,LB,80,.077)
  for n,(a,b) in enumerate(zip(seq(LA,LB,57),seq(LA,LB,57)[1:])):
   vs=[lpoint(a,LI+.15,z+.44),lpoint(a,LO-.15,z+.12),lpoint(b,LO-.15,z+.12),lpoint(b,LI+.15,z+.44)]
   face(vs,pick(['bluegrey','frost','bluegrey','frost','bluegrey']))
   beam(vs[0],vs[1],.043,.043,'frost')
  for a in arcangles[::4]:
   with frame(*lpoint(a,LO+.247,LIBZ),a+90):drainpipe(0,0,0,z-LIBZ+.316,.075)
  for i in (0,4,12,16):
   a=arcangles[i]
   with frame(*lpoint(a,LI-.483,LIBZ),a-90):
    for j in [0,2,3]:ac(0,.269,j*LFH+.183,1.01,.782)
def readingroom():
 zone(D+'/D2   阅览室与藏书')
 for i in range(6):bookshelf('shelf'+str(i),i)
 for i in range(3):readingdesk('reading'+str(i),i)
 with part('阅览室 · 环形灯带与地面嵌条'):
  for r in [18.08,22.669,24.347,28.266]:
   ring(LCX,LCY,LFL+.003,r,.062,'pavegrey',LA,LB,60)
   ring(LCX,LCY,LFL+.0032,r+.082,.032,'brass',LA,LB,60)
  for r in seq(17.471,28.641,17):ring(LCX,LCY,LFL+.0015,r,.007,'pavegrey',LA,LB,80)
  for a in seq(LA,LB,46):line(*lpoint(a,LI)[:2],*lpoint(a,LO)[:2],LFL+.002,.008,'pavegrey')
  for r in [LI+.176,LO-.176]:
   ring(LCX,LCY,LFL,r,.07,'darkwood',LA,LB,80,.16)
   ring(LCX,LCY,LFL+.891,r,.256,'wood',LA,LB,80,.068)
   ring(LCX,LCY,LFL+3.082,r,.232,'wood',LA,LB,80,.095)
   ring(LCX,LCY,LFL+3.314,r,.253,'tile',LA,LB,80,.509)
  for r in [18.483,22.861,24.032,27.85]:
   ring(LCX,LCY,LFL+3.463,r,.177,'honey',LA,LB,90,.356)
   ring(LCX,LCY,LFL+3.446,r,.071,'tube',LA,LB,90,.019)
  ring(LCX,LCY,LFL+3.705,23.142,11.389,'porcelain',LA,LB,80,.122)
  for a in seq(LA+.632,LB-.485,68):
   with frame(*lpoint(a,23.446,LFL),a+90):
    box(0,0,3.574,.061,7.814,.13,'honey')
  for t in range(10):
   a=LA+(t+.5)*(LB-LA)/10
   for r in [20.375,26.144]:
    with frame(*lpoint(a,r,LFL),a+90):
     box(0,0,3.483,1.698,.416,.118,'alum')
     box(0,0,3.452,1.608,.329,.038,'lamp')
     area_light('阅览区 · 拱下灯',(0,0,3.38),(0,0,.77),37,1.56,.524,'FFF7E8',M+'/图书馆')
 with part('长廊 · 端景书法和导向'):
  for a in [LA,LB]:
   with frame(*lpoint(a,23.16,LFL),a+180 if a==LA else a):
    for s in [-1,1]:
     box(s*3.385,-.166,.076,3.605,.118,3.617,'wood')
     for zz in seq(-1.629,1.629,22):
      box(s*3.385+zz,-.236,.139,.085,.06,3.516,'honey')
     box(s*3.385,-.308,.513,2.52,.163,2.617,'cream')
     txt('书山有路勤为径' if s<0 else '学海无涯苦作舟',s*3.385,-.423,1.892,.321,2.123,'darkwood','kai',.046,vert=True)
     indoor_plant(s*2.32,-.776,.011,1.355)
    box(0,-.181,3.14,2.457,.083,.451,'jade')
    txt('阅  览  室',0,-.262,3.365,1.348,.294,'chalk','song',.035)
  for j,a in enumerate(seq(LA+7.312,LB-7.312,10)):
   # Shelves run radially with an aisle between each pair
   with frame(*lpoint(a,20.368,LFL),a):
    for xx in [-1.038,1.038]:inst('shelf'+str((j+(1 if xx>0 else 0))%6),xx,0,0)
   if j%3==1:
    with frame(*lpoint(a,22.878,LFL),a):
     indoor_plant(0,0,.002,.97,'ivory',31)
  for j,a in enumerate(seq(LA+6.761,LB-6.761,8)):
   inst('reading'+str(j%3),*lpoint(a,26.027,LFL),a+90)
  for a in [94.71,104.998,120.251,135.577,150.888,161.062]:
   with frame(*lpoint(a,28.214,LFL),a):
    indoor_plant(0,0,.015,1.31,'porcelain',39)
    box(0,.01,3.151,.221,.152,.353,'tile')
 area_light('阅览室 · 反射光',(39.88,80.5,LFL+2.9),(39.82,80.5,LFL+3.916),191,7.87,10.8,'FFF4DE',M+'/图书馆')
def libtower():
 zone(D+'/D3   北座与东侧藏书楼')
 with part('主体 · 天井周围藏书楼和阅览附楼'):
  buildings=[(69.44,82.61,19.393,10.17,5),(73.2,95.91,11.88,16.545,4),(55.43,104.187,23.665,11.734,4),(38.519,100.183,12.697,13.769,3),(46.55,108.69,25.158,6.685,3)]
  for j,(x,y,w,d,n) in enumerate(buildings):
   z=LIBZ
   roundband(x,y,z-.133,w+.512,d+.44,n*LFH+.149,.39,'tile')
   for f in range(n):
    zf=z+f*LFH
    for xx,yy,width,ang in [(x,y-d/2-.311,w,0),(x,y+d/2+.311,w,180),(x+w/2+.317,y,d,90),(x-w/2-.317,y,d,-90)]:
     with frame(xx,yy,zf,ang):
      count=round(width/4.65)
      for k in range(count):
       sx=(k-(count-1)*.5)*width/count
       if j==0 and k in [1,2]and ang==0:
        width0=width/count
        for s in [-1,1]:window(sx+s*width0*.216,0,1.004,width0*.346,1.929,'win3','darkalu',2,.273)
       else:window(sx,0,.944,width/count*.737,1.972,'any','darkalu'if j!=3 else 'alum',3)
      box(0,.029,.119,width+.211,.144,.151,'tile2')
      for k in [-1,1]:box(k*(width*.5-.203),-.036,0,.332,.176,4.021,'tile')
      if ang==90 and f in (1,2,3)and j in [0,1]:ac(1.423,0,.192,1.02,.693)
   roof=z+LFH*n
   flatroof(x,y,roof,w+.842,d+.845,.563,'tile','roofd',2.17)
   if j in (1,2,3):
    roofmetal(x+.213,y,roof+.595,w-.352,d-.401,'bluegrey',.761)
   if j==3:
    for sx in [-2.94,0,2.94]:
     box(x+sx,y,roof+.674,.277,d-.283,.22,'slate')
   else:
    ac_bank(x-w*.31,y+d*.1,roof+(.768 if j in [1,2]else.015),2)
   for s in [-1,1]:
    with frame(x+s*(w*.5-.812),y-d*.5-.437,z):drainpipe(0,0,0,LFH*n)
  # Lantern with a pale gold pyramidal zinc roof
  x=57.02;y=104.234;z=LIBZ
  box(x,y,z,8.428,13.703,19.338,'tile')
  for j in range(5):
   with frame(x,97.223,z+3.798*j):
    for k in [-2.337,0,2.337]:window(k,0,.889,1.676,2.093,'win2','darkalu',3)
    box(0,-.072,3.114,8.57,.14,.071,'parapet')
   with frame(x-4.326,y,z+3.798*j,-90):
    for k in [-4.657,-2.333,0.,2.333,4.657]:window(k,0,.918,1.674,1.966,'win3','darkalu',2)
  box(x,y,z+19.26,8.777,13.945,.312,'slate')
  frustum(x,y,z+19.54,8.589,13.776,2.848,.155,.188,'goldstone')
  for px in [-4.274,4.274]:
   for py in [-6.86,6.86]:beam((x+px,y+py,z+19.572),(x,y,z+22.41),.105,.11,'brass')
  cyl(x,y,z+22.399,.071,1.644,'titanium',9,.018)
 zone(D+'/D4   空中连廊与侧梯')
 with part('玻璃连廊 · 钢桁架与拱形采光顶'):
  box(58.531,89.618,LFL-.331,3.023,17.703,.33,'tile2')
  for j in range(3):
   z=LFL+j*LFH
   for s in [-1,1]:
    x=58.516+s*1.412
    box(x,89.599,z,.142,17.664,.914,'tile')
    for k in range(7):
     box(x,81.021+k*2.881,z,.171,.171,LFH,'alum')
    with frame(x,89.521,z,90*s):window(0,0,.927,17.288,2.829,'gg','darkalu',14,.232,.069)
   box(58.531,89.663,z+LFH-.251,3.057,17.677,.25,'floor')
  z=LFL+3*LFH
  for k in range(13):
   yy=80.794+1.423*k
   pts=[(x,yy,h)for x,h in arc(58.533,z,1.566,0,180,18,1.025)]
   tubepts(pts,.047,'alum',8)
   if k<12:
    for a,b in zip(pts,pts[1:]):face([a,(a[0],yy+1.423,a[2]),(b[0],yy+1.423,b[2]),b],'glass'if k%3==0 else 'gg')
  for x in [-1,0,1]:box(58.536+x*1.549,89.487,z+(1.03 if x==0 else .101),.065,17.446,.054,'frost')
  for a in [3.293,15.675]:
   box(58.211,80.61+a,LIBZ,.596,.572,LFL-LIBZ,'tile')
  with frame(28.91,68.971,LIBZ,LB-180):
   box(0,0,0,2.383,8.618,11.81,'tile')
   for j in range(3):
    with frame(-1.196,0,j*LFH,-90):window(0,-.068,.841,6.72,2.05,'win3','alum',6)
   flatroof(0,0,11.863,2.491,8.734,.427)
def libplaza():
 zone(D+'/D5   正门、大台阶与馆前小广场')
 with part('庭院 · 林荫与地面铺装'):
  box(51.91,88.281,LIBZ-.195,62.76,58.086,.194,'pave2')
  box(49.11,63.397,LIBZ-.28,57.041,7.3,.292,'moss')
  for y in [63.71,66.11]:
   for x in seq(25.23,76.44,8):tree(x+rnd(-1.411,1.44),y,LIBZ,rnd(6.015,9.341),'camphor',.855,'图书馆')
  for x,y,w,d in [(51.676,74.992,7.541,3.398),(63.849,91.641,5.973,8.745),(44.111,90.79,9.023,3.441),(23.242,77.533,4.362,9.828),(23.87,110.517,5.739,7.474)]:
   planted(x,y,LIBZ,w,d,'moss','marble',.249)
   for k in [-1,1]:
    tree(x+w*.25*k,y+d*.19*k,LIBZ+.23,rnd(7.427,10.51),'osmanthus',1.,'图书馆')
   for k in range(6):
    bush(x+rnd(-w*.411,w*.411),y+rnd(-d*.426,d*.426),LIBZ+.21,1.615,rnd(.659,1.145),'flower'if k%4==0 else'shrub')
  for y in [74.734,83.26,106.317,114.658]:lamp_post(20.093,y,LIBZ,4.636)
  for x in seq(21.407,32.176,16):
   quad(x,96.919,LIBZ+.001,.022,18.761,'pavegrey')
  for y in seq(86.977,106.07,25):
   quad(26.475,y,LIBZ+.002,11.5,.021,'pavegrey')
  for y in [82.051,109.515]:
   for x in [24.32,26.987,29.52]:
    rim_planter(x,y,LIBZ,.93)
    bush(x,y,LIBZ+.34,1.986,1.04,'flower')
    tree(x,y,LIBZ+.36,rnd(5.6,7.31),'osmanthus',.776,'图书馆')
 with part('图书馆 · 石材大台阶与馆名'):
  with frame(21.452,96.178,LIBZ,-90):
   stair(0,0,0,15.78,4.51,2.103,14,'granite','pave2')
   box(0,5.371,-.041,15.833,1.741,2.144,'steps')
   stair(-.88,6.228,2.103,10.762,3.573,LFL-LIBZ-2.103,11,'granite','pave2')
   for s in [-1,1]:
    x=s*7.952
    ramp(x-.181,x+.181,.01,4.492,.257,2.297,.351,'slate')
    railing((x,.03),(x,4.557),.266,.88,'alum',1.043,1,'chrome',2.302)
    x=-.88+s*5.414
    ramp(x-.162,x+.162,6.23,9.81,2.257,3.941,.346,'slate')
    railing((x,6.216),(x,9.772),2.296,.881,'alum',1.06,1,'chrome',3.994)
   box(-6.971,7.746,-.027,2.94,3.447,3.927,'slate')
   box(6.741,9.576,-.027,4.184,6.881,3.927,'slate')
   box(.79,11.742,0,17.744,4.104,3.584,'tile2')
   box(.776,11.719,3.441,18.016,4.118,.286,'slate')
   box(8.236,10.718,3.484,9.183,6.53,.247,'slate')
   for x in [-7.26]:
    railing((x-1.366,6.416),(x+1.312,6.416),3.915,.982,'alum',.944,1,'chrome')
   # Projecting stone entry and recessed dark-glass doors
   box(-1.287,10.492,3.604,9.249,1.836,3.664,'slate')
   for s in [-1,1]:
    box(-1.283+s*3.801,8.612,3.632,.641,2.971,3.235,'slate')
    box(-1.28+s*3.781,7.224,3.635,.697,.398,3.256,'tgray')
   window(-1.284,9.451,3.712,6.961,3.127,'win3','darkalu',6,.201,.119)
   for xx in [-2.591,-1.238,.112]:
    for ss in [-1,1]:box(xx+ss*.109,9.231,4.641,.039,.109,.793,'chrome')
   box(-1.273,8.416,6.811,9.377,5.174,1.323,'tile2')
   box(-1.273,8.376,8.117,9.483,5.351,.212,'slate')
   box(-1.273,5.764,6.862,9.463,.318,.172,'slate')
   for zz in [7.161,7.526,7.884]:box(-1.267,5.817,zz,9.328,.041,.017,'granite')
   for xx in [-2.71,-.118]:
    soffit_light(xx,6.824,6.82,.167)
   box(8.212,11.953,.002,9.773,.648,3.583,'tile2')
   window(8.195,11.551,.217,8.248,3.053,'win3','darkalu',6,.17)
   box(8.212,10.191,3.494,9.93,6.195,.243,'slate')
   for s in [-1,1]:
    box(8.21+s*4.653,9.428,.002,.47,4.767,3.702,'tile2')
   for xx in [-6.523,-7.796]:
    indoor_plant(xx,6.918,3.944,1.21)
   box(8.318,7.083,3.321,9.943,.381,1.029,'slate')
   box(8.318,7.083,4.342,10.031,.45,.109,'steel')
   for xx in [3.79,8.794,12.631]:box(xx,7.562,0,.431,.481,3.737,'tile')
   signrow('图书馆',8.354,6.663,5.281,2.408,1.46,'textgold','kai',.16)
   for xx in [5.946,8.354,10.762]:
    box(xx,6.954,4.276,.068,.11,1.373,'brass')
   box(-6.996,6.001,2.266,2.904,.077,1.466,'black')
   txt('公  笃  诚  勇',-6.984,5.902,3.094,2.464,.441,'gold','kai',.037)
libplaza();libtower();libcurve();readingroom()
