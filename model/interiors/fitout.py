# SPDX-License-Identifier: GPL-3.0-or-later
"""Teaching kits for the other 51 rooms. Chalk and chart marks are meshes
in front of the actual green boards. All floor and room numbers are illustrative."""
# Eight assignments circulate through the school. Geometry uses local axes:
# positive x towards the corridor, positive y towards the lectern.
units=[
('数学 · 二次函数',['二次函数','图像与性质','y = x²','开口向上'],['对称轴','直线 x = 0','顶点','原点 O'],['想一想','平移图像','y = x² + 1','顶点在哪']),
('语文 · 望岳',['古诗诵读','望 岳','杜 甫','五言古诗'],['造化钟神秀','阴阳割昏晓','荡胸生曾云','决眦入归鸟'],['会当凌绝顶','一览众山小','读出节奏','体会意境']),
('物理 · 匀速运动',['直线运动','匀速运动','s = v t','速度恒定'],['观察图线','横轴  时间','纵轴  路程','斜率  速度'],['比较快慢','同时出发','相同时间','看谁更远']),
('英语 · 问路',['English','Directions','Excuse me','How can I get'],['Turn left','at the corner','Walk past','the gate'],['Go straight','Turn right','It is on','your left']),
('数学 · 圆',['圆的方程','半径 r = 1','圆心 O','坐标原点'],['x² + y² = 1','横坐标 x','纵坐标 y','单位圆'],['对称性','关于原点','关于横轴','关于纵轴']),
('地理 · 等高线',['等 高 线','相邻两线','等 高 距','100 米'],['线密坡陡','线疏坡缓','山顶闭合','内高外低'],['随堂练习','找出山顶','判断坡度','绘制剖面']),
('数学 · 等差数列',['等差数列','首项  a₁ = 2','公差  d = 3','2，5，8，…'],['通项公式','aₙ = 3n − 1','第六项','a₆ = 17'],['思 考','前五项和','首尾相加','S₅ = 40']),
('语文 · 登鹳雀楼',['诗词赏析','登鹳雀楼','王之涣','五言绝句'],['欲穷千里目','更上一层楼','名 句','写景与说理'],['近 景','远 景','登 高','视野与胸襟'])]
# Adjust the simple direction-practice words to complete one continuous dialogue.
units[3][1][-1]='Where is'
for i,(name,a,c,d) in enumerate(units):
 with asset('wallLesson'+str(i),'课堂板书 · '+name):
  y=4.248
  def slate(x,z,t,k=1):
   en=i==3 or any(ch in t for ch in '²₁ₙ₆₅')
   wd=min(.976,(.101 if en else .161)*len(t))
   ink(t,x,y,z,wd,.172 if not k else .138,'ivory'if not k else 'chalk','song'if en else'kai')
  for x,rows in [(-1.817,a),(.612,c),(1.806,d)]:
   for j,row in enumerate(rows):slate(x,2.265-j*.322,row,j)
  rod((-2.262,y,2.115),(-1.421,y,2.115),.0062,'ivory',5)
  def ln(pts,col='chalk',r=.0061):
   polyline([(x,y-.002,z)for x,z in pts],r,col,6)
  def axes(fx,fz):
   ln([(-1.111,fz),(-.085,fz),(-.162,fz+.041)])
   ln([(-.085,fz),(-.162,fz-.041)])
   ln([(fx,1.209),(fx,2.386),(fx-.041,2.316)])
   ln([(fx,2.386),(fx+.041,2.316)])
   ink('O',fx-.059,y, fz-.07,.062,.075,'ivory','song')
  if i in (0,2,4,6):
   q=-.614 if i in (0,4)else -1.004
   v=1.792 if i==4 else 1.329
   axes(q,v)
   if i==0:ln([(q+t*.416,v+t*t*.959)for t in seq(-1,1,38)],'ivory',.009)
   if i==2:
    ln([(q,v),(q+.691,v+.954)],'ivory',.009);ln([(q,v),(q+.804,v+.428)],'mint',.009)
   if i==4:
    ln([(q+.404*cos(t),v+.404*sin(t))for t in seq(0,tau,50)],'ivory',.009)
    ln([(q,v),(q+.404*.8660254,v+.202)],'mint')
    ink('r',q+.124,y,v+.146,.072,.081,'ivory','song')
   if i==6:
    for t in range(5):
     rod((q+.158*(t+1),y,v+.053*(2+3*t)),(q+.158*(t+1),y-.004,v+.053*(2+3*t)),.0201,'ivory',9)
     box(q+.158*(t+1),y,v-.018,.007,.006,.038,'chalk')
  if i in (1,7):
   lines=['岱宗夫如何','齐鲁青未了']if i==1 else['白日依山尽','黄河入海流']
   for k,txt0 in enumerate(lines):
    for j,ch in enumerate(txt0):ink(ch,-.392-.443*k,y,2.245-j*.227,.164,.18,'chalk','kai')
  if i==5:
   for k in range(4):
    r=.153+.097*k
    ln([(-.682+.025*k+r*cos(t)*(1.+.069*sin(t*3)),1.764+r*sin(t)*1.17)for t in seq(0,tau,36)],'mint'if k==0 else 'chalk')
   ink('500',-.681,y,1.77,.196,.092,'ivory')
  if i==3:
   for k,t in enumerate(['the library?','Cross the','square and','turn right.']):slate(-.605,2.241-.321*k,t)
  for j,m in enumerate(['paper','ivory','petal','mint','chalk']):
   x=-1.645+j*.179;rod((x,4.208,1.006),(x+.115,4.204,1.006),.012,m,7)
  box(1.523,4.194,.998,.141,.065,.029,'black');box(1.523,4.194,1.026,.142,.065,.019,'wood')
