# SPDX-License-Identifier: GPL-3.0-or-later
# The 2019 admission notice mentions assemblies on floors 2 and 5 of the science building.
# Both are reconstructions. Interior wall positions, meeting programme and capacity are approximate.
def aud_at(x,y,z):return(-33.46+y,69.11-x,18.90+z)
def conf_at(x,y,z):return(-60.65+y,69.11-x,7.38+z)
def softrect(x,y,z,w,d,h,r,m,vertical=False,tilt=0,crown=.014):
 # Upholstery with softened sides, welt and raised faces. When vertical, depth lies along local Z.
 rr=min(w*.44,d*.44,r)
 v=[];f=[];smooth=[]
 for frac,amt in ((0,.76),(.091,.31),(.268,0),(.762,0),(.916,.25),(1.,.76)):
  off=min(.783*rr,crown)*amt
  pts=rounded(0,0,w-off*2,d-off*2,max(.001,rr-off),5)
  n=len(pts)
  for a,b in pts:
   if vertical:v.append((x+a,y+(frac-.5)*h-b*tilt,z+b))
   else:v.append((x+a,y+b,z+h*frac))
 f.append(tuple(reversed(range(n))));smooth.append(False)
 for j in range(5):
  for i in range(n):
   a=i+n*j;b=(i+1)%n+n*j
   f.append((a,b,b+n,a+n));smooth.append(True)
 f.append(tuple(5*n+i for i in range(n)));smooth.append(False)
 if vertical:f=[tuple(reversed(p))for p in f]
 geom(v,f,m,smooth)
def conference_chair():
 with asset('audSeat','礼堂排椅  /  蓝色织物和折叠写字板'):
  for s in (-1,1):
   x=.218*s
   slab(rounded(x,-.013,.067,.421,.012),.004,.039,'iron')
   for y in [-.17,.147]:cyl(x,y,.043,.011,.009,'titanium',8)
   box(x,-.014,.043,.052,.125,.29,'iron')
   box(x,-.064,.31,.045,.272,.227,'rubber')
   beam((x,-.107,.178),(x,-.212,.722),.046,.066,'black')
   box(x,-.053,.413,.055,.267,.163,'darkalu')
   softrect(s*.253,-.035,.553,.064,.453,.057,.023,'black')
   softrect(s*.253,-.041,.611,.067,.458,.031,.024,'darkwood')
   rod((x,-.039,.384),(s*.252,-.039,.384),.027,'steel',12)
   rod((x,-.042,.384),(s*.257,-.042,.384),.012,'iron',8)
  softrect(0,.003,.282,.434,.432,.09,.071,'black')
  softrect(0,.018,.354,.438,.438,.113,.046,'plushBlue',crown=.042)
  softrect(0,-.212,.721,.472,.638,.111,.088,'plushBlue',True,.173,.064)
  softrect(0,-.166,.751,.401,.501,.062,.067,'plushNavy',True,.179,.041)
  softrect(0,-.267,.691,.44,.598,.053,.067,'audBack',True,.174,.046)
  softrect(0,-.304,.704,.346,.256,.024,.021,'black',True,.174)
  softrect(0,-.32,.704,.312,.226,.014,.014,'darkalu',True,.174)
  for x in [-.147,.147]:
   rod((x-.019,-.313,.567),(x+.019,-.313,.567),.013,'titanium',9)
  box(0,-.342,.794,.179,.023,.019,'rubber')
  box(0,-.338,.902,.088,.018,.035,'brass')
  for dx in [-.036,.036]:rod((dx,-.347,.917),(dx,-.35,.917),.0026,'steel',6)
 with asset('boardChair','会议靠椅  /  软垫扶手与脚轮'):
  for j in range(5):
   with frame(0,0,0,j*72):
    rod((0,.239,.042),(.04,.239,.042),.036,'rubber',14)
    rod((.02,.238,.055),(.02,.238,.103),.018,'alum')
    beam((.02,.238,.113),(0,0,.169),.042,.031,'chrome')
  cyl(0,0,.116,.035,.274,'chrome',16)
  cyl(0,0,.151,.047,.149,'iron',24)
  softrect(0,0,.343,.488,.462,.132,.074,'leather',crown=.047)
  for s in [-1,1]:
   x=s*.259
   tubepts([(x,-.167,.409),(x,-.178,.597),(x,-.163,.641),(x,-.137,.655),(x,.15,.655),(x,.173,.643),(x,.179,.618),(x,.145,.401)],.017,'chrome',9)
   softrect(x,.01,.648,.079,.349,.044,.029,'leather')
   beam((x*.674,-.134,.365),(x*.674,-.265,.666),.032,.036,'chrome')
  softrect(0,-.255,.784,.524,.713,.139,.091,'leather',True,.151,.061)
  for k in range(5):
   softrect(0,-.168-.018*k,.546+.12*k,.431,.114,.049,.044,'leather',True,.151,.033)
