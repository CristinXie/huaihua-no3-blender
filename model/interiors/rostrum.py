# SPDX-License-Identifier: GPL-3.0-or-later
"""Original 3D lettering, slides, pottery and stage furniture. No photos or
portraits are embedded. Historic event text identifies the public source."""
sitegroup('05  讲台、黑板与显示屏')
run(EXT/'crest.py')
def display(o,page):
 o['学术厅画面']=page
 for a in ['hide_viewport','hide_render']:
  expr='(p>0.5 and frame==114) or x<0.5 or x>=1.5'if page==1 else'(p<=0.5 or frame!=114) and x<1.5'
  native(o,a,expr,p='demo',x='screen')
def slides():
 with part('舞台 · 2023 年地史组分赛场题页')as theTitle:
  box(0,8.358,1.193,6.39,.029,3.184,'frPinklit')
  # A pair of smooth, asymmetric red ribbons on the entry slide.
  for k,m in enumerate(('frGold','frRed')):
   extrudeXZ([(-3.185,1.206),(3.185,1.206)]+[(x,1.424+.143*sin(.702*x+1.6*k)*cos(x*.43)-.056*k)for x in seq(3.185,-3.185,74)],8.333-.011*k,.008,m)
  extrudeXZ([(-3.188,4.366),(-1.213,4.366),(-1.456,4.283),(-1.941,4.167),(-2.627,4.127),(-3.188,3.938)],8.337,.009,'frRed')
  for x in (-2.539,-2.07,-1.836):
   star(x,8.318,4.254,.049,'frGold',17)
  frontispiece()
  ink('怀化市第三中学讲题比赛',0,8.311,3.329,4.853,.394,'frSlate','bold')
  ink('地理历史组分赛场',0,8.312,2.593,3.118,.307,'frSlate','bold')
  box(.0,8.329,2.207,1.108,.005,.012,'frRed')
  ink('2023 年 11 月 29 日',0,8.311,1.91,2.055,.174,'frSlate','bold')
 display(theTitle.o,1)
 with part('舞台 · 地形课堂课件底色')as slide:
  box(0,8.359,1.193,6.39,.03,3.184,'frSea')
  box(0,8.341,1.217,5.252,.021,3.14,'frGraph')
  for x in [-2.913,2.913]:
   for k,ch in enumerate('山水怀化'if x<0 else '地形判读'):ink(ch,x,8.316,3.337-k*.368,.166,.211,'frGold','kai')
 display(slide.o,2)
 src=unique('210 · 地理投影 · AB')
 mesh=src.data
 o=link(unlinked(mesh,'舞台 · 地形剖面与课堂同源图示'))
 o.location=locH(0,8.283,2.787);o.rotation_euler.z=radians(90);o.scale=(2.074,2.074,2.074)
 display(o,2)
