# SPDX-License-Identifier: GPL-3.0-or-later
"""North daylight, panelled walls, stepped seating rake and the curving
proscenium. Stage receives a separate light control from the audience."""
sitegroup('03  观众厅与弧形舞台')
def ring_level(i):return min(8,max(i,0))*RISE
def bunting(content,dz=4.287):
 # Typeset each glyph on the curved fascia, against a cloth band.
 letters=list(content)
 w=9.061
 for j,ch in enumerate(letters):
  if ch==' ':continue
  x=(j-(len(letters)-1)*.5)*w/len(letters)
  y=lip(x)-.234
  qw,qh,dz0=(.072,.072,0) if ch=='·'else (.125,.083,.117) if ch in '“”' else (.93*w/len(letters),.285,0.)
  txt(ch,x,y,dz+dz0,qw,qh,'chalk','bold',.009,degrees(atan2(2*.619*x,stagew*stagew)),res=3)
def side_sconce(x,y,z):
 with frame(x,y,z):
  rod((0,0,0),(0,-.104,0),.093,'frOil',12)
  for k in [-1,1]:
   tubepts([(0,-.086,-.039),(k*.113,-.181,-.047),(k*.138,-.201,.028)],.0137,'frOil',8)
   cyl(k*.138,-.201,-.003,.047,.06,'brass',12)
   cyl(k*.138,-.201,.047,.052,.146,'frWarm',10,.114)
   cyl(k*.138,-.201,.188,.115,.008,'frBase',10)
def diffuser(x,y,z,r=.073):
 cyl(x,y,z-.024,r+.027,.03,'frBase',16)
 cyl(x,y,z-.027,r+.011,.019,'darkalu',16)
 cyl(x,y,z-.03,r,.009,'frLamp',16)
def plaques():
 with part('侧壁 · 博古格、壁灯与拼花木线'):
  for sgn in [-1,1]:
   with frame(sgn*(halfroom+.004),0,0,-sgn*90):
    a=1 if sgn<0 else -1
    for px in [-5.193,-1.831,1.531,4.893,-8.492]:
     with frame(a*px,.0,.0):
      box(0,-.039,.004,.479,.104,5.177,'frOil')
      box(0,-.106,.116,.397,.057,4.917,'frToffee')
      box(0,-.14,.15,.337,.025,4.831,'frRose')
      for z0,ht in [(.221,.772),(1.164,1.918),(3.246,1.154),(4.546,.353)]:
       box(0,-.163,z0,.291,.037,ht,'frToffee')
      side_sconce(0,-.186,2.822)
      box(0,-.199,1.683,.279,.04,.163,'ivory')
      ink('请安静',0,-.221,1.771,.207,.073,'frOak')
     for ox in [-.26,.26]:box(a*px+ox,-.125,0,.021,.02,4.971,'brass')
    rod((-.0-a*8.6,-.213,4.975),(a*4.719,-.213,4.975),.026,'frOil',9)
    for j,u in enumerate(WINS):
     c=a*u
     base=riser(u)
     if sgn<0:
      for sd in [-1,1]:
       # High unbroken blue curtains, lower hem follows the tier.
       bottom=base+.12 if j>0 else LAST+.159
       drape(c+.984*sd,-.214,bottom,.771,4.844-bottom,9,'frAzure',sd)
       for v in seq(.651,1.252,6):hoopXZ(c+v*sd,-.233,4.957,.031,.0069,'frPorch',10)
      box(c,-.017,3.09,2.305,.052,.951,'frPanel')
      for dz in [3.09,3.997]:box(c,-.048,dz,2.35,.038,.044,'frToffee')
      box(c,-.033,.12,2.718,.07,.762,'frToffee')
      box(c,-.048,.169,2.562,.041,.652,'frPanel')
     else:
      for dx in [-.698,.698]:
       for r in range(6):
        box(c+dx,-.041,.048+r*.799,1.387,.091,.787,'frPanel')
      box(c,-.119,1.118,2.793,.071,.075,'frToffee')
      box(c,-.124,4.611,2.777,.099,.172,'frOil')
      box(c,-.181,4.642,2.763,.041,.096,'frToffee')
      with frame(c,-.168,2.99):
       bx=1.741;bh=1.516
       box(0,-.03,-bh*.5,bx,.067,bh,'frOak')
       box(0,-.072,-bh*.5+.033,bx-.09,.048,bh-.066,'linen')
       # Original linear landscapes and couplets.
       for k,col2 in enumerate(['sage'if 'sage'in MAT else 'frPanel','frAzure','teal']):
        lower=-.504+k*.009
        edge0=[(-.746,lower),(.746,lower)]+[(t,-.112+k*.122+.11*sin(7*t+.715*j)+.13*sin(t*3.91+k*.773))for t in seq(.746,-.746,31)]
        extrudeXZ(edge0,-.114+.008*k,.004,col2)
       for n,ch in enumerate(['厚德载物','宁静致远','行稳致远','志存高远'][j]):
        ink(ch,(n-1.5)*.276,-.12,.478,.206,.221,'frOak','kai')
       rod((-.546,-.123,.228),(-.546,-.126,.228),.086,'mathrust',32)
    for k in [-1,1]:
     box(0,-.052,5.013+k*.119,17.217,.12,.066,'frOak')
 # Two free-standing floor air conditioners below the sconces.
 with part('会场 · 立式空调与回风百叶',.002):
  for sg,t in [(-1,-5.204),(-1,-1.83),(1,-5.204),(1,-1.83)]:
   with frame(sg*6.112,t,riser(t),-sg*90):
    box(0,0,.0,.49,.314,1.824,'porcelain')
    box(0,-.142,.299,.417,.076,1.027,'whitewall')
    for j in range(10):box(0,-.174,1.451+j*.028,.391,.027,.015,'steel')
    box(0,-.193,1.328,.194,.015,.069,'darkalu')
    ink('26°',0,-.207,1.359,.069,.03,'frWhite')
    for j in range(7):box(0,-.17,.076+j*.028,.411,.034,.016,'alum')
