# SPDX-License-Identifier: GPL-3.0-or-later
# Replace the earlier elevation study. Keep the ground levels of the campus
# and the six furnished rooms in the red wings.
for i in range(1,8):
 c=take('G%d '%i)
 for o in list(c.objects):
  if i==2 and o.name.startswith('东院 · 红楼之间'):continue
  if i in (3,5) and o.name.startswith(('课桌椅 ·','标准教室 ·')):continue
  discard(o)
for col in [take('高三部'),take('东院围墙')]:
 for o in list(col.objects):
  x,y,z=o.location
  if col.name=='高三部' and z>4.6 or col.name=='东院围墙' and 99<x<151 and 76<y<86 and z>4.45:discard(o)
for o in list(sc.objects):
 x,y,z=o.location
 if 119<x<191 and 117<y<133 and o.name.startswith('校园车辆'):discard(o);continue
 if 96<x<207.11 and 63<y<146 and z>4.35 and o.name.startswith(('常绿灌木','红花檵木')):discard(o)
def louvered_ac(x,y,z,w=1.,h=.743,metal='dust',scale=1.):
 # Front grille, sill, coolant pair and wall brackets.
 with frame(x,y,z):
  box(0,-.208,0,w,.416,h,metal)
  box(0,-.422,.033,w-.058,.022,h-.066,'oldWhite')
  radius=.403*min(h,w*.796);p=-w*.097
  rod((p,-.433,h/2),(p,-.449,h/2),radius,'acFins',36)
  for r in [.18,.37,.56,.74,.91,1.]:hoopXZ(p,-.455,h/2,r*radius,.006 if r<.99 else .013,metal,32)
  for k in range(9):
   a=k*tau/9
   rod((p,-.457,h/2),(p+radius*cos(a),-.457,h/2+radius*sin(a)),.006,metal,5)
  rod((p,-.45,h/2),(p,-.463,h/2),.059,metal,12)
  box(w*.319,-.439,h*.737,w*.163,.016,.046,'blueLab')
  for k in range(9):box(w*.338,-.436,h*.126+k*.029,w*.158,.015,.013,'silverTrim')
  for q in (-1,1):
   box(q*w*.295,-.236,-.06,.058,.5,.06,'steel')
   beam((q*w*.295,-.417,-.061),(q*w*.295,-.03,-.247),.037,.041,'steel')
  tubepts([(w*.492,-.257,.154),(w*.551,-.253,.155),(w*.57,-.183,.248),(w*.567,.044,.286)],.022,'linen',7)
def hanging_panel(x,y,z,w,h,angle,mat='mirror3',trim='sash'):
 p=h*sin(radians(angle));b=z+h-h*cos(radians(angle))
 face([(x-w/2,y-p,b),(x+w/2,y-p,b),(x+w/2,y,z+h),(x-w/2,y,z+h)],mat)
 for k in [-1,1]:
  beam((x+w*.5*k,y-p,b),(x+w*.5*k,y,z+h),.034,.04,trim)
  rod((x+w*.478*k,y-p*.54,b+h*.44),(x+w*.478*k,y+.03,z+h*.324),.011,'steel',6)
 box(x,y-p,b,w+.028,.046,.037,trim)
def glass_strip(x,y,z,w,n,steps,openings=(),tone=2,palette=None):
 for i in range(n):
  u=x-w/2+(i+.5)*w/n
  box(u,y+.054,z,w/n,.069,sum(steps),'mirror5')
  elev=z
  for k,h in enumerate(steps):
   if palette is not None:color=palette[k]
   else:color='mirror'+str(min(4,max(0,tone+pick([-1,0,0,0,0,1]))))
   if (i,k)in openings:
    hanging_panel(u,y-.024,elev+.019,w/n-.042,h-.042,17.3,'mirror4')
   else:
    face([(u-w/n*.5,y,elev),(u+w/n*.5,y,elev),(u+w/n*.5,y,elev+h),(u-w/n*.5,y,elev+h)],color)
   elev+=h
 for j in range(n+1):box(x-w*.5+j*w/n,y-.016,z,.042,.084,sum(steps),'glassFrame')
 for j in range(len(steps)+1):box(x,y-.017,z+sum(steps[:j])-.021,w,.081,.042,'glassFrame')
def aged_drips(x,y,z,w,lenmax=.82,count=35,m='weep'):
 for j in range(count):
  a=x+rnd(-w,w)*.5
  length=rnd(.09,lenmax)*pick([1.,.4,.53])
  width=rnd(.011,.065)
  face([(a-width,y,z-length*.24),(a-.6*width,y,z-length*.85),(a,y,z-length),(a+.3*width,y,z-length*.83),(a+width,y,z),(a-.8*width,y,z)],m)
