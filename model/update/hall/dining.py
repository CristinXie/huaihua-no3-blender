# SPDX-License-Identifier: GPL-3.0-or-later
def basin(x,y,z,w,d,h,material='Fpolish'):
 slab(rounded(x,y,w-.02,d-.02,.026,4),z,h-.009,'Fmetal')
 slab(rounded(x,y,w,d,.035,4),z+h-.009,.009,material)
 slab(rounded(x,y,w-.033,d-.033,.018,4),z+h,.002,'Fback')
def serving():
 with part('取餐窗口 · 台面、水磨石窗台和挡脚板',.004):
  box(0,6.791,.011,8.379,.809,.826,'Fmint')
  box(0,6.401,.02,8.405,.103,.106,'Ftrim')
  box(0,6.641,.802,8.482,1.035,.093,'Fclear')
  box(0,6.121,.841,8.486,.023,.031,'Fpolish')
  box(0,6.163,.881,8.47,.022,.032,'Fmetal')
  for k in range(33):
   x=(k-16)*.253
   box(x,6.383,.14,.244,.031,.65,'Foak')
   for idx in (-.079,0,.079):box(x+idx,6.36,.137,.064,.029,.655,'Fteak')
  box(0,6.824,2.594,8.412,.566,.58,'Foak')
  box(0,6.775,2.548,8.478,.717,.079,'Ftrim')
  box(0,6.968,2.536,8.361,.204,.039,'Flamp')
  box(0,6.442,3.141,8.422,.118,.064,'Fmetal')
  for x in [-4.189,4.189]:
   gridwall(x,7.424,1.807,3.194,-90 if x>0 else 90,False)
   box(x,6.479,.013,.201,.207,3.159,'Fsea')
  for i in range(5):
   box((i-2)*2.05,6.621,.885,.101,.163,1.678,'Fmetal')
   box((i-2)*2.05,6.59,2.582,.103,.263,.571,'Fteak')
  # The back preparation shelf and vent hood are visible through the openings.
  box(0,8.01,.009,8.341,.513,.796,'Fmetal')
  box(0,8.,.766,8.355,.561,.066,'Fpolish')
  box(0,8.19,1.111,8.368,.162,.907,'Fback')
  for i in range(19):
   box((i-9)*.45,8.105,1.116,.444,.021,.892,'Fmint')
  box(0,7.95,1.873,8.299,.652,.162,'Fmetal')
  box(0,8.011,2.014,8.119,.552,.182,'Fmetal')
  for j in range(56):
   box((j-27.5)*.145,7.608,1.906,.121,.052,.048,'Fink')
 for j,(cate,more)in enumerate([('主食','米饭   杂粮饭'),('时蔬','青菜   豆腐'),('热菜','鱼片   烧肉'),('面点','馒头   花卷')]):
  tx=(j-1.5)*2.05
  with frame(tx,0,0):
   with part('取餐窗口 · 0'+str(j+1)+'  '+cate+' / 窗号与玻璃挡板',.002):
    box(0,6.487,2.652,1.899,.143,.457,'Ftrim')
    box(-.657,6.398,2.672,.43,.048,.418,'Fspice')
    ink('0'+str(j+1),-.659,-.029+6.394,2.888,.289,.21,'Fmenu')
    ink(cate,.234,6.407,2.891,.621,.238,'Fmenu')
    box(.879,6.404,2.713,.024,.018,.312,'Fteak')
    metalpane(0,6.614,1.689,1.956,.826,'Fmetal','shopGlass',.028)
    box(.548,6.572,1.787,.679,.041,.212,'Fteak')
    box(.548,6.544,1.804,.637,.021,.179,'Fcream')
    ink(more,.548,6.53,1.893,.534,.096,'Fpt')
    for side in [-1,1]:
     rod((side*.824,6.454,.913),(side*.824,6.454,1.346),.015,'Fmetal',10)
     rod((side*.824,6.461,1.35),(side*.824,6.873,1.548),.017,'Fmetal',10)
    beam((-.864,6.455,1.37),(.864,6.455,1.37),.033,.022,'Fmetal')
    face([(-.862,6.462,1.374),(.862,6.462,1.374),(.862,6.86,1.542),(-.862,6.86,1.542)],'shopGlass')
    for v in (-.629,-.195,.249,.674):basin(v,6.78,.898,.389,.491,.096)
    # Cashless terminal with angled bracket, card reader and tiny indicator lights.
    box(-.764,6.284,.896,.193,.185,.025,'Fink')
    cyl(-.764,6.284,.911,.028,.249,'Fmetal',10)
    box(-.764,6.282,1.062,.198,.116,.247,'Ftrim')
    box(-.764,6.217,1.123,.166,.031,.141,'Fink')
    box(-.764,6.191,1.169,.141,.018,.076,'Fcyan')
    for k in [-1,0,1]:box(-.764+.046*k,6.191,1.134,.019,.011,.013,'Fpea'if k else 'Fspice')
   with part('取餐窗口 · 0'+str(j+1)+'  '+cate+' / 餐盘与汤勺'):
    for m,dx in enumerate((-.629,-.195,.249,.674)):
     for n in range(10):
      a,b=RNG.uniform(-.124,.124),RNG.uniform(-.146,.146)
      orb(dx+a,6.776+b,1.003+RNG.uniform(-.004,.012),.048,.05,.027,['Fcream','Fpea','Foak','Fclear'][j]if not n%5 else ['Fcream','Fpea','Fspice','Fclear'][j],2)
     rod((dx-.067,6.875,1.021),(dx+.081,7.047,1.183),.009,'Fpolish')
     orb(dx-.075,6.838,1.022,.053,.045,.022,'Fpolish')
    if j in (0,2):
     for side in (-1,1):
      x=.439*side
      cyl(x,7.911,.842,.191,.236,'Fmetal',24,.205)
      cyl(x,7.911,1.078,.212,.023,'Fpolish',24)
      cyl(x,7.911,1.103,.043,.031,'Fink')
      for p in [-1,1]:box(x+p*.229,7.91,1.011,.089,.059,.024,'Fink')
    else:
     for pos in [-.639,-.174,.386,.737]:
      for n in range(5+(j==1)*2):
       cyl(pos,7.932,.83+n*.031,.068,.072,'Fclear',20,.102)
       cyl(pos,7.932,.899+n*.031,.104,.007,'Fcream',20)
 with part('前厅 · 排队扶手、托盘搁条与地面标记',.003):
  for j in [-1,1]:
   cyl(4.178*j,6.06,.019,.03,.942,'Fmetal',12)
   cyl(4.178*j,6.06,.001,.098,.027,'Fmetal',16)
   for k in range(2):rod((4.178*j,6.06,.313+k*.521),(4.178*j,6.43,.313+k*.521),.024,'Fmetal',12)
  for x in [-3.98,-2.24,0,2.24,3.98]:
   for y in [4.582,5.632]:
    cyl(x,y,.0,.097,.027,'Fmetal',20)
    cyl(x,y,.018,.031,.853,'Fmetal',16)
    orb(x,y,.854,.032,.032,.036,'Fmetal',2)
   for z in [.324,.862]:rod((x,4.567,z),(x,5.641,z),.024,'Fpolish',14)
  for x in (-3.08,-1.021,1.021,3.08):
   box(x,5.347,.003,.654,.047,.003,'Fspice')
   for i in [-1,1]:
    beam((x+.107*i,4.819,.006),(x,4.936,.006),.029,.003,'Fsea')
    beam((x+.107*i,4.178,.006),(x,4.295,.006),.029,.003,'Fsea')