def rear():
 with part('后墙 · 浅色吸音板与回风格栅'):
  with frame(0,YBACK+.133,LAST,180):
   left=-rearpos-LEAF*.5-.051;right=-rearpos+LEAF*.5+.051
   for a,b in [(-6.594,left),(right,6.594)]:
    n=ceil((b-a)/1.521)
    for u in range(n):
     x=a+(u+.5)*(b-a)/n
     for j in range(5):
      box(x,.002,.015+.738*j,(b-a)/n-.013,.085,.726,'frPanel')
     box(x,-.043,.014,(b-a)/n,.047,.148,'frOil')
   box(-rearpos,.002,2.458,LEAF+.085,.089,1.224,'frPanel')
   box(0,.015,3.712,13.167,.137,.456,'frToffee')
   for x in seq(-5.971,5.971,9):
    box(x,-.06,3.764,1.224,.081,.33,'frOak')
    for j in range(8):box(x,-.129,3.791+.037*j,1.099,.056,.016,'darkalu')
   box(-rearpos,-.139,2.592,.701,.102,.267,'teal')
   ink('出 口',-rearpos,-.195,2.736,.402,.129,'frWhite')
   for x in [-3.906,3.966]:
    side_sconce(x,-.052,2.467)
   box(1.301,-.065,1.416,3.288,.057,.902,'frRose')
   ink('公   笃   诚   勇',1.301,-.114,1.875,2.746,.418,'gold','kai')
def tier_plate():
 with part('报告厅 · 九排阶梯形地坪'):
  box(.0,5.423,-.034,13.311,6.866,.035,'frPink')
  for i in range(9):
   yp=ROWONE-ROWPITCH*i
   start=YBACK+.041 if i==8 else yp-ROWPITCH/2
   end=yp+ROWPITCH/2
   h=RISE*i
   y=(start+end)/2;size=end-start
   box(0,y,-.012,13.184,size,h+.012,'frPink')
   for x,w in [(0,6.16),(-4.979,1.902),(4.979,1.902)]:
    box(x,yp,h-.004,w,ROWPITCH-.001,.005,'frCarpet')
   if i==8:
    box(0,(start+yp-ROWPITCH/2)*.5,h-.004,13.183,yp-ROWPITCH/2-start,.005,'frPink')
   for sign in (-1,1):
    for xp in [3.133,3.958,6.01]:
     box(xp*sign,yp,h-.006,.104,ROWPITCH-.001,.008,'frBase')
    if i:
     for dy in [.018,.044]:box(sign*3.542,end-dy,h-.002,.882,.015,.005,'frPorch')
     box(sign*3.89,end+.004,h-.089,.122,.022,.046,'frPorch')
     box(sign*3.89,end+.017,h-.081,.106,.007,.027,'frWarm')
   if i:box(0,end+.001,h-.128,13.183,.009,.117,'frBase')
  for x in seq(-6.1,6.1,17):box(x,3.998,.0002,.004,3.981,.002,'frBase')
  for y in [2.51,3.138,3.769]:box(.0,y,.0001,13.178,.004,.002,'frBase')
  for x in (-3.543,3.543):box(x,2.029,.002,.817,.055,.002,'frBase')
