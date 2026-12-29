# SPDX-License-Identifier: GPL-3.0-or-later
# Western gardens, main rear court, housing terrace and meal service building
def gardenbench(x,y,z,ang=0,style=0):
 with frame(x,y,z,ang):
  for xx in [-.717,.717]:
   if style==0:
    box(xx,0,-.071,.161,.477,.463,'granite')
   else:
    for dy in [-.182,.182]:
     beam((xx,dy,-.014),(xx,dy*.64,.435),.056,.061,'iron')
    beam((xx,-.229,.398),(xx,.233,.398),.051,.052,'iron')
   beam((xx,.181,.356),(xx,.347,.913),.064,.065,'steel')
  for yy in [-.191,-.064,.064,.191]:box(0,yy,.423,1.981,.111,.058,'wood2')
  for k in range(3):
   box(0,.203+.032*k,.567+.124*k,1.98,.062,.111,'wood')
  for x1 in [-.746,.746]:
   for y1 in [-.151,.151]:cyl(x1,y1,.476,.014,.012,'chrome',7)
def treepit(x,y,z,h,species='camphor',area='主楼后庭',r=1.267,circ=True,width=1):
 if circ:
  rim_planter(x,y,z,r,.309,'pavered','steps')
  for u,v in wheel(max(6,round(6*r))):bush(x+u*r*.632,y+v*r*.641,z+.263,rnd(.626,.864),rnd(.325,.63),'shrub',area)
 else:
  planted(x,y,z,r*2,r*2,'moss','granite',.247)
  for dx in [-.6,.6]:
   for dy in [-.6,.6]:bush(x+dx*r,y+dy*r,z+.22,.911,.521,'shrub',area)
 tree(x,y,z+.218,h,species,width,area)
def gardenpath(points,z,w=2.74,mat='walk',c='marble',height=.104):
 for i,(a,b) in enumerate(zip(points,points[1:])):
  dx=b[0]-a[0];dy=b[1]-a[1];d=hypot(dx,dy)
  with frame(*a,z,degrees(atan2(dy,dx))-90):
   box(0,.5*d,-.134,w,d+.065,.134,mat)
   if c:
    for x in [-w/2,w/2]:box(x,.5*d,-.088,.12,d+.092,.088+height,c)
   if mat!='tarmac':
    for t in seq(.103,d-.202,max(2,round(d/.83))):quad(0,t,.002,w-.111,.018,'granite')
 for x,y in points[1:-1]:cyl(x,y,z-.091,w/2,.092,mat,20)
