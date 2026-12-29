# SPDX-License-Identifier: GPL-3.0-or-later
# Individual exercise books, student stationery and handwritten notes in the focus room.
material('notebook','练习纸','F6EED9',.79,noise=(68.,'FFFBEA'))
material('noteink','钢笔墨水','254575',.41)
material('notegrid','浅蓝墨印','779CB1',.85)
material('mathcyan','数学封面 · 青蓝','31777B',.34,coat=.32)
material('mathrust','语文封面 · 朱砂','AD543F',.37,coat=.23)
material('reeds','拉链帆布','B0B9AE',.84,noise=(113,'629097'),bump=(195,.00034,.25))
material('fleece','校服 · 深蓝织物','142D4F',.79,noise=(97,'284A72'),bump=(235,.0008,.312))
material('fleece2','校服 · 白色织物','D8DDE0',.77,noise=(124,'F0EBE1'),bump=(242,.0007,.296))
material('penp','透明笔身','667585',.264,.114,glass=.507)
material('bottle','随行杯 · 清蓝','66B8BB',.201,.253,glass=.423)
def printline(s,x,y,z,w,h,mat='navy',font='song',angle=0):
 txt(s,x,y,z,w,h,mat,font,.000105,0,angle,True,2)
def gelpen(x,y,z,a=0,ink='iron',pencil=False):
 with frame(x,y,z,a):
  if pencil:
   rod((0,-.081,.004),(0,-.068,.004),.00047,'black',6,.0023)
   rod((0,-.077,.004),(0,-.065,.004),.0013,'honey',8,.0039)
   rod((0,-.065,.004),(0,.052,.004),.0039,ink,6)
   for yy in [.052,.055,.057,.061]:rod((0,yy,.004),(0,yy+.004,.004),.00413,'chrome',9)
   rod((0,.064,.004),(0,.07,.004),.0039,'petal',8)
   return
  rod((0,-.074,.005),(0,-.068,.005),.0006,'steel',7,.0011)
  rod((0,-.068,.005),(0,-.055,.005),.00117,'chrome',9,.00451)
  rod((0,-.055,.005),(0,-.014,.005),.00491,ink,11,.00512)
  for yy in seq(-.0461,-.0266,9):rod((0,yy,.005),(0,yy+.00081,.005),.005115,'rubber',9)
  rod((0,-.014,.005),(0,.037,.005),.004997,'penp',11)
  rod((0,-.013,.005),(0,.039,.005),.00192,ink,8)
  rod((0,.036,.005),(0,.064,.005),.00537,ink,11)
  rod((0,.064,.005),(0,.066,.005),.00539,'chrome',11)
  rod((0,.066,.005),(0,.071,.005),.00371,ink,11)
  box(.00041,.044,.0113,.00381,.042,.00178,'alum')
  box(.00041,.063,.0081,.0038,.004,.0036,'chrome')
