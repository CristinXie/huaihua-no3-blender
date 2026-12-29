# SPDX-License-Identifier: GPL-3.0-or-later
"""The five lanes, apparatus, perimeter, lighting and planted borders are separate objects."""
def contour(x,y,z,r,t,m):
 # Tangent joins at the corners. The straights and circular curves share the same endpoints.
 for j,(sx,sy)in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
  ring(x*sx,y*sy,z,r,t,m,90*j,90*j+90,46)
  if sx==sy:quad(0,sy*(y+r),z,2*x,t,m)
  else:quad(sx*(x+r),0,z,t,2*y,m)
def lane_track():
 with part('誓师广场 · 灰石砖底与侧场'):
  boundary=[(-52.796,-24.046),(-33.141,-30.811),(-15.809,-30.825),(-15.751,-40.976),(7.287,-40.976),(7.287,-26.479),(58.619,-26.479),(58.619,-18.494),(54.997,-18.479),(54.997,24.39),(-51.36,24.39),(-52.09,5.417)]
  slab(boundary,-.061,.095,'stoneCourt')
  for x in seq(-34.511,48.442,16):quad(x,-.33,.0349,.019,47.601,'pavegrey')
  for y in seq(-21.556,21.684,9):quad(.031,y,.035,102.391,.021,'pavegrey')
  for x in [-32.117,-17.604,-1.477,13.576,28.922,43.774]:
   for s in [-1,1]:grate(x,s*21.102,.028,1.279,.406)
 with part('蓝色橡胶层 · 五道圆角跑道'):
  a=34.18;b=4.226;r=13.925;wd=5.492
  contour(a,b,.039,r,wd+.371,'navy')
  contour(a,b,.043,r,wd+.139,'rubberBlue')
  contour(a,b,.046,r,wd,'rubberBlue')
 with part('跑道 · 六条热熔分道线'):
  for j in range(6):
   ri=r+wd*(j/5-.5)
   contour(a,b,.051,ri,.082 if j==0 or j==5 else .054,'lineGym')
  for k in range(5):
   quad(33.791,15.86+k*1.0984,.052,.083,1.016,'lineGym')
  for x in [-34.71,1.195,35.963]:
   for s in [-1,1]:
    for j in range(6):quad(x,s*(15.405+j*1.098),.054,.031,.168,'lineGym')
 with part('西端 · 旗台与不锈钢旗杆'):
  for i in range(4):
   box(-40.302,0,.037+i*.115,4.212-.573*i,6.167-.574*i,.118,'claret')
  box(-40.301,0,.492,2.553,4.536,.068,'redrock')
  for q in [-1,1]:
   x=-38.791;y=q*1.292
   incline(x-.575,x+.558,y-.193,y+.193,.549,.117,.134,'pavered')
  flagstaff(-40.417,0,.561,12.37,2.883,211)
