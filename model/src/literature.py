# SPDX-License-Identifier: GPL-3.0-or-later
# A second, wood-desk classroom with notes from a Chinese literature lesson.
def unijacket(index):
 with asset('uniform'+str(index),'椅背上的校服外套 '+str(index+1)):
  # one continuous cloth over the curved chair back; sleeves taper toward the seat
  n=26;rowcount=18;v=[];f=[];mats=[]
  def cord(s,t):
   a=(.5-t)*pi
   width=.213+.016*sin(t*pi)-.024*cos(a*1.77)
   x=s*width+.032*t*t+.01*cos(5*t+index)
   y=-.199+.067*sin(1.667*a)+.014*sin(8.1*s+2.56*t)+.01*sin(16*s-t*4)
   if t<.45:y+=.059*(.45-t)
   z=.678+.192*cos(2*a)+.018*sin(6.7*s+.6*index)+.043*s*t
   return x,y,z
  for j,t in enumerate(seq(.078,.953,rowcount+1)):
   for i,s in enumerate(seq(-1,1,n+1)):
    k=len(v);v.append(cord(s,t))
    if i*j:
     f.append((k-n-2,k-1,k,k-n-1))
     mats.append('fleece2' if .412<t<.653 or (i in [2,n-1] and index==1) else ('bk6'if i in [3,n-2]else'fleece'))
  geom(v,f,mats,True)
  for s in [-.931,.927]:
   tubepts([cord(s,t)for t in seq(.08,.945,19)],.0037,'fleece2',5)
  for s in [-1,1]:
   # the cuff lies against the back rather than hanging into the aisle
   pts=[(s*.175,-.194,.826),(s*.213,-.202,.791),(s*.229,-.212,.681),(s*.225,-.218,.533),(s*.211,-.257,.398),(s*.185,-.267,.328)]
   for j,(p,q)in enumerate(zip(pts,pts[1:])):rod(p,q,.046-.0037*j,'fleece2' if j<2 else 'fleece',10,.043-.0031*j)
   rod(pts[-2],pts[-1],.032,'fleece',9)
   rod(pts[-1],(s*.173,-.243,.298),.031,'fleece2',9)
   polyline([(x+s*.037,y-.009,z)for x,y,z in pts[:-1]],.006,'fleece2',5)
  # stitched collar
  tubepts([(.077*cos(t),-.185+.035*sin(t),.854+.007*cos(3*t))for t in seq(0,pi*2,19)],.016,'fleece',8)
def shared_cabinet(x,y,turn=0,n=4):
 with frame(x,y,.004,turn):
  w=.459*n+.064
  box(0,0,0,w,.407,.107,'darkalu')
  box(0,0,.093,w,.412,.763,'wood')
  box(0,0,.822,w+.031,.45,.079,'honey')
  for j in range(n):
   xx=(j-(n-1)*.5)*.459
   box(xx,-.216,.127,.448,.036,.692,'honey')
   for k in range(3):box(xx,-.241,.64+.039*k,.273,.009,.01,'board')
   box(xx+.109,-.253,.426,.096,.022,.024,'steel')
   box(xx+.107,-.264,.489,.144,.01,.031,'paper')
   for t in [.227,.756]:box(xx-.218,-.243,t,.029,.024,.086,'chrome')
  for j in range(8):
   box(-w*.374+.042*j,.034,.904,.035,.255,rnd(.233,.294),pick(BOOK))
  indoor_plant(.279,0,.89,.583,'porcelain',24)
def exam_pack(i):
 with asset('litnotes'+str(i),'语文课 · 课本与练习 '+str(i+1)):
  ofs=-1 if i%3==1 else 1
  if i in [4,7,9]:
   u=-.051
   with frame(-.049,-.011,.7728,rnd(-7.431,5.95)):
    for j in range(i-2):textbook(.004,.013,j*.016,.207,.273,.016,rnd(-4,4),pick(BOOK))
    hardcover(0,0,.016*(i-2),.188,.246,.019,3.27,1)
    gelpen(.198,.01,.0008,rnd(3.403,39.291),pick(['black','deepred','sky']))
  else:
   with frame(.118*ofs,-.016,.7726,rnd(-8,8)):
    box(0,0,0,.284,.261,.003,'notebook')
    quad(-.003,0,.00321,.0009,.22,'linen')
    for s in [-1,1]:
     quad(.068*s,.0985,.0036,.08,.006,'navy')
     for k in range(17):
      wd=rnd(.057,.107)
      quad(.067*s-.05+.5*wd,.077-k*.0108,.00344,wd,.0017,'steel' if k%5 else 'noteink')
    gelpen(.033*ofs,-.004,.00368,rnd(-28,28),'black'if i%4 else 'red')
   z=.77251
   if i!=5:
    for j in range(1+i%4):
     textbook(-.165*ofs,.006,z,.189,.247,.024,rnd(-7.,7.),pick(BOOK));z+=.024
    hardcover(-.171*ofs,.004,z,.182,.236,.02,3.87,1)
   if i%3==0:flask(.25*ofs,.169,.773,pick(['navy','chalk','mathrust','teal']),.211,i%2)
   elif i%3==2:pouch(.023*ofs,.162,.773,3.51,'reeds')