def hardcover(x,y,z,w,d,h,a,topic=0,detail=False):
 title,m,contrast,under=[
  ('数学','mathcyan','paper','teal'),('语文','mathrust','paper','dOrange'),('英语','bk6','paper','navy'),
  ('物理','bk1','navy','azur'),('化学','bk8','paper','petal'),('历史','bk4','deepred','gold'),
  ('地理','bk11','paper','mathrust'),('生物学','bk7','green','teal')][topic%8]
 with frame(x,y,z,a):
  box(0,0,.0016,w-.0026,d-.004,h-.0032,'notebook')
  box(0,0,0,w,d,.0018,m);box(0,0,h-.0017,w,d,.0017,m)
  box(-w*.5+.001,0,0,.0026,d,h,m)
  for zz in [.003,.005,.008,.012]:
   if zz<h-.002:box(.003,-d*.5+.00191,zz,w-.009,.00041,.000246,'silk')
  quad(-w*.442,0,h+.000073,.001442,d-.001,contrast)
  quad(-w*.417,0,h+.000074,.00072,d-.001,contrast)
  quad(w*.037,d*.324,h+.00008,w*.704,.00125,contrast)
  printline(title,.012,d*.195,h+.000181,w*(.591 if topic==7 else .467),.0331,contrast,'kai')
  if topic in [0,2,4,6]:
   s=min(w*.243,d*.187);xc=.007;yc=-.039
   for i in range(3):
    with frame(xc,yc,h+.000099+.000027*i,23+i*11):
     rectline(0,0,0,s*(1.491-.19*i),s*(1.497-.19*i),.0011,contrast)
   disk(xc,yc,h+.000081,s*.371,under,26)
   if detail:
    ring(xc,yc,h+.000203,s*.775,.000853,contrast,0,360,44)
    stroke([(xc+t*.051,yc+.018*sin(t*tau))for t in seq(-1,1,55)],h+.000232,.00089,'notebook')
  else:
   for j in range(3):
    pts=[(-w*.353,-.076)]+[(w*.268*t+.014,-.061+.051*abs(sin(t*2.31+j*.85))-.013*j)for t in seq(-1.55,1.33,14)]+[(w*.431,-.079)]
    slab(pts,h+.00009+j*.000029,0,[under,'brass',contrast][j])
  if detail:
   printline('普通高中教科书',.009,d*.393,h+.000205,w*.461,.00942,contrast,'bold')
   printline('必修   第一册',.021,d*.064,h+.000212,w*.351,.0089,contrast,'song')
   printline('高中课程',.009,-d*.421,h+.000219,w*.274,.00864,contrast,'song')
   # a page marker projecting just beyond the fore edge
   box(w*.5-.002,.04,h*.57,.024,.026,.00061,'yellowline')
  else:
   quad(.009,d*.382,h+.000196,w*.41,.00391,contrast)
   quad(.004,-d*.426,h+.000187,w*.29,.00274,contrast)
def study_notes(x,y,z,a=0,detail=False,exercise=0):
 # Paper bows gently toward its stitched gutter. Rules, writing and diagrams sit on the page.
 with frame(x,y,z,a):
  w=.134;d=.218
  box(0,0,0,w*2+.002,d+.003,.0016,'bk1' if exercise%3 else 'cream')
  for e in [-1,1]:
   box(e*.0674,0,.00153,w-.0006,d,.00562,'notebook')
   for i in range(3):
    box(e*.067,-d/2-.00011,.0027+i*.00137,w-.002,.00023,.00018,'silk')
   for j in range(6):
    t=j/6.;t2=(j+1.)/6.
    def edgept(k,s):return(e*(.00012+.0153*k),s*d/2,.00711+.00269*sin(pi*k))
    pts=[edgept(t,-1),edgept(t2,-1),edgept(t2,1),edgept(t,1)]
    face(pts if e>0 else pts[::-1],'notebook')
   for i in range(20):quad(.06974*e,-.094+i*.009555,.00729,.111,.000286,'notegrid')
   quad(.0693*e,.09591,.00741,.114,.00074,'mathrust')
   quad(e*.0186,-.00521,.007401,.00031,.187,'bk10')
  rod((.00004,-.106,.007),(.00004,.106,.007),.00068,'linen',8)
  if detail:
   h=.00767
   printline('三角函数',-.073,.0801,h,.059,.0101,'noteink','kai',1.8)
   for text,xx,yy,ww,hh in [('y = sin x',-.074,.0607,.065,.0081),('周期  T = 2π',-.067,.0433,.073,.00731),
      ('定义域   R',-.077,.0221,.058,.00661),('值域    [−1, 1]',-.069,.00421,.073,.00661),
      ('奇函数',-.093,-.0764,.0351,.00755),('sin(−x) = −sin x',-.068,-.088,.087,.0061)]:
    printline(text,xx,yy,h,ww,hh,'noteink','song',1.48)
   def chart(cx,cy,s=1,dy=0):
    for l,r in [((cx-.048,cy),(cx+.049,cy)),((cx,cy-.038),(cx,cy+.031)),((cx+.049,cy),(cx+.045,cy+.002)),((cx+.049,cy),(cx+.045,cy-.002)),((cx,cy+.031),(cx+.002,cy+.027)),((cx,cy+.031),(cx-.002,cy+.027))]:
     line(*l,*r,h,.00044,'navy')
    ps=[(cx+t*.046,cy+.023*sin(t*tau+dy))for t in seq(-1,1,57)]
    stroke(ps,h+.000031,.000689,'noteink' if dy else 'deepred')
    for i in [-3,-2,-1,1,2,3]:quad(cx+i*.0115,cy+.001,h+.000018,.000539,.00239,'navy')
   chart(-.069,-.038)
   chart(.0706,.0149,1,pi/2)
   printline('y = cos x',.069,.0746,h,.065,.0091,'noteink','song',-1.46)
   printline('思考',.0356,-.0441,h,.027,.00841,'deepred','kai',.784)
   for xx,yy,t in [(-.07074,-.0479,'O'),(-.0461,-.0472,'π'),(.0936,.003,'π')]:
    printline(t,xx,yy,h,.00478,.00568,'noteink')
   printline('cos x = sin (x + π/2)',.072,-.0616,h,.0982,.00665,'noteink','song',.814)
   line(-.101,.0704,-.044,.0734,h,.00068,'mathrust')
  else:
   for side in [-1,1]:
    n=RNG.randrange(4,17)
    for k in range(n):
     hh=.0825-k*.009568
     width=rnd(.041,.095)
     if k%5==4:continue
     x0=side*.068-.044
     for l in range(4):
      xx=x0+l*width/4
      line(xx,hh,xx+width*rnd(.121,.236),hh+rnd(-.00034,.001419),.007593,rnd(.000536,.001156),'noteink' if k%5 else 'deepred')
    if side==1 and n<10:
     stroke([(.072+t*.044,-.048+.0166*sin(t*tau+.24*exercise))for t in seq(-1,1,31)],.007586,.00064,'mathcyan')
