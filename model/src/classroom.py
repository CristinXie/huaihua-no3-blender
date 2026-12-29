# SPDX-License-Identifier: GPL-3.0-or-later
# Classroom kit. The open example is the westmost second-storey classroom.
def textbook(x,y,z,w,d,h,a=0,m=None,full=True):
 if m is None:m=pick(BOOK)
 with frame(x,y,z,a):
  if full:
   box(0,0,.002,w-.004,d-.007,h-.004,'paper')
   box(0,0,0,w,d,.0023,m);box(0,0,h-.0023,w,d,.0026,m)
   box(-w/2+.002,0,0,.005,d,h,m)
   box(0,d*.185,h+.0004,w*.71,.009,.00063,'paper')
  else:box(0,0,0,w,d,h,m)
def open_notes(x,y,z,a=0,w=.161,d=.218):
 with frame(x,y,z,a):
  for s in [-1,1]:
   box(s*w*.5,0,0,w-.001,d,.009,'paper')
   for i in range(13):
    box(s*w*.5,-d*.387+i*d*.064,.0091,w*.85,.00089,.00048,'wine2')
   box(s*w*.5,d*.379,.0093,w*.47,.003,.0008,'win3')
  rod((-.006,-d/2,.005),(-.006,d/2,.005),.004,'linen',5)
def bottle(x,y,z,mat='seatcyan',h=.212):
 cyl(x,y,z,.035,h*.844,mat,14,.033);cyl(x,y,z+h*.84,.033,h*.086,'chrome',14,.025)
 cyl(x,y,z+h*.923,.031,h*.119,mat,14)
 cyl(x,y,z+.013,.0358,.011,'alum',12)
def satchel(x,y,z,m='navy'):
 # Fabric bag with handle, pocket, zip and straps
 with frame(x,y,z):
  slab(rounded(0,0,.327,.175,.043,3),.021,.351,m)
  orb(0,0,.365,.161,.086,.083,m,2)
  slab(rounded(0,-.093,.27,.071,.021,3),.051,.18,'darkalu')
  box(0,-.132,.216,.242,.008,.012,'titanium')
  box(-.054,-.133,.203,.016,.006,.031,'frost')
  for s in [-1,1]:box(.129*s,0,-.001,.041,.097,.027,'rubber')
  for s in [-1,1]:
   beam((s*.065,.064,.391),(s*.127,.128,.164),.031,.031,'rubber')
   beam((s*.127,.128,.164),(s*.133,.068,.067),.032,.018,'rubber')
  tubepts([(xx,0,zz)for xx,zz in arc(0,.421,.057,0,180,10,.045)],.008,'black',6)
def school_desk(color='dblue',fine=False):
 # Paired C-frame tube stand, hanging basket and moulded chair
 if fine:
  slab(rounded(0,0,.621,.445,.035,5),.734,.038,color)
  slab(rounded(.21,.162,.144,.025,.009,3),.7718,.0013,'seatblue'if color=='dblue'else 'wood')
 else:box(0,0,.737,.625,.445,.036,color)
 box(0,0,.564,.533,.335,.032,'pipe')
 box(0,.157,.597,.531,.027,.143,'pipe')
 for k in [-1,1]:
  xx=.267*k
  box(xx,0,.59,.031,.342,.147,'pipe')
  box(xx,.043,.086,.047,.087,.529,'pipe')
  box(xx,.019,.023,.052,.41,.049,'steel')
  for v in [-.199,.239]:box(xx,v,.009,.062,.058,.067,'rubber')
  if fine:
   box(xx,.045,.371,.056,.1,.242,'alum')
   for v in [.413,.466,.515]:rod((xx,-.022,v),(xx,-.003,v),.0068,'steel',6)
   beam((xx,.022,.378),(xx,.163,.565),.024,.018,'pipe')
 if fine:
  for j in range(2):textbook(-.09,.001,.598+.023*j,.237,.308,.022,m=pick(BOOK))
  for i in range(7):
   x=-.207+.069*i
   polyline([(x,-.091,.177),(x,.133,.177),(x,.155,.265)],.0056,'titanium',6)
  for y in [-.096,.13]:rod((-.27,y,.176),(.27,y,.176),.011,'pipe',7)
  rod((-.27,.15,.261),(.27,.15,.261),.01,'pipe',7)
 else:box(0,.128,.159,.53,.034,.031,'pipe')
