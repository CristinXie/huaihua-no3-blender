# SPDX-License-Identifier: GPL-3.0-or-later
"""Upper campus · reverse view of the blue track. Floors remain aligned with the classroom furniture."""
exec('def add_foliage'+read('green').split('def add_foliage')[1].split('def branch_trunk')[0])
def slimrail(p,q,z,h=.306,m='silverTrim',pitch=1.51):
 x1,y1=p;x2,y2=q;n=max(1,ceil(hypot(x2-x1,y2-y1)/pitch))
 for j in range(n+1):
  x=x1+(x2-x1)*j/n;y=y1+(y2-y1)*j/n
  cyl(x,y,z-.013,.023,h+.026,m,7)
  cyl(x,y,z-.008,.047,.032,m,7)
 for dh in [.47*h,h]:rod((x1,y1,z+dh),(x2,y2,z+dh),.029 if dh==h else .013,m,8)
def campus_badge(s,x,y,z,h=2.8,ambiguous=False):
 # Custom pierced seal and irregular white stone, local origin at bottom centre.
 with frame(x,y,z):
  with part('楼牌 · '+s+' / 白石与朱印',.012)as bg0:
   w=h*.563
   points=[(-.44,.071),(-.467,.169),(-.469,.618),(-.43,.685),(-.377,.586),(-.396,.771),(-.414,.839),(-.379,.917),(-.277,.966),(-.185,.987),(.046,.999),(.169,.98),(.277,.935),(.304,.891),(.298,.764),(.326,.716),(.356,.806),(.403,.727),(.409,.596),(.463,.521),(.46,.25),(.492,.181),(.486,.087),(.428,.041),(.271,.027),(.116,.033),(.059,.091),(-.042,.129),(-.085,.032),(-.326,.032)]
   extrudeXZ([(u*w,v*h)for u,v in points],-.065,.128,'satinSeal')
   cx=-.225*w;sz=.29*w
   plate(cx,-.156,.117*h,sz,sz*1.08,.022,.037,'cutRed')
   with frame(cx,-.157,.117*h):
    for sign in [-1,1]:
     for j in [0,1]:
      with frame(sign*.107,0,.13+j*.213,0):
       for u in [-.064,.008,.065]:box(u,0,-.075,.022,.032,.143,'cutRed')
       for t in [-1,1]:box(t*.033,0,t*.055,.083,.034,.022,'cutRed')
   for k in range(4):rod((.053*sqrt(k+1),.027,.25*h+k*.148*h),(.053*sqrt(k+1),.135,.25*h+k*.148*h),.035,'steel',7)
  with part('楼牌题字 · '+s,.005)as title:
   txt(s[0],-.099*w,-.191,.752*h,w*.539,h*.327,'inkStone','kai',.09,roll=-6.1,res=6)
   txt(s[1],.135*w,-.194,.349*h,w*.513,h*.389,'inkStone','kai',.097,roll=3.,res=6)
  title.o['题字']=s;title.o['照片校读']='远景字形待核对'if ambiguous else'依实景挂匾'
def creeper_assets():
 for i in range(4):
  with asset('terrace'+str(i),'西楼花槽 · 垂蔓 '+str(i+1)):
   sprays=[]
   for j in range(29):
    x=(j-14)*.105
    h0=rnd(.136,.349)
    for k in range(3):
     u=x+rnd(-.069,.069);v=rnd(-.16,.07)+(.116*k-.12)
     z=h0+rnd(-.102,.065)
     sprays.append((u,v,z,.238,.224,.211,rnd(2.43,4.8)))
     orb(u,v,z-.075,.173,.172,.143,'camphor'+str(pick([1,2,3])),1,False,.138)
    if j%2 or RNG.random()>.37:
     end=rnd(.291,.864)
     u=x+rnd(-.108,.158)
     tubepts([(x,0,.02),(u,-.31,.169),(u+.095,-.354,-.11),(u,-.363,-end)],.012,'shrub0',5)
     for k in range(1+int(end*6)):
      z=-k*.156+.073
      sprays.append((u+rnd(-.106,.106),-.309+rnd(-.104,.099),z,.178,.176,.231,rnd(2.36,4.94)))
   add_foliage(sprays,'camphor',2)
creeper_assets()
def vinebox(x,y,z,w=2.947,scale=1.):
 with frame(x,y,z):
  box(0,-.237,-.434,w,.516,.413,'maroonShade')
  box(0,-.244,-.463,w+.041,.551,.072,'polyDrain')
  rect(0,-.235,-.052,w+.059,.551,.061,.071,'redWest')
  quad(0,-.235,.011,w-.046,.427,'blackSoil')
  for u in [-w*.313,w*.313]:
   box(u,-.224,-.536,.096,.535,.098,'iron')
   beam((u,-.026,-.708),(u,-.393,-.537),.051,.054,'iron')
  inst('terrace'+str(RNG.randrange(4)),0,-.269,.01,0,(w/2.946,1.,scale),'外廊花槽 · 常春藤')
