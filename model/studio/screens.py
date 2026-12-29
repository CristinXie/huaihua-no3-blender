# SPDX-License-Identifier: GPL-3.0-or-later
# The two halves move parallel to the writing surface on a separate forward track.
# The display is behind them, plus two stationary chalk boards at the sides.
def atboard(room):
 def erase(p,m,face):
  x,y,z=roomlocal(room,p)
  if room==204:return y>4.035 and abs(x)<2.684 and .754<z<2.601
  return abs(x)<2.669 and 3.961<y<4.346 and .978<z<2.644
 original=pickobj('204 · 讲台与推拉黑板' if room==204 else '202 · 推拉式双翼')
 delete_faces(original,erase)
 original.name='204 · 讲台、实物笔记与麦克风' if room==204 else '202 · 前墙、灯带与扬声器'
def mathscreen():
 with part('204 · 课件  /  函数图象的平移')as p:
  def label(tx,x,z,w,h,col='mediahead',font='bold'):
   ink(tx,x,4.1245,z,w,h,col,font)
  def line2(x,z,xx,zz,r=.003,ma='mediahead',y=4.1335):
   rod((x,y,z),(xx,y,zz),r,ma,7)
  box(0,4.142,2.339,2.257,.008,.149,'mediahead')
  label('三角函数的图象',-.704,2.415,.591,.087,'media')
  label('数学    /    必修',.814,2.411,.387,.052,'medialine')
  x0=-.0675;z0=1.885;dx=.438;dy=.272
  for h in range(-2,3):
   zz=z0+dy*.5*h
   line2(-1.014,zz,.987,zz,.00178,'medialine',4.139)
  for j in range(-4,5):
   xx=x0+dx*.5*j
   line2(xx,1.548,xx,2.225,.00178,'medialine',4.139)
  for a in [(-1.028,z0,1.017,z0),(x0,1.515,x0,2.233),(1.017,z0,.99,z0+.013),(1.017,z0,.99,z0-.013),(x0,2.233,x0-.014,2.204),(x0,2.233,x0+.014,2.204)]:line2(*a,.00315)
  label('x',1.055,1.866,.035,.038)
  label('y',-.108,2.235,.035,.038)
  for i,t in enumerate(['−2π','−π','O','π','2π']):
   x=x0+(i-2)*dx
   label(t,x+(.005 if i!=2 else -.038),z0-.045,.034*len(t),.038)
  label('1',x0-.048,z0+dy+.021,.023,.04)
  label('−1',x0-.069,z0-dy-.032,.063,.041)
  for j,c in enumerate(['mediasky','mediaorange']):
   pnts=[(x0+dx*u,4.117-.011*j,z0+dy*sin((u+.5*j)*pi))for u in seq(-2.09,2.19,113)]
   polyline(pnts,.00743,c,7)
   x=-.978+.785*j
   line2(x,1.371,x+.111,1.371,.0094,c)
   label(('y = sin x','y = cos x')[j],x+.357,1.375,.382,.067,c)
  label('向左平移  π / 2',.736,1.413,.533,.069)
 mark(p.o,204,'显示屏课件')