def school_chair(color='seatblue',fine=False):
 if fine:slab(rounded(0,0,.387,.389,.049,4),.418,.033,color)
 else:box(0,0,.415,.39,.388,.038,color)
 for k in [-1,1]:
  x=k*.152
  if fine:
   for s in [-1,1]:
    rod((x*1.104,s*.159,.032),(x,s*.121,.419),.015,'pipe',7)
    cyl(x*1.104,s*.159,0,.021,.047,'rubber',7)
   rod((x,-.134,.383),(x,-.201,.812),.0151,'pipe',8)
  else:
   box(x,0,.016,.037,.298,.037,'steel')
   box(x,-.052,.046,.038,.055,.389,'pipe')
   box(x,-.179,.415,.029,.028,.32,'pipe')
 if fine:
  rod((-.15,.098,.407),(.15,.098,.407),.016,'pipe',7)
  rod((-.15,-.125,.403),(.15,-.125,.403),.014,'pipe',7)
  extrudeXZ([(-.195,.621),(-.174,.575),(.174,.575),(.195,.621),(.195,.753),(-.195,.753)],-.206,.042,color)
  for xx in [-.15,.15]:
   box(xx,-.205,.748,.09,.035,.061,color)
   rod((xx,-.221,.686),(xx,-.231,.686),.009,'frost',8)
  box(0,-.205,.799,.372,.039,.047,color)
  for xx in seq(-.12,.12,6):box(xx,-.227,.611,.006,.014,.088,'dblue')
 else:box(0,-.2,.575,.387,.04,.228,color)
def desk_items(i):
 n=RNG.randint(2,7)
 for j in range(n):
  w=rnd(.143,.207);d=rnd(.2,.28)
  textbook(-.174+rnd(-.011,.011),.043+rnd(-.016,.016),.7723+j*.022,w,d,.022,rnd(-7.6,7.7),pick(BOOK))
 if i%3:
  for it in range(3):
   box(-.173,.04-.013*it,.7725+n*.022,.09 if it==0 else .054,.006,.0012,'paper')
 if i%4!=0:
  open_notes(.118,-.048,.773,rnd(-6,6),.143,.221)
  beam((.134,-.119,.786),(.193,-.021,.786),.006,.005,pick(['black','sky','red']))
 else:
  textbook(.095,-.05,.773,.183,.246,.01,-7,'paper')
 if i%2:bottle(.228,.134,.773,pick(['teal','green','chalk','dOrange','sky','deepred','seatcyan','darkalu']),rnd(.166,.256))
 else:
  with frame(.076,.132,.773,5):slab(rounded(0,0,.201,.059,.019,3),0,.036,pick(['navy','cream','mint','dOrange']))
 if i%3==0:cyl(-.23,.167,.772+n*.022,.032,.065,'cream',9)
def fan(radius=.5,blade='milk'):
 rod((0,0,0),(0,0,-.286),.016,'steel',10)
 cyl(0,0,-.062,.081,.062,'porcelain',14,.116)
 cyl(0,0,-.34,.101,.12,'alum',18)
 cyl(0,0,-.367,.058,.046,'steel',12,.104)
 for s in [0,120,240]:
  with frame(0,0,-.316,s):
   slab([(.055,-.032),(radius-.055,-.105),(radius,-.083),(radius,.044),(.08,.048)],0,.012,blade)
def wallfan(x,y,z):
 with frame(x,y,z):
  box(0,0,0,.16,.043,.263,'storm')
  beam((0,-.01,.03),(0,-.237,.218),.055,.059,'darkalu')
  rod((0,-.17,.226),(0,-.316,.226),.077,'darkalu',15)
  for r in [.093,.163,.235,.275]:hoopXZ(0,-.389,.226,r,.005,'iron',28)
  for t in seq(0,tau,20)[:-1]:
   rod((0,-.405,.226),(.269*cos(t),-.381,.226+.269*sin(t)),.003,'titanium',4)
  for t in [0,2*pi/3,4*pi/3]:
   p=[(.039,-.036),(.199,-.085),(.236,-.022),(.186,.055),(.046,.042)]
   extrudeXZ([(x*cos(t)-v*sin(t),.226+x*sin(t)+v*cos(t))for x,v in p],-.32,.017,'darkalu')
  rod((0,-.381,.226),(0,-.434,.226),.04,'steel',14)
