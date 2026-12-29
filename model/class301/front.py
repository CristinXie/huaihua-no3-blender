# SPDX-License-Identifier: GPL-3.0-or-later
"""The board, left-hand octagon, pinned notices, dark clock and beige drapes
follow the visible arrangement in the March 2019 admission feature. The
lesson, drawings, notices, texts, times and furnishings are original examples."""
def timber_frame(x,y,z,w,h,t,wood,back):
 box(x,y+.011,z-h*.5,w,.022,h,back)
 for s in [-1,1]:
  box(x+s*(w-t)*.5,y,z-h*.5,t,.029,h,wood)
  box(x,y,z+s*(h-t)*.5-t*.5,w-2*t,.029,t,wood)
def pinned_sheet(x,y,z,w,h,c,header='',inkcolor='noteink',lean=0.):
 # A curled bottom edge and two round-head pins.
 pts=[];fs=[]
 for j in range(11):
  t=j/10.
  for i in range(6):
   u=i/5.-.5
   v=-.0047-(.0121+.0125*(u+.44))*t**8-.0017*cos(4.5*t+u)
   X=u*w;Z=h*(.5-t);sn=sin(radians(lean));co=cos(radians(lean))
   k=len(pts);pts.append((x+co*X-sn*Z,y+v,z+co*Z+sn*X))
   if i*j:fs.append((k-7,k-1,k,k-6))
 geom(pts,fs,c,True)
 for side in [-1,1]:
  sx=side*w*.412;sz=h*.423
  x0=x+sx*co-sz*sn;z0=z+sx*sn+sz*co
  rod((x0,y+.044,z0),(x0,y-.008,z0),.0021,'steel',7)
  rod((x0,y-.006,z0),(x0,y-.012,z0),.007,'clMetal',10)
 # Print directly on the modelled paper. Triangular interpolation follows
 # the same ten by five grid as the curled mesh above.
 def on_sheet(words,U,T,W,H,material='clInk',style='song',lift=.000294):
  vertex,facets=ink_char(words,style);q=[]
  for x1,t1,_ in vertex:
   a=min(4.99999,max(0.,(U+.5+x1*W/w)*5))
   b=min(9.99999,max(0.,(T-t1*H/h)*10))
   i=int(a);j=int(b);a-=i;b-=j
   idx=j*6+i
   if b>=a:weights=[(idx,1.-b),(idx+6,b-a),(idx+7,a)]
   else:weights=[(idx,1.-a),(idx+1,a-b),(idx+7,b)]
   pt=[sum(pts[ix][k]*wt for ix,wt in weights)for k in range(3)]
   pt[1]-=lift
   q.append(tuple(pt))
  geom(q,facets,material)
 text={
 '本周计划':('周一   晨读短歌行','周二   整理意象','周三   小组赏析','周四   交流笔记','周五   诗歌诵读'),
 '值日安排':('本周   第六组','早读   擦净黑板','课间   开窗通风','午后   整理讲台','放学   关灯关窗'),
 '课前准备':('朗读全诗两遍','给生字注音','标记不解之处','查找用典出处','练习分段背诵'),
 '阅读清单':('诗经    子衿','诗经    鹿鸣','曹操    观沧海','曹植    白马篇','李白    将进酒'),
 '诗文':('月明星稀','乌鹊南飞','绕树三匝','何枝可依')if x<3.65 else('青青子衿','悠悠我心','但为君故','沉吟至今'),
 '练习':('观其景','诵其声','知其人','品其情')if x<3.65 else('朝露何意','月指何物','乌鹊何依','用典何为')
 }
 if header:on_sheet(header,0.,.209,w*.638,.0291,inkcolor,'bold')
 if header in text:
  lines=text[header]
  for j,words in enumerate(lines):
   t=.355+j*(.114 if len(lines)==5 else .141)
   linew=min(w*.673,.0197*len(words))
   on_sheet(words,-.317+.5*linew/w,t,linew,.0176,'clGlass')
   sx=-.395*w;sz=h*(.5-t)
   disk_pt=(x+sx*co-sz*sn,y-.0091,z+sx*sn+sz*co)
   rod(disk_pt,(disk_pt[0],disk_pt[1]-.001,disk_pt[2]),.00431,'clCord',9)
  for _ in range(6):rnd(.484,.788)
 else:
  for j in range(6):
   wj=w*rnd(.484,.788)
   box(x-.383*w+.5*wj,y-.0107,z+h*(.114-.0781*j),wj,.00028,.0021,'notegrid')