def backstreet():
 zone(TOP+'/平台与挡墙')
 with part('主楼 · 南北台地与东围墙外绿化'):
  level_patch([(11.832,117.473),(31.671,117.466),(35.387,134.279),(36.689,197.406),(17.036,199.924),(11.466,171.38)],PZ-.093,'walk')
  level_patch([(23.178,115.667),(46.377,110.312),(79.443,110.997),(80.421,139.151),(34.968,139.594),(35.991,170.259),(23.44,174.725)],LIBZ-.076,'walk')
  level_patch([(26.15,116.044),(65.633,114.086),(74.354,114.697),(73.729,137.148),(27.962,138.799)],PZ-.166,'moss')
  wall_line((26.548,116.834),(26.59,175.892),PZ-.147,1.984,'tile2','granite')
  wall_line((26.548,116.834),(70.124,114.3),PZ-.139,1.968,'tile2','granite')
  level_patch([(20.28,115.922),(26.562,116.02),(26.59,170.119),(19.151,170.043)],PZ-.034,'tarmac')
  for y in seq(121.101,166.052,8):
   tree(25.467,y,PZ-.071,rnd(7.54,11.344),'osmanthus',.72,'东围墙')
  for x in seq(29.135,74.348,8):
   tree(x,116.158,PZ-.17,rnd(5.44,9.228),'osmanthus',.79,'东围墙')
   tree(x,134.391,PZ-.17,rnd(6.51,10.226),'plane',.77,'东围墙')
  for y in seq(142.217,193.58,8):
   tree(31.269,y,PZ-.187,rnd(10.26,13.586),'camphor',1.113,'东围墙')
  # Height transition from the gallery to the wooded lane
  level_patch([(-95.536,150.774),(-91.019,149.787),(19.988,150.339),(23.684,164.19),(21.137,169.142),(-95.811,169.147)],PZ-.023,'walk')
  corridor_soil(-94.633,25.812,167.339,175.855,PZ-.052,HZ-.018,'lawn')
  for x in [-86.234,-62.794,-35.512,-8.33,16.652]:
   ramp(x-2.254,x+2.253,167.332,175.844,PZ-.019,HZ,.275,'walk')
   for s in [-1,1]:
    ramp(x+s*2.126-.078,x+s*2.126+.078,167.335,175.88,PZ+.086,HZ+.113,.196,'granite')
    if x!=-35.512:railing((x+s*2.124,167.402),(x+s*2.124,175.78),PZ+.09,.903,'alum',1.74,1,'chrome',HZ+.122)
  gardenpath([(-92.844,165.538),(22.167,165.538)],PZ+.011,3.365,'pave2','steps',.047)
  for x in [-84.676,-76.114,-56.591,-42.415,-28.31,-12.773,4.356,13.027]:
   gardenbench(x,166.93,PZ+.073,0,1)
  for x in [-80.296,-68.112,-46.576,-22.593,-3.182,10.936]:lamp_post(x,167.226,PZ+.066,5.914)
  level_patch([(-100.067,173.389),(26.249,174.095),(27.284,213.916),(-102.732,214.39)],HZ-.086,'moss')
  level_patch([(-93.405,175.699),(26.664,175.684),(27.877,183.04),(-97.767,184.629)],HZ-.001,'tarmac')
  for y in [175.766,182.913]:
   box(-33.748,y,HZ-.062,121.09,.184,.192,'steps')
  for x in seq(-89.011,22.517,27):quad(x,179.348,HZ+.007,1.756,.088,'yellowline')
  for xx in [-87.,-63.,-35.5,-8.331,17.11]:
   for x in seq(xx-1.266,xx+1.266,5):
    quad(x,179.426,HZ+.011,.309,6.795,'stripe')
  for x in [-91.973,-80.414,-72.997,-68.018,-56.976,-47.984,-40.667,-30.217,-20.134,-14.461,-3.701,5.511,12.442,21.905]:
   y=rnd(169.829,173.805)
   z=PZ-.052+((y-167.339)/8.516)*(HZ-PZ+.034)
   h=rnd(9.273,14.646)
   tree(x,y,z,h,pick(['camphor','camphor','osmanthus','plane']),.967,'主楼后庭')
   for i in range(6):
    xx=x+rnd(-1.713,1.817);yy=y+rnd(-1.36,1.383)
    bush(xx,yy,z+(yy-y)*.152-.123,rnd(1.431,2.142),rnd(.672,1.587),pick(['flower','shrub','shrub','shrub']),'主楼后庭')
  # Openings left by the paths, line of shade trees seen through the teaching stair windows
  for i in range(29):
   x=-91.384+4.061*i
   if min(abs(x-v)for v in [-86.234,-62.794,-35.512,-8.33,16.652])<3.3:continue
   tree(x,185.636+rnd(-1.375,2.363),HZ-.107,rnd(11.121,16.448),pick(['camphor','plane','camphor','ginkgo']),1.06,'主楼后庭')
  wall_line((26.568,174.689),(26.704,231.231),HZ-.217,1.702,'tile2','granite')
 zone(K+'/K4   东北侧街坊')
 townblock('图书馆后 · 街坊',52.976,124.891,PZ-.122,41.227,10.184,-4.006,12,5,'old',1,'terracotta',False,True)
