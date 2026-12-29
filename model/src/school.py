# SPDX-License-Identifier: GPL-3.0-or-later
# Main teaching block. Four classroom bays on either side of the central hall, two return stairs and east wing.
AX=-35.5
FW=151.45;CW=154.38;RW=163.08
BW=9.12;GAP=3.45
def fz(f):
 if f==1:return PZ
 return AZ+(f-2)*LEVEL
def bay(q):
 return (1 if q>0 else -1)*(7.38+(abs(q)-.5)*BW+(GAP if abs(q)>2 else 0))
def colA(f,sub=''):
 return A+f'/A{f:02d}   '+{1:'架空层与入口',2:'二层 · 示范教室',3:'三层',4:'四层',5:'五层',6:'六层',7:'顶层与屋面'}[f]+(('/'+sub) if sub else '')
CORE=7.38+2*BW+GAP*.5
ENDX=7.38+BW*4+GAP
BF=FW-0.02
def terrace(x0,x1,y,z,full=True):
 w=x1-x0;xc=(x0+x1)*.5
 box(xc,y,z,w,.28,1.06,'tile')
 box(xc,y,z+1.06,w+.035,.37,.079,'marble')
 box(xc,y-.159,z+.025,w,.046,.115,'tile2')
 if full:
  box(xc,y+.16,z+.015,w,.043,.132,'slate')
  box(xc,y-.15,z+.955,w,.035,.023,'tile2')
def main_base():
 zone(colA(1,'外墙与架空廊柱'))
 with part('首层 · 架空走廊、结构柱与花岗岩基座',.024):
  box(AX,(FW+RW)/2,PZ-.22,111.7,RW-FW+.42,.225,'floor')
  for sg in [-1,1]:
   for p in range(1,5):
    x=AX+bay(p*sg)
    for s in [-1,1]:
     xx=x+s*(BW/2-.22)
     box(xx,FW+.17,PZ,.45,.72,4.08,'tile2')
     box(xx,FW+.17,PZ,.48,.75,.49,'slate')
     box(xx,CW+.15,PZ,.36,.45,4.08,'tile2')
     box(xx,RW-.35,PZ,.45,.5,4.08,'tile2')
    if p==3:continue
    for yy in [CW+.4,RW-.08]:
     box(x,yy,PZ,BW,.22,1.,'tile2')
     box(x,yy,PZ+1,BW,.24,3.08,'tile')
     for q in [-1,1]:
      with frame(x+q*1.84,yy+(.13 if yy>160 else -.13),PZ,180 if yy>160 else 0):
       window(0,0,.96,2.84,1.9,pick(WIN),'darkalu',4)
    for s in [-1,1]:box(x+s*BW/2,(CW+RW)/2,PZ,.19,RW-CW,4.08,'tile2')
   box(AX+sg*CORE,(CW+RW)/2,PZ,GAP,(RW-CW),.08,'chip')
 with part('底层 · 架空通道的吸顶灯'):
  for xx in seq(AX-49.,AX+49,15):soffit_light(xx,152.7,AZ-.23,.2)
  for s in [-1,1]:
   for x in [AX+s*4.,AX+s*12.5]:
    for y in [149.3,154.7,161.3]:
     box(x,y,PZ,.61,.61,4.08,'tile2')
     box(x,y,PZ,.8,.8,.48,'slate')
  box(AX,152.4,PZ,14.8,11.6,3.87,'granite')
  for sg in [-1,1]:
   x=AX+sg*11.23
   box(x,149.22,PZ,7.6,5.05,4.05,'stone')
   box(x,149.16,PZ+3.96,7.97,5.35,.17,'marble')
   for i in range(3):archwin(x-2.23+2.23*i,146.65,PZ+.68,1.24,2.3,'win3','steps')
   parapet(x,149.26,AZ+.06,7.65,5.1,.72,.16,'marble','steps')
   box(x,149.22,AZ+.09,7.1,4.64,.076,'roof')