def wallclock(x,y,z,r=.21):
 rod((x,y,z),(x,y-.061,z),r,'darkalu',46)
 rod((x,y-.057,z),(x,y-.071,z),r*.894,'chalk',46)
 for i in range(12):
  t=tau*i/12
  rod((x+r*.71*cos(t),y-.074,z+r*.71*sin(t)),(x+r*.842*cos(t),y-.074,z+r*.842*sin(t)),r*.020,'black',5)
 for length,angle,m in [(.68,36,'iron'),(.48,144,'iron'),(.79,-72,'red')]:
  t=radians(angle);rod((x,y-.08,z),(x+r*length*cos(t),y-.08,z+r*length*sin(t)),.0061,m,6)
 rod((x,y-.077,z),(x,y-.09,z),.016,'gold',9)
def star(x,y,z,r,m='yellow',roll=0):
 pts=[]
 for i in range(10):
  t=radians(roll)+pi*.5+i*pi/5;R=r*(.381966 if i%2 else 1.)
  pts.append((x+R*cos(t),z+R*sin(t)))
 extrudeXZ(pts,y,.002,m)
def flagboard(x,y,z,w=.76):
 h=w*2/3
 box(x,y,z-h/2,w,.015,h,'red')
 star(x-w*.333,y-.011,z+h*.25,h*.148)
 for i,j in [(10,2),(12,4),(12,7),(10,9)]:star(x+(i/30-.5)*w,y-.011,z+(.5-j/20)*h,h*.05,'yellow',degrees(atan2(j-5,5-i))-90)
def drape(x,y,z,w,h,n=14,mat='silk',s=1):
 v=[];f=[]
 for j in range(8):
  for i in range(n*4+1):
   t=i/(n*4);k=j/7
   u=sin(k*pi)*.12+(1-k)*.045
   v.append((x+(t-.5)*w*(1-u)+s*w*(.18*sin(k*pi)-.07*k),y-.042*sin(t*n*tau+.1*j)-.022*sin(k*pi),z+k*h+.021*cos(t*n*pi)*(1-k)))
 for j in range(7):
  for i in range(n*4):
   j0=j*(n*4+1)+i
   f.append((j0,j0+1,j0+2+n*4,j0+1+n*4))
 geom(v,f,mat,True)
def board_unit(detailed=True,w=4.87,z=1.034):
 box(0,0,z-.053,w+.17,.118,1.59,'brass')
 box(0,-.071,z,w,.076,1.483,'blackboard')
 for i,x in enumerate(seq(-w/2,w/2,5)):
  box(x,-.124,z-.011,.053,.053,1.517,'boardrim')
 for h in [z-.016,z+1.49]:box(0,-.12,h,w+.125,.098,.05,'boardrim')
 box(0,-.137,z-.078,w+.12,.18,.063,'titanium')
 box(0,-.037,z-.19,.064,.07,.186,'steel')
 if not detailed:return
 for j,m in enumerate(['porcelain','yellow','petal','mint','chalk','chalk']):
  x=-1.68+j*.191
  rod((x,-.185,z-.032),(x+.094,-.185,z-.032),.011,m,7)
 box(1.26,-.163,z-.048,.18,.074,.035,'black')
 box(1.26,-.163,z-.013,.18,.073,.019,'wood')
 # An actual sine curve chalk diagram, arranged between the sliding board dividers.
 yy=-.115
 for s,xx,zz,ww,hh,cc in [('正弦函数',-1.795,2.265,.86,.182,'ivory'),('图象与性质',-1.792,1.986,.94,.166,'chalk'),('y = sin x',-1.804,1.603,.91,.159,'chalk'),('定义域  R',.616,2.25,.87,.138,'chalk'),('值域',.552,1.951,.472,.139,'ivory'),('[-1, 1]',.582,1.722,.653,.149,'chalk'),('周期   2π',.625,1.388,.874,.139,'chalk'),('思考',1.781,2.242,.648,.165,'ivory'),('y = cos x',1.813,1.87,.928,.156,'chalk')]:
  txt(s,xx,yy,zz,ww,hh,cc,'kai'if 'π'not in s else 'song',.005,res=3)
 for x1,z1,x2,z2 in [(-1.108,1.8,-.061,1.8),(-.633,1.316,-.633,2.335),(-.061,1.8,-.113,1.835),(-.061,1.8,-.113,1.765),(-.633,2.335,-.60,2.279),(-.633,2.335,-.67,2.279)]:
  rod((x1,yy,z1),(x2,yy,z2),.005,'chalk',5)
 pts=[(-.633+.487*t,yy-.001,1.8+.299*sin(2*pi*t)) for t in seq(-.956,1.,55)]
 polyline(pts,.008,'ivory',5)
 for x,z0,tx in [(-.162,1.731,'x'),(-.536,2.337,'y'),(-.707,1.702,'O')]:txt(tx,x,yy,z0,.055,.07,'chalk','song',.003)
 box(-1.757,-.115,2.107,.929,.004,.009,'ivory')
