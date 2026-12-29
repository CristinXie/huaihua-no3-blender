# SPDX-License-Identifier: GPL-3.0-or-later
# Small-scale finishes at the two demonstration classrooms, their gallery and the two stair cores.
def running_figure(x,y,z,s=.12):
 # ISO-style pictogram cut from the sign surface
 with frame(x,y,z):
  m='safewhite'
  rod((.187*s,0,.356*s),(.187*s,-.004,.356*s),s*.092,m,13)
  for a,b,w in [((.119,.198),(-.011,-.08),.128),((-.02,-.065),(.14,-.212),.091),((.14,-.212),(.171,-.421),.088),((-.016,-.071),(-.186,-.329),.095),((-.186,-.329),(-.417,-.321),.082),((.121,.19),(.251,.045),.079),((.251,.045),(.434,.086),.073),((.127,.19),(-.159,.168),.073),((-.159,.168),(-.238,.017),.074)]:
   beam((a[0]*s,-.002,a[1]*s),(b[0]*s,-.002,b[1]*s),s*w,.004,m)
  for xx in [-.454,.378]:box(xx*s,0,-.47*s,.056*s,.004,.938*s,m)
  box(-.044*s,0,.448*s,.887*s,.004,.052*s,m)
def sign_exit(x,y,z,angle):
 with frame(x,y,z,angle):
  box(0,0,-.113,.632,.062,.236,'softsilver')
  box(0,-.034,-.096,.602,.009,.198,'emergency')
  for dx in [-.283,.282]:box(dx,-.041,-.076,.004,.004,.152,'safewhite')
  for z1 in [-.078,.077]:box(-.001,-.041,z1,.567,.004,.004,'safewhite')
  running_figure(-.176,-.047,.001,.136)
  ink('安全出口',.085,-.045,.027,.31,.067,'safewhite')
  ink('E X I T',.081,-.045,-.043,.137,.032,'safewhite')
  for q in [-.153,.153]:
   rod((q,0,.119),(q,0,.292),.006,'chrome',8)
   box(q,0,.274,.073,.071,.018,'alum')
def wall_light(x,y,z,angle):
 with frame(x,y,z,angle):
  box(0,.012,-.062,.381,.085,.16,'cream')
  box(0,-.034,-.049,.356,.015,.137,'milk')
  for i in range(9):box(.037+.01*i,-.045,-.016,.003,.009,.054,'grout')
  for i,c in enumerate(['red','emergency','yellow']):rod((-.101+i*.031,-.036,.021),(-.101+i*.031,-.047,.021),.009,c,10)
  for s in [-1,1]:
   rod((s*.122,.0,.089),(s*.157,-.031,.158),.013,'steel',10)
   rod((s*.157,-.031,.158),(s*.181,-.091,.132),.056,'milk',16,.069)
   rod((s*.181,-.091,.132),(s*.184,-.098,.129),.06,'lamp',16)
   rod((s*.184,-.098,.129),(s*.185,-.101,.128),.031,'porcelain',16)
def inspection_notice(x,y,z):
 # printed public notice replaces placeholder strips on a blue frame
 with frame(x,y,z):
  box(0,0,-.272,.364,.014,.549,'chalk')
  box(0,-.009,.154,.324,.009,.085,'sky')
  ink('班级公示栏',0,-.014,.197,.249,.043,'paper','bold')
  for j,s in enumerate(['文明守纪    勤学善思','上课前备好学习用品','值日生做好课间整理','养成良好的阅读习惯','离开教室前关闭电源']):
   zz=.096-.0637*j
   ink(s,.002,-.0095,zz,.291 if j>0 else .276,.0284,'deepred' if j==0 else 'darkalu','song')
   box(0,-.0082,zz-.026,.301,.0013,.0014,'notegrid')
  for s in [-1,1]:
   for h0 in [-.248,.254]:pin(s*.156,-.009,h0,'sky')
  ink('怀化市第三中学',.052,-.009,-.222,.187,.019,'mathcyan')