def stage_base():
 with part('弧形讲台 · 青石压边与地脚灯'):
  # Smooth quadratic arc over a tinted stone riser.
  xx=seq(-stagew,stagew,82)
  pts=[(u,lip(u))for u in xx]+[(stagew,YFRONT),(-stagew,YFRONT)]
  slab(pts,.011,.464,'frBase')
  slab([(u,lip(u)-.074)for u in xx]+[(stagew,YFRONT),(-stagew,YFRONT)],.473,.082,'frPorch')
  slab([(u,lip(u)+.141)for u in xx]+[(stagew,YFRONT),(-stagew,YFRONT)],.552,.018,'frPeach')
  for shift,z,w,h in [(-.019,.057,.041,.047),(-.012,.396,.027,.019),(.144,.566,.016,.006)]:
   edge([(x,lip(x)+shift)for x in xx],z,w,h,'frPorch'if z<.52 else'brass',False)
  for x in seq(-3.827,3.827,6):
   with frame(x,lip(x)-.022,.154,degrees(atan2(1.238*x,stagew**2))):
    box(0,0,.0,.336,.036,.113,'frPorch')
    box(0,-.021,.013,.273,.019,.071,'darkalu')
    box(0,-.036,.027,.237,.006,.021,'frWarm')
  for x in seq(-4.614,4.614,13):
   y0=lip(x)+.148
   box(x,(y0+8.768)/2,.569,.006,8.768-y0,.0013,'frOak')
  for y in [4.569,5.356,6.143,6.93,7.717,8.504]:
   box(0,y,.569,10.105,.004,.0012,'frRose')
 with part('讲堂 · 舞台侧门与台阶',.002):
  for side in (-1,1):
   with frame(side*5.831,4.221,.0):
    box(0,-.05,2.264,1.546,.201,2.839,'frPanel')
    for sign in [-1,1]:
     box(sign*.652,-.107,.011,.171,.203,2.346,'frToffee')
     box(sign*.544,-.143,.019,.054,.089,2.302,'frOil')
    box(0,-.106,2.234,1.266,.208,.147,'frToffee')
    with frame(-side*.493,.013,.013,side*91):woodleaf(.949,side,2.188)
    box(.0,-.193,2.571,.673,.105,.242,'teal')
    ink('舞 台',0,-.248,2.69,.324,.111,'paper')
    for px in [-.116,.116]:box(px,-.134,2.922,.191,.117,.084,'frOff')
    box(0,-.096,4.076,1.56,.175,.327,'frToffee')
    rb(0,-.198,4.178,.217,.039,.121,0,'brass')
    stair(0,1.317,.002,1.51,1.279,.568,4,'frBase','wood',True,.012)
    box(0,3.643,.002,1.524,2.09,.568,'frPeach')
   # Openings in the stage flanks lead to the two upper landings.
   with frame(side*5.041,.0,.57,-90*side):
    a,b=sorted([-side*4.31,-side*8.791])
    opening_wall(a,b,0,0,4.117,.15,[(-side*7.473,1.131,0,2.264)],'frRose')
    for pos in [-side*6.856,-side*8.091]:
     box(pos,-.083,.004,.082,.067,2.34,'frOil')
    box(-side*7.473,-.072,2.287,1.318,.083,.086,'frOil')
    # The wood doors slide clear of the stage opening on a rail
    # above the return. Both top landings now connect to the stage.
    box(-side*6.848,.135,2.322,2.382,.077,.066,'frOak')
    with frame(-side*6.271,.163,.019):
     box(0,.0,.0,1.162,.052,2.265,'frOak')
     for sign in [-1,1]:
      box(sign*.37,0,2.261,.109,.037,.072,'iron')
      for y in [-.033,.033]:
       box(sign*.514,y,.042,.045,.022,2.124,'frOil')
     for z in [.051,.859,2.18]:
      box(0,.032,z,.985,.018,.037,'frOil')
     for z in [.87,1.119]:
      rod((-.473*side,.032,z),(-.473*side,.087,z),.011,'brass',9)
     rod((-.473*side,.087,.87),(-.473*side,.087,1.119),.012,'brass',9)
   box(side*5.73,8.745,.572,1.461,.132,4.13,'frRose')
def stage_wood():
 with part('讲台 · 横向木条吸声墙'):
  box(0,8.741,.574,10.184,.192,4.13,'frOak')
  for i in range(65):
   z=.602+i*.062
   box(0,8.601,z,10.072,.128,.059,'frRose')
   for side in [-1,1]:
    for y1,y2 in ([(4.29,6.89),(8.112,8.718)]if z<2.906 else [(4.29,8.718)]):
     box(side*4.972,(y1+y2)*.5,z,.073,y2-y1,.059,'frRose')
  # Sockets and foot trim.
  for x in [-3.354,0,3.354]:
   box(x,8.522,.746,.187,.034,.083,'porcelain')
   for u in [-.054,0,.054]:box(x+u,8.498,.785,.018,.009,.012,'frPorch')
  box(0.,8.514,.58,9.972,.06,.126,'frOak')
  box(0,8.424,1.168,6.46,.118,3.238,'black')
