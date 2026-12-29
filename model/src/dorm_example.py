# SPDX-License-Identifier: GPL-3.0-or-later
# A single model room in the south residence. Approximate, based on accounts of an
# eight-person layout with bunk beds, air conditioning and two wash basins.
def dorm_at(x,y,z):return(-109.055+x,209.614+y,HZ+.19+3.145*2+z)
def plaid(k,base,line,scale):
 m=MAT[k];nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 def nn(t,x,y):
  o=nt.nodes.new('ShaderNode'+t);o.location=(x,y);return o
 def connect(src,dst):nt.links.new(src,dst)
 co=nn('NewGeometry',-1617,-316)
 sep=nn('SeparateXYZ',-1386,-322);connect(co.outputs['Position'],sep.inputs[0])
 prev=None
 for j in range(3):
  p=nn('Math',-1129,-190-236*j);p.operation='MULTIPLY';p.inputs[1].default_value=pi*scale
  connect(sep.outputs[j],p.inputs[0])
  if j==2:
   # Tilt the vertical coordinate to keep broad faces free of a flat, solid line.
   p.inputs[1].default_value=pi*(scale-.39)
  waves=nn('Math',-948,-194-236*j);waves.operation='SINE';connect(p.outputs[0],waves.inputs[0])
  test=nn('Math',-764,-194-236*j);test.operation='GREATER_THAN';test.inputs[1].default_value=.86 if j!=2 else .986;connect(waves.outputs[0],test.inputs[0])
  if prev is None:prev=test.outputs[0]
  else:
   a=nn('Math',-536,-194-j*264);a.operation='ADD';connect(prev,a.inputs[0]);connect(test.outputs[0],a.inputs[1]);prev=a.outputs[0]
 a=nn('Math',-337,-594);a.operation='MULTIPLY';connect(prev,a.inputs[0]);a.inputs[1].default_value=.336
 mix=nn('MixRGB',-192,110);mix.inputs[1].default_value=rgba(base);mix.inputs[2].default_value=rgba(line)
 connect(a.outputs[0],mix.inputs[0]);connect(mix.outputs[0],bs.inputs[0])
def bedding(colour,seed):
 with asset('sleep'+str(seed),'格纹床单与折被 '+str(seed+1)):
  softrect(.0,0,.002,.831,1.922,.079,.043,colour,crown=.022)
  # Vary the fold of each bedcover. The top seam curves gently over the woven cotton.
  with frame(rnd(-.014,.009),.591,.077,rnd(-2.7,2.1)):
   for i in range(3):
    softrect(.0,.011*(i%2),i*.066,.697,.569,.071,.044,colour,crown=.061)
    for s in [-1,1]:
     ps=[(s*.317,y,.07+i*.066+.0038*cos(12*y))for y in seq(-.228,.223,13)]
     tubepts(ps,.004,'linen',6)
   for j in [-.301,.301]:
    tubepts([(j,.025+.283*cos(t),.138+.07*sin(t))for t in seq(0,pi*.733,11)],.003,'milk',7)
   softrect(.014,.004,.204,.671,.462,.071,.059,'linen'if seed%2 else'cream',crown=.043)
  # Rounded pillow with nonuniform height, straight seams and piping on the perimeter
  v=[];f=[];nx=26;ny=15
  for j in range(ny):
   a=2*j/(ny-1)-1
   for i in range(nx):
    b=2*i/(nx-1)-1
    k=max(.001,(1-a*a)*(1-b*b))
    z=.102+.099*k**.384+.004*sin(17*b+.531)*cos(6*a)
    x=.314*b*(1-.053*a*a);y=-.715+.166*a*(1-.049*b*b)
    v.append((x,y,z))
    if i*j:
     s=len(v)-1
     f.append((s-nx-1,s-nx,s,s-1))
  geom(v,f,'clothwhite',True)
  ids=list(range(nx))+[k*nx+nx-1 for k in range(1,ny)]+list(range(ny*nx-2,(ny-1)*nx-1,-1))+[k*nx for k in range(ny-2,0,-1)]
  edge0=[v[i]for i in ids]
  tubepts(edge0,.005,'paper',8,True)
  base=[(x,y,.082)for x,y,z in edge0]
  n=len(ids)
  geom(edge0+base,[(j,j+n,(j+1)%n+n,(j+1)%n)for j in range(n)],'clothwhite')