material('weep','檐下雨痕','594542',.746,glass=.725)
material('fadeWall','浅色风化痕迹','666659',.807,glass=.718)
def stairscreen(x,y,z,w,h):
 with frame(x,y,z):
  plate(0,0,0,w,h,.078,.189,'sash')
  for i in seq(-w/2+.16,w/2-.16,1+round(w/.153)):
   for k in range(5):
    dz=(h-.24)/5
    beam((i-.073,0,.12+k*dz),(i+.073,0,.12+(k+1)*dz),.014,.014,'steel')
    beam((i+.073,.015,.12+k*dz),(i-.073,.015,.12+(k+1)*dz),.014,.014,'steel')
  for dz in [.09,h*.45,h-.13]:box(0,-.016,dz,w-.11,.058,.068,'steel')
def hall_towers():
 zone(district(1)+'/01   知味堂 · 后楼')
 with part('后楼 · 七层砖墙、边跨与背窗'):
  box(0,1.436,-.163,38.88,10.183,25.91,'redHall')
  for j in range(7):
   with frame(0,0,j*3.684):
    with frame(0,6.591,0,180):
     for tx in seq(-16.834,16.834,9):
      window(tx,0,.918,2.733,1.947,pick(['mirror1','mirror2','closedPane']),'sash',3,.324)
     box(0,.023,-.07,38.98,.219,.121,'oldWhite')
    for s in [-1,1]:
     with frame(s*19.528,0,0,s*90):
      box(0,0,-.109,13.089,.201,.144,'oldWhite')
      for tx in [-2.612,1.012,4.787]:window(tx,-.056,.868,2.116,2.017,'closedPane','sash',3)
      if j%2==0:louvered_ac(1.294,-.029,.027,1.032,.739)
    box(0,-5.22,-.19,38.941,3.6,.19,'tile2')
    for s in [-1,1]:
     box(s*18.548,-5.338,0,2.069,3.995,3.701,'redHall')
     box(s*18.637,-5.283,-.064,2.322,4.22,.125,'oldWhite')
     for x in [10.169*s,13.65*s]:
      window(x,-3.749,.943,2.396,1.923,'mirror5','silverTrim',2,.341)
     if j<6:box(s*13.777,-6.888,-.043,3.012,.248,1.16,'redHall')
     railing((s*12.228,-6.89),(s*15.33,-6.89),1.123,.28,'steel',1.267,0,'silverTrim')
     for tx in [12.21,14.918]:cyl(s*tx,-6.898,.018,.084,3.749,'claret',8)
     if j%3==2:louvered_ac(s*13.551,-3.64,.124)
    if j==6:
     # The high window band comes forward under the upper eaves.
     box(0,-4.782,.003,27.658,2.686,3.589,'redHall')
     for x in [-10.128,-6.194,6.194,10.128]:
      window(x,-6.216,.51,2.408,2.286,'closedPane','silverTrim',3,.316)
      box(x,-6.254,.457,2.54,.31,.059,'oldWhite')
      if abs(x)<7:box(x,-6.295,.536,.769,.068,1.532,'nightDoor')
     window(0,-6.327,.328,7.857,2.437,'closedPane','sash',8,.361)
     for e in [-1,1]:box(e*4.12,-6.147,0,.48,.666,3.614,'redHall')
     box(0,-6.854,0,27.061,.222,.421,'redHall')
     railing((-13.6,-6.831),(13.6,-6.831),.421,.468,'steel',1.383,1,'steel')
  flatroof(0,.024,25.814,39.083,13.622,.55,'redHall','roofd',2.434)
  box(-.479,1.61,25.811,6.624,5.229,1.283,'redHall')
  flatroof(-.479,1.61,27.105,6.818,5.425,.237,'redHall','roof')
  ac_bank(-12.415,2.312,25.814,3)
 with part('知味堂 · 悬挑屋檐与防雷带'):
  # Single continuous stepped soffit avoids coplanar shading at changes in depth.
  edges=[(-14.744,-8.311,-7.001),(-8.311,-3.094,-7.372),(-3.094,3.206,-7.121),(3.206,14.773,-7.346)]
  contour_soffit=[(a,y-.721) for l,r,y in edges for a in (l,r)]+[(14.773,-5.195),(-14.744,-5.195)]
  slab(contour_soffit,25.534,.212,'oldWhite')
  for i,(a,b,y) in enumerate(edges):
   x=.5*(a+b);w=b-a
   box(x,y-.62,25.746,w,.213,.744,'redHall')
   box(x,y-.614,26.482,w,.241,.057,'claret')
   box(x,y-.646,25.746,w,.211,.102,'oldWhite')
   aged_drips(x,y-.731,25.971,w,.284,31,m='fadeWall')
   if i:
    y0=edges[i-1][2]
    box(a,.5*(y+y0)-.621,25.756,.166,abs(y0-y)+.136,.73,'redHall')
  for i in seq(-15,15,19):cyl(i,-7.447,25.813,.016,1.056,'steel')
  beam((-15.,-7.447,26.864),(15.,-7.447,26.864),.035,.035,'steel')
 for sign,side in [(-1,'北'),(1,'南')]:
  with part('知味堂 · '+side+'侧弧形玻璃筒与金属顶圈'):
   x=sign*16.556;y=-6.196
   cyl(x,y,-.029,1.965,26.697,'sash',36)
   for j in range(14):
    z=.157+j*1.897
    curved_windows(x,y,z,2.018,120,420,15,1.896,pick(['mirror1','mirror2']if j>6 else ['mirror0','mirror1']),'glassFrame',1,0,.028)
   ring(x,y,26.666,1.946,.293,'oldWhite',0,360,60,.287)
   disk(x,y,26.757,1.875,'roofd')
   ring(x,y,26.951,1.976,.322,'silverTrim',0,360,60,.048)
   for t in [126,166,206,246,286,326,366,406]:
    th=radians(t)
    cyl(x+2.003*cos(th),y+2.003*sin(th),.14,.0223,26.514,'sash',8)
   cyl(x,y,-.02,2.035,.21,'granite',48)