def corridor_gallery(n,j,southern=False):
 w=n*8.27;h=3.666
 if j>0:
  box(0,-6.32,-.093,w,.227,1.044,'redSouth'if southern else'redWest')
  box(0,-6.319,.951,w+.062,.286,.063,'oldWhite')
  slimrail((-w/2,-6.331),(w/2,-6.331),1.016,.284,pitch=1.498)
 for k in range(n):
  x=(k+.5)*8.27-w*.5
  for t in [-1,1]:box(x+t*4.069,-6.11,-.016,.188,.382,h-.186,'ashWall')
  if not southern:continue
  if j>0:
   for a in [-3.9,-1.96,0,1.96,3.9]:
    box(x+a,-6.804,3.301,.053,1.369,.068,'silverTrim')
    beam((x+a,-6.269,3.013),(x+a,-7.29,3.307),.032,.035,'steel')
   box(x,-6.835,3.366,8.266,1.236,.027,'frost')
   box(x,-7.443,3.301,8.272,.046,.072,'steel')
   for a in [-3.693,3.693]:rod((x+a,-6.414,2.912),(x+a,-7.29,3.346),.019,'silverTrim',6)
def west_windows(j):
 # Solid apron and upper lights with real open lower sashes.
 w=8.27*9
 box(0,-6.327,-.117,w,.253,1.172,'redWest')
 box(0,-6.441,1.031,w,.189,.083,'oldWhite')
 box(0,-6.447,3.325,w,.184,.246,'redWest')
 for k in range(9):
  mid=(k-4)*8.27
  for i in range(9):
   x=mid+(i-4)*(8.27/9)
   dye=['mirror1','mirror2','mirror3'][j-1]
   if (i+k+j)%8==0:dye='mirror'+str(1+j)
   pane(x,-6.374,2.608,.9188,.729,dye,'glassFrame',.028)
   if (i+k*3+j*4)%9 not in (1,6):
    mat='lightSmoke' if (i+j+k*11)%5==0 and j<3 else dye
    pane(x,-6.376,1.096,.9188,1.533,mat,'glassFrame',.029)
   else:
    box(x,-6.378,1.101,.918,.044,.058,'sash')
    if (i+k*11+j)%4==0:
     box(x,-6.372,1.105,.056,.056,1.592,'glassFrame')
    if (i+j+k)%2==0:box(x,-6.377,2.585,.923,.091,.052,'sash')
  for t in [-1,1]:box(mid+t*4.081,-6.006,-.014,.143,.497,3.409,'ashWall')
def wing_stairs(j):
 # Two flights of eleven. Clear a 3.06 m run, 1.44 m landing to the inside of the back wall.
 half=3.666/2
 box(0,-2.363,-.224,8.271,7.934,.226,'chip')
 box(0,6.22,0,8.269,.246,3.454,'redWest')
 box(0,-3.311,2.742,8.27,.216,.732,'ashWall')
 for t in [-1,1]:
  box(t*3.998,1.486,.004,.24,9.593,3.448,'ashWall')
  box(t*3.218,-3.311,0,1.826,.221,2.767,'ashWall')
  box(t*3.002,3.889,-.221,1.993,4.581,.226,'chip')
  box(t*3.002,1.52,.004,1.993,.164,3.445,'ashWall')
  if j>0:railing((t*2.012,1.601),(t*2.012,6.067),.009,.964,'steel',1.302,1,'darkwood')
 if j<3:
  box(0,5.378,half-.177,4.016,1.454,.18,'chip')
  for k in (0,1):
   with frame(-.999 if k==0 else .999,1.603 if k==0 else 4.661,half*k,180*k):
    stair(0,0,.003,1.937,3.058,half,11,'oldWhite','steps',False)
    for t in [-1,1]:
     railing((t*.931,.015),(t*.931,3.051),.127,.902,'steel',1.078,1,'darkwood',half+.011)
  for t in [-1,1]:
   railing((t*1.936,4.661),(t*1.936,6.075),half+.003,.932,'steel',.891,1,'darkwood')
  rod((-.069,4.651,half+.928),(.069,4.661,half+1.026),.038,'darkwood')
  # Light serves the front slab. Recessed landing lights sit on the back wall.
  soffit_light(0,-.262,3.439,.196)
  box(.0,6.066,half+2.171,.737,.099,.164,'steelGrey')
  box(.0,6.004,half+2.184,.668,.061,.133,'lamp')
 if j==3:
  railing((-1.946,1.556),(-.035,1.556),.008,1.052,'steel',1.125,1,'darkwood')