backstreet()
def oldschool():
 zone(H+'/H1   西侧旧教学楼')
 # Ridge and curved stair of the small white building west of the main school
 with frame(-123.086,141.413,HZ,86.415):
  d=11.23;w=27.46;ht=3.378
  with part('旧教学楼 · 浅色外墙与连续窗带'):
   box(0,0,-.226,w,d,.246,'steps')
   for j in range(5):
    z=j*ht
    box(0,0,z,w,d,ht-.086,'old')
    box(0,0,z+ht-.094,w+.21,d+.182,.103,'tile2')
    for ang in (0,180,-90,90):
     with frame(0,0,z,ang):
      span,dep=(w,d) if ang%180==0 else (d,w)
      count=7 if ang%180==0 else 3
      for i in range(count):
       x=(i+.5)*span/count-span*.5
       if j==0 and ang==0 and i in (1,2):
        window(x,-.5*dep-.106,.046,3.524,2.831,'win3','darkalu',4,.263)
        porch_roof(x,-.5*dep-1.311,2.974,3.906,2.724,'wine2')
        stair(x,-.5*dep-2.839,-.239,3.914,1.033,.332,2)
        continue
       width=(1.473 if i==0 and ang==0 else span/count*.752)
       window(x,-.5*dep-.109,.93,width,1.832,'any','pipe',4 if width>2 else 2,.316)
       if (j*5+i+ang)%7==0:old_ac(x-.37,-.5*dep-.147,.154)
       if ang==0 and i==4 and j<4:
        for u in [-1.72,1.72]:box(x+u,-.5*dep-.216,.012,.233,.336,ht,'tile2')
      box(0,-.5*dep-.145,2.832,span+.388,.282,.104,'marble')
      for s in [-1,1]:box(s*(span*.5-.431),-.5*dep-.112,0,.39,.245,ht,'tile')
      if j==0:
       for dx in [-span*.394,span*.394]:drainpipe(dx,-.5*dep-.277,.1,5*ht-.1)
   flatroof(0,0,5*ht+.057,w+.463,d+.424,.824,'tile2','roofd')
   roofmetal(0,-.488,5*ht+.553,w-.222,d-1.523,'frost',.778)
   box(1.331,2.531,ht*5+.123,11.798,4.227,2.819,'tile')
   flatroof(1.331,2.531,ht*5+2.964,12.092,4.519,.311,'tile2','roof')
   for i in range(5):window(-3.427+2.301*i,.334,5*ht+1.188,1.683,1.343,'win2','alum',2)
   ac_bank(-9.993,3.264,5*ht+.941,3)
  with part('旧楼背面 · 露天弧梯和金属网架'):
   with frame(11.576,6.121,0,88):
    for j in range(5):
     z=j*ht
     for k in range(18):
      a=k*20;b=a+20
      c=z+(k+1)*ht/18
      ring(0,0,c-.119,1.11,1.484,'granite',a,b,5,.122)
      t=radians(a);q=radians(b);r=1.837
      rod((r*cos(t),r*sin(t),c),(r*cos(t),r*sin(t),c+.989),.021,'steel',6)
      rod((r*cos(t),r*sin(t),c+.988),(r*cos(q),r*sin(q),c+ht/18+.988),.036,'alum',7)
      rod((r*cos(t),r*sin(t),c+.518),(r*cos(q),r*sin(q),c+ht/18+.518),.021,'alum',7)
     box(1.089,1.478,z+ht-.188,1.536,2.97,.181,'floor')
    cyl(0,0,-.151,.244,5*ht+1.112,'steel',16)
    cyl(0,0,5*ht+1.36,2.192,.171,'roof',36)
   for x in [-13.03,-10.358]:
    for y in [-6.203,-5.87]:box(x,y,.489,.129,.113,17.881,'alum')
   for z in seq(.533,17.725,9):
    box(-11.694,-6.15,z,2.8,.109,.124,'alum')
    beam((-12.996,-6.17,z),(-10.399,-6.17,z+1.979),.077,.078,'pipe')
   for x,y in [(-7.132,-7.72),(-13.425,-6.736),(5.177,-7.425)]:
    treepit(x,y,.012,rnd(9.224,13.28),'camphor','西校区',1.014,False)
def westgrade(y):
 return .181+(HZ-.181)*max(0,min(1,(y-62.43)/69.124))