def master_stair():
 zone(colA(1,'三分大台阶'))
 with part('三跑并列大台阶 · 二十六级花岗岩',.012):
  bx=AX;wy=14.4;sy=136.42;length=9.18
  stair(bx,sy,PZ,wy,length,4.08,26,'granite','steps',True,.03)
  box(AX,146.9,AZ-.32,14.55,2.94,.33,'steps')
  for i in range(26):
   for lane,off in [(3.48,-5.4),(6.84,0),(3.48,5.4)]:
    box(AX+off,sy+.054+i*length/26,PZ+4.08*(i+1)/26,lane,.019,.007,'pavegrey')
 with part('入口 · 石栏板、望柱与柱头'):
  for k in [-7.23,-3.57,3.57,7.23]:
   stone_bal((AX+k,136.44),(AX+k,145.65),PZ+.09,AZ+.04,.85,5)
  for sg in [-1,1]:
   box(AX+sg*7.26,146.22,PZ,.31,1.29,4.91,'granite')
   box(AX+sg*7.26,146.22,PZ+4.91,.42,1.37,.09,'steps')
   stone_bal((AX+sg*7.23,145.65),(AX+sg*7.23,146.96),AZ+.04,AZ+.04,.85,1)
def return_stair(x,y,z,h,w,run=6.65,levels=11,fine=True,cutaway=False):
 # Lower landing at y. The two flights leave actual holes in the floor slabs.
 fw=(w-.31)*.5;S=run-1.49;rise=h*.5
 box(x,y+S+.731,z+rise-.21,w,1.5,.21,'chip')
 x1=x-w/2+fw/2+.064;x2=x+w/2-fw/2-.064
 stair(x1,y,z,fw,S,rise,levels,'granite','floor',False,.017)
 with frame(x2,y+S,z+rise,180):stair(0,0,0,fw,S,rise,levels,'granite','floor',False,.017)
 for l,r,a,b in [(x-.087,x-.087,z+.095,z+rise+.015),(x+.087,x+.087,z+2*rise+.005,z+rise+.095)]:
  railing((l,y),(r,y+S),a,.92,'darkalu',.74,int(fine),'board',b)
 if fine:
  for side in [-1,1]:
   if side==1 and cutaway:continue
   xx=x+side*(w/2-.151)
   rod((xx,y,z+(.96 if side<0 else h+.90)),(xx,y+S,z+rise+.93),.034,'chrome',10)
  for j in range(levels):
   zz=z+rise*(j+1)/levels
   box(x1,y+S/levels*j+.038,zz,fw-.04,.028,.005,'slate')
   box(x2,y+S-S/levels*j-.038,zz+rise,fw-.04,.028,.005,'slate')
   if j in (0,levels-1):
    box(x1,y+S/levels*j+.074,zz,fw-.03,.039,.006,'yellowline')
    box(x2,y+S-S/levels*j-.074,zz+rise,fw-.03,.039,.006,'yellowline')
def staircases(f):
 z=fz(f);ht=fz(f+1)-z;fine=f in (1,2,3)
 zone(colA(f,'楼梯与平台'))
 for s in [-1,1]:
  x=AX+s*CORE;y=CW+1.26
  with part(('东' if s>0 else '西')+'内梯 · 休息平台 / 扶手 / 踏步'):
   w=GAP-.22
   box(x,CW+.646,z-.2,GAP,1.29,.20,['milk','chip','milk','milk','milk','milk'])
   return_stair(x,y,z,ht,w,6.52,12 if f==1 else 11,True)
   opening_wall(x-GAP*.5,x+GAP*.5,RW,z,ht,.24,[(x,2.48,.42,ht-1.02)],'whitewall')
   window(x,RW,z+.42,2.48,ht-1.02,'glass','darkalu',4,.28,.056,deep=.102)
   box(x,CW,z+ht-.42,GAP,.31,.42,'whitewall')
   for sx in [-1,1]:
    box(x+sx*(GAP/2-.088),158.72,z,.16,8.8,ht,'whitewall')
    box(x+sx*(GAP/2-.179),158.74,z,.03,8.5,1.18,'porcelain')
   if fine:
    box(x,162.42,z+ht/2-.284,1.2,.38,.08,'alum')
    box(x,162.42,z+ht/2-.313,1.12,.31,.043,'tube')

  with part('楼层号 · '+str(f)+'F  /  '+('东'if s>0 else '西')):
   with frame(x+w*.5-.103,155.05,z,-90):
    box(0,0,1.31,.48,.035,.69,'teal')
    txt(str(f),0,-.022,1.727,.227,.35,'chalk','bold',.012)
    txt('FLOOR',0,-.024,1.421,.318,.062,'chalk','bold',.01)
   if fine:
    with frame(x,FW+.17,z,180):
     box(0,-.089,.24,1.15,.029,.58,'navy');txt('上下楼梯靠右行',0,-.11,.53,.94,.142,'chalk','bold',.008,res=2)