def room_face(k,j,real,brick,west):
 span=8.27;h=3.666
 box(0,0,-.224,span,12.642,.226,'chip')
 if west and k==1 and j==0:
  for s in [-1,1]:
   x=s*3.46
   box(x,1.495,.001,1.344,9.595,h-.224,brick)
   box(x,1.495,.008,1.401,9.595,1.093,'periwinkle')
   box(s*2.883,-3.336,.002,.252,.496,3.421,'oldWhite')
  box(0,-3.288,2.992,6.062,.316,.437,'ashWall')
  for y in [-1.811,.822,3.462,5.112]:soffit_light(0,y,h-.289,.139)
  with frame(0,6.321,0,180):
   box(0,.016,2.785,8.291,.326,.864,brick)
   box(0,-.602,2.809,6.474,1.661,.132,'oldWhite')
   box(0,-.092,3.046,5.617,.273,.846,brick)
   txt('高三部',0,-.263,3.461,2.48,.575,'castGold','kai',.094,res=5)
  quad(0,.47,.004,5.559,12.192,'stoneEntry')
  return
 if not real:
  box(0,1.489,0,8.27,9.608,h-.219,brick)
  box(0,-3.316,0,8.269,.161,h-.221,'ashWall')
 else:
  for a in [-1,1]:box(a*(span/2-.064),1.467,0,.128,9.637,h-.216,'whitewall')
  ops=[(sg*1.951,2.94,.865,1.936)for sg in [-1,1]]
  opening_wall(-span/2,span/2,6.194,0,h-.213,.227,ops,brick)
  ops=[(sg*1.376,2.136,.841,1.862)for sg in [-1,1]]+[(sg*3.254,1.077,0,2.565)for sg in [-1,1]]
  opening_wall(-span/2,span/2,-3.341,0,h-.214,.199,ops,'whitewall')
 if not j:
  for x,w in [(-3.982,.306),(0,5.433),(3.982,.306)]:
   box(x,-3.394,.012,w,.049,.573,'periwinkle')
 for s in [-1,1]:
  yy=-3.35 if real else -3.447
  x=s*3.254
  window(s*1.376,yy,.841,2.136,1.862,'glass'if real else pick(['closedPane','mirror5','nightDoor']),'sash',3,bar=.045)
  if j==0:iron_grille(s*1.376,yy-.091,.838,2.151,1.872)
  if real:
   window(x,yy,2.242,1.077,.326,'glass','darkalu',2,0,sill=False)
   door(x,yy,0,1.077,2.24,'darkwood','board',74 if s==1 and k==1 else 0,-1 if s==1 else 1)
  else:
   window(x,yy,.009,1.075,2.577,'mirror5','sash',1,.21,sill=False)
   box(x,yy-.054,.055,.893,.043,1.376,'nightDoor' if not j else 'wood2')
   box(x,yy-.077,1.813,.046,.036,.39,'sash')
   cyl(x+.282,yy-.111,.968,.018,.229,'silverTrim',6)
  if j==1 and k<5 and s<0:
   box(-2.706,-3.568,2.499,.067,.437,.367,'darkalu')
   for e in [-1,1]:txt(str(301+k),-2.706+e*.039,-3.582,2.682,.337,.165,'chalk','bold',.01,deg=e*90,res=2)
 box(0,-4.828,h-.456,.172,3.039,.253,'ashWall')
 box(0,-4.782,h-.329,1.248,.24,.113,'milk')
 with frame(0,6.194 if real else 6.366,0,180):
  for s in [-1,1]:
   window(s*1.951,-.034,.864,2.945,1.943,'glass'if real else'closedPane','darkalu',4,.24)
   box(s*1.951,-.087,.766,3.129,.278,.084,'marble')
  if (k*12+j*7)%5==1:ac(.08,-.208,1.102,1.091,.841)
  if k%3==1:drainpipe(3.984,-.114,-.211,h,.067,'polyDrain')
  if j==0:box(0,-.024,.006,span,.21,.588,'redBase')