def poster(x,y,z,w,h,base='cream',head='red',title='',body='steel',rows=8):
 box(x,y,z-h/2,w,.019,h,base)
 if head:
  box(x,y-.014,z+.28*h,w*.86,.01,.1*h,head)
 if title:txt(title,x,y-.023,z+.331*h,w*.64,min(w*.65/len(title),h*.079),'chalk','bold',.005,res=2)
 if title in ('课程表','值日表','学习园地','公约','奖状','班务'):
  for _ in range(rows):rnd(0,1)
  table_poster(x,y,z,w,h,title,head)
 elif rows:
  for t in seq(z-.37*h,z+.201*h,rows):
   wd=w*rnd(.59,.85)
   box(x-.41*w+wd/2,y-.012,t,wd,.01,.011*h,body)
def podium():
 box(0,3.414,0,5.432,1.453,.134,'wood2')
 box(0,3.42,.122,5.47,1.47,.052,'honey')
 box(0,2.667,.091,5.44,.024,.031,'brass')
 box(.104,3.092,.174,1.52,.629,.118,'darkwood')
 box(.104,3.092,.27,1.447,.57,.791,'wood2')
 box(.104,3.092,1.048,1.609,.695,.044,'board')
 box(.104,2.751,.409,1.185,.038,.523,'board')
 for i in [-1,1]:
  box(.104+.646*i,2.774,.297,.041,.072,.709,'brass')
 box(.104,2.748,1.106,1.623,.043,.094,'wood2')
 study_notes(.243,3.082,1.0928,184,True)
 gelpen(.312,3.079,1.1019,167.4,'mathrust')
 hardcover(-.529,3.209,1.092,.175,.24,.028,3.682,0,True)
 bottle(.69,3.13,1.093,'wine2',.25)
 cyl(.595,2.87,1.102,.064,.026,'black')
 rod((.595,2.87,1.12),(.48,3.017,1.44),.009,'iron',8)
 rod((.48,3.017,1.44),(.48,3.109,1.47),.023,'rubber',10)
run('study')
def furniture():
 for j,c in enumerate(['dblue','honey']):
  with asset('desk'+str(j),'可调式课桌 · '+['蓝色','木色'][j],.0038):school_desk(c,True)
  with asset('chair'+str(j),'学生椅 · '+['蓝色','木色'][j],.0029):school_chair('seatblue'if not j else 'honey',True)
 for j in range(24):
  with asset('notes'+str(j),'课本、笔记与水杯 '+str(j+1)):desk_items(j)
 for j,c in enumerate(['navy','darkalu','deepred','black']):
  with asset('bag'+str(j),'帆布书包 '+str(j+1)):satchel(0,0,0,c)
 with asset('fan','吊扇'):fan(.491)
 for j in range(2):
  with asset('studentgroup'+str(j),'课桌椅 · 四组八列  /  '+['蓝色','木色'][j]):
   for y in seq(-3.04,2.03,7):
    for x in [-3.365,-2.697,-1.422,-.754,.553,1.221,2.46,3.129]:
     with frame(x,y,0):
      school_desk('dblue' if j==0 else 'honey')
      with frame(0,-.353,0):school_chair('seatblue'if not j else 'honey')
      if RNG.random()>.35:
       for n in range(RNG.randrange(1,5)):textbook(-.16,.04,.773+n*.026,.196,.242,.026,rnd(-.6,.6),pick(BOOK),False)
       textbook(.09,-.027,.773,.208,.234,.014,rnd(-5,5),'paper',False)
 with asset('regular','标准教室 · 前后黑板 / 讲台 / 照明 / 窗帘'):
  with frame(0,4.362,.003):board_unit(False)
  box(0,3.651,.008,4.86,1.316,.127,'wood')
  box(.008,3.303,.139,1.442,.621,.83,'wood2')
  box(0,3.299,.965,1.496,.671,.061,'wood')
  box(0,-4.29,1.047,5.82,.05,1.377,'blackboard')
  for x in [-2.94,2.94]:box(x,-4.268,1.04,.045,.084,1.399,'boardrim')
  for z in [1.026,2.413]:box(0,-4.268,z,5.898,.084,.048,'boardrim')
  for xx in [-2.7,0,2.7]:
   for yy in [-2.7,.034,2.69]:fluoro(xx,yy,3.511,1.243,.145)
  for yy in [-1.69,1.619]:
   for xx in [-1.34,1.355]:
    with frame(xx,yy,3.516,RNG.randint(0,360)):fan(.471)
  for s in [-1,1]:
   with frame(-4.059,s*1.961,0,-90):
    drape(-1.49,0,.428,.547,2.578,5,'silk',-1)
    drape(1.438,0,.428,.524,2.578,5)
  flagboard(0,4.382,2.861,.68)
