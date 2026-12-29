# SPDX-License-Identifier: GPL-3.0-or-later
"""Curtain cloth opens from its stitched edge, with the suspension rings, hem and
the folded panel all evaluated together from a continuous geometry key."""
def window_panel(label,north,idx,x,anchor,direction,length,top,bottom,breadths):
 key='fabric301_'+str(idx)
 def model(pose):
  with asset(key+str(pose),label):
   m=breadths*12;rows=[0.,.009,.019,.025,.036,.057,.074,.15,.20,.24,.37,.5,.62,.75,.87,.929,.97,.985,.99,1.]
   verts=[];faces=[];mats=[]
   def point(s,t):
    a=tau*breadths*s
    w=(.405 if north else .46)*(1.-pose)+length*pose
    # In a gathered curtain the wave amplitude and frequency both increase.
    y=direction*(w*s+.024*t*t*sin(2.82*s)+.012*t*sin(8.1*s+idx))
    sag=.012*(1.-cos(a))*.5
    wav=.0415+.0103*(1.-pose)+.0071*t+.0039*sin(2*pi*s+idx)
    xx=wav*cos(a+sin(t*4.91+.17*idx)*t*.42)+.0223*t*t+.012*cos(pi*(s+.11)*3.2)*t
    if not north:xx=-xx
    z=top-.023-(top-bottom-.023)*t-sag*(1.-t)+t*(.0136*cos(12.*s+.55*idx)+.021*s*s)
    return xx,y,z
   for j,t in enumerate(rows):
    for i in range(m+1):
     k=len(verts);verts.append(point(i/m,t))
     if i*j:
      face=(k-m-2,k-m-1,k,k-1)
      faces.append(face if direction<0 else tuple(reversed(face)))
      mats.append('clStitch'if j in (2,len(rows)-2)or i in (1,m)else'clFold')
   geom(verts,faces,mats,True)
   for t in (.029,.985):tubepts([point(i/m,t)for i in range(m+1)],.00191,'clStitch',5)
   for i in range(breadths+1):
    a,b,z=point(i/breadths,0.)
    hoopXZ(0,b,top,.026,.0035,'clShine',18)
    rod((0,b,top-.022),(a,b,z-.018),.0043,'clMetal',6)
    rod((a-.009,b,z-.025),(a+.009,b,z-.025),.00983,'clShine',10)
 model(0);model(1)
 q=inst(key+'0',x,anchor,0,name=label)
 q['窗侧']='北窗' if north else '廊窗';q['课堂']='301'
 q.shape_key_add(name='收起',from_mix=False)
 closed=q.shape_key_add(name='合帘',from_mix=False)
 verts=LIB[key+'1'][0].vertices
 assert len(verts)==len(closed.data)
 points=np.empty(len(verts)*3,dtype='f')
 verts.foreach_get('co',points);closed.data.foreach_set('co',points)
 fc=closed.driver_add('value');dr=fc.driver;dr.type='SCRIPTED'
 for attr,var in [('01  北窗合帘'if north else '02  廊窗合帘','c'),('00  机位预设','p')]:
  x=dr.variables.new();x.type='SINGLE_PROP';x.name=var;t=x.targets[0];t.id=controller;t.data_path='["'+attr+'"]'
 val0=.973 if north else .583
 dr.expression=f'{val0} if p>.5 and frame==125 else (0.0 if p>.5 and frame==126 else c*.01)'
 assert dr.is_simple_expression