def porch_trims():
 zone(colA(2,'外廊设施与班牌'))
 with part('廊上设备 · 釉砖缝、压边、合页与防撞条'):
  for q in [-4,-3,-2,-1,1,2,3,4]:
   x=AX+bay(q)
   with frame(x,CW,AZ):
    for a,b in [(-4.49,-4.161),(-3.064,3.064),(4.161,4.49)]:
     wd=b-a
     for off in [-1,1]:
      for h in [.159,.328,.511,.692,.869]:
       box((a+b)/2,off*.1248,h,wd,.0023,.0031,'grout')
      for xx in seq(a+.054,b-.054,round(wd/.307)+1):
       box(xx,off*.1248,.116,.0036,.0026,.762,'grout')
     box((a+b)/2,-.123,.875,wd,.044,.038,'skirting')
    for xx in [-1.43,1.43]:
     for u in [-.518,.353]:
      rod((xx+u,-.075,.974),(xx+u,-.129,.974),.0046,'titanium',7)
     for dx in [-.659,.659]:
      box(xx+dx,-.063,1.479,.026,.034,.185,'alum')
      box(xx+dx,-.084,1.499,.017,.015,.142,'steel')
    # Conduit, saddles on the front beam, pull-boxes and drip edges.
    for xx in seq(-4.016,4.008,7):
     box(xx,-.206,3.062,.035,.099,.19,'alum')
     for z1 in [3.081,3.237]:
      rod((xx,-.249,z1),(xx,-.266,z1),.005,'steel',8)
    box(-.337,-.204,3.019,.246,.124,.241,'linen')
    box(-.337,-.268,3.036,.201,.012,.21,'milk')
    rod((-.351,-.225,3.031),(-.351,-.225,2.941),.013,'alum',8)
    box(-.381,-.231,2.887,.124,.056,.091,'cream')
    for k in range(3):box(-.417+k*.032,-.26,2.912,.014,.011,.029,'titanium')
    # Glazed tile return on corridor side of the balustrade
    for z1 in [.155,.314,.465,.617,.772,.93]:
     box(0,FW-CW+.141,z1,8.361,.0025,.0037,'grout')
    for xx in seq(-4.137,4.137,28):
     box(xx,FW-CW+.142,.147,.004,.0033,.903,'grout')
    for xx in seq(-3.77,3.77,10):
     box(xx,FW-CW+.012,1.1397,.0032,.364,.0013,'grout')
    if q in (-4,-3,-2):inspection_notice(2.84,-.182,1.591)
    # Slim plug strip behind the front door and label above the transom.
    if q in (-4,-3,-2):
     for dx in [3.612,-3.612]:
      box(dx,.118,2.735,.457,.021,.16,'navy')
      txt(str(200-q),dx,.133,2.809,.252,.086,'paper','bold',.006,deg=180,res=2)
     for xx in [2.94,-2.94]:
      box(xx,.127,1.241,.157,.029,.094,'milk')
      for dx in [-.044,0,.044]:
       box(xx+dx,.146,1.267,.034,.013,.054,'porcelain')
       box(xx+dx,.154,1.309,.013,.004,.006,'green')
     for xx in [-3.971,3.988]:
      box(xx,.127,2.752,.092,.034,.086,'milk')
    if q in [-4,-2,4,2]:
     for side in [-1,1]:
      cyl(-2.85+side*.138,-.208,.012,.029,.061,'steel',10)
     for zz in [.286,.617]:
      box(-3.035,-.366,zz,.037,.024,.073,'alum')
     rod((-2.697,-.366,.478),(-2.697,-.384,.478),.022,'steel',9)
     box(-2.85,-.372,.454,.262,.009,.017,'chalk')
     ink('119',-2.85,-.377,.349,.144,.067,'paper')
 with part('廊上设备 · 双面应急灯、雨水斗、铃与配线'):
  for side in [-1,1]:
   xcore=AX+side*CORE
   sign_exit(xcore,CW-.222,AZ+2.997,0)
   wall_light(xcore+.817,CW-.184,AZ+3.065,0)
   for f in (3,4,5,6):
    zz=fz(f)
    with part('廊上设备 · 疏散照明',col=colA(f,'外廊设施与班牌')):
     sign_exit(xcore,CW-.222,zz+2.997,0)
   for k in [1,3,4]:
    xx=AX+bay(k*side)+side*4.528
    if k!=4:
     for h in [.36,1.541,2.661]:
      cyl(xx,FW+.337,AZ+h,.068,.072,'alum',12)
      box(xx,FW+.287,AZ+h+.023,.147,.149,.026,'frost')
     cyl(xx,FW+.337,AZ,.054,LEVEL-.376,'milk',12)
     cyl(xx,FW+.337,AZ+2.941,.059,.23,'milk',15,.099)
     box(xx,FW+.337,AZ+3.156,.195,.197,.134,'porcelain')
     box(xx,FW+.337,AZ+.014,.253,.243,.025,'slate')
     for r in range(8):box(xx-.091+r*.026,FW+.337,AZ+.039,.014,.211,.007,'steel')
    if k==3:
     xbell=xx-side*.727
     box(xbell,CW-.137,AZ+2.741,.377,.093,.334,'steel')
     rod((xbell,CW-.187,AZ+2.911),(xbell,CW-.25,AZ+2.911),.144,'red',32,.119)
     rod((xbell,CW-.248,AZ+2.911),(xbell,CW-.298,AZ+2.911),.12,'deepred',32,.081)
     rod((xbell,CW-.298,AZ+2.911),(xbell,CW-.308,AZ+2.911),.016,'chrome',12)
     rod((xbell-.153,CW-.209,AZ+2.942),(xbell-.15,CW-.228,AZ+3.089),.009,'titanium')
     orb(xbell-.145,CW-.209,AZ+2.937,.021,.021,.024,'darkalu')
 # A table along the gallery inspired by the public photograph of students studying outdoors.
 with frame(AX+bay(-3)-.41,153.861,AZ+.006,-89.522):
  inst('desk0',0,0,0,name='外廊 · 课桌')
  inst('chair0',-.014,-.493,0,5.747,name='外廊 · 学生椅')
  inst('notes0',0,0,0,name='外廊 · 翻开的数学笔记')
 with part('外廊 · 窗沿绿植'):
  for q in [-4,-3]:
   x=AX+bay(q)
   for xx,scal,cl in [(x+1.594,.341,'terra'),(x+1.85,.458,'porcelain')]:
    # The outer sill is extended a little beneath the potted plants.
    box(xx,CW-.223,AZ+.924,.239,.241,.042,'marble')
    indoor_plant(xx,CW-.239,AZ+.966,scal,cl,23)
 for q in [-4,-3]:
  x=AX+bay(q)
  area_light('外廊 · 顶部回光',(x,152.878,AZ+2.927),(x,154.885,AZ+1.21),32,3.88,.451,'FFF7E9',M+'/主楼')