def lesson():
 with part('204 · 讲台与推拉黑板',.0024):
  with frame(0,4.36,0):board_unit()
  with frame(0,.218):podium()
 with part('204 · 班级布置与课程表'):
  flagboard(0,4.404,2.892,.85)
  signrow('志存高远',-1.581,4.407,2.931,.407,.304,'deepred','kai',.018)
  signrow('脚踏实地',1.581,4.407,2.931,.407,.304,'deepred','kai',.018)
  wallclock(2.572,4.394,2.872,.183)
  box(-3.158,4.392,1.073,1.052,.047,1.441,'boardrim')
  box(-3.158,4.358,1.087,.99,.039,1.408,'mint')
  for s in [-1,1]:
   poster(-3.17+s*.231,4.325,1.643,.411,.665,'paper','sky','课程表'if s<0 else'值日表','steel',11)
  poster(-3.168,4.324,2.226,.872,.367,'cream',None,rows=0)
  txt('静 以 修 身',-3.174,4.296,2.216,.744,.166,'darkwood','kai',.006)
  poster(3.069,4.367,1.789,.734,1.35,'paper','deepred','学习园地','iron',14)
  poster(3.764,4.382,1.79,.433,.613,'ivory','red','公约','iron',5)
  # Side speakers, air conditioning, folded curtains
  for s in [-1,1]:
   x=3.911*s
   box(x,4.338,2.583,.307,.201,.426,'darkalu')
   for zr,r in [(2.711,.101),(2.901,.056)]:
    rod((x,4.233,zr),(x,4.202,zr),r,'black',16)
    rod((x,4.199,zr),(x,4.193,zr),r*.42,'storm',12)
   wallfan(3.155*s,4.322,2.715)
  with part('204 · 后墙板报与奖状'):
   with frame(0,-4.324,0,180):
    box(0,0,.957,5.97,.073,1.496,'boardrim')
    box(0,-.038,.996,5.89,.028,1.415,'blackboard')
    for k in range(8):
     poster(-2.485+.71*k,-.03,2.755,.59,.385,'ivory','red','奖状','board',3)
    for k in [-2.355,-1.868,1.876,2.354]:
     poster(k,-.065,1.78,.383,.591,'paper',None,'','slate',9)
    txt('学而时习之',0,-.064,1.755,2.58,.396,'ivory','kai',.008)
  # Drawer cabinet, learning materials and a water dispenser.
  box(-3.51,4.049,.007,1.169,.543,.81,'honey')
  for j in range(3):
   box(-3.51,3.759,.052+j*.254,1.12,.051,.224,'wood')
   box(-3.51,3.714,.183+j*.254,.259,.057,.029,'chrome')
  for k in range(8):textbook(-3.78,4.061,.817+.025*k,.23,.33,.025,rnd(-2,4))
  for k in range(9):box(-3.439+.05*k,4.093,.817,.043,.226,rnd(.247,.305),pick(BOOK))
  with frame(0,.111):
   box(3.8,4.036,.01,.44,.434,1.062,'milk');box(3.8,3.821,.439,.308,.035,.415,'darkalu')
   for s in [-1,1]:box(3.8+s*.071,3.785,.759,.027,.084,.064,'sky'if s<0 else'red')
   cyl(3.8,4.035,1.07,.141,.105,'sky',17,.191)
   cyl(3.8,4.035,1.175,.192,.35,'blueflat',17)
   cyl(3.8,4.035,1.522,.192,.061,'blueflat',17,.137)
   for h in [1.241,1.438]:cyl(3.8,4.035,h,.2,.026,'seas',17)
 with part('204 · 地砖、窗帘与空调'):
  for xx in seq(-4.2,4.2,15):line(xx,-4.421,xx,4.421,.0016,.0062,'pavegrey')
  for yy in seq(-4.20,4.20,15):line(-4.21,yy,4.21,yy,.0017,.0062,'pavegrey')
  for j in [-1,1]:
   with part('204 · 北窗布帘' if j<0 else '204 · 廊侧布帘'):
    with frame(j*(4.048 if j<0 else 4.071),0,0,-90*j):
     # interior face is local -Y
     rod((-4.17,.014,3.098),(4.17,.014,3.098),.021,'chrome',12)
     if j<0:
      for x,w,s in [(-3.841,.655,-1),(-2.94,1.06,-1),(-.621,.607,-1),(.651,.59,1),(3.089,1.007,1),(3.851,.56,1)]:
       drape(x,-.007,.434,w,2.64,round(w*11),'silk',s)
     else:
      for x,w,s in [(-2.55,.41,-1),(-.34,.434,1),(.32,.394,-1),(2.46,.446,1)]:
       drape(x,-.016,.684,w,2.378,5,'silk',s)
     if j<0:
      wallfan(0,.133,2.696)
      box(0,.141,1.127,.299,.043,1.382,'wood')
      box(0,.112,1.149,.261,.019,1.339,'paper')
      txt('惜寸阴',0,.094,1.826,.176,1.081,'deepred','kai',.01,vert=True)
  box(0,0,3.504,8.398,8.813,.021,'whitewall')
  for i in [-3.091,3.091]:box(0,i,3.472,8.41,.107,.04,'linen')
  with frame(3.598,-4.214,0,180):
   box(0,.046,.0,.614,.36,1.915,'porcelain')
   blind(0,-.139,1.425,.541,.428,'milk',12)
   blind(0,-.139,.163,.529,.512,'alum',12)
   box(0,-.139,.993,.389,.037,.166,'darkalu')
   txt('26°',0,-.164,1.073,.098,.048,'lamp','bold',.005)
 with part('204 · 吊灯与幕布支架',.004):
  for xx in [-2.671,0,2.671]:
   for yy in [-2.617,.143,2.71]:fluoro(xx,yy,3.511,1.318,.157)
  for xx in [-1.34,1.34]:
   for yy in [-1.583,1.52]:
    cyl(xx,yy,3.334,.016,.192,'steel',9)
    with frame(xx,yy,3.355,rnd(-50,50)):fan(.524,'alum')
  for xx in [-1.4,1.4]:fluoro(xx,3.72,3.449,1.312,.283)
  box(0,1.756,2.997,.37,.322,.159,'alum');cyl(0,1.756,3.153,.032,.35,'steel',8)
  rod((.061,1.911,3.061),(.061,1.952,3.061),.048,'darkalu')
  rod((.061,1.948,3.061),(.061,1.961,3.061),.036,'seas')