def framebox(room,pw):
 x=(pw+.009)*2
 with part(str(room)+' · 一体机、边框、笔槽与两道滑轨',.0013)as p:
  # Wall bracket, plinth and side sections
  box(0,4.334,1.021,2*x+.09,.115,1.591,'board')
  box(0,4.251,1.044,2*x+.02,.093,1.538,'darkalu')
  box(0,4.189,1.093,2*pw-.006,.051,1.472,'rubber')
  if room==202:box(0,4.157,1.176,2.337,.024,1.312,'media')
  else:box(0,4.157,1.154,2.259,.024,1.334,'media')
  # Physical buttons along the lower edge plus stylus cradles
  for j in range(7):
   q=-.963+.055*j
   box(q,4.152,1.111,.039,.025,.016,'steel')
   box(q,4.136,1.116,.017,.009,.005,'whiteled'if not j else'black')
  rod((1.05,4.17,1.124),(1.05,4.141,1.124),.008,'whiteled',10)
  for j in range(15):box(-.093+.014*j,4.156,1.111,.005,.019,.024,'black')
  for s in (-1,1):
   box(s*(x+.029),4.18,1.009,.062,.352,1.623,'bronze')
   box(s*(x+.023),3.994,1.014,.028,.028,1.601,'boardrim')
   # Shock stops that sit beyond each moving leaf
   for h in [1.219,2.319]:
    box(s*(x+.0005),4.047,h,.008,.06,.039,'rubber')
   # Stationary outer boards
   xx=s*1.5*(pw+.009)
   box(xx,4.182,1.097,pw+.005,.077,1.456,'boardrim')
   box(xx,4.131,1.119,pw-.047,.035,1.409,'blackboard')
  for h in (1.023,2.555):
   box(0,4.139,h,x*2+.096,.317,.06,'bronze')
   box(0,3.976,h+.007,x*2+.12,.023,.049,'boardrim')
   for at in (4.123,4.043):
    box(0,at,h+(.06 if h<2 else -.0055),x*2,.024,.0055,'chrome')
  box(0,4.003,.966,x*2+.12,.243,.049,'titanium')
  box(0,3.889,1.014,x*2+.101,.017,.022,'boardrim')
  for s in [-1,1]:
   box(s*(x+.048),3.988,.976,.021,.226,.058,'slate')
  for j,m in enumerate(['porcelain','yellow','petal','mint','chalk','chalk']):
   xx=-1.834+.149*j;rod((xx,3.968,1.025),(xx+.089,3.959,1.025),.0094,m,8)
  box(1.64,3.986,1.014,.183,.094,.027,'black')
  box(1.64,3.986,1.041,.185,.096,.018,'wood')
  if room==202:
   rod((-.821,3.979,1.024),(-.652,3.979,1.024),.009,'black',12)
   rod((-.821,3.979,1.024),(-.798,3.979,1.024),.0095,'red',12)
 mark(p.o,room,'轨道与一体机')
 with part(str(room)+' · 两侧固定板书')as p:
  for s in [-1,1]:
   xx=1.5*s*(pw+.009)
   if room==204:
    words=['正弦函数','图象与性质','y = sin x']if s<0 else['思考','y = cos x','图象怎样平移']
    heights=[.184,.153,.141] if s<0 else [.17,.151,.115]
    widths=[.882,.979,.867]if s<0 else[.417,.838,.86]
   else:
    words=['Warm-up','What is your','school like?']if s<0 else['Useful phrases','We have ...','I like ...']
    heights=[.139,.108,.115];widths=[.917,.866,.822]
   for k,(tx,w,h)in enumerate(zip(words,widths,heights)):
    txt(tx,xx,4.107,2.249-k*.327,w,h,'ivory'if k==0 else 'chalk','kai',.0046,res=3)
   box(xx,4.106,2.105,widths[0]+.013,.008,.008,'ivory')
 mark(p.o,room,'左右板书')