def black_clock(x,y,z,r):
 with frame(x,y,z):
  rod((0,0,0),(0,-.041,0),r,'clGlass',64)
  rod((0,-.041,0),(0,-.047,0),r*.901,'rubber',64)
  hoopXZ(0,-.041,.0,r*.957,.006,'titanium',56)
  for j in range(60):
   t=tau*j/60
   u=sin(t);v=cos(t)
   rod((r*.872*u,-.053,r*.872*v),(r*(.792 if j%5 else .754)*u,-.053,r*(.792 if j%5 else .754)*v),.0011 if j%5 else .00182,'chalk',5)
   if j%5==0:ink(str(j//5 or 12),u*r*.651,-.054,v*r*.651,.021 if j not in(50,55,0)else .039,.035,'chalk','bold')
  for title,w,mat,depth,period in [('时针',.103,'chalk',.059,43200.),('分针',.146,'chalk',.066,3600.),('秒针',.157,'deepred',.072,60.)]:
   key='301'+title
   with asset(key,'301 · 黑盘挂钟 · '+title):
    # Long axis is local Z. Rotate about the local horizontal Y axle.
    if title=='秒针':
     rod((0,0,-.036),(0,0,w),.00147,mat,8)
     rod((0,-.001,-.028),(0,.001,-.028),.0058,mat,14)
    else:
     width=.0062 if title=='时针'else .0041
     extrudeXZ([(-width,-.018),(width,-.018),(width*.87,w-.007),(0,w),(-width*.87,w-.007)],0,.00284,mat)
     box(0,-.0017,.021,.00254 if title=='时针'else .0014,.00086,w-.043,'clCord')
   hand=inst(key,0,-depth,0)
   hand['周期（秒）']=period;hands301.append((hand,period))
  rod((0,-.047,0),(0,-.073,0),.0113,'steel',18)
  rod((0,-.072,0),(0,-.076,0),.0089,'gold',21)
  rod((0,-.075,0),(0,-.077,0),.0048,'deepred',16)
hands301=[]
def lesson_wall():
 zone('301/301 · 班务、挂钟与书法')
 with part('301 · 八角静字牌、周计划和夹纸栏',.00091):
  x=-3.024;z=2.543
  for h,d,m in [(.284,4.4,'clCord'),(.269,4.378,'clShine'),(.241,4.36,'whitewall')]:
   extrudeXZ([(x+h*cos(a+pi*.125),z+h*sin(a+pi*.125))for a in [n*tau/8 for n in range(8)]],d,.026,m)
  ink('静',x-.012,4.34,z+.037,.218,.248,'clCord','kai',-4.)
  ink('宁 静 致 远',x,4.341,z-.145,.233,.035,'deepred','song')
  box(-3.042,4.404,1.235,.864,.05,.997,'clRubber')
  for sign in [-1,1]:
   box(-3.042+.418*sign,4.362,1.239,.017,.029,.996,'clMetal')
   for j,t in enumerate(('本周计划','课前准备')if sign==-1 else('值日安排','阅读清单')):
    pinned_sheet(-3.041+.192*sign,4.372,2.004-j*.452,.329,.39,'paper'if j else'clSalmon',t,'clInk',sign*(j+1))
  for j,ch in enumerate('读书在心'):
   ink(ch,-3.687,4.382,2.128-.221*j,.137,.166,'teal','kai',(-1)**j*4.)
  box(-2.496,4.394,1.238,.189,.071,.471,'cream')
  box(-2.496,4.34,1.255,.154,.041,.429,'linen')
  box(-2.496,4.314,1.517,.085,.012,.04,'storm')
  rod((-2.492,4.366,1.664),(-2.492,4.367,3.213),.006,'pipe',7)
  for zh in (1.87,2.326,2.941):box(-2.492,4.414,zh,.022,.119,.018,'steel')
 with part('301 · 国旗与墙上题字'):
  # The emblem and clock sit below the cornice. Recessed backing strips
  # attach each element to the common front wall.
  for xp in [-.216,.216]:box(xp,4.43,2.638,.038,.09,.35,'wood2')
  rod((.604,4.352,2.809),(.604,4.487,2.809),.062,'steel',12)
  flagboard(0,4.38,2.816,.671)
  for sign,words in [(-1,'志存高远'),(1,'脚踏实地')]:
   for j,ch in enumerate(words):
    xpos=sign*(1.485 if sign<0 else 1.662)+(j-1.5)*.435
    txt(ch,xpos,4.364,2.843,.337,.303,'deepred','kai',.018,roll=rnd(-2.15,2.3))
  black_clock(.604,4.356,2.809,.191)
 with part('301 · 书法条屏和班级展示区',.00048):
  timber_frame(2.887,4.395,1.802,.657,1.393,.047,'clCord','clUphol')
  box(2.887,4.381,1.213,.509,.013,1.174,'paper')
  # Hand-modelled scroll with a public-domain excerpt from the Letter to My Son.
  for j,words in enumerate(('夫君子之行','静以修身','俭以养德','非淡泊无以明志','非宁静无以致远')):
   for k,ch in enumerate(words):
    ink(ch,3.064-.0892*j,4.373,2.27-k*.122,.067,.084,'clCord','kai',rnd(-4.3,4.2))
  box(2.689,4.368,1.282,.053,.006,.063,'deepred')
  # A stylised classroom commendation, with no attributed issuer or stamp.
  box(2.873,4.391,2.492,.761,.039,.48,'clMetal')
  box(2.873,4.364,2.51,.719,.02,.446,'clPale')
  box(2.873,4.35,2.737,.694,.018,.194,'deepred')
  ink('优秀班集体',2.873,4.332,2.851,.516,.085,'clPale','song')
  ink('同心同行',2.872,4.333,2.643,.348,.064,'clCord','kai')
  box(3.53,4.409,2.051,.419,.044,.327,'clRubber')
  ink('积 累',3.53,4.379,2.269,.282,.069,'clInk','kai')
  ink('每 日 一 句',3.53,4.379,2.13,.297,.055,'clCord','bold')
  for j in range(2):
   for k in (-1,1):pinned_sheet(3.653+k*.144,4.398,1.793-j*.436,.275,.397,'notebook','练习'if j else'诗文','clInk',k*rnd(1.,4.))
  for j,ch in enumerate('专注'):ink(ch,3.957,4.382,2.481-j*.235,.165,.191,'teal','kai',-11.)
  box(3.376,4.339,2.495,.153,.157,.37,'storm')
  box(3.597,4.417,2.574,.224,.049,.229,'milk')
  box(3.597,4.377,2.605,.177,.038,.143,'porcelain')
  for z in [2.602,2.745]:rod((3.377,4.268,z),(3.377,4.245,z),.047,'darkalu',23)
  for xx in [3.374,3.591]:rod((xx,4.382,2.804),(xx,4.382,3.207),.009,'milk',8)
with room():
 poetry_board()
 lesson_wall()