# Side posters, rear boards, chalk, desk trays and edge trim. Main rooms and
# east-return rooms have different distances to the windows.
for i in range(4):
 with asset('bayDecor'+str(i),'学习园地 · 窗台与班级陈设 '+str(i+1)):
  wallclock(2.934,4.363,2.848,.189)
  motto=[('勤学善思','知行合一'),('志存高远','脚踏实地'),('学而不厌','诲人不倦'),('博学笃志','切问近思')][i]
  for k,sn in enumerate((-1,1)):
   x=sn*1.496
   for j,t in enumerate(motto[k]):ink(t,x-.623+j*.417,4.392,2.869,.283,.293,'deepred','kai')
   x=sn*3.278
   box(x,4.365,.922,.91,.031,1.546,'board')
   box(x,4.341,.949,.853,.024,1.491,'linen')
   box(x,4.315,2.104,.778,.021,.221,'teal'if sn<0 else'deepred')
   ink('课 程 表'if sn<0 else'今日班务',x,4.302,2.221,.443,.117,'paper')
   if sn<0:table_poster(x,4.326,1.673,.768,1.333,'课程表','teal')
   else:table_poster(x,4.326,1.673,.762,1.333,'班务','deepred')
  with frame(0,-4.29,.0,180):
   ink(['学 海 拾 贝','阅 读 角','每 日 一 练','每 周 一 诗'][i],0,-.031,2.121,1.965,.199,'ivory','kai')
   ink(['学而时习之','读万卷书','温故而知新','海内存知己'][i],0,-.032,1.764,1.317,.147,'chalk','kai')
   ink(['不亦说乎','行万里路','可以为师矣','天涯若比邻'][i],0,-.032,1.441,1.287,.144,'chalk','kai')
   for x in (-2.062,2.062):
    box(x,-.043,1.208,1.154,.012,.974,'ivory')
    txt0='值日表'if x<0 else'公约'
    box(x,-.059,1.978,1.093,.021,.163,'teal'if x<0 else'deepred')
    ink('本周值日表'if x<0 else'班级公约',x,-.077,2.059,.516,.103,'paper')
    table_poster(x,-.05,1.704,1.074,.901,txt0,'teal'if x<0 else'deepred')
    for v in [-.51,.51]:rod((x+v,-.048,2.109),(x+v,-.067,2.109),.014,'red',10)
   for x in [-3.492,3.492]:
    box(x,.103,1.122,.643,.044,1.198,'wood')
    box(x,.074,1.16,.575,.019,1.119,'notebook')
    for j,ch in enumerate(('诚勇'if x<0 else'公笃')):
     ink(ch,x,.058,1.935-j*.397,.287,.309,'deepred','kai')
  # Floor joints, rods, book-box details and podium shelves
  for x in seq(-3.936,3.936,14):box(x,0,.004,.0046,8.757,.001,'grout')
  for y in seq(-4.179,4.179,15):box(0,y,.0037,8.235,.0046,.001,'grout')
  rod((-4.017,-4.029,3.052),(-4.017,4.023,3.052),.019,'steel',9)
  for xx in [-2.735,0,2.735]:box(xx,0,3.49,.107,8.624,.028,'whitewall')
  box(.012,2.979,.244,1.271,.018,.638,'honey')
  box(0,2.967,.328,1.057,.017,.465,'board')
  box(0,2.954,.347,1.009,.016,.428,'honey')
  for x in [-.657,.657]:box(x,2.977,.167,.047,.044,.731,'wood')
  for j in range(5):volume(-.428,3.321,1.027+.021*j,.216,.273,.021,rnd(-4,3))
  pages(.061,3.302,1.028,174)
  cyl(.483,3.464,1.028,.057,.106,'teal',11,.064)
  for j in range(6):rod((.48,3.46,1.09),(.48+rnd(-.052,.051),3.46+rnd(-.042,.042),1.198+rnd(0,.045)),.0043,pick(['black','navy','brick','gold']if 'brick'in MAT else['black','navy','teal','gold']),6)
  for sgn in [-1,1]:
   x=sgn*2.924;y=4.267
   box(x,y,.271,.134,.029,.081,'porcelain')
   for u in (-.046,0,.046):box(x+u,y-.016,.284,.026,.007,.049,'milk')
  # Keep the top of the back and front doors clear of the near light beam.
  for xx in [-1.42,1.42]:fluoro(xx,3.671,3.499,1.186,.237)
 # A light layer of objects on many, but not all, desks.
 with asset('cups'+str(i),'文具、保温杯与水杯 '+str(i+1)):
  for j,y in enumerate(seq(-3.04,2.03,7)):
   for k,x in enumerate([-3.365,-2.697,-1.422,-.754,.553,1.221,2.46,3.129]):
    if (j+k*2+i)%3==0 or RNG.random()<.19:continue
    col=pick(['teal','sky','navy','milk','seatcyan','titanium'])
    bottle(x+.255,y+.143,.773,col,rnd(.139,.24))
    if j%3==0 or k%2==0:
     ax=x+.241
     rod((ax,y-.121,.777),(ax+.004,y+.039,.777),.004,'noteink',6)
     rod((ax,y-.139,.777),(ax,y-.121,.777),.0012,'gold',6,.004)