def hoop_assembly():
 with asset('outdoorHoop','移动篮球架 · 配重、悬臂、篮圈和编织网',.002):
  # The hoop faces local -Y. Wheels and tow loops are on the back edge.
  box(0,1.221,.045,1.036,2.267,.374,'fernMetal')
  box(0,1.221,.409,1.047,2.273,.044,'fernLight')
  box(0,1.221,.032,1.055,2.301,.066,'fernDark')
  for s in [-1,1]:
   for y in [.337,2.097]:
    rod((s*.459,y,.081),(s*.533,y,.081),.081,'rubber',12)
    rod((s*.532,y,.081),(s*.539,y,.081),.031,'steelGrey',10)
   box(s*.453,.32,.443,.079,.313,.197,'fernDark')
   beam((s*.437,.327,.607),(s*.437,.327,2.076),.086,.095,'fernMetal')
   beam((s*.436,.329,1.721),(s*.187,.327,2.237),.089,.095,'fernMetal')
   beam((s*.416,1.676,.448),(s*.192,.34,2.351),.069,.068,'fernMetal')
   beam((s*.4,2.233,.448),(s*.194,.409,2.456),.052,.061,'fernMetal')
   beam((s*.396,1.355,.784),(s*.396,1.963,.777),.047,.045,'fernMetal')
   beam((s*.271,.281,2.324),(s*.271,-.633,3.074),.078,.078,'fernLight')
   beam((s*.271,.252,2.205),(s*.271,-.683,2.935),.071,.075,'fernMetal')
   beam((s*.271,-.66,2.931),(s*.271,-1.171,2.931),.074,.078,'fernLight')
   beam((s*.271,-.639,3.096),(s*.271,-1.171,3.096),.074,.077,'fernMetal')
   for u in [0,.406,.813]:
    beam((s*.27,.186-.891*u,2.278+.701*u),(s*.27,.025-.891*u,2.522+.701*u),.023,.028,'fernLight')
   beam((s*.277,-.589,3.01),(s*.768,-1.151,3.179),.051,.049,'fernMetal')
   beam((s*.263,-.652,3.017),(s*.764,-1.147,3.897),.029,.03,'fernLight')
   box(.415*s,.314,1.398,.106,.113,.219,'fernLight')
   box(s*.318,2.315,.424,.054,.214,.054,'steelGrey')
  box(0,.329,.453,.381,.377,1.924,'fernMetal')
  box(0,.313,2.311,.582,.391,.103,'fernDark')
  for z in [.689,1.011]:
   box(0,.318,z,.953,.133,.076,'fernLight')
   box(0,1.584-(z-.689)*.891,z,.761,.042,.043,'fernDark')
   for e in [-1,1]:beam((e*.358,1.584-(z-.689)*.891,z),(e*.4,1.981-(z-.689)*.891,z),.043,.037,'fernDark')
  # Real transparent backboard with protective edge, separate red loop and return plate
  face([(-.892,-1.196,2.902),(.892,-1.196,2.902),(.892,-1.196,3.936),(-.892,-1.196,3.936)],'netGlass')
  plate(0,-1.195,2.875,1.835,1.094,.034,.062,'silverTrim')
  for sx in [-.892,.892]:box(sx,-1.194,2.872,.049,.088,.254,'fernLight')
  box(0,-1.198,2.845,1.856,.098,.077,'fernMetal')
  plate(0,-1.222,3.025,.596,.468,.035,.014,'lineGym')
  box(0,-1.257,2.986,.181,.088,.141,'basketRim')
  box(0,-1.314,3.022,.176,.203,.042,'basketRim')
  for s in [-1,1]:
   rod((s*.052,-1.276,2.997),(s*.196,-1.533,3.035),.012,'basketRim',7)
   for x in [s*.698,s*.176]:rod((x,-1.18,2.927),(x,-1.246,2.927),.018,'steel',7)
  ring(0,-1.583,3.033,.232,.024,'basketRim',0,360,56,.024)
  for i in range(12):
   phi=tau*i/12
   for s in [-1,1]:
    pts=[(r*cos(phi+s*d),-1.583+r*sin(phi+s*d),z)for r,z,d in [(.229,3.03,0),(.197,2.933,.261),(.163,2.829,.524),(.136,2.748,.785),(.137,2.639,1.047)]]
    polyline(pts[:3],.0052,'vanilla',5);polyline(pts[2:],.0052,'ropePink',5)
   rod((.232*cos(phi),-1.583+.232*sin(phi),3.037),(.232*cos(phi),-1.583+.232*sin(phi),3.009),.008,'basketRim',6)
  ring(0,-1.583,2.628,.136,.008,'ropePink',0,360,36,.012)
 with asset('outdoorFloor','彩色拼装球场 · 界线、三秒区和罚球弧'):
  basketball_court(0,0,0,field=None,key='serviceOrange',accent='lineGym')
