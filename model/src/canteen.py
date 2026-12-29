# SPDX-License-Identifier: GPL-3.0-or-later
# Dining hall inferred from the published counter and table details. The quantity of bays is illustrative.
CAX=-122.078;CAY=258.403;CANG=-3.58;CAF=CAZ+.371
CAFHT=4.236
def cafept(x,y,z):
 t=radians(CANG)
 return(CAX+cos(t)*x-sin(t)*y,CAY+sin(t)*x+cos(t)*y,CAF+z)
def dining_finishes():
 material('floorcf','食堂 · 绿水磨石','6A8D81',.332,.003,noise=(41,'B8CDB7'),bump=(85,.0026,.138),coat=.087)
 material('steeltop','拉丝不锈钢','B9BDBD',.351,.822,noise=(188,'CED2D3'),bump=(241,.00025,.198))
 material('cfwall','食堂釉面墙裙','9AB9B1',.327,.031,noise=(28,'BCD1C8'),coat=.11)
 material('cfmenu','灯箱 · 菜单朱红','B6221E',.426,.142,emit=.234)
 material('cftube','窗口灯箱','FFF6D3',.56,.0,emit=.794)
 material('tomato','番茄','DB432A',.411,.022,noise=(27,'A42D16'))
 material('egg','蒸蛋','E3A523',.471,.016,noise=(32,'FDE888'))
 material('spinach','青菜','39702B',.462,.02,noise=(68,'6C9929'))
 material('pepper','青椒','2A743E',.287,.014,noise=(121,'639326'))
 material('rice','米饭','ECE3CF',.614,.0,noise=(267,'FFFAF0'),bump=(244,.00266,.54))
 material('braise','红烧','723722',.334,.058,noise=(42,'C06324'))
 material('tofu','豆腐','D9B785',.403,.012,noise=(134,'FAECD4'))
def mealtray(style):
 with asset('plate'+str(style),'餐盘 · 套餐 '+str(style+1)):
  w=.363;d=.284
  slab(rounded(0,0,w-.019,d-.022,.026,6),0,.023,'steeltop')
  slab(rounded(0,0,w,d,.024,6),.022,.007,'chrome')
  for i,(x,y,ww,dd)in enumerate([(-.078,-.061,.158,.109),(.082,-.059,.134,.107),(-.111,.068,.092,.102),(.0,.068,.101,.099),(.112,.067,.091,.101)]):
   ff=[('rice',),('spinach','tofu'),('tomato','egg'),('braise','pepper'),('egg','tofu','tomato')][i]
   ps=rounded(x,y,ww,dd,.0146,5)
   slab(ps,.026,.006,'titanium')
   edge(ps,.029,.006,.005,'alum')
   if style==0:continue
   if i==0:
    orb(x,y,.039,.071,.048,.037,'rice',2,True,.11)
    for j in range(63):
     r=rnd(.013,.981);t=rnd(0,tau)
     orb(x+.061*r*cos(t),y+.043*r*sin(t),.041+.034*sqrt(1-r*r),.0047,.0027,.0021,'rice',1)
   else:
    for j in range(18):
     xx=x+rnd(-.36,.36)*ww;yy=y+rnd(-.34,.34)*dd
     if i==4 and style==1:cyl(xx,yy,.031,.0128,.0214,'tofu',7)
     else:orb(xx,yy,.037+(j%3)*.0051,rnd(.0085,.018),rnd(.009,.017),rnd(.008,.016),pick(ff),1,True,.233)
  for x in [.166,.179]:rod((x,-.122,.038),(x,.134,.038),.0039,'darkwood',7,.0024)