oldscape=RNG.getstate()
porch_trims()
RNG.setstate(oldscape)
def stair_joints(x,z,h,cut=False):
 # Hardware expressed in millimetres. Posts meet each flight and the turn at the landing.
 with frame(x,155.64,z):
  a=h*.5
  for s in [-1,1]:
   for i in range(8):
    t=i/7.
    zz=(a-.08)*t+.095 if s<0 else h+.005-(a-.09)*t
    yy=5.03*t
    box(s*.087,yy,zz-.076,.067,.07,.181,'darkalu')
    box(s*.087,yy,zz+.811,.077,.081,.059,'bronzeCap')
    box(s*.087,yy,zz+.696,.071,.076,.018,'titanium')
    if i in [0,7]:
     orb(s*.087,yy,zz+.92,.039,.039,.039,'board')
     rod((s*.087,yy-.041,zz+.719),(s*.087,yy-.028,zz+.719),.012,'chrome',11)
   if cut and s>0:continue
   xx=1.464*s
   high=.96 if s<0 else h+.90
   # radiused rail returns terminate at the tile face
   for yy,zz,t in [(0,high,-1),((6.12 if cut else 6.318),a+.93,1)]:
    tubepts([(xx,yy,zz)]+[(xx+.086*s*(1-cos(t0)),yy+t*.093*sin(t0),zz)for t0 in seq(.043,pi/2,11)]+[(xx+.119*s,yy+t*.093,zz)],.034,'chrome',12)
    rod((xx+s*.074,yy+.093*t,zz),(xx+s*.116,yy+.093*t,zz),.053,'softsilver',16)
   for yy in ([.041,1.681,3.334,5.032,5.997]if cut else[5.978]):
    zz=high+(a+.93-high)*min(1,yy/5.03)
    rod((xx,yy,zz-.085),(xx,yy,zz),.017,'chrome',8)
    rod((xx,yy,zz-.083),(xx+s*.126,yy,zz-.083),.017,'chrome',9)
    rod((xx+s*.077,yy,zz-.083),(xx+s*.126,yy,zz-.083),.047,'chrome',12)
   if cut:continue
   # Stone tile dados are parallel to both stair flights.
   xw=s*1.525
   start=0 if s<0 else h
   lo=.127;hi=1.117
   ramp(xw-.011,xw+.011,0,5.033,start+hi,a+hi,hi-lo,'skirting')
   ramp(xw-.024,xw+.024,0,5.033,start+hi+.042,a+hi+.042,.048,'marble')
   ramp(xw-.015,xw+.015,.002,5.032,start+hi-.034,a+hi-.034,.016,'grout')
   for t in [.404,.751]:
    ramp(xw-.012,xw+.012,.0,5.033,start+t,a+t,.0039,'grout')
   for y in seq(.163,4.892,13):
    z1=start+(a-start)*y/5.03
    box(xw,y,z1+.206,.024,.004,.904,'grout')
   box(xw,6.124,a+.047,.022,2.184,1.07,'skirting')
   box(xw,6.124,a+1.108,.048,2.189,.05,'marble')
   for t in [.403,.751,1.08]:
    box(xw,6.124,a+t,.026,2.186,.0038,'grout')
   for yy in seq(5.085,7.072,6):
    box(xw,yy,a+.097,.026,.004,1.016,'grout')
  # landing stonework and the two tactile warning strips
  for y1 in [5.062,5.641,6.21,6.772]:
   quad(0,y1,a+.0014,3.041,.0047,'pavegrey')
  for x1 in seq(-1.19,1.19,5):
   quad(x1,6.082,a+.0012,.0048,2.086,'pavegrey')
  for yy in [5.204,5.249]:box(0,yy,a+.001,2.913,.025,.003,'pavegrey')
  for x1 in seq(-1.187,1.187,5):quad(x1,-.618,.0054,.005,1.223,'pavegrey')
  if cut:return
  tubepts([(.087*cos(t),-.111*sin(t),.97-.045*cos(t))for t in seq(pi,0,17)],.038,'board',11)
  for y in [-.601,-1.167]:quad(0,y,.0051,3.031,.005,'pavegrey')
  # rounded dark join at the middle rail
  for xx in [-.087,.087]:
   for yy in [.006,5.022]:
    rise=(.095+(a-.08)*yy/5.03) if xx<0 else (h+.005-(a-.09)*yy/5.03)
    rod((xx,yy,rise+.78),(xx,yy,rise+.873),.049,'darkalu',10)
  for xx in [-1.142,1.142]:
   for off in range(2):quad(xx,-.816+.084*off,.0062,.593,.0122,'pavegrey')