def classroom_front(q,f):
 x=AX+bay(q);z=fz(f);h=LEVEL;detailed=f in [2,3];w=BW
 with frame(x,CW,z):
  # Room outside width 9.12 m. The door frame and glazing are fitted to openings.
  yback=RW-CW
  ops=[(-3.612,1.075,0,2.68),(-1.43,2.64,1.,1.575),(1.43,2.64,1.,1.575),(3.612,1.075,0,2.68)]
  opening_wall(-w/2,w/2,0,0,h-.165,.193,ops,'whitewall')
  for xx,wd,sill,hei in ops:
   if sill==0:
    if q in (-4,-3,-2) and f==2:classroom_leaf(200-q,xx,0,0,1 if xx<0 else -1,86 if xx>0 else (-87 if q==-4 else 0))
    else:door(xx,0,0,wd,2.218,'darkwood','board',0,1 if xx<0 else -1)
    window(xx,0,2.22,wd,.46,'glass','darkwood',2,0,.042,sill=False)
   else:
    window(xx,0,sill,wd,hei,'glass','alum',4,.30,.047)
    box(xx,-.105,.886,wd+.08,.222,.072,'marble')
  backopen=[(k,3.27,.855,1.96)for k in [-1.952,1.952]]
  opening_wall(-w/2,w/2,yback,0,h-.165,.25,backopen,'whitewall')
  with frame(0,yback,0,180):
   for xx,wd,si,hh in backopen:
    window(xx,0,si,wd,hh,'glass','alum',4,.294,.055)
    box(xx,-.083,si-.073,wd+.19,.35,.07,'marble')
   box(0,-.169,2.92,w,.2,.102,'tile2')
  for k in [-1,1]:
   box(k*(w/2-.056),yback/2,0,.112,yback-.185,h-.165,'whitewall')
   box(k*(w/2-.106),yback/2,h-.43,.233,yback-.18,.274,'milk')
   box(k*(w/2-.119),yback/2,0,.031,yback-.18,.098,'slate')
  box(0,0,h-.5,w,.321,.364,'milk')
  box(0,yback-.089,h-.481,w,.356,.32,'milk')
  if detailed:
   for a,b in [(-4.54,-4.149),(-3.076,3.076),(4.149,4.54)]:
    for s in [-1,1]:
     box((a+b)/2,.106*s,0,b-a,.036,.92,'porcelain')
     box((a+b)/2,.126*s,.009,b-a,.028,.1,'slate')
   box(0,yback-.133,0,w,.043,.105,'slate')
   box(0,.27,h-.16,w,.12,.025,'linen')
def main_floors():
 for f in range(1,7):
  z=fz(f);h=fz(f+1)-z
  if f>1:
   zone(colA(f,'结构与走廊'))
   with part('结构楼板 · 留空梯井'):
    box(AX,(FW+CW-.144)/2,z-.192,111.46,CW-FW+.146,.192,['whitewall','chip','milk','milk','milk','milk'])
    for q in [-4,-3,-2,-1,1,2,3,4]:
     x=AX+bay(q)
     box(x,(CW+RW)*.5+.08,z-.192,BW,RW-CW+.16,.192,'floor')
    box(AX,155.801,z-.193,14.76,14.949,.192,'floor')
    if f==2:box(AX,147.5,z-.195,14.76,1.835,.195,'floor')
   with part('南廊 · 护墙与层间腰线',.014):
    for s in [-1,1]:
     x=AX+s*(ENDX+7.38)*.5
     terrace(x-(ENDX-7.38)/2,x+(ENDX-7.38)/2,FW,z)
     box(x,FW-.015,z-.198,ENDX-7.38,.382,.229,'tile')
     box(x,FW-.208,z-.041,ENDX-7.38,.029,.042,'tile2')
     box(x,RW+.045,z-.155,ENDX-7.38,.36,.219,'tile2')
     for u in [AX+s*7.45,AX+s*(7.38+BW),AX+s*(7.38+BW*2),AX+s*(7.38+BW*2+GAP),AX+s*(7.38+BW*3+GAP),AX+s*ENDX]:
      box(u,FW,z,.8,.55,h,'tile2')
      box(u,FW-.304,z,.66,.208,h,'tile')
      box(u,152.855,z+h-.454,.37,3.1,.32,'milk')
     # Pair of slim slits at intermediate stair
     x=AX+s*CORE
     for off in [-1.07,1.07]:
      box(x+off,FW-.101,z,.687,.42,h,'tile2')
     if f==6:
      for p in [1,2,3,4]:arch(AX+bay(s*p),FW,z+h-.758,BW-.60,.84,.54,'tile2',.46)
      arch(x,FW,z+h-.944,1.54,1.0,.53,'tile2',.71)
   zone(colA(f,'教室围护与门窗'))
   for sign in [-1,1]:
    with part(('西'if sign<0 else '东')+'段 · 前后门、墙、采光窗'):
     for p in range(1,5):classroom_front(p*sign,f)
   corridor_detail(f)
  staircases(f)