def window_detail():
 global controller
 zone('301/301 · 窗帘与挂环')
 controller=link(unlinked(None,'00   301 语文课堂  |  窗帘与光线'))
 controller.location=wp(-3.97,2.673,1.638)
 controller.empty_display_type='PLAIN_AXES';controller.empty_display_size=.195
 controller.lock_location=controller.lock_scale=controller.lock_rotation=(True,True,True)
 for key,value,high,detail in [
   ('00  机位预设',1.,1.,'1 会在第 125 帧合帘，126 帧开帘。设为 0 可全程手动。'),
   ('01  北窗合帘',76.,100.,'北侧四片布帘。0 为全部拉开，100 为全部合上。'),
   ('02  廊窗合帘',13.,100.,'靠走廊的一对布帘，可独立于北窗调整。'),
   ('03  灯光亮度',100.,170.,'新增的讲台、天花和北窗补光。原来的环境光继续保持。')]:
  controller[key]=value
  controller.id_properties_ui(key).update(min=0.,max=high,soft_min=0.,soft_max=high,default=value,precision=0,step=1.,description=detail)
 with part('301 · 北窗滑杆、固定座和包边',.0011):
  for x,w,z in [(-4.017,3.856,3.061),(4.047,2.871,2.885)]:
   rod((x,-w,z),(x,w,z),.0157,'steel',12)
   for side in (-1,1):
    y=(w-.019)*side
    rod((x,y,z),((4.234 if x>0 else -4.23),y,z),.0141,'pipe',9)
    orb(x,side*w,z,.03,.031,.03,'clMetal',2)
    if x<0:box(x-.116,y,2.973,.077,.067,.143,'storm')
  for v in (-1,1):
   for y in (.267,3.614):box(-4.188,v*y,.833,.193,.067,2.051,'milk')
  # High section of the door-side schedule board, visible from the teacher's desk.
  with frame(4.223,3.53,0,-90.):
   timber_frame(0,0,2.919,.953,.427,.024,'mathcyan','paper')
   ink('课程安排',0,-.022,3.027,.484,.089,'teal','bold')
   for i in range(6):box((i-2.5)*.157,-.021,2.778,.0026,.003,.178,'clInk')
   for j in range(3):box(0,-.021,2.782+j*.078,.764,.003,.0027,'notegrid')
 for side in (-1,1):
  i=0 if side<0 else 2
  window_panel('301 · 北窗内幅 '+str(i+1),True,i,-4.017,side*.153,side,1.807,3.061,.277,8)
  window_panel('301 · 北窗外幅 '+str(i+2),True,i+1,-4.017,side*3.794,-side,1.810,3.061,.277,8)
  window_panel('301 · 廊窗布帘 '+str(1 if side==-1 else 2),False,4 if side==-1 else 5,4.047,side*2.815,-side,2.701,2.885,.462,12)
 with part('301 · 墙角风扇与电源'):
  for a in (-1,1):
   with frame(-4.184,a*4.078,2.598,90):
    wallfan(0,0,0)
    for r in [.245,.262,.112]:hoopXZ(0,-.38,.226,r,.0029,'clGlass',32)
    tubepts([(.0,-.169,.138),(.018,-.092,-.058),(.033,-.047,-.202),(.101,-.045,-.145),(.108,-.03,-.085)],.0061,'rubber',6)
    box(.112,.015,-.118,.069,.073,.106,'porcelain')
    box(.112,-.028,-.118,.064,.018,.103,'tile2')
    box(.108,-.041,-.108,.036,.029,.043,'clGlass')
    for pos in (.093,.131):rod((pos,-.038,-.029),(pos,-.044,-.029),.0029,'steel',7)
 zone('301/301 · 讲桌与书箱')
 with part('301 · 木制讲台、斜边与上台踏面',.0034):
  box(0,3.616,.005,4.97,1.502,.105,'clCord')
  box(0,3.615,.105,4.989,1.524,.044,'wood')
  for j in range(9):box(-2.184+j*.546,3.619,.149,.0021,1.493,.0019,'clCord')
  box(0,3.343,.151,1.473,.591,.897,'clCord')
  box(0,3.332,1.047,1.553,.656,.067,'clCord')
  box(0,3.029,.246,1.261,.052,.708,'wood')
  box(0,2.998,.288,1.158,.037,.632,'clCord')
  box(.078,3.674,.738,1.142,.044,.234,'honey')
  for i in (-1,1):
   box(i*.703,3.033,.187,.065,.09,.834,'clCord')
   rod((.078+i*.061,3.701,.867),(.078+i*.061,3.74,.867),.006,'iron')
  rod((.017,3.74,.867),(.139,3.74,.867),.007,'steel')
  for sign in [-1,1]:box(sign*.745,3.351,1.113,.017,.561,.045,'clMetal')
 with part('301 · 语文讲义、半杯茶和红笔'):
  hardcover(-.468,3.243,1.115,.22,.283,.022,178,1,True)
  for j in range(3):rb(-.202,3.32,1.115+j*.001,.211,.298,.00094,rnd(7.,9.),'paper')
  with frame(.173,3.329,1.116,177.):
   open_notes(0,0,0.,a=3)
   gelpen(.088,.015,.011,9,'deepred')
  cyl(.531,3.48,1.114,.052,.113,'teal',22,.047)
  cyl(.531,3.48,1.226,.041,.002,'clCord',22)
  ring(.531,3.48,1.224,.048,.004,'clShine',0,360,24,.006)
  for j in range(18):
   p=tau*j/18.;q=tau*(j+1)/18.
   rod((.592+.029*cos(p),3.48,1.173+.031*sin(p)),(.592+.029*cos(q),3.48,1.173+.031*sin(q)),.005,'teal',7)
 with part('301 · 后墙班报和借阅角',.00071):
  with frame(0,-4.392,0.,180):
   timber_frame(.0,0.,1.713,5.934,1.443,.037,'clMetal','clEvergreen')
   ink('开 卷 有 益',0,-.027,2.087,1.591,.227,'clPowder','kai')
   ink('读书破万卷',0,-.024,1.772,.932,.135,'chalk','kai')
   ink('下笔如有神',0,-.024,1.502,.929,.139,'chalk','kai')
   for side in (-1,1):
    x=side*1.973;z=1.65
    box(x,-.021,z-.426,1.469,.027,.987,'clUphol')
    box(x,-.041,z+.378,1.391,.017,.164,'teal'if side<0 else'deepred')
    ink('班级书单'if side==-1 else'本周值日',x,-.053,z+.454,.721,.106,'paper','bold')
    for j in (0,1,2):
     for k in (-1,1):
      pinned_sheet(x+.423*(j-1),-.068,z-.072+k*.175,.37,.31,'paper'if(j+k)%2==0 else'clPoster','古诗文' if side<0 else'记 录','clInk',rnd(-1.9,2.2))
   for sign in (-1,1):
    for j,word in enumerate('笃行'if sign==1 else'好学'):
     ink(word,sign*3.508,-.037,1.955-j*.443,.279,.355,'clCord','kai')
 with part('301 · 教师用书与收纳柜',.0012):
  with frame(-3.192,4.177,.003):
   box(0,0,0,1.023,.429,.867,'honey')
   box(0,0,.868,1.063,.443,.032,'clCord')
   for i in (-1,1):
    box(i*.25,-.229,.032,.488,.026,.778,'wood')
    rod((i*.042,-.24,.551),(i*.042,-.277,.551),.012,'clMetal',9)
   for j in range(12):
    box(-.426+j*.035,-.018,.901,.031,.224,rnd(.215,.303),pick(BOOK))
    box(-.426+j*.035,-.133,.945,.027,.005,.019,'paper')
   for j in range(4):
    textbook(.263,-.005,.901+j*.022,.262,.248,.022,rnd(-2.7,3.1))
 # Secondary soft light bounces restore the warm reflected light behind curtains.
 zone(M)
 for label,pos,aim,en,w,h,color in [
  ('黑板灯',(.0,3.36,3.181),(.0,4.366,1.93),45.2,4.291,.483,'FFF9ED'),
  ('顶棚反射',(.0,-.46,2.39),(.0,.62,3.53),181.,5.371,4.488,'F7F5ED'),
  ('北窗透光',(-3.743,-.056,2.12),(.0,-.19,1.33),127.,1.85,6.726,'E8F4FF')]:
  light=area_light('301 · '+label,pos,aim,en,w,h,color,M)
  fc=light.data.driver_add('energy');dr=fc.driver;dr.type='SCRIPTED'
  v=dr.variables.new();v.name='c';v.type='SINGLE_PROP';t=v.targets[0];t.id=controller;t.data_path='["03  灯光亮度"]'
  dr.expression=f'c*{en/100.}';assert dr.is_simple_expression
with room():window_detail()