def example_room():
 zone(colA(2,'204  详模教室 /讲台与软装'))
 with frame(AX+bay(-4),158.73,AZ,-90):
  lesson()
  lecture_extras()
  zone(colA(2,'204  详模教室 /课桌与学生椅'))
  for j,y in enumerate(seq(-3.04,2.03,7)):
   for i,x in enumerate([-3.365,-2.697,-1.422,-.754,.553,1.221,2.46,3.129]):
    k=j*8+i+1
    dx=x+rnd(-.012,.013);dy=y+rnd(-.0049,.0049);a=rnd(-1.22,1.22)
    if k==18:dx=x;dy=y;a=0
    with frame(dx,dy,0,a):
     inst('desk0',0,0,0,name='204 课桌 %02d'%k)
     inst('chair0',rnd(-.019,.019),rnd(-.346,-.319),0,rnd(-3.1,3.1),name='204 座位 %02d'%k)
     if (k%11!=0):
      inst('notes'+str(0 if k==18 else (i*7+j*5)%23+1),0,0,0,name='桌面 · 第 %02d 席'%k,col=colA(2,'204  详模教室 /书本与文具'))
     if k in [3,7,15,18,20,30,34,43,44,47,51]:
      inst('bag'+str(k%4),-.544 if i%2==0 else .552,-.103,.009,rnd(-35,25),col=colA(2,'204  详模教室 /书本与文具'))
  for xx in [-2.526,0,2.526]:
   for yy in [-2.559,.114,2.695]:
    area_light('204 · 双管灯',(xx,yy,3.211),(xx,yy,0),27.,1.294,.253,'FFF7EA',M+'/主楼')
  area_light('204 · 黑板洗光',(0,3.608,3.065),(0,4.291,1.699),29,3.759,.216,'FFF3DC',M+'/主楼')
  area_light('204 · 窗边柔光',(-3.881,0,2.07),(2,0,1.1),116,1.866,5.673,'EBF6FF',M+'/主楼')
  area_light('204 · 天花反射',(0,-.311,2.681),(0,-.311,3.542),103,5.692,5.331,'FFF4E0',M+'/主楼')