def fit_room(no,data):
 f,east,at,center,ob,d=data
 zone(f'{f}/普通教室 · 课程、软装与照明')
 lesson=(no%100+f*3)%len(units)
 # Fix a few assignments so the camera name and board agree.
 lesson={304:2,305:1,311:3,407:6,504:4,601:7,610:5}.get(no,lesson)
 k=(f+no)%4
 with frame(*center):
  sx=.928 if east else 1.
  for id,name,xs in [('wallLesson'+str(lesson),units[lesson][0],sx),('bayDecor'+str(k),'室内软装与展板',sx),('cups'+str((k+f)%4),'学生文具',.94 if east else 1.)]:
   inst(id,0,0,0,scale=(xs,1.,1.),name=str(no)+' · '+name)
  # Actual room-size area lights and ceiling bounce in rooms near the new views.
  for pos,to,en,w,h,kel in [((0.,-.411,3.134),(0.,-.06,.019),201.,5.423,4.962,'FFF7EA'),((.0,2.687,3.013),(0.,4.24,1.58),72.,4.368,.524,'FFF5E2')]:
   lt=area_light(str(no)+' · 教室顶灯',pos,to,en,w,h,kel,M)
  if no in [304,305,311,407,504,601,610]:
   area_light(str(no)+' · 墙面反射',(0,-.651,2.485),(0,.4,3.47),142.,4.286,4.726,'FFF1DA',M)
   area_light(str(no)+' · 日光柔光',(-3.56,0,2.189),(1.45,-.057,1.059),82.,3.433,5.126,'E2F1FF',M)
 with frame(*at):
  with part(str(no)+' · 门牌与廊窗下框'):
   for sign in (-1,1):
    u=sign*d
    yy=-.152
    box(u,yy+.016,2.671 if east else 2.778,.447,.029,.161,'teal')
    ink(str(no),u,yy-.006,2.754 if east else 2.861,.213,.104,'chalk')
   if f>3:
    if east:
     x=-2.69;y=-.484;z=2.892
    else:x=2.61;y=-.36;z=2.979
    for sign in (-1,1):txt(str(no),x+sign*.032,y,z,.352,.159,'paper','bold',.006,sign*90,res=2)
   if not east and f>3:
    for a,b in [(-4.519,-4.153),(-3.067,3.067),(4.153,4.519)]:
     for s in (-1,1):
      box((a+b)/2,.106*s,0,b-a,.03,.911,'porcelain')
      box((a+b)/2,.133*s,.012,b-a,.03,.099,'slate')
    for xx in seq(-2.898,2.896,21):box(xx,-.124,.113,.004,.006,.792,'grout')
    for zz in seq(.126,.901,5):box(0,-.126,zz,6.084,.006,.004,'grout')
for no,data in catalog.items():fit_room(no,data)
log('FITTED',len(catalog),'classes',len(units),'lesson designs')