def pouch(x,y,z,rot,m='reeds',w=.185,d=.068):
 with frame(x,y,z,rot):
  slab(rounded(0,0,w,d,.013,4),.0,.039,m)
  stroke(rounded(0,0,w-.002,d-.002,.012,4),.03925,.00158,'navy',True)
  slab(rounded(.019,.001,.051,.021,.003,3),.03938,.00072,'silk')
  box(.018,.001,.04018,.033,.0026,.00062,'navy')
  box(-.043,-d*.5,.032,.027,.009,.006,'chrome')
  box(-.061,-d*.5,.031,.022,.01,.007,'iron')
def flask(x,y,z,c='teal',h=.222,style=0):
 with frame(x,y,z):
  r=.0347
  if style==0:
   cyl(0,0,0,r-.001,h*.758,c,21,r)
   cyl(0,0,h*.758,r,h*.107,'chrome',21,r*.926)
   cyl(0,0,h*.865,r*.926,h*.124,c,21,r*.854)
   cyl(0,0,h*.989,r*.854,h*.012,'rubber',21)
   cyl(0,0,.003,r,.009,'chrome',21)
   ring(0,0,h*.75,r,.00068,'black',n=22,h=.003)
   box(0,-r-.0004,h*.636,.029,.00096,.006,'frost')
  elif style==1:
   cyl(0,0,.0,r,.015,'steel',18)
   cyl(0,0,.015,r,h*.721,'bottle',22,r+.001)
   cyl(0,0,.018,r-.002,rnd(.081,.115),'gg',18)
   cyl(0,0,h*.72+.015,r+.001,h*.133,'bottle',22,r*.817)
   cyl(0,0,h*.849+.015,r*.858,h*.12,c,22)
   for xx in [-1,1]:box(xx*.025,0,h-.003,.008,.008,.022,c)
   rod((-.027,0,h+.017),(.026,0,h+.017),.00432,c,9)
   for zz in [.055,.075,.095,.115,.135]:
    box(.00021,-r-.00079,zz,.013,.00126,.00137,'milk')
  else:
   cyl(0,0,0,.033,.094,c,21,.038)
   cyl(0,0,.094,.038,.004,'chalk',20)
   cyl(0,0,.096,.034,.002,'darkwood',20)
   tubepts([(.035+.028*sin(t),0,.049+.029*cos(t))for t in seq(0,pi,12)],.0051,c,7)
