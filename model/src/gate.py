# SPDX-License-Identifier: GPL-3.0-or-later
# Gate on Yingfeng Zhonglu. Proportions from the frontal image, incl. granite panel joints.
IX=-96.55;IY=-35.043;IR=-2.045
def gatepier(x0,x1,y0,y1,z0,z1,n,q):
 box((x0+x1)*.5,(y0+y1)*.5,z0,x1-x0-.026,y1-y0-.021,z1-z0-.014,'reddark')
 dx=(x1-x0)/n;dh=(z1-z0)/q
 for j in range(q):
  z=z0+dh*j
  for i in range(n):
   x=x0+dx*(i+.5)
   box(x,y0,z,dx-.008,.047,dh-.009,'redrock')
   box(x,y1,z,dx-.008,.042,dh-.009,'redrock')
  for x in [x0,x1]:
   for i in range(2):
    box(x,y0+(y1-y0)*(.25+.5*i),z,.042,(y1-y0)*.5-.008,dh-.01,'redrock')
 box((x0+x1)*.5,(y0+y1)*.5,z1-.022,x1-x0+.057,y1-y0+.041,.041,'reddark')
def gate_front():
 zone(I+'/I1   大门 · 石材门架与校徽')
 with frame(IX,IY,GZ+.025,IR):
  with part('门柱及横梁 · 分块红色花岗岩',.008):
   gatepier(-5.022,-3.332,-.266,1.146,0,4.369,2,8)
   gatepier(-4.83,-3.379,-.067,1.149,4.336,6.721,2,4)
   gatepier(3.695,4.996,-.083,1.193,0,2.972,2,5)
   gatepier(3.842,4.792,.121,1.508,4.393,5.642,1,2)
   gatepier(-3.379,7.093,.082,1.117,3.828,4.424,18,1)
   box(.207,.416,4.405,7.266,.5,.756,'redrock')
   box(.205,.083,4.407,7.242,.198,.741,'iron')
   box(.209,-.033,4.449,7.169,.079,.658,'ledmesh')
   box(.196,.686,4.419,7.16,.206,.675,'redrock')
   box(.21,.426,5.113,7.246,.83,.085,'reddark')
   for x in [-1.706,.848]:
    box(x,.583,3.767,.484,.571,.068,'darkalu')
    box(x,.58,3.751,.423,.501,.026,'lamp')
   for xx in seq(-2.876,3.563,9):
    box(xx,.619,3.802,.035,.978,.047,'slate')
   box(.304,.593,3.818,6.998,.971,.019,'granite')
  with part('校门 · 发光屏与圆形校徽'):
   emblem(-4.105,-.126,5.566,.655,2)
   txt('欢迎来到怀化市第三中学',.209,-.096,4.778,6.879,.435,'led','bold',.038,res=5)
   with frame(0,.877,4.774,180):signrow('公笃诚勇',0,0,0,1.233,.512,'sign','kai',.054)
  with part('白底竖牌 · 校名与党委名牌',.002):
   for xx,string,ma in [(-4.57,'湖南省怀化市第三中学','iron'),(-3.821,'中国共产党怀化市第三中学委员会','reddark')]:
    box(xx,-.316,.867,.569,.063,3.183,'bronze')
    box(xx,-.351,.879,.558,.045,3.161,'porcelain')
    txt(string,xx,-.392,2.472,.332,3.029,ma,'song',.031,vert=True,res=5,space=.814 if ma=='iron'else .855)
  with part('示范性高中 · 黑底竖牌与铜牌'):
   box(4.578,-.134,.689,.473,.082,2.265,'black')
   txt('湖南省示范性普通高级中学',4.578,-.195,1.851,.219,2.168,'textgold','kai',.032,vert=True,res=5,space=.862)
   box(4.067,-.147,.693,.435,.067,2.249,'brass')
   box(4.067,-.183,.714,.391,.024,2.218,'gold')
   for xx in [3.892,4.24]:box(xx,-.198,.727,.013,.012,2.191,'bronze')
   txt('拔尖创新人才培养基地',4.067,-.213,1.692,.181,1.858,'black','kai',.014,vert=True,res=4)
   hoopXZ(4.068,-.217,2.767,.118,.009,'ivory',32)
   txt('育',4.068,-.221,2.767,.119,.125,'chalk','kai',.012)
   box(5.355,.032,2.695,.797,.091,.577,'brass')
   box(5.355,-.018,2.714,.757,.025,.534,'gold')
   txt('文明校园',5.355,-.043,2.993,.529,.093,'bronze','song',.021)
   for xx in [6.426,6.776]:
    box(xx,.019,.687,.318,.066,2.083,'brass')
    box(xx,-.019,.707,.29,.029,2.039,'gold')
    for sx in [-.106,.106]:
     for z in [.765,2.695]:rod((xx+sx,-.034,z),(xx+sx,-.051,z),.014,'chrome',8)
   for xx,t in [(6.426,'全面发展'),(6.776,'出类拔萃')]:
    txt(t,xx,-.061,1.713,.171,1.758,'bronze','kai',.019,vert=True)
  zone(I+'/I2   门卫室与伸缩门')
  with part('门卫室 · 开窗、值班台与百叶'):
   box(5.396,2.886,.004,3.472,5.696,.081,'granite')
   box(5.416,.665,2.978,3.348,1.159,.856,'tile2')
   box(6.65,.184,.021,.877,.201,3.198,'tile2')
   box(5.599,.189,2.119,1.251,.195,1.024,'tile2')
   window(5.598,.157,1.061,1.223,1.063,'glass','alum',2,0,.041)
   box(5.597,.139,.014,1.249,.226,1.046,'tile2')
   box(5.587,.014,1.017,1.299,.441,.084,'marble')
   box(5.428,5.713,0,3.469,.185,3.846,'tile2')
   box(7.021,2.914,.021,.241,5.604,3.823,'tile2')
   with frame(3.806,3.468,0,-90):
    opening_wall(-2.27,2.231,0,.009,3.839,.233,[(-1.414,1.127,0,2.361),(.701,2.445,.917,1.477)],'tile2')
    door(-1.414,0,.022,1.124,2.359,'alum','darkalu',0,1,True)
    window(.701,0,.928,2.445,1.477,'gg','alum',3,.24)
   box(5.427,3.377,3.602,3.426,4.92,.265,'tile')
   flatroof(5.434,3.091,3.947,3.618,5.634,.376,'tile2','roof')
   for zz in [1.04,2.044,3.088]:
    for a,b in [(6.226,7.066),(4.947,6.214)if zz>2.9 else(4.94,4.95)]:
     box((a+b)*.5,.075,zz,b-a,.018,.012,'tile')
   box(5.44,1.003,.096,1.721,.766,.797,'honey')
   box(5.449,1.016,.883,1.786,.851,.11,'worktop')
   box(5.713,.926,.994,.077,.119,.272,'steel')
   box(5.721,.926,1.216,.59,.053,.346,'darkalu')
   box(5.721,.969,1.233,.561,.041,.315,'win3')
   cyl(5.156,.691,.993,.043,.218,'steel',12)
   with frame(5.519,1.995,.091,180):readingseat(0,0,0)
   poster(5.377,5.596,1.896,1.171,1.274,'paper','sky','值班表','darkalu',10)
   fluoro(5.48,1.961,3.596,1.411,.171)
   area_light('门卫 · 顶灯',(5.411,2.766,3.251),(5.417,2.081,.674),111.,1.49,1.496,'FFEECC',M+'/正门')
   for xx in [5.11,6.131]:
    cyl(xx,-.159,.0,.036,1.014,'chrome',14);cyl(xx,-.159,.0,.104,.036,'steel',21)
   rod((5.112,-.162,1.001),(6.137,-.162,1.001),.039,'chrome',14)
   # community notice on the right end wall
   box(7.521,.274,.031,1.261,.28,3.531,'darkalu')
   for i,s in enumerate(['校园公告','文明校园']):
    poster(7.593,.1,2.444-i*.494,.863,.42,'paper','navy',s,'darkalu',3)
   poster(7.593,.10,1.347,.891,.572,'paper','red','公示栏','darkalu',6)
  with part('伸缩校门 · 门框、连杆、驱动轮及导轨'):
   box(.155,.014,.009,7.202,.129,.033,'steel')
   box(.156,-.034,.042,7.19,.03,.019,'titanium')
   x0=-3.256;x1=3.341;dx=(x1-x0)/18
   for i in range(19):
    x=x0+i*dx
    for y in [-.161,.178]:
     cyl(x,y,.134,.025,1.34,'chrome',10)
     cyl(x,y,.167,.035,.103,'steel',9)
     cyl(x,y,1.354,.032,.082,'brass',10)
     for zz in [.418,1.163]:rod((x,y-.036,zz),(x,y+.036,zz),.032,'titanium',9)
    tubepts([(x,.009+.169*cos(u),1.474+.174*sin(u))for u in seq(0,pi,12)],.025,'chrome',9)
    if not i%2:
     for u in [-.146,.156]:
      rod((x,u-.024,.102),(x,u+.024,.102),.089,'rubber',12)
      rod((x,u-.033,.102),(x,u+.032,.102),.051,'frost',10)
     rod((x,-.152,.143),(x,.154,.143),.043,'steel',10)
    if i<17:
     for m in [-1,1]:
      for yy in [-.123,.141]:
       beam((x,yy+m*.018,.799+m*.425),(x+2*dx,yy+m*.018,.799-m*.425),.029,.046,'chrome')
     rod((x+dx,-.176,.8),(x+dx,.19,.8),.028,'steel',9)
   for x in [-3.243,3.375]:
    box(x,.02,.124,.344,.443,1.234,'chrome')
    box(x,-.221,.281,.258,.057,.97,'titanium')
    box(x,-.244,.979,.278,.073,.321,'iron')
    txt('三中',x,-.286,1.136,.224,.127,'led','bold',.01)
    box(x,.021,1.358,.315,.414,.066,'darkalu')
    for xx in [-.099,.098]:
     rod((x+xx,-.233,.124),(x+xx,.233,.124),.101,'rubber',14)
     rod((x+xx,-.239,.124),(x+xx,-.246,.124),.054,'chrome',9)
  zone(I+'/I1   大门 · 石材门架与校徽')
  with part('旗阵 · 七面红旗与国旗'):
   for i in range(7):
    xx=(i-3)*.859+.214;hh=2.837 if i==3 else 2.432+.022*sin(i*3)
    cyl(xx,.353,5.17,.015,hh,'chrome',10)
    orb(xx,.353,5.176+hh,.03,.031,.037,'gold',2)
    flag_wave(xx,.353,5.053+hh,1.715 if i==3 else 1.397,[-107,-125,-111,-140,-109,-125,-117][i],i==3,ripple=1.12,slack=[.844,.673,.924,.693,.721,.641,.767][i])