def carafe(x,y,z):
 with frame(x,y,z):
  cyl(0,0,.001,.034,.027,'iceglass',18,.032)
  cyl(0,0,.022,.0319,.111,'iceglass',18)
  for ZZ in [.019,.031,.041,.053,.062,.13,.143]:cyl(0,0,ZZ,.0331,.005,'iceglass',18)
  cyl(0,0,.074,.033,.049,'paper',22)
  cyl(0,0,.085,.0334,.019,'azur',22)
  cyl(0,0,.133,.032,.042,'iceglass',18,.013)
  cyl(0,0,.169,.016,.011,'clearwater' if 'clearwater'in MAT else'iceglass',18)
  cyl(0,0,.177,.017,.012,'porcelain',18)
def teacup(x,y,z):
 with frame(x,y,z):
  cyl(0,0,0,.046,.008,'milk',20,.059)
  cyl(0,0,.008,.032,.091,'chalk',24,.042)
  for zz,rr in [(.014,.033),(.019,.034),(.089,.042),(.097,.043)]:cyl(0,0,zz,rr,.003,'navy',24)
  cyl(0,0,.099,.046,.013,'chalk',24,.022)
  cyl(0,0,.109,.011,.016,'porcelain',12,.014)
  hoopXZ(.042,0,.064,.024,.0042,'milk',16)
def panel_mic(x,y,z,a=0):
 with frame(x,y,z,a):
  slab(rounded(0,0,.124,.161,.021),.006,.026,'black')
  box(0,-.028,.029,.049,.044,.008,'steel')
  box(.044,.055,.031,.013,.006,.004,'redlight')
  ps=[(0,y,z)for y,z in [(.061,.029),(.063,.177),(.061,.218),(.052,.252),(.036,.269),(-.056,.313)]]
  tubepts(ps,.0061,'iron',9)
  rod((0,-.054,.312),(0,-.101,.333),.0141,'rubber',12,.016)
  rod((0,-.066,.317),(0,-.074,.321),.016,'red',12)
  orb(0,-.101,.333,.0149,.0153,.0146,'black',2)
def meeting_laptop(x,y,z,a=0):
 with frame(x,y,z,a):
  slab(rounded(0,0,.367,.228,.011),0,.018,'steel')
  box(0,.023,.017,.323,.123,.002,'rubber')
  for j in range(5):
   for k in range(13):
    box(-.147+k*.0245,-.027+j*.024,.019,.021,.019,.003,'darkalu')
  box(.0,-.075,.018,.114,.051,.0011,'alum')
  beam((0,.11,.009),(0,.169,.245),.361,.014,'iron')
  screen=[(-.169,.106,.021),(.169,.106,.021),(.169,.158,.234),(-.169,.158,.234)]
  face(screen,'mediasky')
  box(0,.155,.142,.041,.008,.021,'alum')
def talk_lectern(x,y,z):
 with frame(x,y,z):
  slab(rounded(0,0,.889,.595,.044),0,.077,'darkwood')
  box(0,0,.077,.672,.463,.923,'wood2')
  for s in [-1,1]:
   box(s*.318,-.231,.096,.049,.058,.885,'board')
  box(0,-.237,.508,.413,.013,.306,'board')
  ink('怀化三中',0,-.252,.687,.353,.081,'textgold','kai')
  slab(rounded(0,0,.986,.563,.061),.949,.073,'honey')
  box(0,-.27,.979,.962,.066,.134,'wood2')
  for s in [-1,1]:box(s*.457,0,.98,.066,.532,.134,'wood')
  meeting_laptop(.061,.037,1.023,179)
  panel_mic(-.317,-.107,1.023,156)
  panel_mic(.308,-.146,1.023,207)