def ruler(x,y,z,ang=0):
 with frame(x,y,z,ang):
  slab(rounded(0,0,.16,.024,.003,3),0,.00142,'silk')
  for i in range(76):
   hh=.009 if i%5==0 else .0056
   box(-.075+.002*i,.012-.5*hh,.00144,.00026,hh,.00018,'noteink')
  for i in range(4):printline(str(i*5),-.075+.05*i,-.003,.00172,0,.00423,'navy','bold')
def desk_items(i):
 seed=RNG.getstate();RNG.seed(3728+i*5)
 special=i==0
 s=-1 if i%7 not in [4,6] else 1
 if i in [5,14,19]:s=0
 n=[4,5,1,8,4,0,2,5,2,3,6,4,3,1,0,5,3,1,7,0,4,2,6,3][i]
 top=.77253
 if s==0:n=0
 if i==19:
  hardcover(-.133,-.022,top,.19,.261,.027,7.116,1)
  pouch(.094,.071,.773,-29.93,'navy')
  gelpen(.103,-.019,.773,47.9,'dOrange',True)
  RNG.setstate(seed)
  return
 for j in range(n):
  w=rnd(.161,.195);d=rnd(.202,.26);h=rnd(.013,.029)
  a=rnd(-9.6,9.6)
  xx=s*(.177+rnd(-.009,.009));yy=.022+rnd(-.019,.019)
  if j==n-1:
   if special:xx=-.181;yy=.021;w=.191;d=.245;a=-6.145;h=.019
   hardcover(xx,yy,top,w,d,h,a,i%8,special)
  else:textbook(xx,yy,top,w,d,h,a,pick(BOOK))
  top+=h+.00044
 if n>2 and i%3==1:pouch(s*.174,.036,top+.00041,71.7,pick(['navy','teal','reeds','wood']),.151,.062)
 if i in [7,10,11,18,22]:
  flx=-s*.097
  hardcover(flx,rnd(-.086,.011),.77286,.183,.246,.0169,rnd(-16.,15.),(i+3)%8)
  gelpen(flx,-.011,.791,rnd(-44,52),'navy',i%2==0)
 else:
  x0=.097*(-s) if s else rnd(-.093,.093);y0=-.0395+rnd(-.029,.001)
  ang=rnd(-9.817,9.786)
  if special:x0=.089;y0=-.044;ang=2.148
  study_notes(x0,y0,.77286,ang,special,i)
  r=rnd(-29,34)
  if special:
   gelpen(.215,-.046,.7804,-6.2,'black')
   gelpen(-.165,.167,.7733,85.516,'deepred')
   ruler(.012,-.188,.77316,6.179)
  elif i%3:
   gelpen(x0+.053*(-s if s else 1),y0,.7804,r,pick(['black','navy','sky','red']),i%4==1)
  else:
   gelpen(x0,.138,.774,rnd(73.44,105.92),'black')
   if i%2==0:gelpen(x0+.044,-.046,.781,rnd(-24,32),'deepred')
 if i%5 in [0,1,3]and i!=5:
  xx=(-s*.248 if s else -.226)
  flask(xx,rnd(.121,.147),.7731,('teal' if special else pick(['mint','deepred','alum','chalk','seatcyan','dOrange','darkalu','teal','sky'])),rnd(.198,.269),1 if special else pick([0,0,0,1,1,2]))
 if special or i%5 in [2,4]or i==5:
  if i%3 and i not in [14]:pouch(-.088*s,.141,.773,rnd(-11.98,9.14),pick(['reeds','mint','navy','brickEdge','dOrange','cream']))
  else:
   with frame(.123 if s<0 else -.115,.145,.7733,11.331):
    slab(rounded(0,0,.062,.065,.004,4),0,.0143,'ivory')
    quad(0,0,.0146,.061,.0642,'yellow')
    if special:
     printline('复习',0,.014,.01481,.027,.009,'navy','kai',8)
     printline('P. 56',.005,-.007,.0148,.032,.009,'navy','kai',5)
 if i in [8,15,20,23]:
  with frame(.151,.133,.773,7.815):
   slab(rounded(0,0,.041,.026,.005,4),0,.012,'chalk')
   box(.004,0,.011,.025,.026,.002,'red')
 RNG.setstate(seed)