def typical_rooms():
 for f in range(2,7):
  zone(colA(f,'普通教室 · 课桌椅与设备'))
  for q in [-4,-3,-2,-1,1,2,3,4]:
   if q in [-4,-3,-2] and f==2:continue
   x=AX+bay(q);v=fz(f)
   label=str(f*100+(abs(q)if q<0 else q+4))
   inst('regular',x,158.73,v,-90,name=label+' · 教室设施')
   inst('studentgroup'+str((abs(q)+f//3)%2),x,158.73,v,-90,name=label+' · 56席')
  for i in range(3):
   x=15.037;y=151.36-(4.573+9.142*i)
   inst('regular',x,y,fz(f),180,scale=(.928,1,1),name='东翼教室 · '+str(i+1))
   inst('studentgroup'+str(i%2),x,y,fz(f),180,scale=(.94,1,1))
 for s in [-1,1]:
  for f in range(1,4):
   h=fz(f)+3.08
   area_light('休息平台 · 间接光',(AX+s*CORE,161.501,h+.30),(AX+s*CORE,162.674,h+1.985),39.,1.257,.395,'FFFBF2',M+'/主楼')
   area_light('楼梯下行照明',(AX+s*CORE,155.067,h),(AX+s*CORE,157,h-2.62),38.,1.45,.285,'FFF7E9',M+'/主楼')
furniture();example_room();typical_rooms()
def enrich_school():
 for sg in [-1,1]:
  x=AX+sg*CORE
  for f in range(1,7):
   z=fz(f);hh=fz(f+1)-z;hf=hh*.5
   zone(colA(f,'楼梯与平台'))
   with part('转折梯 · 白瓷墙裙、靠墙扶手与固定座'):
    for s in [-1,1]:
     xx=x+s*1.464
     for j in range(4):
      v=j/3.;yy=155.64+5.03*v
      he=z+(.96+(hf-.03)*v if s<0 else hh+.90+(.03-hf)*v)
      rod((xx,yy,he-.087),(xx+s*.118,yy,he-.087),.015,'titanium',7)
      rod((xx,yy,he-.087),(xx,yy,he),.015,'titanium',7)
      rod((xx+s*.063,yy,he-.088),(xx+s*.097,yy,he-.088),.054,'steel',10)
     if f<=3:
      xx=x+s*1.523
      # diagonal granite skirt follows the flight
      line0=z+(.12 if s<0 else hh+.124)
      ramp(xx-.022,xx+.022,155.64,160.67,line0+.12,z+hf+.262,.16,'pavegrey')
      ramp(xx-.031,xx+.031,155.64,160.67,line0+.021,z+hf+.168,.026,'slate')
      for off in seq(0,7.92,14):box(xx+s*.017,154.771+off,z,.011,.005,1.18,'pavegrey')
      box(xx+s*.023,158.74,z+1.17,.05,8.46,.062,'marble')
      box(xx+s*.02,158.74,z+.621,.019,8.45,.009,'tile2')
     box(x+s*1.506,161.442,z+hf,.11,1.613,.13,'granite')
     rod((x+s*1.464,160.665,z+hf+.93),(x+s*1.464,161.965,z+hf+.93),.036,'chrome',9)
    box(x,162.573,z+hf-.21,3.23,.844,.21,'chip')
    box(x,162.91,z+hf,3.39,.18,.124,'slate')
    box(x,162.91,z+hf+.115,3.356,.226,.26,'milk')
    box(x,162.891,z+hf+.35,3.394,.286,.063,'marble')
    for rail in [.601,.920]:rod((x-1.59,162.77,z+hf+rail),(x+1.59,162.77,z+hf+rail),.026,'steel',9)
    for xx in seq(x-1.514,x+1.514,13):rod((xx,162.78,z+hf+.39),(xx,162.78,z+hf+.942),.012,'titanium',6)
    # curved turn between the inner rails
    tubepts([(x+.088*cos(t),160.67+.088*sin(t),z+hf+.975+.04*cos(t))for t in seq(pi,0,14)],.038,'board',10)
    if f<=3:
     indoor_plant(x+1.166,162.346,z+hf+.005,.873)
     indoor_plant(x-1.163,162.427,z+hf+.005,1.04,'ivory')
     with frame(x-1.526,157.632,z,90):
      box(0,0,2.13,1.392,.084,1.319,'wood')
      box(0,-.048,2.175,1.301,.033,1.229,'paper')
      box(0,-.082,3.186,1.057,.026,.017,'deepred')
      txt('笃 学',0,-.078,2.917,.742,.339,'deepred','kai',.016,res=3)
      txt('学而不思则罔  思而不学则殆',0,-.077,2.539,1.076,.076,'iron','song',.012,res=2)
      txt('论语 · 为政',0,-.077,2.353,.504,.071,'bronze','kai',.01,res=2)
     with frame(x+1.517,156.13,z,-90):
      box(0,0,1.566,.808,.045,.37,'jade')
      txt('文明礼让',0,-.033,1.761,.646,.142,'chalk','bold',.012,res=2)
    if f>=2:
     box(x,155.251,z+.004,3.542,.03,.003,'slate')
     box(x,155.307,z+.005,3.542,.04,.004,'yellowline')
     box(x,155.41,z+.004,3.542,.024,.003,'slate')
 zone(colA(2,'中央门厅'))
 with part('门厅 · 校徽与校训陈列'):
  z=AZ
  emblem(AX,157.295,z+2.032,.308,1)
  txt('怀化市第三中学',AX,157.313,z+.762,2.01,.178,'bronze','song',.026)
  txt('HUAIHUA  NO.3  MIDDLE  SCHOOL',AX,157.306,z+.477,2.37,.094,'bronze','bold',.018,res=3)
  for s in [-1,1]:
   indoor_plant(AX+s*2.786,156.91,z+.02,1.627,'porcelain',43)
   indoor_plant(AX+s*3.21,156.692,z+.02,.977,'ivory')
   x=AX+s*5.13
   txt('校史长廊' if s<0 else '校园文化',x,155.862,z+2.393,1.76,.225,'deepred','kai',.033)
   for i in range(4):
    xx=x-1.32+i*.879
    poster(xx,155.798,z+1.117,.673,.988,'paper','deepred',''if i else '1958','slate',10)
    box(xx,155.78,z+1.671,.62,.033,.201,'sky'if s<0 else'jade')
   with frame(AX+s*3.367,151.09,z,90*s):
    box(0,0,1.166,1.378,.069,.84,'brass')
    box(0,-.044,1.2,1.292,.03,.777,'navy')
    txt('教 学 楼',0,-.072,1.733,.983,.209,'ivory','song',.022)
    txt('二层',0,-.071,1.408,.364,.161,'paper','bold',.013)
  for yy in seq(148.6,157.12,12):line(AX-3.28,yy,AX+3.28,yy,z+.028,.008,'pavegrey')
  for xx in seq(-3.1,3.1,9):line(AX+xx,148.6,AX+xx,157.12,z+.028,.009,'pavegrey')
  box(AX,156.221,z+3.318,5.534,.113,.173,'darkwood')
  for xx in [-1.88,-.94,0,.94,1.88]:
   cyl(AX+xx,156.221,z+3.197,.062,.13,'steel',10)
   cyl(AX+xx,156.221,z+3.188,.056,.01,'lamp',10)
 area_light('主门厅 · 校训投光',(AX,156.112,z+3.112),(AX,157.343,z+1.442),94,4.024,.454,'FFEDC8',M+'/主楼')
 area_light('主门厅 · 漫射补光',(AX,150.132,z+2.831),(AX,156.113,z+1.2),116,3.024,.769,'FFF4D8',M+'/主楼')
 zone(colA(2,'外廊设施与班牌'))
 with part('西廊 · 花盆与班级公示栏'):
  for xx in [AX-26.814,AX-37.93,AX-16.242,AX+16.24,AX+26.814]:
   indoor_plant(xx,151.938,AZ,.896,'terra')
  for q in [-4,-3,-2,-1,1,2,3,4]:
   xx=AX+bay(q)
   box(xx-2.88,CW-.129,AZ+1.385,.347,.059,.621,'wood')
   poster(xx-2.88,CW-.168,AZ+1.695,.308,.546,'chalk','teal','班务','storm',7)
   if q==-4:txt('204',xx+3.57,CW-.191,AZ+2.791,.447,.143,'navy','bold',.021)
enrich_school()