def cafe_table(style):
 with asset('cafeset'+str(style),'学生餐桌 · 不锈钢与蓝凳 '+str(style+1)):
  slab(rounded(0,0,1.741,.807,.037,6),.742,.043,'titanium')
  slab(rounded(0,0,1.748,.814,.038,6),.78,.014,'steeltop')
  box(0,0,.524,1.213,.061,.081,'pipe')
  for s in [-1,1]:
   xx=.57*s
   box(xx,0,.068,.123,.16,.678,'titanium')
   box(xx,0,.672,.115,.691,.064,'steel')
   box(xx,0,.035,.104,1.329,.075,'frost')
   for q in [-1,1]:
    yy=.617*q
    box(xx,yy,.013,.126,.133,.046,'rubber')
    cyl(xx,yy,.089,.04,.319,'pipe',12)
    cyl(xx,yy,.396,.073,.044,'titanium',12)
    c='dblue' if style in [0,1]else 'seatblue'
    cyl(xx,yy,.424,.174,.031,c,26,.178)
    cyl(xx,yy,.455,.178,.016,c,26,.172)
    cyl(xx,yy,.471,.172,.005,c,26,.15)
    ring(xx,yy,.475,.142,.004,'sky',n=26,h=.0012)
  # Third pair of seats between the legs
  for s in [-1,1]:
   y=.619*s
   box(0,y,.052,1.131,.079,.056,'pipe')
   cyl(0,y,.087,.039,.34,'titanium',12)
   cyl(0,y,.42,.174,.036,'seatblue',26,.178)
   cyl(0,y,.455,.177,.018,'seatblue',26,.162)
  if style==1:
   with frame(.627,.001,.794):
    slab(rounded(0,0,.187,.111,.017,4),0,.099,'teal')
    box(0,0,.096,.088,.016,.006,'iron')
    face([(-.037,0,.102),(.036,0,.102),(.048,-.016,.151),(-.048,-.008,.163)],'milk')
    box(-.014,-.055,.034,.091,.004,.007,'chalk')
  if style==2:
   with frame(-.516,.011,.795):
    box(0,0,.001,.124,.133,.176,'steel')
    for j in range(28):
     x=rnd(-.051,.048);y=rnd(-.055,.051)
     rod((x,y,.117),(x+rnd(-.032,.032),y+rnd(-.021,.029),rnd(.231,.282)),.0038,pick(['darkwood','wood','board']),5)
def food_dishes(i):
 with asset('pan'+str(i),'食堂 · 保温菜盆 '+str(i+1)):
  ps=rounded(0,0,.284,.433,.033,5)
  slab(ps,0,.104,'steeltop')
  edge(ps,.091,.016,.018,'frost')
  slab(rounded(0,0,.265,.407,.022,4),.101,.004,'worktop')
  for k in range(62):
   xx,yy=rnd(-.104,.104),rnd(-.187,.187)
   z=.109+.016*sin(12*xx+1.1)*cos(8*yy)
   mat=pick([['braise','tomato','pepper','braise'],['spinach','pepper','tofu','spinach'],['egg','egg','tomato'],['tofu','tofu','tomato'],['rice']][i])
   if mat=='tofu':rb(xx,yy,z-.009,.031,.035,.025,rnd(-34,21),mat)
   else:orb(xx,yy,z,rnd(.023,.041),rnd(.018,.037),rnd(.018,.035),mat,1,True,.241)
  if i!=4:
   orb(.011,.148,.153,.046,.061,.028,'frost',2)
   rod((0,.103,.166),(.089,.332,.287),.007,'chrome',8)
   rod((.073,.289,.267),(.093,.368,.308),.012,'darkwood',9)