def auditorium_fixtures():
 for name,cn,base,second,scale,rough in [('hallwood','会场 · 樱桃木饰面','884C31','B46C47',4.91,.479),('halllight','会场 · 枫木格栅','9F6643','D49661',6.42,.407),('panels','会场 · 吸音棉板','B48439','E4B958',14.92,.879),('overhead','会场 · 顶棚','CAC8B9','E9E7D7',53.,.622),('plushBlue','会场 · 蓝绒座套','114999','246EE1',96.21,.769),('plushNavy','会场 · 观众靠垫','1647A0','2765CB',71.62,.76),('leather','会场 · 黑皮座椅','141D24','38404A',37.,.497),('audBack','会场 · 塑料椅背','151F2B','273341',11.,.428),('hallcarpet','会场 · 地毯','60585B','746D72',49.,.862),('walnut','会场 · 胡桃木','361812','542919',5.298,.292),('hallcurtain','会场 · 遮光帘','A7824A','D2B276',7.38,.859),('beamcover','会场 · 氧化铝','6D787C','B4B9B1',5.11,.417)]:
  material(name,cn,base,rough,noise=(scale,second),bump=(118.,.0023,.15),spec=.329)
 material('projsilk','会场 · 亚光银幕','C6D9EC',.79,emit=.48,spec=.11)
 material('hallamber','会场 · 侧墙灯','FFE8AC',.38,emit=2.37)
 material('iceglass','透明水瓶 · 薄雾蓝','C1E5F0',.29,glass=.593)
 conference_chair()
def side_lamp(x,y,z):
 with frame(x,y,z):
  box(0,0,0,.262,.105,.507,'walnut')
  box(0,-.075,.039,.185,.119,.42,'hallamber')
  for dx in [-.093,.093]:box(dx,-.143,.023,.017,.019,.466,'bronze')
  for zz in [.038,.146,.403,.458]:box(0,-.138,zz,.212,.028,.014,'bronze')
def hall_speaker(x,y,z):
 with frame(x,y,z):
  box(0,0,0,.43,.38,.713,'iron')
  box(0,-.183,.021,.402,.073,.663,'black')
  for zz,r in [(.207,.153),(.483,.091)]:
   rod((0,-.224,zz),(0,-.23,zz),r,'darkalu',21)
   rod((0,-.226,zz),(0,-.237,zz),r*.883,'rubber',21,r*.277)
  ink('SOUND',0,-.228,.073,.082,.019,'pipe')
def mountain_slide(x,y,z,w,h):
 # Simplified brush shapes, built on the face of the projection screen
 with frame(x,y,z):
  box(0,0,0,w,.028,h,'projsilk')
  rod((w*.327,-.016,h*.697),(w*.327,-.024,h*.697),.122*h,'mediaorange',47)
  for j,(col,f) in enumerate([('medialine',1),('medialime',.58),('mediasky',.361),('mediahead',.208)]):
   pts=[]
   for i in range(51):
    xx=i*.02
    zz=.034+.026*j+(.179+.085*cos(xx*7.36+j*4)+.049*sin(xx*24+j*31)+.023*sin(xx*71)+rnd(-.031,.013)+.065*xx)*f
    if j>1:zz=(.024+.036*(3-j))+.144*xx**2+.024*cos(xx*14+j)-.006*sin((xx+j)*29)-.051*(1-xx)**2+.124*(1-xx)**3
    pts.append(((xx-.5)*w,h*max(zz,.016)))
   extrudeXZ(pts+[(w/2,0),(-w/2,0)],-.029-j*.007,.003,col)
  ink('山 水 之 间',-w*.064,-.069,h*.642,.464*w,.187*h,'mediahead','kai')
  ink('怀化三中    /    校园阅读分享会',-w*.052,-.073,h*.428,.502*w,.067*h,'mediahead','song')
  for q in range(3):
   x0=-w*.337+.036*q*w;z0=.707*h+sin(q*4.01)*h*.059
   pts=[(x0+.044*w*i,-.059,z0+.067*h*(.23*abs(i)-.42*(i+.34)**2 if i<0 else (.334*i+.19)))for i in (-.613,-.312,0,.41)]
   polyline(pts,.004,'mediahead',6)
def bands_at_frame(y,xL,xR,z0,z1,n,m='hallwood'):
 for k in range(n):
  w=(xR-xL)/n;x=xL+(k+.5)*w
  box(x,y,z0,w-.019,.052,z1-z0,m)
  if k:box(x-w/2,y+.021,z0,.022,.027,z1-z0,'walnut')