def lecture_extras():
 with part('204 · 讲桌控制台、电脑和板擦托架'):
  with frame(0,.218):
   # Teacher's desk has a recessed equipment shelf on the teacher side.
   box(-.263,3.389,.456,.596,.066,.492,'darkalu')
   box(-.263,3.422,.769,.49,.018,.086,'black')
   box(-.263,3.434,.799,.342,.008,.016,'alum')
   for z in seq(.527,.671,6):box(-.262,3.438,z,.457,.014,.009,'steel')
   box(.465,3.384,.393,.639,.072,.622,'wood')
   for zz in [.588,.792]:
    box(.462,3.424,zz,.629,.013,.011,'darkwood')
    box(.458,3.454,zz-.114,.247,.051,.022,'chrome')
   with frame(-.209,3.261,1.097,169.4):
    slab(rounded(0,0,.337,.213,.014,4),.0,.013,'steel')
    slab(rounded(0,-.057,.099,.065,.006,4),.0133,.001,'alum')
    for i in range(6):
     for j in range(14):
      if i==0 and 4<j<10:continue
      box(-.143+j*.022,.007+.016*i,.0132,.019,.014,.002,'black')
    box(.012,.007,.013,.107,.013,.002,'black')
    beam((0,.098,.012),(0,.185,.203),.339,.012,'darkalu')
    beam((0,.09,.027),(0,.169,.186),.317,.003,'win1')
    for j in range(5):
     beam((-.081,.122+.0061*j,.107+.0135*j),(-.011,.122+.0061*j,.107+.0135*j),.0018,.0019,'pipe')
    beam((-.14,.088,.011),(.14,.088,.011),.013,.014,'iron')
   # Colour-coded push buttons and a coiled cable
   box(-.544,2.922,1.094,.184,.123,.008,'black')
   for x in [-.605,-.574,-.543,-.512,-.481]:
    cyl(x,2.92,1.101,.009,.008,'red' if x<-.58 else 'alum',10)
   tubepts([(-.222,3.152,1.111),(-.436,3.083,1.104),(-.441,2.948,1.108),(-.51,2.95,1.11)],.0039,'iron',7)
  # Louvres and connectors on projector, retracted screen and light track
  box(0,1.756,2.985,.328,.304,.021,'porcelain')
  for j in range(11):
   box(.018+j*.012,1.591,3.037,.005,.009,.08,'steel')
   box(-.151+j*.012,1.591,3.037,.005,.009,.08,'steel')
  box(-.012,1.588,3.127,.097,.01,.017,'darkalu')
  box(.134,1.59,3.119,.012,.012,.009,'green')
  for x in [-.187,.187]:
   for y in seq(1.62,1.781,13):box(x,y,3.029,.01,.006,.083,'steel')
  tubepts([(.005,1.598,3.13),(.007,1.522,3.169),(.014,1.524,3.261),(.039,1.608,3.272),(.026,1.732,3.305),(.022,1.723,3.487)],.007,'rubber')
  box(-.108,4.216,3.223,2.911,.127,.118,'alum')
  box(-.108,4.149,3.188,2.846,.026,.049,'milk')
  for x in [-1.566,1.349]:
   box(x,4.173,3.207,.041,.207,.156,'steel')
   box(x,4.285,3.31,.042,.048,.169,'pipe')
  # Small brackets for the four moving panels
  for x in [-2.362,-1.279,1.297,2.361]:
   box(x,4.226,1.614,.027,.018,.218,'brass')
   box(x,4.212,1.631,.015,.017,.191,'darkalu')
  for dx in [-.241,-.121,.121,.245]:
   box(-.633+dx,4.239,1.782,.0049,.009,.036,'chalk')
  for zz in [1.501,2.099]:box(-.651,4.24,zz,.034,.009,.0043,'chalk')
  txt('π',-.391,4.239,1.733,.048,.044,'chalk','song',.004)
  txt('1',-.682,4.239,2.102,.021,.044,'chalk','song',.004)
  # Chalk dust on the tray
  for i in range(76):
   xx=rnd(-2.163,2.192)
   orb(xx,rnd(4.15,4.208),.989,rnd(.0014,.006),rnd(.0021,.008),rnd(.001,.0035),pick(['ivory','chalk','chalk']),1)