def bunkframe():
 with asset('bunkframe','宿舍 · 双层钢管床架与爬梯',.003):
  for x in [-.432,.432]:
   for y in [-.994,.994]:
    box(x,y,.013,.042,.049,2.101,'bedsteel')
    box(x,y,.003,.053,.054,.051,'rubber')
    box(x,y,2.109,.046,.05,.026,'softsilver')
  for z in [.366,1.647]:
   for x in [-.426,.426]:
    box(x,0,z,.046,1.987,.076,'bedsteel')
    box(x,0,z+.071,.04,1.975,.014,'alum')
   for y in [-.994,.994]:
    box(0,y,z,.891,.045,.073,'bedsteel')
    for t in [.207,.363]:
     rod((-.433,y,z+t),(.433,y,z+t),.013,'bedsteel',10)
    for u in [-.23,0,.23]:rod((u,y,z+.202),(u,y,z+.365),.008,'bedsteel')
   for j in range(12):box(0,-.904+.164*j,z+.039,.81,.144,.033,'honey')
   box(0,0,z+.073,.824,1.935,.013,'cream')
  # Raised guard and ladder on aisle side
  for h in [1.946,2.098]:
   rod((-.438,-.604,h),(-.438,.988,h),.016,'bedsteel',10)
  for u in seq(-.6,.991,7):rod((-.44,u,1.718),(-.44,u,2.09),.012,'bedsteel',9)
  for y in [-.93,-.605]:
   rod((-.473,y,.146),(-.473,y,1.764),.017,'bedsteel',10)
   rod((-.473,y,.387),(-.421,y,.387),.016,'bedsteel',9)
   rod((-.473,y,1.699),(-.427,y,1.699),.017,'bedsteel',10)
  for j in range(6):
   z=.251+j*.257
   rod((-.473,-.93,z),(-.473,-.605,z),.017,'bedsteel',10)
   rod((-.473,-.871,z),(-.473,-.666,z),.019,'rubber',10)
def wash_basin(x,y):
 with frame(x,y,.788):
  # Deep porcelain bowl with a lowered drain, chromed swan-neck tap
  pts=[];fs=[]
  for r,w,d,z in [(.061,.562,.453,.043),(.061,.561,.451,.107),(.05,.473,.357,.113),(.04,.391,.294,-.028),(.034,.216,.177,-.05)]:
   line0=rounded(0,0,w,d,r,5);n=len(line0);k=len(pts)
   pts.extend((a,b,z)for a,b in line0)
   if k:
    for j in range(n):fs.append((k-n+j,k-n+(j+1)%n,k+(j+1)%n,k+j))
  fs.append(tuple(k+i for i in range(n)));geom(pts,fs,'milk',True)
  cyl(0,.0,-.049,.037,.008,'chrome',18)
  cyl(0,.0,-.041,.018,.006,'iron',16)
  tubepts([(0,.206,.113),(0,.206,.251),(0,.202,.276),(0,.19,.289),(0,.171,.294),(0,.106,.294),(0,.089,.282),(0,.087,.253)],.014,'chrome',12)
  cyl(0,.205,.106,.027,.019,'chrome',18)
  cyl(.069,.207,.111,.017,.041,'chrome',12)
  rod((.068,.207,.145),(.112,.211,.159),.009,'alum',9)
  cyl(.0,.113,-.687,.029,.671,'pipe',14)
def sneaker(x,y,z,c='whitewall'):
 with frame(x,y,z):
  slab(rounded(0,0,.101,.246,.047),0,.023,'milk')
  softrect(0,-.035,.017,.095,.176,.052,.04,c,crown=.026)
  softrect(.0,.053,.024,.094,.142,.083,.036,c,crown=.039)
  softrect(.0,.068,.102,.076,.083,.009,.032,'iron')
  for i in range(4):
   yy=-.041+.017*i;zz=.069+.011*i
   rod((-.032,yy,zz),(.032,yy+.013,zz+.002),.0028,'cream',6)
   rod((.032,yy,zz),(-.032,yy+.014,zz+.002),.0028,'paper',6)