def literature_room():
 oldstate=RNG.getstate();RNG.seed(8105)
 cx=AX+bay(-3)
 for i in range(2):unijacket(i)
 for i in range(10):exam_pack(i)
 # school colours at the rear of the two rooms, where the backrest is unobstructed
 for j in [1,5,8,27,40]:
  ob=next(o for o in getcol(A).all_objects if o.name=='204 座位 %02d'%j)
  inst('uniform'+str(j%2),*ob.location,degrees(ob.rotation_euler.z),name='204 · 搭在椅背上的校服 '+str(j),col=colA(2,'204  详模教室 /书本与文具'))
 zone(colA(2,'203  语文课堂 /讲台与板书'))
 with frame(cx,158.73,AZ,-90):
  with part('203 · 木讲台与诗文板书'):
   box(.0,3.619,.007,5.716,1.355,.147,'board')
   box(.0,3.619,.154,5.779,1.398,.025,'honey')
   for x in seq(-2.69,2.691,18):quad(x,3.618,.18,.007,1.304,'wood')
   with frame(0,.098):
    box(-.383,3.294,.172,1.82,.646,.118,'darkwood')
    box(-.383,3.29,.286,1.757,.601,.741,'wood')
    box(-.387,3.269,1.024,1.903,.677,.075,'board')
    box(-.391,2.97,.429,1.57,.071,.466,'board')
    for u in [-1,1]:
     box(-.393+u*.836,2.973,.338,.091,.105,.638,'darkwood')
     box(-.39+u*.867,3.267,1.113,.056,.609,.086,'wood2')
    box(-.387,2.949,1.082,1.885,.049,.163,'wood2')
    for j in range(6):textbook(.15,3.245,1.101+.026*j,.255,.331,.026,3*j+180,pick(BOOK))
    hardcover(.146,3.226,1.259,.206,.255,.029,186,1,True)
    open_notes(-.41,3.293,1.102,177)
    gelpen(-.287,3.255,1.115,187,'red')
    flask(-1.051,3.386,1.101,'chalk',.21,2)
   with frame(0,4.35,.01):
    board_unit(False,5.398,1.027)
    for zz in [-2.634,-1.421,1.445,2.627]:
     box(zz,-.125,1.615,.044,.061,.197,'brass')
    for j in range(12):rod((-2.323+.134*j,-.165,.986),(-2.227+.134*j,-.168,.986),.0097,pick(['chalk','ivory','mint']),8)
    box(2.167,-.182,.984,.213,.072,.052,'charcoal' if 'charcoal'in MAT else 'steel')
    txt('山居秋暝',-2.014,-.123,2.188,1.053,.237,'ivory','kai',.005)
    txt('唐 · 王维',-2.027,-.125,1.787,.737,.158,'chalk','kai',.006)
    txt('五言律诗',-2.025,-.125,1.359,.836,.146,'chalk','kai',.005)
    for col,text in enumerate([['空山新雨后','天气晚来秋','明月松间照','清泉石上流'],['竹喧归浣女','莲动下渔舟','随意春芳歇','王孙自可留']]):
     for row,words in enumerate(text):
      txt(words,-.672+col*1.342,-.125,2.279-.304*row,1.113,.185,'chalk'if row%2==0 else 'ivory','kai',.006)
    for row,words in enumerate(['品读','动静结合','情景交融']):
     txt(words,1.995,-.124,2.159-.357*row,.548 if not row else .934,.162,'ivory' if not row else 'chalk','kai',.006)
    for xx,yy,w in [(-2.016,2.004,1.077),(-.645,1.519,.983),(2.012,2.019,.587)]:box(xx,-.124,yy,w,.007,.009,'ivory')
   wallclock(-2.843,4.39,2.848,.208)
   flagboard(0,4.397,2.923,.871)
   signrow('博观约取',-1.665,4.407,2.968,.447,.311,'deepred','kai',.021)
   signrow('厚积薄发',1.665,4.407,2.968,.447,.311,'deepred','kai',.021)
   for s in [-1,1]:
    wallfan(3.527*s,4.312,2.732)
    box(3.234*s,4.339,1.184,.786,.057,1.222,'board')
    poster(3.234*s,4.282,1.793,.726,1.165,'paper','teal' if s<0 else 'red','课程表' if s<0 else '值日表','steel',11)
   shared_cabinet(-3.169,4.023,0,3)
   indoor_plant(2.621,3.823,.18,.964,'terra')
  with part('203 · 后墙板报与书报架'):
   with frame(0,-4.245,.009,180):
    box(.0,0,1.058,6.037,.102,1.612,'boardrim')
    box(.0,-.072,1.072,5.94,.067,1.556,'blackboard')
    for j in range(7):
     txt('书香校园共成长'[j],(j-3)*.369,-.117,2.149,.272,.277,'ivory','kai',.007)
    for j in [-2.397,-1.705,-1.025,-.341,.342,1.028,1.714,2.396]:
     poster(j,-.121,1.548,.429,.641,'paper',None,None,'steel',7)
    box(-.019,-.124,2.833,6.237,.041,.444,'deepred')
    txt('读万卷书     行万里路',0,-.171,3.038,4.326,.294,'textgold','kai',.016)
    shared_cabinet(-1.267,-.156,0,5)
  with part('203 · 地砖与踢脚线'):
   for xx in seq(-4.196,4.196,15):line(xx,-4.365,xx,4.365,.001,.0053,'pavegrey')
   for yy in seq(-4.24,4.24,15):line(-4.195,yy,4.195,yy,.0015,.0053,'pavegrey')
   box(-4.203,0,.006,.047,8.775,.089,'slate')
   for a,b in [(-4.395,-4.164),(-3.065,3.065),(4.164,4.395)]:box(4.203,(a+b)*.5,.006,.047,b-a,.089,'slate')
  with part('203 · 北窗布帘'):
   with frame(-4.062,0,.013,90):
    rod((-4.168,0,3.071),(4.168,0,3.071),.021,'alum',11)
    for x,w,s in [(-3.699,.896,-1),(-2.755,1.091,-1),(-.712,.609,1),(.656,.677,-1),(2.638,1.408,1),(3.749,.93,1)]:
     drape(x,-.008,.35,w,2.723,round(w*11),'curtain',s)
    wallfan(.0,.106,2.623)
    box(0,.095,1.031,.382,.041,1.322,'wood')
    box(0,.061,1.046,.355,.035,1.277,'paper')
    txt('勤读书',0,.021,1.694,.237,1.105,'deepred','kai',.011,vert=True)
  with part('203 · 吊灯与幕布'):
   box(0,0,3.504,8.38,8.841,.021,'whitewall')
   for x in [-2.798,0,2.798]:
    for y in [-2.568,.051,2.683]:
     fluoro(x,y,3.497,1.302,.164)
     area_light('203 · 双管灯',(x,y,3.193),(x,y,.671),30.42,1.292,.272,'FFF7EC',M+'/主楼')
   for xx in [-1.414,1.414]:
    for y in [-1.444,1.468]:
     rod((xx,y,3.526),(xx,y,3.291),.013,'steel',8)
     with frame(xx,y,3.324,rnd(-130,170)):fan(.583,'pipe')
   area_light('203 · 黑板洗光',(0,3.656,3.138),(0,4.303,1.87),32.27,4.79,.313,'FFF7EE',M+'/主楼')
   area_light('203 · 顶面反射',(.0,-.183,2.446),(0.,0,3.5),124.767,6.021,4.657,'FFF8E8',M+'/主楼')
   area_light('203 · 北窗柔光',(-3.912,.015,2.058),(.12,.015,1.369),93.,1.78,6.17,'EEF8FF',M+'/主楼')
  zone(colA(2,'203  语文课堂 /课桌与学生椅'))
  for j,y in enumerate(seq(-2.919,2.063,7)):
   for i,x in enumerate([-3.366,-2.701,-1.459,-.794,.549,1.211,2.466,3.129]):
    k=j*8+i+1
    with frame(x,y,.003,rnd(-1.124,1.112)):
     inst('desk1',0,0,0,name=f'203 课桌 {k:02d}')
     s=rnd(-3.148,2.845);dx=rnd(-.015,.015);dy=rnd(-.333,-.309)
     inst('chair1',dx,dy,0,s,name=f'203 座位 {k:02d}')
     if k in [2,6]:inst('uniform1',dx,dy,0,s,name=f'203 校服 {k:02d}')
     if k%7!=0:inst('litnotes'+str((7*i+5*j+1)%10),0,0,0,name=f'203 桌面练习 {k:02d}',col=colA(2,'203  语文课堂 /课本与文具'))
     if k in [2,7,8,11,18,22,26,31,42,47,52]:
      inst('bag'+str(k%4),-.531 if i%2==0 else .536,.072,.001,rnd(-10,12),name=f'203 书包 {k:02d}',col=colA(2,'203  语文课堂 /课本与文具'))
 RNG.setstate(oldstate)
literature_room()