def screenboard():
 with frame(-3.077,5.276,.571,13.32):
  with part('舞台 · 移动粉笔板、脚轮与托槽')as stand:
   for x in [-.839,.839]:
    box(x,.0,.069,.046,.541,.071,'titanium')
    box(x,.004,.128,.039,.054,1.624,'alum')
    for z in [.439,.727]:box(x,0,z,.057,.079,.048,'darkalu')
    for y in [-.224,.224]:
     rod((x-.018,y,.035),(x+.018,y,.035),.035,'black',13)
     rod((x-.022,y,.035),(x+.022,y,.035),.011,'titanium',11)
     box(x,y,.035,.02,.027,.055,'steel')
   box(0,.003,.602,1.662,.031,.026,'steel')
   box(0,-.046,.731,2.007,.071,1.29,'alum')
   box(0,-.093,.768,1.943,.03,1.219,'blackboard')
   box(0,-.12,.734,1.547,.129,.021,'titanium')
   for x in [-.273,-.067,.031,.274,.365]:rod((x,-.169,.768),(x+.078,-.169,.768),.009,pick(['chalk','ivory']),8)
   ink('地 形 剖 面',-.405,-.112,1.806,.74,.15,'chalk','kai')
   ink('西',-.778,-.112,1.018,.102,.112,'chalk','kai')
   ink('东',.751,-.112,1.018,.102,.112,'chalk','kai')
   ink('A — B',.457,-.112,1.812,.38,.117,'ivory','song')
   with np.load(ROOT/'geography/data/terrain.npz')as el:
    hs=el['elev'];sample=hs[len(hs)//2]
   polyline([(-.793+1.585*i/(len(sample)-1),-.113,1.145+.524*(float(h)-200.)/400.)for i,h in enumerate(sample)],.0062,'chalk',5)
   box(.0,-.112,1.116,1.693,.006,.009,'ivory')
   box(-.798,-.112,1.123,.009,.006,.566,'ivory')
  stand.o['报告厅黑板']=True
  for val in ['hide_render','hide_viewport']:native(stand.o,val,'(p>0.5 and frame==110) or x<0.5',p='demo',x='board')
def lectern():
 with asset('rosette','讲台 · 立体校徽'):
  emblem(0,0,.0,.99,1)
 with frame(3.231,5.084,.572,-7.5):
  with part('舞台 · 木讲台和麦克风',.0036):
   box(0,0,.0,.848,.619,.058,'frPorch')
   box(0,0,.057,.821,.591,.064,'frOak')
   box(0,0,.117,.797,.568,.012,'brass')
   box(0,0,.127,.746,.501,.948,'frRose')
   box(0,-.261,.156,.626,.027,.896,'frOak')
   for x in [-.358,.358]:box(x,-.267,.133,.041,.028,.931,'frOil')
   box(0,0,1.023,.937,.683,.064,'frOil')
   box(0,-.324,1.045,.928,.069,.239,'frOak')
   box(0,-.363,1.236,.942,.021,.014,'brass')
   box(0,-.362,1.048,.938,.012,.011,'brass')
   txt('怀化市第三中学',.0,-.371,1.152,.771,.113,'paper','kai',.011,res=3)
   for x in [-.351,.351]:
    y=-.128
    cyl(x,y,1.092,.057,.038,'black',17,.045)
    tubepts([(x,y,1.117),(x,y-.022,1.242),(x-.014,y-.009,1.296),(x*.856,.006,1.38),(x*.77,.119,1.426)],.008,'iron',8)
    rod((x*.77,.119,1.426),(x*.73,.204,1.442),.017,'black',9)
    rod((x*.74,.154,1.432),(x*.735,.193,1.441),.0174,'mathrust',10)
   pages(.0,.078,1.089,180,.157,.227)
   box(.268,.112,1.091,.13,.089,.019,'black')
   for x in [.232,.263,.294]:cyl(x,.117,1.111,.01,.01,'petal'if x>.28 else'chrome',9)
  inst('rosette',0,-.282,.584,scale=(.162,.135,.162))
  # Discreet lectern light.
  frlight('讲台',(0.,-.868,2.614),(0.,-.277,.686),16.32,1.031,.282,'FFF5EE','stage')
run(EXT/'adorn.py')
pigment('frInkDeep','青花 · 钴蓝','1B2150',.295)
pigment('frPearl','青花 · 半白釉','D7E8F2',.24)
pigment('frCobalt','青花 · 分水','4860A8',.26)
pigment('frKnot','丝带 · 朱砂','BE1423',.365)
pigment('frSilk','丝带 · 丹红','DB2832',.41)
def pots():
 # Wheel-thrown flared vessels with cobalt lotus decoration. Build a shared
 # ring surface in metres. The mouth has an inner recess and a glazed rim.
 profile=[(0,.192),(.021,.198),(.046,.189),(.068,.153),(.147,.159),(.278,.193),(.441,.235),(.547,.263),(.676,.277),(.781,.271),(.908,.228),(.982,.168),(1.047,.122),(1.132,.102),(1.279,.106),(1.368,.126),(1.458,.166),(1.496,.205),(1.509,.213),(1.521,.199)]
 def radius(z):
  if z<=0:return .192
  for (a,r),(b,t)in zip(profile,profile[1:]):
   if z<=b:return r+(t-r)*(z-a)/(b-a)
  return .199
 def pos(th,z,bias=.0016):
  r=radius(z)+bias
  return (r*sin(th),-r*cos(th),z)
 def band(z0,h):
  swept([[pos(t,z)for t in seq(0,tau,57)[:-1]]for z in [z0,z0+h]],'frInk',False)
 def leaf(t,z,b,h,delta=0.):
  # A pointed leaf following the curved glaze.
  v=[];f=[]
  for i,u in enumerate(seq(-1,1,10)):
   halfw=b*(.039+.961*max(0.,1.-u*u)**.694)
   for k in [-1,0,1]:v.append(pos(t+delta*u+halfw*k,z+u*h,.0035+.0006*(1-k*k)))
   if i:
    for j in (0,1):
     n=3*(i-1)+j;f.append((n,n+1,n+4,n+3))
  geom(v,f,'frInk',True)
 with asset('porcelainhall','青花瓷 · 缠枝莲纹梅瓶'):
  swept([[(r*sin(t),-r*cos(t),z)for t in seq(0,tau,49)[:-1]]for z,r in profile+[(1.518,.191),(1.486,.179),(1.444,.137),(1.37,.107),(1.203,.082)]],'frPorcelain')
  cyl(.0,.0,1.197,.083,.007,'frInk',39)
  for z,h in [(.018,.019),(.057,.013),(.176,.014),(.197,.009),(.371,.008),(.403,.027),(.932,.019),(.966,.007),(1.059,.021),(1.245,.009),(1.271,.017),(1.485,.011),(1.507,.009)]:band(z,h)
  for j in range(12):
   t=j*tau/12.
   leaf(t,.295,.147,.075,.045);leaf(t,1.392,.126,.076,-.091)
   if j%2:continue
   for i in range(-2,3):
    leaf(t+i*.137,.646-.021*abs(i),.074,.104-.014*abs(i),.083*i)
   for k in [-1,1]:leaf(t+k*.23,.51,.106,.051,k*.151)
   leaf(t,.862,.123,.051,.05)
  for z,cycles,amp in [(.793,6,.050),(.804,6,.05),(.14,12,.022),(1.161,8,.049)]:
   tubepts([pos(t,z+amp*sin(t*cycles),.005)for t in seq(0,tau,193)[:-1]],.0082,'frInk',6,True)
  bluework(pos);knot(pos)
 for sgn in [-1,1]:
  x=4.279*sgn
  with frame(x,8.062,.571):
   with part('舞台 · 青花座托',.004):
    cyl(0.,.0,.0,.296,.041,'frOak',20)
    cyl(.0,.0,.039,.241,.063,'frRose',20,.258)
    cyl(.0,.0,.1,.27,.032,'frOak',20)
   inst('porcelainhall',.0,.0,.132,8*sgn,1.24)
with auditorium():
 slides();screenboard();lectern();pots();tables()