def hallshell(hd,rows,large):
 d=hd
 stage=d-(3.689 if large else 2.559);riser=.061 if large else 0.
 high=(rows-1)*riser;fdoor=d-2.4;rear=-d+1.077
 ztop=3.558
 with part('讲堂 · 室内分隔、双开门与窗帘'):
  # Exterior lab block has full walls at the ends, a row of south windows
  # and a recessed northern access gallery. The long room faces east.
  with frame(-6.078,0,0,90):
   opening_wall(-d,d,0,0,3.598,.107,[(fdoor,1.714,0,2.362),(rear,1.714,high,2.313)],'whitewall')
   for x,z in [(fdoor,0),(rear,high)]:
    with frame(x,-.017,z):
     for s in (-1,1):
      door(s*.426,0,0,.855,2.331,'walnut','darkwood',0,-s,False)
      box(.418*s,-.161,.853,.047,.046,.241,'brass')
     sign_exit(0,-.107,2.521,0)
     box(0,.213,2.34,1.158,.035,.235,'navy')
     txt('五楼会议室'if large else '二楼会议室',0,.242,2.456,.803,.126,'paper','bold',.007,180,res=2)
     if z:
      box(0,.563,.0,1.773,.848,.015,'floor')
      with frame(0,2.339,-z,180):stair(0,0,0,1.73,1.333,z,4,'granite','steps')
      # stairs descend into the gallery, redirect slope to point towards the door
      box(0,.594,-z,1.77,.919,z,'chip')
   for a,b in [(-d,rear-.906),(rear+.911,fdoor-.918),(fdoor+.919,d)]:
    if b-a<.021:continue
    n=max(1,round((b-a)/.924))
    bands_at_frame(-.078,a,b,0,3.461,n,'hallwood')
    for h0 in [.671,1.278,2.751]:box((a+b)/2,-.114,h0,b-a,.012,.011,'walnut')
    if b-a>2.1:
     for x0 in seq(a+.211,b-.19,round((b-a)/2.36)+1):
      box(x0,-.134,.006,.151,.064,3.294,'halllight')
      side_lamp(x0,-.176,2.061+.186*(1-x0/d))
  box(-7.266,0,-.018,2.294,d*2+.012,.042,'floor')
  for u in seq(-d+.821,d-.946,3):fluoro(-7.258,u,3.585,1.029,.079)
  with frame(5.968,0,0,-90):
   rod((-d+.074,0,3.253),(d-.073,0,3.253),.022,'alum',11)
   ny=round(2*d/1.214);span=(2*d-.124)/ny
   for j in range(ny):
    x=-d+.062+(j+.5)*span
    h=(.168 if large else .104)+high*max(0,min(1,(d*.599-x)/(2*d*.718)))
    # Two alternating sets of continuous pleated curtains reach the stepped floor
    v=[];f=[];cols=49
    for k in range(10):
     for i in range(cols):
      t=i/(cols-1);u=k/9
      v.append((x+(t-.5)*span*1.027,-.043*sin(tau*8*t+u*.623)-.031*u,h+(3.281-h)*u+.012*cos(7*tau*t)))
      a=len(v)-1
      if i*k>0:f.append((a-1,a,a-cols,a-cols-1))
    geom(v,f,'hallcurtain',True)
   box(0,-.032,3.183,d*2,.289,.281,'halllight')
   for u in seq(-d+.237,d-.237,5):
    box(u,-.125,0,.278,.234,3.321,'hallwood')
    for x1 in [-.084,0,.084]:box(u+x1,-.245,.083,.027,.038,3.149,'halllight')
    side_lamp(u,-.274,2.089)
  for x in [-5.896,5.896]:box(x,0,.017,.172,2*d,.096,'walnut')
  with frame(0,-d+.105,0,180):
   box(0,0,0,12.116,.111,3.559,'hallwood')
   for x0 in seq(-5.94,5.94,107):box(x0,-.084,0,.063,.098,3.426,'halllight')
   for xx in [-4.973,-2.711,2.711,4.973]:side_lamp(xx,-.151,2.221)
   if large:
    box(0,-.171,.619,3.918,.081,2.631,'darkwood')
    window(0,-.225,1.596,3.551,1.227,'win1','alum',5,.0,.053)
    ink('音响控制',0,-.265,1.363,.81,.144,'textgold')
   else:
    box(0,-.149,.223,4.213,.096,2.667,'walnut')
    txt('公  笃  诚  勇',0,-.254,1.654,3.462,.594,'textgold','kai',.037)
 with part('讲堂 · 吸声吊顶与空调出风口'):
  box(0,0,ztop,12.108,d*2,.059,'steel')
  nz=round(d*2/1.168)
  span=(2*d-.008)/nz
  for j in range(nz):
   yc=-d+.004+(j+.5)*span
   for i in range(10):
    x=(i-4.5)*1.197
    box(x,yc,3.509,1.187,span-.009,.051,'overhead')
    if i in [0,9] and j%3==1:
     box(x,yc,3.483,.816,.433,.041,'iron')
     for k in range(14):box(x,yc-.196+k*.029,3.469,.824,.019,.042,'alum')
   if j%3==0:
    box(0,yc-span*.5,3.286,12.001,.276,.266,'beamcover')
    box(0,yc-span*.5,3.266,11.97,.129,.034,'alum')
   if j%2==1:
    for x in [-3.617,-1.193,1.193,3.617]:
     if large and j>=nz-4:
      cyl(x,yc,3.331,.527,.218,'beamcover',36)
      cyl(x,yc,3.318,.483,.016,'lamp',36)
      cyl(x,yc,3.311,.269,.018,'overhead',36)
      cyl(x,yc,3.291,.149,.026,'alum',24)
      cyl(x,yc,3.284,.126,.013,'tube',24)
     else:
      box(x,yc,3.426,.521,.726,.089,'pipe')
      box(x,yc,3.413,.432,.675,.028,'tube')
      for sy in [-1,1]:box(x,yc+.109*sy,3.399,.434,.024,.019,'alum')
     if abs(x)>2.1:
      area_light('会场 · 嵌灯',(x*.774,yc,3.214),(x*.774,yc,1.071),72.98 if large else 58.1,2.23,1.042,'FFFAF2',M+'/科教楼会议室')
  for x in [-5.616,5.616]:box(x,0,3.091,.297,2*d,.411,'hallwood')
  area_light('会场 · 天花回光',(0,-.013,2.233),(0,0,3.431),143.31,6.321,8.997,'FFEBD1',M+'/科教楼会议室')
 with part('讲堂 · 主席台与灯光'):
  box(0,(stage+d)*.5,.002,10.091,d-stage,.192,'walnut')
  box(0,(stage+d)*.5,.192,10.144,d-stage+.041,.033,'halllight')
  box(0,stage-.014,.16,10.152,.063,.037,'brass')
  for x in [-4.169,4.169]:
   box(x,stage-.286,0,1.201,.527,.097,'darkwood')
   box(x,stage-.286,.097,1.235,.558,.016,'halllight')
  for x in [-2.9,2.9]:
   area_light('会场 · 洗墙',(x,d-1.738,3.179),(x,d-.427,1.612),59.33,2.489,.371,'FFF1D2',M+'/科教楼会议室')
  area_light('会场 · 前场柔光',(.0,stage-.519,2.376),(.0,d-1.,1.11),87.006,4.612,.609,'F7FCFF',M+'/科教楼会议室')
 return stage