def corridor_detail(f):
 z=fz(f);fine=f in [2,3]
 zone(colA(f,'外廊设施与班牌'))
 with part('外廊 · 排水、顶灯、管线、踢脚线'):
  for s in [-1,1]:
   x=AX+s*(ENDX+7.38)/2
   for yy in [FW+.236,CW-.2]:
    box(x,yy,z+.002,ENDX-7.38,.07,.006,'pavegrey')
   if fine:
    for xx in seq(AX+s*7.41,AX+s*ENDX,67):box(xx,(CW+FW)/2,z+.001,.006,2.62,.005,'pavegrey')
    for yy in seq(FW+.33,CW-.3,5):box(x,yy,z+.0005,ENDX-7.38,.005,.004,'pavegrey')
    rod((AX+s*7.35,CW-.21,z+3.12),(AX+s*ENDX,CW-.21,z+3.12),.041,'cream',10)
    rod((AX+s*7.35,CW-.22,z+3.22),(AX+s*ENDX,CW-.22,z+3.22),.021,'alum',8)
   for p in range(1,5):
    x=AX+bay(s*p)
    fluoro(x,152.86,z+LEVEL-.193,1.22,.083)
    if fine:fluoro(x+3.01,152.86,z+LEVEL-.193,.89,.088)
    box(x+2.61,CW-.33,z+2.781,.052,.53,.32,'navy')
    box(x+2.61,CW-.33,z+2.687,.064,.542,.053,'teal')
    if f==4:
     xp=x+s*1.07
     box(xp,FW-.186,z+.098,1.187,.088,.932,'deepred')
     txt(('展发面全' if s<0 else '出类拔萃')[p-1],xp,FW-.253,z+.546,.769,.734,'textgold','kai',.043,res=5)
    if fine:
     for side in [-1,1]:txt(str(100*f+(p if s<0 else p+4)),x+2.61+side*.032,CW-.36,z+2.979,.36,.147,'chalk','bold',.005,side*90,res=2)
     box(x+2.84,CW-.128,z+1.28,.409,.042,.634,'sky')
     box(x+2.84,CW-.154,z+1.34,.353,.014,.479,'paper')
     for zz in seq(1.41,1.741,8):box(x+2.84,CW-.164,z+zz,.279,.012,.008,'titanium')
     if p in (2,4):
      box(x-2.85,CW-.22,z+.06,.43,.267,.75,'red')
      box(x-2.85,CW-.358,z+.237,.33,.023,.47,'deepred')
      txt('灭火器',x-2.85,CW-.376,z+.6,.3,.081,'chalk','bold',.004,res=2)