def slider_panel(room,pw,side):
 x0=side*(.5*pw+.0045)
 label='左板' if side<0 else'右板'
 with part(f'{room} · 活动绿板 · {label}')as p:
  with frame(x0,0,0):
   box(0,4.047,1.112,pw,.053,1.417,'boardrim')
   box(0,4.019,1.133,pw-.044,.019,1.371,'blackboard')
   for s in [-1,1]:
    box(s*(pw*.5-.011),4.009,1.124,.022,.026,1.392,'bronze')
    # Stainless latch and inset rubber finger grip
    u=s*(pw*.5-.052)
    if side==-s:
     box(u,3.995,1.683,.032,.034,.208,'frost')
     box(u,3.975,1.701,.016,.015,.162,'black')
    for h in [1.101,2.538]:
     xx=s*(.5*pw-.101)
     box(xx,4.047,h-.008,.137,.042,.017,'darkalu')
     rod((xx,4.031,h),(xx,4.061,h),.0106,'black',16)
     rod((xx,4.028,h),(xx,4.033,h),.007,'chrome',12)
   if room==202:
    ls=['演讲技巧','开场问候','介绍主题','邀请提问']if side<0 else ['Welcome','to our','school!']
    for j,t in enumerate(ls):
     txt(t,0,4.004,2.277-(.296 if side<0 else .333)*j,.818 if j==0 else .709,.148 if side<0 else .174,'ivory'if j==0 else'paper','kai',.005,res=3)
    box(0,4.004,2.134,.849,.008,.008,'ivory')
   elif side>0:
    for text,z,w,h in [('定义域  R',2.255,.871,.141),('值域',1.954,.448,.14),('[-1, 1]',1.722,.653,.151),('周期  2π',1.389,.834,.142)]:
     txt(text,0,4.004,z,w,h,'chalk','kai'if 'π'not in text else'song',.005,res=3)
   else:
    for a,b,u,v in [(-.487,1.817,.501,1.817),(0,1.341,0,2.31),(.501,1.817,.452,1.852),(.501,1.817,.452,1.782),(0,2.31,.032,2.247),(0,2.31,-.032,2.247)]:
     rod((a,4.004,b),(u,4.004,v),.0054,'chalk',6)
    polyline([(.455*t,3.999,1.817+.296*sin(2*pi*t))for t in seq(-1,1.,83)],.0078,'ivory',7)
    for x,z,tx in [(.458,1.745,'x'),(.077,2.311,'y'),(-.064,1.74,'O')]:txt(tx,x,4.001,z,.05,.063,'chalk','song',.0034)
 o=mark(p.o,room,label,'平移')
 o['水平行程']=pw+.009;o['左右']=side
 rest=o.location.y
 # The room is rotated -90 degrees about global Z.
 drive(o,'location',str(room)+'p',f'{rest:.9f}+({-side*(pw+.009):.9f})*V*.01',1)