def updated_wing(idx,x,y,a,n,west=False,south=False):
 with frame(x,y,SZ,a):
  zone(district(idx)+'/01   教室、过道与外墙')
  w=n*8.27;h=3.666;brick='redSouth'if south else'redWest'
  for j in range(4):
   with frame(0,0,h*j):
    with part(('西楼'if west else'南楼' if south else'北楼')+' · '+str(j+1)+'层 / 门窗和走廊'):
     for k in range(n):
      xx=(k+.5)*8.27-w*.5
      with frame(xx):
       if west and k==0:wing_stairs(j)
       else:room_face(k+int(south),j,(west or south) and j==1 and k+int(south) in(1,2,3),brick,west)
     box(0,-6.274,-.226,w+.022,.335,.256,brick if j else 'steps')
     box(0,6.269,-.228,w,.328,.255,brick)
     for sign in [-1,1]:
      box(sign*(w/2-.045),.0,-.126,.239,12.734,h-.166,brick)
      if not j:box(sign*(w/2-.068),.005,.014,.206,12.719,.862,'redBase')
     if west and j:west_windows(j)
     elif j>0:corridor_gallery(n,j,south)
     else:
      for k in range(n+1):
       x0=k*8.27-w*.5
       if west and k in [1,2]:continue
       box(x0,-6.171,.018,.379,.399,h-.178,'ashWall')
       box(x0,-6.171,.012,.393,.418,.684,'periwinkle')
      if not west:
       for k in range(n):
        mid=(k+.5)*8.27-w*.5
        if south and k>=4:continue
        if k%2==1:continue
        box(mid,-6.85,.033,4.735,.915,.245,'steps')
        quad(mid,-6.85,.28,4.62,.825,'blackSoil')
        for ix,xx in enumerate(seq(-1.752,1.752,5)):hedge(mid+xx,-6.849,.271,1.23,.822 if ix in(1,3)else 1.03,.897)
     if west:
      if not j:
       for k in range(2,8):
        xx=(k-4)*8.27
        for tx in [-1.927,1.978]:
         box(xx+tx,-6.918,.022,3.869,1.12,.218,'steps')
         quad(xx+tx,-6.919,.242,3.761,1.017,'blackSoil')
         for i,aa in enumerate([-1.38,-.508,.466,1.413]):hedge(xx+tx+aa,-6.918,.23,1.21,1.291 if i==2 else rnd(.554,.916),1.012)
      else:
       for tx in seq(-19.912,21.317,7):vinebox(tx,-6.456,.826,rnd(3.061,3.626),rnd(.931,1.418))
     if not south and not west and j:
      for tx in seq(-9.063,9.646,4):vinebox(tx,-6.47,.761,3.05,rnd(.862,1.264))
  z=h*4
  with part('屋面 · 屋顶花槽、避雷带和机位'):
   box(0,0,z-.22,w+.343,13.07,.177,'ashWall')
   flatroof(0,0,z,w+.374,13.077,.442,brick,'roofd',2.586)
   box(0,-6.353,z-.226,w+.329,.341,1.981 if not south else .887,brick)
   if not south:
    box(0,-6.328,z+1.749,w+.388,.496,.108,'claret')
    for tx in seq(-19.912,21.317,7)if west else seq(-9.063,9.646,4):vinebox(tx,-6.532,z+1.196,2.777,.992)
    for s in [-1,1]:box(s*w*.5,0,z,.269,12.836,1.812,brick)
   if west:
    box(-26.43,.994,z,4.829,6.64,2.06,brick)
    flatroof(-26.43,.994,z+2.108,5.062,6.954,.139,brick,'roof')
    window(-26.43,-2.39,z+.188,3.247,1.818,'mirror3','sash',3)
   for j in range(max(1,n//3)):
    ac_bank(-w*.303+8.2*j,3.991,z,2)
   rod((-w*.486,6.414,z+.646),(w*.486,6.414,z+.646),.014,'steel')
   for u in seq(-w*.483,w*.483,ceil(w/4.24)):cyl(u,6.414,z+.42,.014,.214,'steel',6)
  if not (west or south):
   with frame(.5*w+.091,-1.99,0,90):campus_badge('机达',-.369,-.025,12.414,3.234,True)
  if south:
   with part('南楼 · 悬挑顶层与过街廊窗'):
    box(-11.482,-6.394,11.018,18.32,.373,1.09,'redSouth')
    box(-11.482,-6.394,13.967,18.32,.373,2.09,'redSouth')
    for xx in seq(-19.467,-3.497,9):
     box(xx-.987,-6.377,12.104,.751,.358,1.873,'redSouth')
     window(xx,-6.437,12.081,1.249,1.916,'closedPane','glassFrame',2,.282)
    box(-2.493,-6.363,12.108,.761,.359,1.871,'redSouth')
    box(-11.485,-6.485,16.038,18.543,.628,.157,'claret')
    slab(rounded(-15.756,-6.681,5.117,.17,.067,5),14.481,1.296,'satinSeal')
    txt('同 慧',-15.756,-6.802,15.142,2.662,.928,'inkStone','kai',.114,res=5)
    txt('桐林',-13.881,-6.807,15.174,.626,.459,'cutRed','kai',.092,res=4)
updated_wing(3,91.991,105.781,90,9,True)
updated_wing(4,111.271,136.672,0,3)
updated_wing(5,119.912,66.704,187.43,5,False,True)
if (U/'countdown.py').exists():rev('countdown')
if (U/'dinghui.py').exists():rev('dinghui')