def dorm_room():
 oldstate=RNG.getstate();RNG.seed(833)
 material('bedsteel','寝室 · 烤漆床架','6B8D98',.411,.386,noise=(85.,'879CA1'))
 material('clothwhite','寝室 · 枕套','E2E7E4',.849,noise=(8.,'FCF9EB'),bump=(195.,.002,.133))
 for k,base,lines in [('midblue','4081B3','AED8ED'),('inkblue','294F83','B9D1DB'),('cornflower','72A4D2','F5F4E6'),('lake','326E87','9DC6C5')]:
  material(k,'宿舍 · 棉格床单',base,.815,bump=(147.,.003,.193))
  plaid(k,base,lines,17.55 if k!='inkblue' else 13.34)
 material('dormtile','宿舍 · 米白墙砖','D9E3DF',.449,noise=(5.,'EDF0E7'),coat=.182)
 material('lookingglass','寝室 · 镜面','DAE3E1',.084,.981,coat=.108)
 material('greybag','寝室 · 帆布包','8B9DA8',.875,noise=(17.,'536979'))
 material('shower','寝室 · 浴室磨砂玻璃','85BAB8',.462,glass=.191)
 bunkframe()
 for j,m in enumerate(['midblue','inkblue','cornflower','lake']):bedding(m,j)
 zone(H+'/H3b   宿舍样间/房间与阳台')
 with frame(*dorm_at(0,0,0)):
  with part('宿舍 · 南窗、走廊门与地坪'):
   box(0,-.614,-.028,3.617,9.627,.071,'floor')
   for y in seq(-5.281,4.122,17):box(0,y,.043,3.457,.004,.0017,'grout')
   for x in seq(-1.759,1.76,7):box(x,-.641,.043,.004,9.399,.0017,'grout')
   box(0,-.61,2.947,3.626,9.637,.198,'whitewall')
   for s in [-1,1]:
    box(s*1.744,-.611,0,.126,9.626,2.976,'whitewall')
    box(s*1.665,-.611,.039,.041,9.496,.101,'slate')
    box(s*1.664,-4.078,.042,.037,2.377,2.172,'dormtile')
    for i in range(7):box(s*1.645,-4.095,.368+i*.291,.008,2.394,.004,'grout')
    for j in range(4):box(s*1.645,-4.843+j*.574,.044,.009,.004,2.163,'grout')
   opening_wall(-1.732,1.732,-5.353,.038,2.942,.167,[(0,2.397,.824,1.753)],'tile2')
   window(0,-5.406,.862,2.397,1.753,'glass','alum',3,.201)
   box(0,-5.235,.777,2.558,.211,.081,'marble')
   # Corridor entrance and high window
   opening_wall(-1.746,1.746,4.168,.043,2.947,.181,[(-.557,1.503,.918,1.447),(.877,.978,0,2.344)],'whitewall')
   with frame(0,4.197,0,180):
    window(.557,.009,.961,1.503,1.447,'glass','alum',2,.226)
    door(-.877,-.056,.043,.978,2.344,'bluegrey','pipe',-82,1)
    box(-.876,-.132,2.474,.422,.052,.172,'navy')
    txt('308',-.876,-.167,2.556,.227,.101,'paper','bold',.007,res=2)
    fluoro(.0,-.708,2.871,1.162,.074)
   box(-.577,4.066,.882,1.693,.174,.069,'marble')
   box(.066,4.065,1.194,.132,.021,.097,'milk')
   for xx in [.041,.092]:box(xx,4.045,1.21,.04,.01,.064,'pipe')
   poster(-.588,3.994,1.39,.317,.454,'paper','teal','公约','iron',5)
   # Sheltered wash area, shower compartment and sliding glass divider
   for x in [1.141,-1.14]:
    window(x,-2.864,.057,1.023,2.521,'glass','alum',1,.152,.053,sill=False)
   box(0,-2.864,2.567,3.383,.201,.395,'whitewall')
   box(0,-2.864,2.514,3.366,.202,.087,'alum')
   box(0,-2.864,.044,3.366,.16,.019,'steps')
   box(0,-2.864,2.129,1.252,.087,.043,'alum')
   window(0,-2.865,2.145,1.259,.391,'glass','alum',1,0,.042,sill=False)
   with frame(.419,-4.201,0,-90):
    box(0,0,.044,2.067,.072,2.178,'shower')
    for x in [-1.003,1.005]:box(x,-.045,.047,.05,.05,2.181,'alum')
   box(1.054,-3.171,2.174,1.258,.077,.056,'alum')
   for x in [.482,1.578]:box(x,-3.166,.048,.055,.071,2.189,'alum')
   box(1.033,-3.154,.066,1.074,.044,2.104,'shower')
   rod((.621,-3.101,.936),(.621,-3.101,1.195),.015,'chrome',9)
   for zz in [.94,1.194]:rod((.621,-3.101,zz),(.621,-3.171,zz),.014,'chrome',9)
   for x in [-1.168,-.609,.035]:
    rod((x,-5.18,.881),(x,-5.18,2.619),.012,'steel',8)
   for zz in [1.131,1.675]:rod((-1.261,-5.176,zz),(.391,-5.176,zz),.013,'steel',8)
  with part('宿舍 · 洗漱台、淋浴与晾衣杆'):
   with frame(-1.351,-4.151,0,90):
    for x in [-.421,.421]:
     wash_basin(x,0)
     box(x,.268,.519,.692,.043,.459,'dormtile')
     box(x,.259,1.218,.593,.051,.697,'alum')
     box(x,.229,1.245,.549,.013,.642,'lookingglass')
    box(0,.186,1.131,1.601,.224,.032,'steps')
    for i in range(6):
     x=-.649+.231*i
     cyl(x,.145,1.165,.034,.086,pick(['clearwater'if 'clearwater'in MAT else'bluegrey','seatcyan','cream','paper']),14,.041)
     for j in range(2):
      rod((x,.138,1.211),(x+.021*j-.009,.13,1.376),.005,pick(['dblue','teal','red','milk']),8)
      box(x+.021*j-.009,.143,1.356,.011,.013,.021,'cream')
    for j in range(2):
     x=(-1)**j*.529
     cyl(x,-.073,.058,.119,.171,'seatblue'if j else'mint',21,.169)
     cyl(x,-.073,.229,.166,.011,'paper',24)
     cyl(x,-.073,.24,.151,.003,'bluegrey' if j else'seatcyan',24)
   tubepts([(1.599,-3.782,.718),(1.599,-3.782,2.031),(1.588,-3.782,2.131),(1.552,-3.782,2.188),(1.412,-3.782,2.219),(1.267,-3.782,2.209),(1.247,-3.782,2.179)],.016,'chrome',11)
   cyl(1.249,-3.782,2.162,.097,.024,'alum',24)
   cyl(1.249,-3.782,2.151,.091,.011,'slate',24)
   rod((-1.561,-4.819,2.451),(1.57,-4.819,2.451),.018,'chrome',12)
   for x in [-1.499,1.469]:rod((x,-4.819,2.452),(x,-4.819,2.947),.011,'pipe')
   for i in range(4):
    x=-1.14+.361*i
    tubepts([(x+.027,-4.821,2.48),(x-.02,-4.821,2.502),(x-.048,-4.821,2.464),(x-.042,-4.821,2.421),(x,-4.821,2.401),(x,-4.821,2.334),(x-.171,-4.821,2.262),(x+.172,-4.821,2.262),(x,-4.821,2.334)],.006,'seatcyan'if i%2 else'cream',9)
    if i!=1:
     drape(x,-4.82,1.919,.292,.354,3,['clothwhite','seatblue','lake','cornflower'][i])
     box(x,-4.82,2.245,.284,.076,.018,'milk')
  zone(H+'/H3b   宿舍样间/床铺与衣柜')
  for k,(x,y,a) in enumerate([(-1.156,-1.577,180),(-1.156,.582,180),(1.156,-1.577,0),(1.156,.582,0)]):
   with frame(x,y,.044,a):
    inst('bunkframe',0,0,0,name=f'{k+1} · 双层床架')
    for j,z in enumerate([.451,1.734]):
     inst('sleep'+str(([0,2,1,3,1,0,2,3][k*2+j])),0,0,z,name='床品与折被 · '+str(1+k*2+j))
   with frame(x,y,.044,90 if x<0 else -90):
    with part('床下 · 收纳箱与运动鞋 '+str(k+1)):
     softrect(.392,.071,.013,.71,.559,.233,.033,'bluegrey'if k%2 else'seatcyan',crown=.025)
     softrect(.392,.071,.244,.739,.581,.037,.022,'linen')
     box(.392,-.216,.145,.143,.018,.043,'iron')
     box(.392,-.232,.073,.151,.004,.049,'paper')
     for i in [-1,1]:sneaker(-.403+i*.069,-.321,.009,'navy'if k%2 else'slate')
     for j in range(2):
      x0=.471 if k%2 else -.216
      z=.713+1.258*j
      box(x0,.328,z-.056,.742,.179,.056,'wood')
      for s in [-1,1]:box(x0+s*.353,.34,z,.031,.151,.143,'pipe')
      for i in range(5):
       xx=x0-.262+.038*i
       hh=rnd(.169,.222)
       box(xx,.321,z,.036,.117,hh,pick(BOOK))
       box(xx,.26,z+.018,.031,.006,.034,'paper')
       for j0 in [.018,.039,.058]:
        box(xx,.259,z+hh-j0,.017,.003,.006,'chalk')
      cyl(x0+.162,.31,z,.043,.134,'porcelain',13,.05)
      box(x0+.118,.383,z+.106,.267,.029,.063,'milk')
      for t in [-.029,.029]:
       box(x0+.142+t,.364,z+.123,.009,.006,.028,'iron')
  with part('宿舍 · 挂衣柜和鞋架',.003):
   with frame(-1.358,2.876,.043,90):
    box(0,.021,.022,1.949,.552,2.27,'bluegrey')
    for i in range(4):
     for j in range(2):
      x=-.728+i*.484;z=.086+j*1.077
      box(x,-.276,z,.476,.041,1.064,'pipe')
      box(x+.159,-.302,z+.442,.046,.046,.143,'darkalu')
      box(x+.161,-.332,z+.498,.016,.022,.031,'chrome')
      for k in range(5):box(x,-.304,z+.046*k+.077,.284,.007,.012,'bluegrey')
      box(x,-.304,z+.911,.141,.016,.082,'paper')
      ink(f'{i+1+j*4:02d}',x,-.317,z+.95,.077,.051,'iron')
    for x,c in [(-.546,'greybag'),(.033,'navy'),(.616,'seatcyan')]:
     softrect(x,0,2.302,.494,.447,.269,.042,c,crown=.034)
     box(x,-.218,2.415,.174,.031,.039,'rubber')
     box(x,0,2.472,.501,.452,.009,'iron')
   with frame(1.452,2.616,.043,-90):
    box(0,.151,.023,1.528,.052,.895,'wood')
    for x in [-.746,-.29,.293,.751]:box(x,0,.025,.041,.385,.886,'honey')
    for i in range(4):box(0,0,.033+i*.287,1.546,.391,.032,'honey')
    for i in range(3):
     for x in [-.507,0,.514]:
      if i==2 and x==0:continue
      for sg in [-1,1]:sneaker(x+.066*sg,-.006,.066+i*.287,pick(['chalk','navy','chalk','red','iron']))
    flask(.448,.063,.932,'teal',.292,2)
    flask(.236,.043,.932,'sky',.328,1)
    indoor_plant(-.461,.01,.932,.421,'porcelain',16)
    poster(-.077,.182,1.69,.571,.789,'paper','teal','值日表','iron',6)
  zone(H+'/H3b   宿舍样间/空调、吊扇与照明')
  with part('宿舍 · 挂式空调、摇头扇与线管'):
   with frame(0,-2.715,2.576,180):
    softrect(0,0,0,1.166,.252,.277,.039,'porcelain',crown=.024)
    box(0,-.129,.044,1.096,.033,.073,'iron')
    for zz in [.059,.087]:box(0,-.148,zz,1.034,.042,.009,'alum')
    box(0,-.137,.13,1.134,.019,.096,'milk')
    box(.414,-.152,.16,.071,.012,.032,'green')
    ink('26',.413,-.16,.174,.029,.014,'lamp')
    tubepts([(.547,-.006,.166),(.702,-.006,.166),(.763,.121,.168),(.763,.364,.169)],.023,'pipe',12)
   with frame(.0,4.002,0):wallfan(-.312,0,2.589)
   area_light('宿舍 · 走廊灯',(.0,4.884,2.538),(.091,4.337,.094),22.3,1.193,.224,'FFFBF0',M+'/生活区')
   for y in [-1.782,1.873]:
    fluoro(0,y,2.944,1.169,.061)
    area_light('寝室 · 灯管',(0,y,2.675),(0,y,.869),37.9,1.21,.211,'FFF6E9',M+'/生活区')
   box(.0,0,2.908,.051,7.968,.032,'pipe')
   rod((0,0,2.95),(0,0,2.687),.016,'steel',9)
   with frame(0,0,2.762,17.):fan(.465,'pipe')
   soffit_light(0,-4.088,2.91,.163)
   area_light('寝室 · 盥洗间',(0,-3.917,2.755),(0,-3.942,.4),18.1,.531,.466,'F6FFFE',M+'/生活区')
   area_light('寝室 · 顶部反射',(0,.624,1.665),(0,.618,2.895),32.,2.913,4.776,'FFF4DF',M+'/生活区')
   area_light('寝室 · 南窗柔光',(-.188,-4.503,1.731),(-.188,-.226,.72),48.932,1.995,1.473,'EFFAFF',M+'/生活区')
 RNG.setstate(oldstate)
dorm_room()