def buildup_canteen():
 zone(H+'/H9   食堂/01   外墙与门廊')
 with part('食堂 · 基座、立柱、落地门和明窗'):
  box(0,0,-.72,37.812,21.826,.703,'concrete')
  box(0,0,-.159,37.505,21.47,.166,'floorcf')
  box(0,-10.631,-.207,37.982,2.517,.216,'floor')
  box(.76,-11.634,-.269,37.074,.648,.284,'steps')
  for k in range(3):
   box(-3.187,-12.403+k*.367,-.483,28.84,.385,.161*(k+1),'granite')
   box(-3.187,-12.394+k*.368,-.341+k*.161,28.843,.429,.037,'pave2')
  for x in [-17.894,17.894]:
   box(x,-11.416,-.127,.116,2.233,.349,'steps')
  # shopfront and blue roller shutters under the white cantilever
  openings=[(-14.676,4.428,.923,2.51),(-9.76,3.267,.02,3.23),(-5.976,3.825,.02,3.21),(-1.262,3.995,.951,2.426),(3.426,3.413,.019,3.263),(7.981,3.993,.02,3.21),(13.237,4.92,.024,3.226)]
  opening_wall(-18.77,18.77,-9.724,0,CAFHT,.266,openings,'tile')
  for i,(xp,sp,si,wh)in enumerate(openings):
   if i in (4,5,6):
    box(xp,-9.755,si,sp,.184,wh,'sky')
    for j in range(36):box(xp,-9.89,si+.087*j,sp,.123,.027,'azur')
    for u in [-.5,.5]:box(xp+u*sp,-9.854,si,.073,.135,wh,'steel')
    box(xp,-9.82,si+wh-.096,sp+.163,.471,.219,'alum')
   elif i in (1,2):
    if i==2:
     for u in [-1,1]:
      door(xp+u*.854,-9.718,.024,1.718,2.736,'alum','darkalu',-92*u,u,True)
     window(xp,-9.736,2.761,sp,.486,'gg','alum',4,0,sill=False)
    else:window(xp,-9.764,si,sp,wh,'gg','alum',4,.251,sill=False)
   else:
    window(xp,-9.754,si,sp,wh,'glass','alum',5,.237)
    iron_grille(xp,-9.852,si,sp,wh)
  for x in [-17.743,-11.856,-3.781,1.249,5.671,11.073,17.74]:
   cyl(x,-11.47,0,.169,CAFHT,'tile2',14)
   cyl(x,-11.47,.009,.204,.322,'granite',14)
   cyl(x,-11.47,3.868,.151,.364,'marble',14,.345)
  for ang,x,y,w,d,n in [(-90,-18.594,.361,20.23,.266,5),(90,18.599,.361,20.237,.266,5),(180,0,10.587,37.437,.267,9)]:
   with frame(x,y,0,ang):
    ops=[((i+.5)*w/n-w/2,w/n*.78,.935 if ang!=180 else 1.157,2.703 if ang!=180 else 2.377)for i in range(n)]
    opening_wall(-w/2,w/2,.0,0,CAFHT,d,ops,'whitewall')
    for xx,wd,si,ht in ops:
     window(xx,.0,si,wd,ht,'glass','alum',4,.234)
     box(xx,.129,si-.059,wd+.141,.24,.059,'marble')
     if ang==180:iron_grille(xx,-.139,si,wd,ht)
    box(0,.16,0,w,.082,.864,'cfwall')
    box(0,.19,.812,w,.069,.062,'mint')
    box(0,.191,.029,w,.089,.127,'granite')
  for x in [-14.581,-7.291,0,7.291,14.581]:
   for y in [-8.788,-.063,6.561]:
    box(x,y,-.034,.466,.518,4.347,'whitewall')
    box(x,y,.002,.503,.557,1.191,'cfwall')
    box(x,y,1.132,.526,.58,.088,'mint')
    box(x,y,.013,.534,.576,.142,'granite')
    box(x,y,3.652,.565,.654,.571,'whitewall')
   box(x,.361,3.81,.531,20.364,.398,'whitewall')
  # Beam and flat panel ceiling
  box(0,0,4.046,37.647,21.725,.208,'milk')
  for y in [-8.803,-.056,6.518]:box(0,y,3.808,37.642,.552,.272,'whitewall')
  for x in seq(-18.003,18.003,31):box(x,0,4.031,.015,21.186,.026,'pipe')
  for y in seq(-9.623,10.41,21):box(0,y,4.025,37.214,.016,.029,'pipe')
  for x in seq(-18.451,18.421,47):quad(x,.339,.008,.0094,20.147,'pavegrey')
  for y in seq(-9.543,10.439,26):quad(0,y,.008,37.411,.009,'pavegrey')
  box(-8.12,-10.133,3.197,8.711,.294,.632,'slate')
  txt('学生食堂',-8.126,-10.305,3.51,3.18,.471,'led2','kai',.046)
  for x in seq(-14.741,16.074,7):soffit_light(x,-10.554,3.741,.168)
  for x in [-16.375,-2.193,16.74]:
   indoor_plant(x,-10.577,.021,1.289,'terra')
 with part('食堂 · 楼上回廊和弧形阳台'):
  for j in range(1,3):
   z=CAFHT+(j-1)*3.712;ht=3.712
   box(-.129,.708,z,37.122,19.737,ht-.113,'tile')
   box(-.318,-.497,z-.244,37.624,22.131,.271,'tile2')
   cyl(15.473,-9.456,z-.217,3.134,.262,'tile',36)
   ring(15.473,-9.456,z+.035,3.081,.19,'tile',180,360,28,.744)
   ring(15.473,-9.456,z+.771,3.028,.063,'alum',180,360,28,.093)
   for ang,x,y,w,n in [(0,-.177,-9.26,36.967,9),(-90,-18.754,.708,19.761,5),(90,18.512,.708,19.761,5),(180,-.119,10.662,37.16,9)]:
    with frame(x,y,z,ang):
     for i in range(n):
      xx=(i+.5)*w/n-w/2
      window(xx,-.041,.874,w/n*.742,1.981,'any','alum',4,.25)
      if ang==180:old_ac(xx+.733,-.124,.14)
     if ang==0:
      box(-3.368,-2.142,.001,30.462,.216,.641,'tile')
      railing((-18.462,-2.171),(11.882,-2.171),.628,.487,'pipe',1.583,1,'chrome')
      for xx in seq(-18.321,12.292,8):box(xx,-2.083,0,.412,.371,ht,'tile2')
     else:box(0,-.021,2.881,w+.466,.257,.126,'parapet')
   for x in [-17.956,17.854]:drainpipe(x,-9.416,z,.12+ht)
  top=CAFHT+7.424
  flatroof(0,-.432,top,37.803,22.197,.863,'tile','roofd',2.294)
  for x in [-12.145,10.757]:
   box(x,0,top,10.779,17.737,2.656,'tile')
   flatroof(x,0,top+2.712,11.178,18.123,.457,'tile2','roof')
   roofmetal(x,0,top+3.121,11.32,18.214,'frost',.679)
   for j in [-3.781,-1.273,1.263,3.777]:window(x+j,-8.923,top+1.126,1.871,1.087,'win2','alum',2,.28)
  ac_bank(-3.7,-6.143,top+.056,5)
  box(-.886,8.48,top,9.345,3.435,2.118,'tile2')
  roofmetal(-.886,8.472,top+2.14,9.854,3.717,'frost',.713)