def central():
 with frame(AX,0,0):
  zone(A+'/A08   双塔与主入口/双塔')
  with part('双塔 · 米灰面砖、分缝、拱窗与挑檐',.022):
   for s in [-1,1]:
    tx=s*5.38
    box(tx,149.195,PZ,3.92,4.09,32.41,'tgray')
    box(tx,154.86,PZ,3.92,.98,32.41,'tgray')
    for j0 in range(2,7):
     box(tx,152.81,fz(j0)+2.92,3.92,3.18,LEVEL-2.92,'tile')
    box(tx,152.81,fz(7)+2.92,3.92,3.18,34.73-fz(7)-2.92,'tgray')
    box(tx,151.26,34.69,4.04,8.35,.18,'tile2')
    box(tx,151.25,34.86,4.13,8.47,.195,'marble')
    flatroof(tx,151.25,35.06,3.98,8.26,.264,'tile2','roof')
    for zz in seq(7.26,31.15,7):
     box(tx,147.138,zz,3.91,.041,.104,'marble')
     for sign in [-1,1]:
      box(tx+sign*1.952,149.204,zz,.037,4.095,.104,'marble')
      box(tx+sign*1.952,154.852,zz,.037,.985,.104,'marble')
    for sx in [-1,1]:
     archwin(tx+sx*.514,147.086,31.39,.704,2.312,'sead','steps')
    for y in [148.33,149.45]:
     with frame(tx+s*1.968,y,31.42,s*90):archwin(0,0,0,.664,2.231,'sead','steps')
    rod((tx+s*1.73,147.5,35.10),(tx+s*1.73,147.5,36.14),.026,'titanium')
    for z in [7,14.5,22,28.5]:
     box(tx+s*1.93,147.48,z,.08,.35,.112,'alum')
    cyl(tx+s*1.987,147.507,6.4,.049,26.2,'titanium',9)
  with part('中轴 · 青蓝色单元式玻璃幕墙'):
   curtainwall(0,147.91,11.16,6.88,15.22,9,16,('seab','sea','sea','seas','seab'),'darkalu',.042)
   box(0,148.02,11.15,6.84,.212,15.33,'darkalu')
   box(0,152.46,26.39,6.89,8.58,.29,'tile2')
   for xx in seq(-3.34,3.34,9):box(xx,149.91,26.51,.216,.45,5.59,'tgray')
   for zz in seq(26.72,31.99,6):box(0,149.93,zz,6.79,.48,.21,'tgray')
   box(0,150.45,26.63,6.93,.45,5.48,'sead')
   box(0,150.77,32.06,7.1,6.904,.31,'tile2')
   box(0,150.77,32.355,7.24,6.99,.136,'parapet')
   for xx in seq(-3.3,3.3,9):box(xx,148.68,31.83,.18,2.65,.23,'tile')
  with part('教学楼 · 金属竖字'):
   for ch,zz in zip('教学楼',[22.86,19.12,15.44]):
    txt(ch,0,147.76,zz,1.56,1.74,'sign','kai',.155,res=7)
  with part('塔身 · 强国有我  请党放心'):
   for s,ss in [(-1,'强国有我'),(1,'请党放心')]:
    for i,ch in enumerate(ss):
     txt(ch,s*5.38,147.041,27.93-3.815*i,2.,2.03,'sign','song',.18,res=5)
  zone(A+'/A08   双塔与主入口/大厅与雨篷')
  with part('门廊 · 拉杆玻璃挑篷',.016):
   porch_roof(0,145.84,11.04,11.31,3.82,'gg','titanium')
   for yy in [145.,146.35]:box(0,yy,10.91,11.32,.072,.146,'chrome')
   box(0,147.81,9.11,6.98,.4,2.06,'tgray')
   box(0,146.76,9.04,6.93,2.5,.278,'marble')
   box(0,145.39,9.36,7.94,.225,.83,'black')
  with part('主入口 · 电子屏与门额'):
   txt('怀化市第三中学    欢迎您',0,145.247,9.798,6.98,.417,'led','bold',.036,res=3)
  for f in range(2,8):
   zone(colA(f,'中央门厅'))
   zz=fz(f)
   with part(str(f)+' 层 · 贯通门厅与展示墙'):
    with frame(0,0,zz):
     if f==2:
      box(0,151.36,0,6.827,8.62,.025,'steps')
      for s in [-1,1]:
       box(s*3.39,149.55,0,.13,5.02,3.08,'tile2')
      for y in [148.9,151.32]:
       for x in [-2.55,-.78,.78,2.55]:soffit_light(x,y,3.42,.105)
      box(0,149.83,3.341,6.84,5.31,.314,'porcelain')
      # Sliding doors recessed to the sides. Central opening stays clear.
      for s in [-1,1]:
       window(s*2.616,149.02,.01,1.58,2.578,'glass','darkalu',2,.0,.076,sill=False)
       box(s*2.62,149.005,.994,1.48,.077,.093,'ironred')
       rod((s*1.949,148.918,.73),(s*1.949,148.918,1.512),.025,'chrome',10)
      window(0,149.02,2.605,6.8,.683,'gg','darkalu',6,0,.062,sill=False)
     elif f<7:
      box(0,148.29,0,6.82,.215,LEVEL-.19,'whitewall')
      box(0,150.17,0,6.82,3.89,.018,'chip')
     y0=155.22
     for s in [-1,1]:
      # passage through tower between front entrance, main corridor and teaching-floor halls
      box(s*5.245,154.76,0,3.52,.17,3.531,'whitewall')
     if f<7:
      box(0,161.28,0,14.75,3.61,.049,'chip')
      opening_wall(-7.384,7.384,163.1,0,3.545,.216,[(0,10.03,.68,2.363)],'tile')
      window(0,163.132,.68,10.03,2.363,'glass','alum',14,.176,.053)
      for s in [-1,1]:
       box(s*6.91,158.99,0,.39,8.,3.555,'tile')
       box(s*5.13,156.19,.11,3.87,.41,2.71,'honey')
       box(s*5.13,155.948,.28,3.58,.114,2.4,'paper')
       for j in range(4):
        box(s*5.13-1.32+j*.879,155.851,.53,.726,.074,1.43,'wine2' if j%2 else 'cream')
      box(0,157.67,.015,4.4,.53,2.44,'wood2')
      box(0,157.383,.18,4.11,.074,2.14,'porcelain')
      if f in (2,3):signrow('公笃诚勇',0,157.318,1.369,.87,.624,'deepred','kai',.042)
      for x in [-2.,0,2.]:
       for y in [153.39,158.82,161.6]:fluoro(x,y,3.45,1.2,.13)
      for x in [-3.,3.]:
       box(x,157.69,.41,.41,.32,.64,'wood')
      rect(0,154.06,.032,5.82,4.71,.09,.012,'pavered')
      box(0,157.62,0,5.33,.92,.17,'darkwood')
   if f==2:
    area_light('中央门厅 · 顶光',(-.05,154.1,zz+3.25),(0,154.1,zz),245,5,3,col=M+'/主楼')