def lecture_area():
 oldstate=RNG.getstate();RNG.seed(5261)
 auditorium_fixtures()
 material('daisstone','会场 · 云纹石','383334',.333,noise=(4.61,'665A51'),coat=.166)
 tactile_layer('daisstone','504642','B0A18E',3.282,(.85,1.37,2.451),.863,.321,.03,.0001,3.18,.29)
 m=MAT['daisstone']
 for n in m.node_tree.nodes:
  if n.label=='色泽变化':
   n.color_ramp.elements[0].position=.493;n.color_ramp.elements[1].position=.501
   e=n.color_ramp.elements.new(.516);e.color=rgba('392F2A')
 hallzone=C+'/C6   五楼会议室'
 zone(hallzone+'/墙板、门与照明')
 with frame(*aud_at(0,0,0),-90):
  d=9.279
  stage=hallshell(d,10,True)
  zone(hallzone+'/主席台与投影')
  with part('五层 · 壁板、投影与天花吊架'):
   box(0,d-.084,0,12.119,.15,3.519,'walnut')
   for s in [-1,1]:
    x=s*4.764
    bands_at_frame(d-.181,x-1.209,x+1.209,.026,3.486,3,'hallwood')
    side_lamp(s*4.009,d-.268,2.01)
    box(s*5.249,d-.239,0,.672,.312,3.311,'halllight')
    hall_speaker(s*5.197,d-.558,2.302)
    for k in [-.16,0,.16]:box(s*5.249+k,d-.449,.018,.034,.072,2.218,'walnut')
   for h0 in range(5):
    box(0,d-.189,.141+h0*.655,7.071,.083,.638,'panels')
   box(0,d-.391,.461,4.317,.073,2.827,'black')
   box(0,d-.401,3.215,4.658,.221,.117,'alum')
   for h0 in [.428,.506]:rod((-2.199,d-.452,h0),(2.195,d-.452,h0),.017,'iron',15)
   mountain_slide(0,d-.455,.554,4.173,2.643)
   area_light('会场 · 幕面溢光',(0,d-.645,1.872),(0,stage,.784),45.07,3.295,2.147,'ECF7FF',M+'/科教楼会议室')
   box(0,2.671,3.441,.316,.299,.064,'steel')
   cyl(0,2.671,3.056,.038,.402,'alum',12)
   slab(rounded(0,2.671,.506,.442,.029),2.919,.144,'milk')
   for k in range(12):box(.162-.0256*k,2.449,2.962,.011,.009,.058,'steel')
   rod((.084,2.889,2.978),(.084,2.984,2.978),.066,'black',21,.069)
   rod((.084,2.984,2.978),(.084,3.002,2.978),.048,'lamp',20)
   # Desk, lectern and guest chairs
   talk_lectern(-3.943,stage+1.17,.228)
   with frame(-3.317,d-1.042,.226):
    cyl(0,0,0,.244,.031,'chrome',24)
    cyl(0,0,.03,.124,.069,'alum',20,.081)
    cyl(0,0,.079,.019,2.457,'chrome',14)
    orb(0,0,2.592,.058,.058,.058,'gold',2)
    # a folded, hanging red stage flag
    pts=[];fs=[]
    for i in range(20):
     u=i/19
     for j in range(21):
      t=j/20;R=(.351+.097*u)*t
      pts.append((-.005-.041*u-R,-.031-.071*u+.044*sin(t*4*tau+u*.7),2.469-u*2.114-.181*t+.044*sin(t*pi)*u))
      if i*j:
       a=i*21+j;fs.append((a-22,a-21,a,a-1))
    geom(pts,fs,'redlight',True)
   with frame(0,stage+.683,.225):
    for x in [-2.641,-1.294,0,1.294,2.641]:
     box(x,.025,.054,.087,.691,.695,'walnut')
    box(0,-.319,.061,5.526,.089,.671,'walnut')
    for x in [-2,-.687,.687,2]:
     box(x,-.371,.151,1.238,.039,.49,'daisstone')
     for z in [.136,.637]:box(x,-.393,z,1.264,.022,.01,'brass')
    slab(rounded(0,0,5.718,.806,.069),.703,.087,'walnut')
    slab(rounded(0,0,5.66,.774,.061),.789,.009,'darkwood')
    for i in range(5):
     x=1.098*(i-2)
     inst('boardChair',x,.739,0,180+rnd(-9.,9.),name='主席台 · 座位 '+str(i+1))
     carafe(x+.325,.021,.798)
     teacup(x+.219,.192,.798)
     panel_mic(x-.193,-.197,.798,180+rnd(-10,10))
     if i==2:meeting_laptop(.064,.061,.799,182)
     else:
      textbook(x-.036,.123,.798,.234,.315,.019,180+rnd(-5,5),'paper')
      gelpen(x-.091,.138,.821,38)
   indoor_plant(4.044,d-1.111,.225,1.383,'terra')
   indoor_plant(4.641,d-.823,.225,1.016,'porcelain')
  # 10 stepped tiers, seven pairs per row. Keep front, side and centre aisles clear.
  zone(hallzone+'/十排座椅')
  pitch=1.074;first=3.797
  for row in range(10):
   z=row*.061;y=first-pitch*row;fwd=y+pitch*.5;back=y-pitch*.5 if row!=9 else -d+.171
   with part(f'会场 · 第 {row+1:02d} 排台阶与地毯'):
    box(0,(fwd+back)*.5,0,11.736,fwd-back,z+.015,'walnut')
    box(0,(fwd+back)*.5,z+.015,11.719,fwd-back-.002,.021,'hallcarpet')
    for x,wid in [(0,1.239),(-5.272,1.196),(5.272,1.196)]:
     box(x,fwd-.033,z+.031,wid,.052,.009,'brass')
     for sg in [-1,1]:
      box(x+sg*(wid*.5-.061),fwd-.113,z+.033,.039,.133,.008,'hallamber')
   for side in [-1,1]:
    for i in range(7):
     x=side*(.864+i*.571)
     inst('audSeat',x,y,z+.036,name=f'礼堂 · {row+1:02d} 排 {7-i if side<0 else 8+i:02d} 座')
  with part('会场 · 铜质座号'):
   for row in range(10):
    z=row*.061+.036;y=first-pitch*row
    for side in [-1,1]:
     for i in range(7):
      x=side*(.864+i*.571)
      tc=f'{7-i if side<0 else 8+i:02d}'
      ink(tc,x,y-.349,z+.919,.031,.019,'walnut')
  with part('会场 · 侧过道及前排长桌'):
   box(0,(stage+first+.537)*.5,0,11.719,stage-first-.537,.036,'hallcarpet')
   for x in [-2.531,2.531]:
    slab(rounded(x,4.272,3.981,.349,.043),.738,.043,'walnut')
    for xx in [-1.831,0,1.831]:box(x+xx,4.307,.034,.04,.217,.712,'iron')
    box(x,4.406,.433,3.917,.036,.247,'hallwood')
    for i in range(5):
     xx=x-.8+.44*i
     if i%2==0:carafe(xx+.146,4.286,.781)
     else:open_notes(xx,4.231,.781,rnd(-4.,3.),.124,.177)
  for x in [-5.262,5.262]:area_light('讲堂 · 过道光',(x,-2.523,2.749),(x,-2.812,.381),48.15,1.374,4.987,'FFEED4',M+'/科教楼会议室')
  area_light('讲堂 · 观众席补光',(0,1.667,2.143),(0,-3.425,.814),68.779,4.711,.843,'E1F1FD',M+'/科教楼会议室')
 RNG.setstate(oldstate)