def westroad():
 zone(H+'/H2   西路与停车树阵')
 with part('校西路 · 从操场到旧楼的上坡段'):
  level_patch([(-109.612,56.877),(-97.553,53.93),(-90.315,54.74),(-81.111,62.172),(-82.11,95.142),(-92.865,102.123),(-124.575,116.668)],.161,'walk')
  for a,b in zip(seq(59.315,132.811,32),seq(59.315,132.811,32)[1:]):
   za=westgrade(a);zb=westgrade(b)
   xl=-103.82 if b<88.31 else -113.347
   xr=-89.21 if a<90.79 else -90.488
   corridor_soil(xl,xr,a,b,za-.17,zb-.17,'moss')
   corridor_soil(-98.292,-90.984,a,b,za,zb,'tarmac')
   for x in [-98.352,-90.966]:
    ramp(x-.093,x+.093,a,b,za+.115,zb+.115,.219,'marble')
    ramp(x+(1.037 if x>-95 else -1.963),x+(1.967 if x>-95 else -.996),a,b,za+.056,zb+.056,.157,'walk')
   for x in [-97.916,-91.323]:ramp(x-.041,x+.041,a,b,za+.011,zb+.011,.011,'stripe')
   if int(a/2.3)%2:ramp(-94.702,-94.585,a,b,za+.014,zb+.014,.011,'yellowline')
  # west approach gap lying between the two parallel ramps
  corridor_soil(-89.561,-81.805,62.27,91.621,.151,PZ-.074,'walk')
  level_patch([(-107.883,103.4),(-113.661,86.621),(-143.651,84.92),(-151.763,125.633),(-123.723,128.923)],.175,'leaflow')
  for x,y in [(-102.211,70.639),(-103.298,77.892),(-108.664,82.213),(-100.053,92.226),(-103.082,103.218),(-102.114,112.289),(-101.644,118.765),(-102.318,127.243)]:
   tree(x,y,westgrade(y)-.18,rnd(8.652,14.78),'camphor',1.062,'西校区')
  for y in [64.886,80.774,97.611,114.619,129.47]:
   with frame(-98.901,y,westgrade(y)):lamp_post(0,0,0,5.386)
  # Main branch reaches courtyard slightly earlier than the parking lane
  ramp(-91.191,-88.754,88.951,103.772,westgrade(89.)-.008,westgrade(103.77)-.008,.399,'tarmac')
  incline(-92.837,-88.817,92.178,98.299,westgrade(96.42),PZ+.011,.401,'tarmac')
  for y in [92.09,98.427]:
   beam((-92.817,y,westgrade(96.42)+.078),(-88.82,y,PZ+.079),.188,.136,'steps')
  for x in [-92.638,-91.771,-90.96,-90.116]:
   za=westgrade(96.42)+(PZ-westgrade(96.42))*(x+92.817)/3.997
   incline(x,x+.243,92.781,97.771,za+.029,za+.078,.028,'stripe')
  # elevated old courtyard, planting along western wall
  level_patch([(-153.318,110.112),(-144.511,109.885),(-112.25,119.784),(-99.41,130.781),(-94.717,166.529),(-94.9,199.79),(-153.32,201.585)],HZ-.148,'moss')
  level_patch([(-97.984,129.571),(-90.944,129.841),(-91.171,168.721),(-86.841,175.84),(-87.079,183.423),(-101.358,184.62),(-104.316,201.),(-118.113,201.037),(-123.12,193.054),(-109.668,176.682),(-102.017,164.316),(-98.267,155.857)],HZ-.012,'tarmac')
  level_patch([(-138.143,125.943),(-109.831,124.761),(-100.871,133.724),(-96.663,137.216),(-97.871,159.626),(-128.82,159.89),(-140.158,155.9)],HZ-.047,'pave2')
  for a,b in [((-144.089,111.611),(-142.841,157.733)),((-142.841,157.733),(-143.842,206.362)),((-144.089,111.611),(-113.621,121.497))]:
   wall_line(a,b,HZ-.208,1.883,'old')
  for x,y in [(-138.496,y)for y in seq(118.373,196.749,11)]+[(-148.448,y)for y in seq(117.16,198.219,10)]:
   tree(x+rnd(-1.299,1.549),y,HZ-.186,rnd(10.443,14.371),'camphor',1.014,'旧楼花园')
  # Parking court and shaded staff lane
  box(-118.697,178.812,HZ-.205,30.165,37.671,.207,'tarmac')
  box(-106.624,156.581,HZ-.151,14.94,52.46,.148,'tarmac')
  park_stripe(-129.526,179.428,HZ+.002,12,90,fullness=.817)
  park_stripe(-113.747,190.719,HZ+.002,7,0,fullness=.735)
  park_stripe(-111.074,164.605,HZ+.004,5,180,fullness=.743)
  park_stripe(-111.601,144.037,HZ,9,90,fullness=.687)
  for x,y in [(-122.917,155.49),(-113.257,157.549),(-119.252,176.054),(-122.931,176.032),(-99.987,144.286),(-99.656,150.765),(-98.461,164.17),(-104.014,182.739),(-99.279,188.164)]:
   treepit(x,y,HZ+.011,rnd(8.516,13.911),'camphor','西校区',1.228 if x<-115 else .992,False)
  for y in seq(131.781,161.231,5):tree(-100.292,y,HZ,rnd(10.112,14.51),'osmanthus',.859,'西校区')
  for y in [139.041,153.611,168.736,181.702]:
   for x in [-104.191,-132.687]:
    lamp_post(x,y,HZ,5.677)
  for y in seq(133.838,167.97,9):quad(-94.613,y,HZ+.002,.108,1.744,'yellowline')