def end_stair(f):
 z=fz(f);h=fz(f+1)-z
 zone(colA(f,'两端梯间与西连廊'))
 with part('东西端 · 采光梯间'):
  for s in [-1,1]:
   x=AX+s*(ENDX+4.16);yy=145.01 if s<0 else FW
   with frame(x,yy,z):
    box(0,1.5,-.204,8.32,3.17,.206,'chip')
    if s<0:box(0,6.4,-.204,8.32,7.12,.209,'chip')
    for xx in [-4.063,4.063]:
     box(xx,1.58,0,.195,3.31,h,'tile2')
    opening_wall(-4.16,4.16,0,0,h,.22,[(-2.54,1.185,.91,1.87),(-.94,1.17,.91,1.87),(.674,1.183,.91,1.87),(2.25,1.153,.91,1.87)],'tile')
    for xx in [-2.54,-.94,.674,2.25]:
     window(xx,0,.91,1.169,1.87,'gg','alum',2,.3,.052)
    box(0,-.119,0,8.338,.098,.124,'marble')
    if s<0:
     for xx in [-4.084,4.084]:
      box(xx,4.7,0,.149,3.14,h,'tile')
     for t in [-1.188,1.188]:box(t,6.15,0,.024,9.35,.013,'pavegrey')
   box(x-s*2.361,159.06,z-.17,3.6,8.3,.187,'floor')
   box(x,163.072,z,8.377,.23,h,'tile')
   for px in [-2.43,.12,2.55]:
    with frame(x+px,163.224,z,180):window(0,0,.96,1.694,1.85,'any','alum',2)
   with frame(x+s*4.104,157.35,z,90*s):
    box(0,0,0,11.746,.216,h,'tile')
    for px in [-3.54,0,3.54]:window(px,-.149,.95,2.27,1.864,'any','alum',3)
   box(x,154.605,z-.22,8.21,1.317,.221,'floor')
   # Open stairwell and daylight return landing at both ends
   xx=x+s*1.72
   return_stair(xx,155.26,z,h,3.89,6.9,12 if f==1 else 11,f==2)
   box(xx,162.563,z+h/2-.21,3.89,.824,.21,'floor')
   box(x-s*.476,158.71,z,.171,7.27,h,'whitewall')
   box(x-s*2.374,154.99,z,3.46,.15,h,'tile2')
   window(x-s*2.29,154.866,z+.2,1.7,2.34,'wine2','board',2)