gate_front()
def spheres(x,y,z):
 cyl(x,y,z,.33,.061,'granite',32)
 cyl(x,y,z+.061,.31,.054,'steps',32,.252)
 orb(x,y,z+.338,.278,.278,.278,'marble',3)
 for j in [-1,1]:
  t=j*pi*.491
  for u in range(2):
   a=t+u*.401
   ring(x,y,z+.411,.265,.012,'pavered',degrees(a),degrees(a+.157),5,.024)
def entrance_road():
 zone(I+'/I3   校前区与斜坡路')
 with part('校门前 · 禁停网格、止车球和限速牌'):
  with frame(IX,IY,GZ+.004,IR):
   box(0,-5.548,-.399,17.64,11.082,.408,'tarmac')
   box(5.867,-4.772,-.058,2.882,10.186,.105,'pave2')
   for x in [-5.513,4.24]:
    box(x,-4.582,.008,.149,9.214,.009,'yellowline')
    for y in [-1.093,-2.681,-4.322,-6.146,-7.422]:spheres(x+.446*(1 if x>0 else -1),y,.037 if x>0 else .016)
   box(2.198,-1.332,.008,.963,.768,.009,'pavered')
   rect(2.198,-1.332,.016,.982,.739,.027,.012,'steel')
   for i in range(6):box(2.198,-1.583+.098*i,.019,.896,.021,.001,'slate')
   # yellow crosshatched area on asphalt
   xmin=-5.387;xmax=4.112;ymin=-8.335;ymax=-1.951
   rectline((xmin+xmax)/2,(ymin+ymax)/2,.024,xmax-xmin,ymax-ymin,.121,'yellowline')
   for sign in [-1,1]:
    for x in seq(xmin-ymax+ymin+1.04,xmax,12):
     a=max(x,xmin);b=min(x+ymax-ymin,xmax)
     if b-a<.22:continue
     y0=a-x+ymin if sign==1 else ymax-a+x
     y1=b-x+ymin if sign==1 else ymax-b+x
     line(a,y0,b,y1,.0245+sign*.00035,.099,'yellowline')
   for y in [-1.426,-.961,-.516]:
    for i in range(12):box(-3.077+i*.566,y,.013,.356,.037,.018,'stripe')
   cyl(-5.235,-.481,.002,.062,5.986,'porcelain',12,.041)
   rod((-5.238,-.482,5.387),(-6.755,-.782,5.821),.047,'alum',9)
   box(-6.81,-.767,5.817,.542,.347,.114,'frost')
   box(-6.811,-.771,5.773,.466,.312,.049,'lamp')
   box(-5.618,-.485,3.196,.771,.069,1.451,'navy')
   box(-5.617,-.525,3.214,.739,.029,1.417,'milk')
   box(-5.615,-.546,3.229,.704,.021,1.382,'navy')
   txt('进入校园  减速慢行',-5.861,-.573,3.919,.127,1.278,'chalk','bold',.012,vert=True)
   for zz in [4.297,3.706]:
    rod((-5.506,-.566,zz),(-5.506,-.581,zz),.215,'chalk',24)
    hoopXZ(-5.506,-.591,zz,.178,.022,'red',26)
   txt('5',-5.502,-.611,3.736,.151,.181,'black','bold',.008)
   txt('km/h',-5.503,-.611,3.606,.216,.041,'black','bold',.008)
   box(-5.536,-.604,4.257,.113,.021,.086,'black')
   extrudeXZ([(-5.529,4.271),(-5.411,4.398),(-5.411,4.192),(-5.529,4.302)],-.602,.016,'black')
   beam((-5.63,-.632,4.429),(-5.371,-.632,4.168),.022,.036,'red')
   txt('禁止鸣笛',-5.506,-.579,4.014,.312,.074,'chalk','bold',.012)
   txt('限速5km/h',-5.507,-.579,3.397,.433,.077,'chalk','bold',.012)
 with part('入校路 · 上坡地面与人行带'):
  def pt(y,u,zoff=0.):return(streetX(y)+u,y,grade(y)+zoff)
  def lane(y0,y1,u,v,z,mat,h=0):
   if h:
    ps=[pt(y0,u,z),pt(y0,v,z),pt(y1,v,z),pt(y1,u,z)]
    geom([(a,b,c-h)for a,b,c in ps]+ps,BOXF,mat)
   else:face([pt(y0,u,z),pt(y0,v,z),pt(y1,v,z),pt(y1,u,z)],mat)
  for i,y0 in enumerate(seq(-35.322,60.401,45)[:-1]):
   y1=y0+95.723/44
   lane(y0,y1,-5.861,5.152,.012,'tarmac',.405)
   if i>2:
    lane(y0,y1,-5.617,-3.291,.113,'walk',.139)
    lane(y0,y1,3.21,4.86,.124,'walk',.169)
    lane(y0,y1,-3.34,-3.22,.14,'marble',.121)
    lane(y0,y1,3.216,3.326,.146,'marble',.129)
   for a0 in [-2.972,2.947]:lane(y0,y1,a0,a0+.077,.025,'stripe')
   if i%2==1 and i>2:lane(y0,y1,-.045,.045,.033,'yellowline')
   if i%5==3:
    for sign in [-1,1]:lane(y0,y0+.585,sign*3.05-.17,sign*3.05+.173,.036,'storm')
  for y in [-21.702,11.623,42.867]:
   with frame(streetX(y),y,grade(y)+.046,-2.061):
    for k in range(16):
     box(-2.807+k*.378,0,.0,.361,.263,.041,'yellowline'if k%2 else 'black')
  # upper fork to the square and the rear of the school
  slab([(-98.891,53.408),(-90.14,53.337),(-79.667,55.14),(-77.321,66.372),(-98.636,68.906)],-.23,.414,'tarmac')
  for x in [-88.431,-92.617,-96.261]:
   box(x,58.326,.185,.092,3.051,.008,'stripe')
 with part('两侧文化墙、宣传橱窗与沿途红旗'):
  for s in [-1,1]:
   start=(-34.26 if s<0 else -28.976)
   end=54.78;nn=round((end-start)/4.15)
   for i in range(nn):
    y0,y1=start+(end-start)*i/nn,start+(end-start)*(i+1)/nn
    y=(y0+y1)*.5;zc=grade(y)
    x=streetX(y)+(-5.268 if s<0 else 4.414)
    ww=y1-y0
    theta=90*(-s)-2.061
    tall=3.338 if s<0 else max(3.668,1.811-zc)
    with frame(x,y,zc,theta):
     box(0,.147,-.513,ww+.014,.424,tall+.511,'old'if s<0 else 'tile2')
     box(0,.155,tall,ww+.114,.567,.145,'parapet')
     box(0,.015,.087,ww+.028,.228,.464,'slate')
     box(-ww/2,-.026,-.17,.233,.54,tall+.418,'rust' if s<0 else 'tile')
     box(-ww/2,-.033,tall+.213,.311,.639,.138,'marble')
     if s>0:
      box(0,-.128,.664,ww-.237,.152,2.33,'ironred')
      box(0,-.217,.732,ww-.363,.121,2.179,'paper')
      box(0,-.288,2.563,ww-.437,.031,.292,'red'if i%3 else'azur')
      if i<5 or i%4==0:
       txt(['校园文化','优秀习作','社团风采','书香校园','体育天地'][i%5],0,-.311,2.699,1.374,.187,'paper','bold',.021,res=2)
      for j in range(4):
       poster((j-1.5)*(ww-.513)*.25,-.287,1.679,(ww-.646)*.24,1.46,'cream','sky'if (j+i)%3 else 'red','',rows=8)
      box(0,-.094,3.038,ww-.22,.753,.119,'reddark')
     elif i%2:
      box(0,-.101,.844,ww-.471,.129,1.722,'cream')
      box(0,-.184,2.257,ww-.598,.053,.218,'darkrust')
      for j in [-1,0,1]:
       poster(j*1.007,-.188,1.579,.813,1.11,'paper','teal','',rows=7)
     else:
      for k in range(10):box(0,-.091,.71+.247*k,ww-.26,.034,.049,'terracotta')
    cyl(x+.062*s,y,zc+tall,.021,1.46,'chrome',8)
    flag_wave(x+.062*s,y,zc+tall+1.438,1.242,-129+9*sin(i*.37),False,slack=.29+.148*sin(.623*i))
    if i%4==2:
     with frame(x-s*.598,y,zc+.119,180 if s>0 else 0):lamp_post(0,0,0,5.171)
    if s==1 and i%2==1:
     tree(x+1.613,y,max(-.098,zc+.03),rnd(10.78,15.991),'camphor',.994,'入校大道')
    if s==-1 and i%3==1:
     tree(x-1.061,y,zc,rnd(8.034,12.277),'camphor',1.148,'入校大道')
  for y in [-30.536,-25.637,-17.454,-10.499,8.34,17.977,32.88]:
   if y<-26:continue
   with frame(streetX(y)-4.271,y,grade(y)+.133):
    rim_planter(0,0,0,.469,.408,'terra','brickEdge')
    bush(0,0,.389,.784,.949,'shrub')
entrance_road()