oldschool()
westroad()
def dormitory():
 zone(H+'/H3   宿舍与老楼')
 # H-shaped residence south of the cafeteria, sharing a central circulation gallery
 for s in [-1,1]:
  y=221.808+s*12.194
  with part('学生宿舍 · 外廊和栏板 '+('南座'if s<0 else'北座')):
   with frame(-118.095,y,HZ+.19,0 if s<0 else 180):
    w=36.513;d=10.137;dh=3.145
    box(0,.376,-.547,w+.523,d+2.129,.558,'concrete')
    for j in range(6):
     z=j*dh
     open_room=(s<0 and j==2)
     if open_room:
      for a,b in [(-w/2,7.232),(10.848,w/2)]:box((a+b)/2,-.611,z,b-a,d-.515,dh,'tile2')
     else:box(0,-.611,z,w,d-.515,dh,'tile2')
     for k in range(10):
      x=(k-4.5)*3.616
      if open_room and k==7:pick(WIN)
      else:window(x,-5.482,z+.862,2.397,1.753,'any','alum',3,.201)
      if j in (1,3,4)or k%3==1:old_ac(x+.8,-5.533,z+.176)
      if j<2:
       for p in seq(-1.193,1.193,15):box(x+p,-5.641,z+.838,.017,.017,1.847,'pipe')
       for zz in [1.373,1.911]:box(x,-5.65,z+zz,2.407,.019,.025,'pipe')
      if open_room and k==7:pick(WIN)
      else:
       with frame(x,4.253,z,180):
        window(.557,-.062,.961,1.503,1.447,'any','alum',2,.226)
        window(-.877,-.071,.02,.941,2.372,'win3','pipe',1,.153)
        box(-.874,-.08,.01,.881,.067,1.438,'bluegrey')
      if j>0:
       box(x,6.081,z,3.634,.164,.81,'tile')
       box(x,6.091,z+.788,3.673,.199,.071,'steps')
       rod((x-1.803,6.09,z+1.036),(x+1.809,6.09,z+1.036),.034,'alum')
       for dx in [-1.748,0.,1.748]:box(x+dx,6.091,z+.83,.042,.044,.206,'alum')
     box(0,5.219,z-.166,w+.361,2.012,.184,'concrete')
     box(0,6.128,z-.25,w+.357,.236,.264,'oldpeach')
     box(0,-5.413,z+dh-.114,w+.217,.332,.144,'marble')
     for x in seq(-18.135,18.135,6):
      box(x,5.961,z,.319,.381,dh,'tile2')
      box(x,-5.413,z,.209,.236,dh,'old')
     for side in [-1,1]:
      with frame(side*w/2,-1.081,z,90*side):
       for dx in [-2.373,1.939]:window(dx,-.118,.868,1.439,1.763,'win3','alum',2,.247)
       if j%2==1:old_ac(-2.52,-.129,.148)
    roof=dh*6
    flatroof(0,.379,roof+.086,w+.761,12.918,.64,'tile','roofd',2.881)
    for v in [-13.828,13.821]:
     box(v,3.337,roof+.083,5.612,4.737,2.54,'tile2')
     flatroof(v,3.337,roof+2.66,5.986,5.224,.221,'tile2','roof')
     for xx in [-1.178,1.176]:window(v+xx,.878,roof+.86,1.713,1.225,'win3','alum',2,0)
    ac_bank(-6.174,-2.16,roof+.161,4)
    for x in [-15.941,-7.228,.0,7.221,15.941]:drainpipe(x,-5.643,.117,roof)
    for x in [-7.093,7.093]:
     with frame(x,-5.685,.013):
      window(0,-.121,.006,3.611,2.748,'win3','darkalu',4,.179)
      porch_roof(0,-1.016,2.836,4.117,2.883,'wine2')
      stair(0,-1.56,-.276,3.914,1.431,.321,2)
 with part('学生宿舍 · 两座天井和贯通雨棚'):
  with frame(-118.095,221.808,HZ+.19):
   box(0,0,-.318,10.23,15.297,19.331,'tile2')
   for j in range(6):
    for s in [-1,1]:
     with frame(s*5.19,0,j*3.145,90*s):
      for xx in [-3.93,0,3.93]:window(xx,-.032,.71,2.847,1.956,'win2','pipe',3,.24)
   flatroof(0,0,19.031,10.465,15.51,.723,'tile2','roof',1.52)
   for x in [-11.52,11.52]:
    planted(x,0,-.272,7.221,7.127,'moss','marble',.234)
    for y in [-1.67,1.843]:tree(x,y,-.098,12.37,'osmanthus',.914,'宿舍区')
   for x in [-10.13,10.137]:
    box(x,0,18.903,.338,12.282,.683,'stone')
    roofmetal(x,0,19.562,.599,12.293,'pipe',.505)
 for i,(x,y,z,w,ang,n,levels,style,sh,cl) in enumerate([
   (-67.56,210.193,HZ,34.681,-1.777,9,6,1,None,'old'),
   (-3.299,210.663,HZ+.028,52.617,-1.913,14,6,3,'bluegrey','tile2'),
   (-61.771,239.058,HZ+.61,38.596,-4.162,10,5,0,None,'old'),
   (-6.266,233.743,HZ+.572,54.009,-6.732,14,6,1,'tileD','oldpeach'),
   (-64.707,264.537,HZ+3.761,38.171,-11.463,10,5,1,None,'tile2'),
   (-13.996,259.595,HZ+3.325,32.81,-6.21,9,5,0,'tileD','old')]):
  townblock('生活区 · '+str(i+1)+' 号条形楼',x,y,z,w,10.019 if i!=1 else 11.03,ang,n,levels,cl,style,sh,solar=True,base=HZ-1.077)
  with frame(x,y,z,ang):
   with part('条形楼 '+str(i+1)+' · 台地与路缘'):
    box(0,0,-z+2.051,w+2.836,15.873,z-2.051,'stone')
    box(0,0,-.159,w+2.933,15.852,.192,'walk')
    for k in range(4):
     xx=(k-1.5)*(w/4.142)
     with frame(xx,-6.9,.017):
      gardenbench(0,0,0,0,1)
      box(-1.469,.16,-.024,.397,.432,.821,'steel')
      box(-1.471,.157,.797,.444,.471,.061,'alum')
     tree(xx,7.08,.018,rnd(7.977,11.099),pick(['osmanthus','camphor','plane']),.894,'宿舍区')
dormitory()