def top():
 zone(colA(7,'屋顶层与设备带'))
 z=fz(7)
 with part('顶层 · 高窗、女儿墙与通行边带'):
  box(AX,152.87,z-.196,111.72,3.19,.196,'chip')
  for q in [-4,-3,-2,-1,1,2,3,4]:
   xx=AX+bay(q);box(xx,158.86,z-.19,BW,8.82,.19,'floor')
  for s in [-1,1]:
   xx=AX+s*31.37
   for l0,l1 in [(7.38,CORE-1.53),(CORE+1.53,ENDX),(ENDX,ENDX+3.95)]:
    box(AX+s*(l0+l1)*.5,CW,z,l1-l0,.27,3.47,'tile2')
   for ax0 in [CORE,ENDX+5.88]:
    for j0 in [-1,1]:
     box(AX+s*ax0+j0*1.583,158.73,z,.151,8.78,3.461,'tile2')
   box(xx,RW,z,47.93,.28,3.47,'tile')
   for p in range(5):
    xp=AX+s*(11.53+p*9.38)
    if p in (0,1,3):window(xp,CW-.15,z+.87,6.71,1.96,'any','alum',8,.31)
    if p in (0,1,3):window(xp,CW-.15,z+.015,1.18,2.414,'win3','tile2',2,.13,sill=False)
    with frame(xp,RW+.15,z,180):window(0,0,.87,6.712,1.966,'any','alum',8,.31)
   terrace(xx-23.98,xx+23.98,FW+.02,z,False)
   box(AX+s*55.288,(RW+FW)/2,z,.195,RW-FW,3.47,'tile2')
   box(xx,FW-.044,z-.205,48.33,.386,.234,'marble')
   box(xx,157.191,z+3.388,48.65,12.81,.306,'tile')
   for tx in seq(xx-21.612,xx+21.61,8):box(tx,152.78,z+3.104,.19,3.37,.382,'tile2')
   x=AX+s*(ENDX+4.16)
   box(x-s*2.04,158.675,z-.203,3.88,8.88,.203,'chip')
   box(x+s*1.72,154.834,z-.203,4.146,.963,.203,'chip')
   railing((x+s*1.72-1.94,155.305),(x+s*1.72,155.305),z,1.08)
   x=AX+s*CORE
   box(x,155.044,z-.203,GAP,1.42,.203,'chip')
   railing((x-GAP/2,155.79),(x,155.79),z,1.08)
  box(AX,158.41,z-.203,14.951,9.679,.204,'chip')
  box(AX,162.85,z,14.91,.64,3.46,'tile2')
 ztop=z+3.722
 with part('屋顶 · 卷材、檐口、防护栏杆'):
  flatroof(AX,157.32,ztop,112.15,13.29,.39,'tile','roof',2.14)
  roofrails(AX,157.32,ztop+.401,111.91,13.055)
  flatroof(AX-ENDX-4.16,148.288,z+.19,8.826,6.878,.505,'tile2','roofd')
  box(AX-ENDX-4.16,148.24,z-.115,8.752,6.855,.25,'tile2')
  for s in [-1,1]:
   ac_bank(AX+s*33,161.2,ztop,4)
   for j in [17,43.23]:
    xx=AX+s*j
    cyl(xx,162.87,ztop,.125,.755,'storm',12)
    cyl(xx,162.87,ztop+.7,.223,.17,'alum',12)
   for u in [8.,25.624,29.,47.36]:
    xx=AX+s*u
    cyl(xx,163.286,PZ,.089,ztop-PZ,'alum',10)
  for xx in seq(AX-53,AX+53,18):cyl(xx,163.664,ztop,.022,1.702,'titanium',7)
 with part('屋顶校训 · 不锈钢骨架'):
  for j,tx in enumerate([-37,-15.,15.,37]):
   x=AX+tx;y=151.479;zz=ztop+.32
   for kk in range(5):
    off=(kk-2)*.851
    rod((x+off,y,zz),(x+off,y,zz+4.314),.041 if kk in [0,4]else .024,'frost',6)
    rod((x-1.72,y,zz+.82+kk*.87),(x+1.72,y,zz+.82+kk*.87),.034,'frost',6)
   for off in [-1.3,1.3]:
    beam((x+off,y,zz+3.11),(x+off,y+2.,ztop),.08,.08,'storm')
 with part('校训 · 公 笃 诚 勇'):
  for ch,tx in zip('公笃诚勇',[-37,-15.,15.,37]):
   txt(ch,AX+tx,151.36,ztop+2.904,2.99,3.073,'sign','kai',.135,res=7)