def service_line():
 zone(H+'/H9   食堂/02   售餐窗口与后厨')
 with part('食堂 · 八个服务窗口与传菜台'):
  for s in [-1,1]:
   x=s*17.548
   box(x,2.921,.016,2.261,.206,4.071,'tile')
   with frame(x,2.782,0):
    window(0,0,.011,1.48,2.492,'win3','darkalu',2,.226,sill=False)
    box(0,-.031,.02,1.447,.093,1.222,'pipe')
    box(.037,-.077,1.416,.844,.022,.248,'green')
    txt('工作区',.037,-.102,1.543,.566,.117,'milk','bold',.021)
  for x in seq(-16.501,16.501,9):
   box(x,2.519,.044,.18,.738,3.969,'tile')
   box(x,2.131,.136,.105,.059,3.084,'steel')
  for i,(title,words)in enumerate([
    ('早餐',('馒头','烧卖','鸡蛋')),('特色米粉',('牛肉粉','三鲜粉','肉丝粉')),
    ('家常小炒',('青椒肉丝','番茄炒蛋','清炒时蔬')),('套餐',('红烧肉','豆腐','时令蔬菜')),
    ('自选餐',('鱼香肉丝','蒸鸡蛋','小白菜')),('面食',('汤面','拌面','饺子')),
    ('蒸菜',('排骨','南瓜','豆角')),('粥点',('八宝粥','小米粥','红豆粥'))]):
   with frame((i-3.5)*4.125,2.355,.012):
    box(0,.017,.027,4.103,.855,.937,'cream')
    box(0,-.436,.029,4.112,.071,.172,'steel')
    for x in [-1.985,.0,1.985]:box(x,-.452,.09,.074,.083,.852,'titanium')
    box(0,-.057,.946,4.121,1.305,.063,'steeltop')
    box(0,.077,1.011,3.987,.763,.055,'alum')
    for x in [-1.921,-.177,1.917]:box(x,.134,1.03,.056,.166,1.884,'alum')
    # Glass sneeze guard and red list
    window(0,.102,1.597,3.907,1.319,'clear','alum',3,.129,.042,False,True,False)
    box(0,.017,1.608,3.921,.237,.06,'steeltop')
    box(-.428,.017,1.754,2.164,.053,.681,'cfmenu')
    box(-.429,-.019,2.231,2.096,.012,.019,'yellow')
    txt(title,-.47,-.034,2.326,.81,.131,'yellow','song',.009,res=3)
    for j,name in enumerate(words):
     xx=-1.095+.691*j
     txt(name,xx,-.029,2.052,.476 if len(name)>2 else .31,.106,'cftube','bold',.009,res=2)
     for k in range(2):box(xx,-.022,1.835+k*.038,.3 if k else .381,.013,.009,'yellow')
    # White backlit band with a hand-drawn bowl emblem
    box(0,-.145,2.73,4.123,.494,.832,'darkalu')
    box(-1.488,-.411,2.772,1.045,.103,.743,'cfmenu')
    txt(str(i+1).zfill(2),-1.489,-.49,3.142,.671,.453,'yellow','bold',.033)
    box(.544,-.412,2.771,2.967,.116,.74,'cftube')
    txt(title,.128,-.506,3.191,1.46 if len(title)>2 else .953,.354,'darkrust','kai',.043)
    box(.136,-.484,2.952,1.364,.031,.027,'mathrust')
    rod((1.489,-.477,3.148),(1.489,-.504,3.148),.291,'mathrust',32)
    extrudeXZ(arc(1.489,3.157,.211,180,360,22,.153),-.52,.019,'chalk')
    box(1.489,-.533,3.099,.478,.018,.031,'milk')
    box(1.489,-.519,2.977,.199,.019,.036,'chalk')
    for dx in [-.093,.0,.093]:
     tubepts([(1.489+dx+.016*sin(t*1.63*pi),-.529,3.189+.147*t)for t in seq(0.,1.,9)],.011,'ivory',6)
    for k in range(9):inst('pan'+str((k+2*i)%5),-1.646+.348*k,.012,1.066)
    # Angle-mounted payment display and small return shelf
    box(1.617,-.242,1.008,.406,.446,.078,'iron')
    box(1.615,-.181,1.077,.311,.347,.073,'alum')
    box(1.608,-.139,1.133,.074,.091,.361,'titanium')
    box(1.615,-.193,1.383,.407,.141,.194,'darkalu')
    box(1.614,-.273,1.411,.33,.029,.124,'screen')
    txt('0.00',1.599,-.296,1.473,.199,.066,'led','bold',.009)
    box(.59,-.462,1.011,.572,.319,.037,'steeltop')
    for k in range(5):cyl(-1.467,-.48,1.009+k*.027,.124,.054,'mint',20,.157)
    box(1.496,-.694,.677,.176,.454,.073,'pipe')
    box(0,-.84,.742,3.802,.303,.04,'steeltop')
    for s in [-1,1]:
     box(s*1.298,-.605,.354,.054,.061,.415,'pipe')
     beam((s*1.298,-.606,.43),(s*1.298,-.917,.742),.051,.039,'pipe')
    if i in [1,5]:
     wallclock(1.182,-.062,2.19,.296)
    if i%2==1:area_light('食堂 · 灯箱',(0,-.564,2.692),(0,-.482,.277),42.5,3.894,.233,'FFFAE9',M+'/食堂')
  for x in [-16.482,-8.279,.0,8.216,16.503]:
   cyl(x,.179,.024,.204,.052,'steeltop',18)
   cyl(x,.179,.07,.037,1.012,'chrome',10)
   orb(x,.179,1.094,.059,.059,.059,'chrome',2)
   rod((x,.18,1.059),(x,1.715,1.062),.031,'chrome',10)
   rod((x,.18,.372),(x,1.715,.375),.022,'chrome',8)
   cyl(x,1.726,.025,.041,1.084,'chrome',9)
 with part('食堂 · 厨房不锈钢工作台与蒸柜'):
  for x in seq(-14.884,14.884,6):
   for y in [5.081,8.856]:
    box(x,y,.894,4.796,1.362,.109,'steeltop')
    for xp in [-2.222,.0,2.221]:
     for yp in [-.539,.539]:box(x+xp,y+yp,.0,.084,.087,.91,'pipe')
    box(x,y,.186,4.424,1.282,.061,'titanium')
    if y<7:
     for k in [-1.525,-.619,.28,1.18]:
      if k>0:
       cyl(x+k,y+.15,1.01,.327,.539,'steeltop',22)
       cyl(x+k,y+.15,1.55,.346,.054,'alum',22,.296)
       box(x+k,y+.15,1.598,.198,.037,.029,'darkalu')
      else:
       for n in range(6):cyl(x+k,y+.068,1.018+n*.051,.17,.067,'porcelain',16,.228)
    else:
     for xx in [-1.262,.027,1.306]:
      box(x+xx,y,.995,.989,.789,.148,'steel')
      cyl(x+xx,y,1.132,.384,.189,'worktop',20,.489)
     frustum(x,y,2.582,4.749,2.278,.559,4.067,.869,'steeltop')
     box(x,y,3.138,.967,.817,.938,'pipe')
  for x in [-17.892,17.901]:
   box(x,6.112,0,1.21,4.953,2.442,'titanium')
   with frame(x,6.115,0,90 if x<0 else -90):
    for xx in seq(-1.852,1.851,4):
     box(xx,-.619,.16,1.134,.13,2.01,'steeltop')
     box(xx-.435,-.721,.749,.051,.099,.721,'darkalu')
     box(xx-.22,-.697,1.932,.274,.077,.121,'navy')