def two_courts():
 with part('双篮球场 · 粉红外圈和绿色地胶'):
  box(20.146,0,.036,32.937,29.822,.019,'serviceRed')
  for e in [-1,1]:
   y=e*7.417
   quad(20.146,y,.057,28.003,13.914,'serviceGreen')
   inst('outdoorFloor',20.146,y,.06,0,(1,.9276,1),'外场线 · '+('北场' if e==1 else'南场'))
   for b in [-1,1]:
    inst('outdoorHoop',20.146+b*14.,y,.061,90 if b<0 else -90,1,'配重篮球架 · '+('北' if e==1 else'南')+('西'if b<0 else'东'))
def weight_stand(x,y,z,direction,model=0):
 amt=1.55 if not model else 2.114
 mat='netPurple' if model else'netYellow'
 with frame(x,y,z,direction):
  box(0,.231,.031,.374,.572,.106 if not model else .149,mat)
  box(0,.449,.076,.378,.565,.067 if not model else .172,mat)
  box(0,.0,.033,.68 if not model else .493,.05,.037,mat)
  cyl(0,0,.042,.021 if not model else .028,amt,mat,9)
  if model:beam((0,.515,.153),(0,0,.93),.031,.036,mat)
  for i in [-1,1]:
   rod((i*.179,.532,.049),(i*.213,.532,.049),.049,'rubber',10)
   rod((i*.209,.532,.049),(i*.219,.532,.049),.018,'dust',8)
  cyl(0,0,.068,.034,.239,mat,8)
  cyl(0,0,amt,.024,.066,'oldWhite',9)
  for k in [.041,.626]:
   box(.046,0,amt-k,.075,.017,.026,'silverTrim')
def halfcourt(x,y,model=False):
 with frame(x,y,.037):
  w=6.11 if not model else 7.914
  l=13.408 if not model else 15.476
  rectline(0,0,.0016,l,w,.039,'lineGym'if not model else 'tile2')
  for s in [-1,1]:
   weight_stand(0,s*w*.5,.006,0 if s==1 else 180,int(model))
   if not model:
    quad(0,s*(w/2-.443),.003,l,.034,'lineGym')
    for xx in [1.981,l/2-.735]:quad(xx*s,0,.002,.036,w,'lineGym')
    quad(s*(l*.25+.989),0,.003,l*.5-1.975,.034,'lineGym')
   else:
    for xx in [2.917*s,0]:quad(xx,0,.002,.037,w,'tile2')
  if model:
   height=2.132
   def top(t):return height-.201*(4*t-4*t*t)+.034*sin(t*5*pi)
   def point(t,dh):return (.077*sin(t*5),w*(t-.5),top(t)-dh)
   for v in range(10):
    polyline([point(t,v*.085)for t in seq(0,1,40)],.0023,'steelGrey',4)
   for t in seq(0,1,82):rod(point(t,0.),point(t,.771),.0022,'steelGrey',4)
   for k in range(39):
    t=k/39;t1=(k+1)/39
    face([point(t,0.),point(t1,0.),point(t1,.051),point(t,.051)],'lineGym')
   polyline([point(t,.018)for t in seq(0,1,46)],.012,'oldWhite',5)
def games():
 zone(district(2)+'/01   直道与弯道')
 with eframe():lane_track()
 zone(district(2)+'/02   双篮球场')
 hoop_assembly()
 with eframe():two_courts()
 zone(district(2)+'/03   羽毛球和排球')
 with eframe():
  with part('定慧楼端墙前 · 羽毛球双场与黄漆配重杆'):
   for y in [-26.489,-34.154]:halfcourt(-3.545,y)
   halfcourt(-20.455,-25.354)
  with part('排球场 · 场线、深蓝配重架与网带'):
   for x,y in [(-5.17,-4.94),(-5.17,6.004),(-23.145,-4.94),(-23.145,6.004)]:halfcourt(x,y,True)
games()
if (U/'grounds.py').exists():rev('grounds')