lecture_area()
def conference_area():
 state=RNG.getstate();RNG.seed(221139)
 hallzone=C+'/C5   二楼会议室'
 zone(hallzone+'/会议室与演示大屏')
 with frame(*conf_at(0,0,0),-90):
  d=6.025
  stage=hallshell(d,0,False)
  with part('二层 · 拼接大屏与立式音箱'):
   box(0,d-.021,0,12.049,.171,3.622,'walnut')
   bands_at_frame(d-.127,-5.998,5.998,.029,3.398,15,'hallwood')
   box(0,d-.196,.651,6.972,.099,2.532,'iron')
   w=6.824;h=2.426;y=d-.258;z=.709
   # The wall is an editable mosaic of twelve panels with an original public lecture slide.
   box(0,y,z,w,.029,h,'mediahead')
   for k in range(3):
    for j in range(4):
     x=(j-1.5)*w/4
     box(x,y-.018,z+.007+k*h/3,w/4-.008,.018,h/3-.011,'mediasky'if j>1 else'mediahead')
   for j,(x0,c)in enumerate([(1.02,'medialine'),(1.507,'mediaorange'),(2.242,'media')]):
    t=.68-j*.131
    pts=[(x0+.919*cos(a),y-.036-.009*j,1.906+t*sin(a)+.384*cos(a))for a in seq(0,tau,95)]
    polyline(pts,.011,c,7)
    a=[1.11,-.7,.233][j]
    orb(x0+.919*cos(a),y-.037-.009*j,1.906+t*sin(a)+.384*cos(a),.088,.042,.088,c,2)
   rod((1.541,y-.078,1.96),(1.541,y-.094,1.96),.261,'mediaorange',56)
   rod((1.541,y-.096,1.96),(1.541,y-.105,1.96),.228,'media',56)
   for i in range(57):
    px=rnd(.109,3.235);pz=rnd(.888,2.911);r0=rnd(.004,.017)
    if hypot(px-1.611,pz-1.84)>.761:rod((px,y-.066,pz),(px,y-.073,pz),r0,'media',9)
   ink('怀化三中  ·  科技讲堂',-2.336,y-.036,2.692,1.487,.118,'medialine')
   ink('仰望星空',-1.743,y-.036,2.063,2.556,.467,'media','kai')
   ink('认识我们的太阳系',-2.108,y-.036,1.552,1.974,.187,'media')
   box(-2.873,y-.041,1.229,.402,.004,.027,'mediaorange')
   for x0 in [-5.091,5.091]:
    hall_speaker(x0,d-.446,2.289)
    side_lamp(x0*.813,d-.263,1.851)
    for dx in [-.54,-.477,-.42,.421,.476,.543]:box(x0+dx,d-.189,.016,.032,.043,3.259,'halllight')
    box(x0,d-.332,.274,.494,.273,1.731,'black')
    for j in range(3):
     rod((x0,d-.49,.612+.523*j),(x0,d-.532,.612+.523*j),.184,'darkalu',27,.151)
     rod((x0,d-.53,.612+.523*j),(x0,d-.549,.612+.523*j),.107,'iron',27)
   talk_lectern(-3.762,stage+1.232,.226)
   for x in [3.62,4.364]:indoor_plant(x,stage+1.61,.226,1.204,'terra')
   with frame(.187,stage+1.011,.225):
    box(0,0,0,5.689,.68,.789,'walnut')
    slab(rounded(0,0,5.866,.843,.019),.789,.058,'darkwood')
    for j in range(4):
     x=-2.134+1.403*j
     inst('boardChair',x,.672,.005,180+rnd(-7,8))
     panel_mic(x+.24,-.217,.847,207)
     open_notes(x,.091,.85,179)
     teacup(x-.289,.173,.849)
     carafe(x-.412,.028,.849)
    for x in seq(-2.6,2.6,25):box(x,-.34,.104,.116,.034,.609,'darkwood')
   area_light('科教楼 · 屏幕反光',(0,5.676,2.071),(0,3.154,1.174),41.83,5.738,1.784,'CCECFF',M+'/科教楼会议室')
  zone(hallzone+'/研讨桌与座椅')
  # Continuous rectangular conference table with inset glass, note pads and microphones.
  with part('二层 · 研讨长桌和茶具'):
   box(0,-1.016,.004,11.748,8.919,.021,'hallcarpet')
   with frame(0,-1.011,.027):
    for s in [-1,1]:
     x=s*1.357
     slab(rounded(x,0,1.111,6.196,.093),.706,.071,'walnut')
     box(x,0,.774,1.041,6.126,.012,'darkwood')
     box(x,0,.784,1.023,6.111,.016,'tablecoat')
     for y in [-2.849,-1.064,1.064,2.849]:
      box(x,y,.0,.931,.059,.718,'walnut')
      box(x,y,.005,1.006,.093,.058,'iron')
     box(x-.435*s,0,.123,.071,6.071,.601,'walnut')
     for j in range(6):
      y=(j-2.5)*1.009
      seatx=x+s*.904
      inst('boardChair',seatx,y+rnd(-.066,.067),0,s*90+rnd(-7,7),name='研讨桌 · 座位 '+str(1+j+(0 if s<0 else 6)))
      with frame(x,y,.802,s*90):
       teacup(.306,-.293,0)
       carafe(-.303,.104,0)
       if (s+j)%4==0:meeting_laptop(.016,-.172,0,rnd(-4,5))
       else:
        open_notes(.016,-.196,0,rnd(-11,3))
        gelpen(.035,-.153,.019,rnd(3,53))
       panel_mic(.286,.193,.003,-22)
       box(.004,.267,.012,.293,.013,.124,'red')
       box(.004,.269,.003,.332,.085,.019,'chrome')
       txt((['物理组','生物组','化学组','地理组','数学组','信息组'] if s<0 else ['天文社','科创社','文学社','学生会','广播站','摄影社'])[j],.004,.282,.073,.202,.067,'paper','bold',.006,180,res=2)
       txt((['物理组','生物组','化学组','地理组','数学组','信息组'] if s<0 else ['天文社','科创社','文学社','学生会','广播站','摄影社'])[j],.004,.254,.073,.202,.067,'paper','bold',.006,0,res=2)
     for x0 in [-4.485,4.485]:
      # The two groups of side seats are linked rather than merged into the walls.
      if s>0:continue
      for j in range(6):inst('audSeat',x0,-2.582+j*.995,0,15 if x0<0 else -15,name='旁听席')
    box(0,-2.551,.145,1.596,.118,.589,'walnut')
    box(0,-2.647,.709,1.615,.911,.073,'walnut')
    box(0,-2.655,.78,1.612,.886,.026,'tablecoat')
    for x in [-.525,.524]:
     inst('boardChair',x,-3.454,0,rnd(-6,6))
     teacup(x+.057,-2.811,.808)
     open_notes(x-.118,-2.555,.807)
    for y in [-1.619,-.41,.873,2.012]:
     indoor_plant(0,y,.004,.926,'terra',26)
   area_light('科教楼 · 研讨桌',(0,-.922,3.19),(0,-.918,.802),136.824,5.636,5.761,'FFFAF2',M+'/科教楼会议室')
 RNG.setstate(state)
material('tablecoat','玻璃桌面 · 深棕','442920',.143,.12,noise=(2.416,'683E27'),coat=.52)
conference_area()