def dining_hall():
 zone(H+'/H9   食堂/03   餐厅与餐具')
 for j in range(3):mealtray(j);cafe_table(j)
 for k in range(5):food_dishes(k)
 for i,x in enumerate([-16.231,-14.317,-12.406,-10.488,-8.573,-6.208,-4.301,-2.402,1.094,3.008,4.928,6.843,9.106,11.018,12.935,14.851,16.783]):
  for k,y in enumerate([-6.986,-4.525,-2.103]):
   # keep the entrance clear
   if k==0 and i in (4,5):continue
   inst('cafeset'+str((i+3*k)%3),x,y,.011)
   if i in [1,2,6,10,12,15]or k==2 and i in [4,11]:
    if k%2==0:
     for q in [-1,1]:
      inst('plate'+str(1+(i+k+q//2)%2),x+.566*q,y-.178,.805,rnd(-6.122,4.626))
    if i%2:inst('plate0',x,y+.218,.806,180)
    else:inst('plate2',x+.56,y+.208,.806,178.826)
 with part('食堂 · 照明、吊扇与吊牌'):
  for ix,x in enumerate(seq(-16.61,16.61,9)):
   for y in [-7.246,-4.113,-1.623,3.861,7.415]:
    fluoro(x,y,4.059,1.548,.297)
    if ix%2==0:
     area_light('食堂 · 区域照明',(x,y,3.528),(x,y,0),135+18*(y<0),3.311,1.734,'FFF8EC',M+'/食堂')
   if ix%2==1:
    with frame(x,-5.681,3.963,rnd(-180,180)):fan(.668,'alum')
    with frame(x,-.867,3.963,rnd(-180,180)):fan(.627,'alum')
  for i,x in enumerate([-14.571,-7.286,.002,7.294,14.573]):
   for u in [-1,1]:rod((x+u,-.209,4.027),(x+u,-.209,3.314),.009,'steel',6)
   box(x,-.481,3.106,2.687,.112,.416,'cfmenu')
   txt(['按需取餐','文明用餐','珍惜粮食','光盘行动','餐具回收'][i],x,-.564,3.321,1.611,.236,'cftube','kai',.031)
   poster(x,-.361,1.784,.413,.862,'paper','deepred','节约','steel',8)
  for i in [-1,1]:
   with frame(17.318*i,-3.018,.01,i*-90):
    for y in [-4.67,4.57]:indoor_plant(y,.041,.023,1.209,'terra')
    box(0,.024,.011,6.241,.683,.568,'wood')
    box(.0,0,.534,6.346,.737,.109,'board')
    box(0,0,.619,6.184,.613,.081,'soil')
    for x in seq(-2.883,2.883,10):indoor_plant(x,0,.659,.719,'terra',19)
  # Ceiling bounce
  for x in [-12.474,-.531,11.773]:area_light('食堂 · 反射光',(x,-3.48,3.235),(x,-3.28,4.063),239.,8.741,6.31,'FFF3DF',M+'/食堂')
dining_finishes()
with frame(CAX,CAY,CAF,CANG):
 buildup_canteen()
 dining_hall()
 service_line()