def overhead():
 with part('报告厅 · 弧形台眉与题字'):
  xx=seq(-stagew-.044,stagew+.044,64)
  outer=[(x,lip(x)-.091)for x in xx]
  slab(outer+[(xx[-1],8.85),(xx[0],8.85)],4.713,.654,'whitewall')
  edge(outer,4.694,.16,.224,'frRose',False)
  edge([(x,y-.111)for x,y in outer],4.253,.052,.636,'frFlag',False)
  for z in [4.249,4.871]:edge([(x,y-.137)for x,y in outer],z,.011,.012,'frGold',False)
  bunting('怀化三中 “科创筑梦” 助力 “双减” 之 “逐梦空天·励志报国” 专题讲座',4.579)
  for sgn in [-1,1]:
   x=4.969*sgn
   box(x,3.863,3.236,.489,.636,.897,'black')
   box(x,3.542,3.264,.461,.059,.846,'darkalu')
   for b in range(9):box(x,3.507,3.316+.085*b,.412,.013,.032,'iron')
   box(x,3.49,3.287,.117,.021,.04,'brass')
   for k in [-1,1]:rod((x+.183*k,3.761,4.127),(x+.183*k,3.761,4.595),.019,'black')
 with part('观众席 · 造型天花、嵌灯与悬吊设备'):
  box(0,-2.438,5.069,13.177,12.86,.34,'whitewall')
  for sgn in [-1,1]:
   box(sgn*5.833,1.78,4.911,1.502,5.429,.425,'whitewall')
   box(sgn*6.026,-3.19,4.844,1.214,11.317,.267,'porcelain')
   box(sgn*5.385,-3.202,4.887,.078,11.135,.064,'frWarm')
   for y in seq(-8.121,2.037,6):box(sgn*5.333,y,5.014,.813,.229,.086,'frPorch')
  xx=seq(-6.582,6.582,56)
  for v in [1.817,-6.439]:
   pts=[(k,v+.468*(k/6.58)**2)for k in xx]
   edge(pts,4.926,.202,.164,'milk',False)
   edge([(x,y-.123)for x,y in pts],4.942,.041,.064,'frWarm',False)
  for row,y in enumerate(seq(-7.943,3.632,9)):
   for x in seq(-4.891,4.891,7):
    diffuser(x,y,5.062,.081)
  for y in [4.629,6.142,7.727]:
   for x in seq(-4.12,4.12,6):diffuser(x,y,4.712,.083)
  for x in [-3.82,3.82]:diffuser(x,8.272,4.713,.049)
  for j in range(6):
   xx0=seq(-4.892,4.892,6)[j]
   box(xx0,1.746,4.903,.635,.094,.058,'frPorch')
  for y in [-4.778,-1.681,1.472]:
   cyl(.0,y,4.643,.026,.439,'frPorch')
   cyl(.0,y,4.599,.055,.126,'black')
   cyl(.0,y,4.605,.062,.02,'frBase')
   box(.0,y,5.039,.189,.176,.046,'steel')
  # Ceiling fill above the curtain of the banner.
  box(.0,4.232,5.071,10.422,1.127,.305,'whitewall')
def stageillumination():
 for k in [-3.76,-1.31,1.31,3.76]:
  for yy in [4.786,7.381]:
   frlight('台口下照',(k,yy,4.576),(k*.953,yy-.462,.929),201.6,1.972,1.718,'FFF5EC','stage')
  frlight('木饰面洗光',(k,8.176,4.556),(k,8.554,2.915),27.3,.507,.171,'FFF6EC','stage')
 for x in (-3.383,0,3.383):
  for y in [-6.29,-1.843,2.122]:
   frlight('观众席顶灯',(x,y,4.808),(x*.952,y,.578),276.8,2.584,2.13)
  frlight('漫反射',(x,1.547,3.943),(x,-.618,5.011),91.,2.89,2.531,'FFF2DB')
 for x in [-3.091,3.091]:
  frlight('台口补光',(x,2.754,3.743),(x,5.437,1.361),115.39,2.178,.614,'FFF8EE','stage')
  frlight('顶棚回光',(x,6.308,3.747),(x,5.673,4.629),96.,2.138,1.38,'FFE8DB','stage')
 frlight('讲台屏幕辉光',(.0,8.125,2.485),(.0,5.353,1.016),164.,5.858,2.461,'FFD1D4','stage')
 for u in WINS:
  frlight('高侧窗',(-6.16,u,3.493),(-.692,u,1.216),122.,2.216,2.12,'E9F6FF')
with auditorium():
 tier_plate();stage_base();stage_wood();overhead();stageillumination();plaques();rear()