def stair_details():
 state0=RNG.getstate()
 for side in [-1,1]:
  x=AX+side*CORE
  for f in (2,3,4,5):
   z=fz(f);h=LEVEL
   zone(colA(f,'楼梯与平台'))
   with part(('西' if side<0 else '东')+'梯间细部 · 扶手弯头、墙裙和防滑石材'):
    stair_joints(x,z,h)
    with frame(x,155.64,z):
     for y,zh in [(5.745,3.467)]:
      with frame(-1.526,y,zh,90):
       box(0,0,-.308,.75,.079,.605,'navy')
       box(0,-.044,-.283,.706,.027,.555,'teal')
       box(0,-.062,-.231,.631,.007,.008,'chalk')
       txt(str(f)+'  —  '+str(f+1),0,-.067,.085,.49,.147,'safewhite','bold',.008,res=2)
       ink('教学楼   西梯' if side<0 else '教学楼   东梯',0,-.066,-.11,.452,.075,'chalk')
     with frame(1.524,5.766,3.678,-90):
      box(0,0,-.446,.799,.063,.873,'wood')
      box(0,-.042,-.412,.727,.035,.814,'paper')
      txt('慎  思',-.001,-.068,.198,.52,.192,'deepred','kai',.013,res=3)
      box(.0,-.069,.015,.548,.008,.009,'brass')
      ink('知之为知之',0,-.071,-.101,.449,.064,'board','song')
      ink('不知为不知',0,-.071,-.211,.45,.063,'board','song')
     # Rose on the landing light and a small battery-backed fixture
     wall_light(1.52,-.493,2.678,-90)
     box(0,6.684,h*1.5-.30,1.308,.404,.036,'frost')
     for u in [-.597,.597]:box(u,6.684,h*1.5-.363,.051,.324,.088,'milk')
     with frame(-1.532,-.602,1.502,90):
      box(0,0,-.084,.135,.037,.164,'softsilver')
      box(0,-.023,-.066,.114,.014,.133,'porcelain')
      box(0,-.032,-.04,.066,.009,.049,'milk')
      box(0,-.038,.041,.053,.01,.0048,'emergency')
   if f in (2,3):
    area_light('西梯 · 平台顶灯' if side<0 else '东梯 · 平台顶灯',(x,162.184,z+5.16),(x,160.847,z+2.03),32.,1.04,.266,'F4FBFF',M+'/主楼')
 RNG.setstate(state0)
stair_details()