def project(room):
 with part('203 · 卷幕机壳与侧板',.003)as p:
  box(0,4.019,2.568,2.707,.126,.091,'alum')
  box(0,4.029,2.56,2.603,.041,.013,'iron')
  for s in (-1,1):
   box(s*1.356,4.016,2.561,.053,.137,.103,'steel')
   box(s*1.107,4.157,2.628,.046,.441,.031,'chrome')
   box(s*1.107,4.322,2.617,.088,.047,.115,'steel')
   rod((s*1.349,4.019,2.559),(s*1.349,4.019,2.372),.0034,'steel',8)
  box(1.226,3.953,2.601,.017,.006,.009,'lamp')
 mark(p.o,203,'卷幕机壳')
 with part('203 · 投影仪、镜头与吊架',.0053)as p:
  cyl(.054,1.746,3.164,.025,.338,'steel',12)
  cyl(.054,1.746,3.457,.102,.044,'alum',16)
  box(.054,1.746,3.006,.428,.334,.156,'alum')
  box(.054,1.747,3.009,.388,.343,.124,'cream')
  for j in range(9):box(.061+.016*j,1.572,3.036,.008,.015,.081,'slate')
  rod((0,1.907,3.079),(0,1.971,3.079),.053,'black',22)
  rod((0,1.969,3.079),(0,1.977,3.079),.039,'mediasky',22)
  for xx in [-.088,-.064,-.04]:box(xx,1.566,3.059,.011,.012,.009,'steel')
 mark(p.o,203,'吊装投影仪')
 width=2.518;top=2.56;high=1.407;bot=top-high
 with part('203 · 投影幕布 · 柔白')as p:
  box(0,4.024,bot,width+.07,.012,high,'rubber')
  box(0,4.015,bot+.028,width,.011,high-.051,'milk')
 screen=pivot(mark(p.o,203,'软幕','下拉'),pos(203,0,4.024,top))
 screen['落距']=high
 drive(screen,'scale','203p','.001+.00999*V',2)
 with part('203 · 卷幕下缘 · 配重杆')as p:
  rod((-1.321,4.021,bot-.01935),(1.321,4.021,bot-.01935),.019,'steel',14)
  for s in [-1,1]:rod((s*1.301,4.021,bot-.01935),(s*1.33,4.021,bot-.01935),.025,'black',14)
 hem=mark(p.o,203,'配重杆','下拉')
 drive(hem,'location','203p',f'{hem.location.z+high*.999:.9f}-{high*.999/100:.9f}*V',2)
 with part('203 · 课件  /  松间明月')as p:
  box(0,4.007,bot+.032,width-.01,.003,high-.059,'paperbeam')
  # Layered mountain silhouettes, moon, running water, and pine branches, in physical geometry.
  def ridge(points,floor,c,depth):
   pol=[(points[0][0],floor),(points[-1][0],floor)]+list(reversed(points))
   extrudeXZ(pol,depth,.0016,c)
  def tree(x,z,h,dep):
   for j in range(6):
    zl=z+h*(.22+.119*j);w=(.245-.026*j)*h
    extrudeXZ([(x-w,zl),(x-.47*w,zl+.12*h),(x-.98*w,zl+.091*h),(x,zl+.336*h),(x+.491*w,zl+.216*h),(x+w,zl+.022*h),(x+.34*w,zl+.052*h)],dep,.0015,'inkpine')
   rod((x,dep,z),(x+.028*h,dep,z+h*.884),.016*h,'inkpine',6,.008*h)
  rod((.623,4.004,2.159),(.623,3.999,2.159),.191,'inkmoon',58)
  far=[(-.325,1.444),(-.172,1.806),(-.079,1.747),(.177,2.075),(.344,1.878),(.467,1.913),(.713,1.756),(.977,2.081),(1.245,1.998)]
  lower=[(-.418,1.34),(-.168,1.512),(.081,1.71),(.298,1.641),(.488,1.711),(.595,1.603),(.808,1.754),(1.083,1.903),(1.245,1.78)]
  ridge(far,1.364,'inkfog',3.997);ridge(lower,1.317,'inkstone',3.991)
  ridge([(-.617,1.252),(-.209,1.41),(.074,1.476),(.312,1.432),(.402,1.388),(.789,1.459),(1.245,1.642)],1.202,'inkwater',3.986)
  for x,h,z in [(.831,.302,1.478),(.941,.535,1.511),(1.112,.346,1.598),(.048,.263,1.395),(.153,.176,1.431),(-.042,.16,1.417)]:tree(x,z,h,3.978)
  for j in range(10):
   a=j/9;length=.054+.211*a;xx=.572+.05*sin(7*a)-.146*a
   box(xx,3.973,1.438-.218*a,length,.003,.005+.005*a,'inkmoon'if j%3==0 else'inkfog')
  for xx,zh,s in [(.125,2.282,.077),(.277,2.345,.056),(.389,2.305,.043)]:
   polyline([(xx-s,3.971,zh+.037),(xx-s*.48,3.971,zh+.024),(xx,3.971,zh),(xx+s*.37,3.971,zh+.018),(xx+s,3.971,zh+.022)],.0041,'inkpine',6)
  ink('山居秋暝',-.68,4.0007,2.251,.926,.216,'inkpine','kai')
  ink('唐    王维',-.909,4.0004,2.021,.371,.069,'inkwater','song')
  box(-.55,4.001,2.016,.129,.004,.009,'inkstamp')
  ink('明月松间照',-.761,4.0001,1.807,.682,.117,'inkpine','kai')
  ink('清泉石上流',-.762,4.0001,1.603,.687,.119,'inkpine','kai')
  box(-1.038,3.998,1.294,.104,.005,.149,'inkstamp')
  txt('山水',-1.038,3.991,1.371,.056,.111,'paperbeam','kai',.0045,vert=True,res=2)
  ink('光与声',-.757,3.997,1.363,.251,.062,'inkwater','song')
 poem=pivot(mark(p.o,203,'松间明月','投影'),pos(203,0,4.02,2.59))
 for j in range(3):drive(poem,'scale','203p','1 if V>99.8 else .0001',j)
def boards():
 for room in [204,202]:
  atboard(room)
  zone(path(room,'双轨黑板与课件'))
  with roomframe(room):
   pw=1.209 if room==204 else 1.247
   framebox(room,pw)
   if room==204:mathscreen()
   for sg in (-1,1):slider_panel(room,pw,sg)
 zone(path(203,'投影幕与王维诗课'))
 with roomframe(203):project(203)
 bpy.context.view_layer.update()