def hall_main():
 zone(district(1)+'/02   知味堂 · 正立面')
 # Front wall is 12.1 metres forward of the rear block's centre.
 with frame(0,-12.14,0):
  with part('门厅与两层退台 · 主体'):
   box(0,5.49,-.021,27.376,5.861,18.208,'redHall')
   box(0,1.393,4.077,27.376,2.868,14.152,'redHall')
   box(0,1.302,.023,8.62,2.71,4.061,'redHall')
   for sign in (-1,1):
    box(11.699*sign,1.466,-.021,3.976,3.055,20.664,'redHall')
    box(11.699*sign,4.467,18.051,3.976,3.244,2.547,'redHall')
    for x in [4.325,9.618]:box(x*sign,1.253,-.019,.445,2.732,4.091,'redHall')
    box(11.736*sign,-.056,.018,4.028,.076,.599,'redBase')
    box(11.691*sign,2.901,20.605,4.099,6.33,.143,'claret')
    box(11.691*sign,2.914,20.694,4.169,6.435,.117,'silverTrim')
    box(11.721*sign,-.067,1.371,2.267,.147,16.324,'sash')
   box(0,3.822,18.215,19.381,7.692,.135,'roofd')
   box(0,.017,18.349,19.776,.486,.365,'redHall')
   box(0,-.141,18.697,19.705,.267,.126,'silverTrim')
   aged_drips(0,-.053,18.205,18.718,1.919,231)
   for u in seq(-4.331,4.331,4):
    for v in [1.72,4.92]:box(u,v,18.277,.258,.271,1.888,'oldWhite')
   for v in [1.72,4.919]:box(0,v,20.076,9.443,.298,.209,'oldWhite')
   for x in seq(-4.444,4.445,13):box(x,3.321,20.134,.179,3.428,.144,'oldWhite')
   box(0,3.321,20.281,9.538,3.633,.171,'oldWhite')
   for e in [-1,1]:
    box(e*7.294,3.821,18.311,4.818,.337,.773,'sash')
    railing((e*4.944,3.79),(e*9.645,3.79),19.103,.18,'steel',1.248,0,'steel')
  with part('蓝黑玻璃中庭 · 分格与九扇上悬窗'):
   steps=[1.238,1.01,1.412,1.296,.74,1.404,1.378,1.619,.819,1.112,1.177]
   glass_strip(0,-.141,4.332,8.267,9,steps,{(4,1),(1,4),(3,4),(5,4),(7,4),(1,8),(3,8),(5,8),(7,8)},palette=['mirror5','mirror5','mirror0','mirror0','mirror1','mirror1','mirror1','mirror2','mirror2','mirror2','mirror2'])
   for sign in [-1,1]:
    glass_strip(sign*11.722,-.196,1.43,2.06,2,[1.51,1.63,.61,1.924,1.771,.676,1.799,1.73,1.524,1.497,1.26],palette=['mirror5','mirror5','mirror3','mirror0','mirror0','mirror3','mirror1','mirror1','mirror1','mirror2','mirror2'])
  for sign,side in [(-1,'北'),(1,'南')]:
   with part('知味堂 · '+side+'翼银框横窗与室外机'):
    x=6.771*sign
    for i in range(3):
     z=5.126+4.136*i
     box(x,-.083,z-.172,2.834,.165,2.697,'oldWhite')
     window(x,-.217,z,2.501,2.278,'closedPane','sash',3,.307,.048,False,True,False)
     if i!=1:
      box(x+.414*sign,-.268,z+.063,.729,.021,1.401,'nightDoor'if sign>0 else'curtainW')
     box(x,-.296,z-.092,2.846,.46,.112,'oldWhite')
     if i==0 or (i==1 and sign>0):
      for sx in [-.554,.554]:louvered_ac(x+sx,-.229,z-.873,1.051,.832)
     if i==1 and sign<0:louvered_ac(x-.959,-.309,z-.906,1.08,.874)
     for k in [-1,1]:box(x+k*1.199,-.116,z-.94,.048,.432,.922,'silverTrim')
     box(x,-.187,z-.969,2.579,.329,.055,'silverTrim')
    drainpipe(x+1.56*sign,-.092,4.33,13.714,.045,'polyDrain')
   words=('生如逆旅','一苇以航')if sign<0 else('心之所向','素履以往')
   with part('知味堂 · '+('左联'if sign<0 else'右联')+' · '+' '.join(words),.007) as motto:
    for j,t in enumerate(words):
     txt(t,9.118*sign,-.196,13.817-j*6.338,.984,5.713,'leafGold','kai',.133,vert=True,res=6,space=.759)
     for k in range(4):
      zz=13.817-j*6.338+(1.5-k)*5.713/4
      for dh in [-.176,.18]:rod((9.118*sign,-.029,zz+dh),(9.118*sign,-.153,zz+dh),.037,'brass',6)
   motto.o['题字']='  '.join(words)
   with part('知味堂 · '+side+'门洞、玻璃门扇与门楣'):
    x=sign*7.028
    box(x,.024,.017,5.117,2.3,.082,'steps')
    box(x,.11,3.416,5.339,1.144,.632,'oldWhite')
    box(x,-.423,3.491,5.383,.126,.483,'oldWhite')
    txt('文 明 就 餐' if sign<0 else '节 约 粮 食',x,-.502,3.729,3.098,.289,'red','bold',.025,res=2)
    box(x,2.501,.028,5.312,.14,3.443,'nightDoor')
    window(x,.868,.069,4.953,3.372,'mirror5','sash',4,.278,.059,sill=False)
    for xx in [-.121,.121]:cyl(x+xx,.774,.996,.026,.67,'chrome')
    if sign<0:
     for i in (-1,1):
      with frame(x+i*1.215,.844,0,-i*74):
       pane(-i*.603,0,.094,1.202,2.424,'shopGlass','sash')
      box(x+.609*i,.706,.112,1.157,.081,2.333,'nightDoor')
     for i in range(2):louvered_ac(x-1.422+i*3.048,-.257,4.088,1.101,.729)
    else:
     box(x,.307,.123,4.958,.672,.883,'steelGrey')
     box(x,.187,1.012,4.983,.971,.066,'silverTrim')
  placard('知味堂',0,-.158,3.902,3.313,.606,'oldWhite','kai',.093,6)
  with part('知味堂 · 门前宣传栏、盖板和支撑'):
   box(0,-.424,.38,8.197,.133,2.973,'bbService')
   plate(0,-.507,.323,8.292,3.068,.064,.144,'bbService')
   for s in [-1,1]:
    box(s*4.021,-.391,.01,.111,.183,3.364,'bbService')
    box(s*4.022,-.42,.003,.311,.399,.152,'granite')
   box(0,-.51,.494,8.07,.059,2.798,'oldWhite')
   for i,t in enumerate(['膳食营养','饮食安全','光盘行动']):
    x=(i-1)*2.636
    poster(x,-.56,1.761,2.506,2.351,'paper','bbService',t,'steelGrey',9)
   box(0,-.62,3.37,8.496,.699,.083,'bbService')
with eframe(66.117,1.027,0,-90):
 hall_towers()
 hall_main()