def place_setting(x,y):
 with frame(x,y,0):
  z=.781
  slab(rounded(0,0,.284,.399,.037,5),z,.016,'Fmetal')
  slab(rounded(0,0,.277,.39,.034,5),z+.016,.006,'Fpolish')
  for xx,yy,w,d in [(-.036,-.093,.173,.154),(-.036,.087,.174,.178),(.088,.091,.084,.163),(.088,-.091,.084,.157)]:
   slab(rounded(xx,yy,w,d,.024,4),z+.022,.002,'Fback')
  cyl(.073,.094,z+.025,.032,.061,'Fcream',22,.059)
  cyl(.073,.094,z+.086,.061,.003,'Fcream',22)
  cyl(.073,.094,z+.089,.055,.001,'Fclear',22)
  for w in (-.007,.007):rod((-.159+w,-.162,.79),(-.153+w,.082,.79),.004,'Foak',8,.003)
def dining_sets():
 with asset('lobbySet','知味 · 四座餐桌',.0025):
  slab(rounded(0,0,.767,1.258,.074,6),.703,.029,'Ftrim')
  slab(rounded(0,0,.783,1.277,.081,7),.732,.048,'Fclear')
  box(0,0,.635,.196,1.076,.072,'Fmetal')
  for p in [-1,1]:
   box(0,p*.354,.053,.096,.146,.621,'Fmetal')
   box(0,p*.35,.052,1.384,.091,.068,'Fmetal')
   for q in [-1,1]:
    x,y=q*.649,p*.334
    box(x,p*.35,.007,.125,.146,.062,'Fink')
    cyl(x,y,.11,.039,.29,'Fmetal',16)
    cyl(x,y,.393,.146,.044,'Fmetal',20,.15)
    cyl(x,y,.419,.172,.029,'Farm',24,.177)
    cyl(x,y,.447,.177,.012,'Frim',24,.159)
    cyl(x,y,.455,.159,.012,'Farm',24,.154)
 for j in [-1,1]:
  for dx in [5.631,7.942]:
   for k,y in enumerate((4.984,7.039)):
    x=j*dx
    ident=('北'if j<0 else'南')+str(int(dx>6)*2+k+1)
    inst('lobbySet',x,y,0.,name='知味堂 · '+ident+'号餐桌 / 不锈钢脚和四人凳')
    with frame(x,y,0):
     with part(ident+'号桌 · 筷盒、餐纸与不锈钢分格餐盘',.0013):
      box(0,.418,.781,.128,.169,.107,'Foak')
      box(0,.418,.886,.104,.146,.006,'Fclear')
      box(0,.416,.882,.011,.093,.041,'Fcream')
      box(.0,.248,.781,.12,.116,.142,'Fsea')
      for n in range(12):
       a,b=RNG.uniform(-.041,.041),RNG.uniform(-.041,.041)
       rod((a,.248+b,.894),(1.23*a,.248+b*1.23,.984+RNG.uniform(.003,.042)),.0039,'Fteak',6)
      if (int(dx)+j+k)%3==0 or (j==-1 and k==0):place_setting(.217 if k else -.219,-.301)