def east_wing():
 # Three-bay return facing the pond. Short stairs and passage to the east hall.
 for f in range(1,7):
  z=fz(f);ht=fz(f+1)-z
  zone(colA(f,'东翼 · 朝向半月池'))
  with frame(7.85,151.36,z,-90):
   with part('东翼 · 教室与外廊'):
    box(17.25,6.66,-.203,34.5,13.38,.205,'chip')
    for j in range(3):
     x=4.573+9.142*j
     for xx in [x-4.39,x+4.39]:box(xx,.26,0,.41,.61,ht,'tile2')
     if f>1:terrace(x-4.566,x+4.566,.013,0)
     if f==6:arch(x,.014,ht-.712,8.54,.77,.45,'tile2',.454)
     for xx in [x-4.49,x+4.49]:
      box(xx,8.07,0,.146,10.18,ht-.181,'whitewall')
      box(xx,1.643,ht-.451,.233,3.3,.36,'milk')
     openings=[(o,3.168,.924,1.852)for o in [-2.04,2.04]]
     opening_wall(x-4.572,x+4.572,11.74,0,ht-.19,.228,[(x+p,k,v,u)for p,k,v,u in openings],'tile')
     for s in [-1,1]:
      box(x+s*4.29,12.54,0,.491,1.62,ht,'tile2')
     box(x,12.547,0,9.142,1.606,.733,'tile')
     box(x,12.581,ht-.376,9.142,1.642,.376,'tile2')
     with frame(x,11.74,0,180):
      for p,k,v,u in openings:window(p,0,v,k,u,'glass','alum',4)

     for s in [-1,1]:
      with frame(x+s*2.04,13.32,0,180):window(0,0,.924,3.168,1.852,'gg','alum',4)
     if f>1:
      ops=[(-3.627,1.085,0,2.56),(-1.338,2.429,.938,1.707),(1.338,2.429,.938,1.707),(3.627,1.085,0,2.56)]
      opening_wall(x-4.57,x+4.57,2.82,0,ht-.166,.224,[(x+p,k,v,u)for p,k,v,u in ops],'whitewall')
      for sx in [-1,1]:
       window(x+1.338*sx,2.836,.938,2.429,1.707,'glass','alum',3)
       door(x+3.627*sx,2.82,0,1.085,2.208)
       window(x+3.627*sx,2.82,2.208,1.085,.352,'glass','board',2,0,sill=False)
    box(30.934,7.12,0,6.9,12.3,ht,'tile2')
    with frame(34.452,7.23,0,90):
     for xx in [-3.58,-1.758,1.75,3.51]:window(xx,-.032,.901,1.19,1.946,'any','alum',2)
     box(0,-.065,0,12.52,.11,.113,'marble')
    box(30.62,.88,0,3.817,1.86,ht,'tgray')
    curtainwall(30.62,-.083,.33,2.27,ht-.54,3,3,SEA)
    box(17.13,.035,-.167,34.43,.296,.217,'marble')
    if f>=2 and f<=4:ac(32,13.41,1.05,.99,.82)
 zone(colA(7,'东翼屋顶'))
 with part('东翼 · 浅灰镀锌屋面及检修梯'):
  with frame(7.85,151.36,fz(7),-90):
   box(13.74,6.48,0,27.59,13.17,1.34,'tile2')
   roofmetal(13.74,6.54,1.345,27.86,13.59,'frost')
   parapet(13.74,6.54,1.4,27.92,13.74,.418,.142,'tile2')
   box(30.99,6.67,-.081,7.1,13.38,.46,'tile')
   flatroof(30.99,6.67,.409,7.16,13.53,.48)
   box(30.62,.88,0,3.824,1.86,2.438,'tgray')
   curtainwall(30.62,-.084,.115,2.27,1.93,3,2)
   for k in [0,1]:cyl(.24,6.+k*.748,1.43,.045,3.12,'titanium',7)
   for j in range(10):box(.24,6.375,1.51+.316*j,.083,.756,.051,'steel')
main_base();master_stair();main_floors();central();top();east_wing()
for f in range(1,7):end_stair(f)
