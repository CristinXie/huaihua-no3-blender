# SPDX-License-Identifier: GPL-3.0-or-later
"""Original study materials and desk accessories. The printed lines follow
the curvature of the open leaves. No scans of books or photographs are used."""
def literature_book(x,y,z,a):
 c=.157;depth=.228
 def height(w):
  u=abs(w)/c
  return .0076+.0048*(1.-exp(-u*8.))+.00265*sin(1.5*pi*u)-.0011*u*u
 def onpage(s,cx,cy,w,h,m='clGlass',font='song',ang=0.):
  v,p=ink_char(s,font)
  co=cos(radians(ang));sn=sin(radians(ang))
  xy=[(cx+u*w*co-t*h*sn,cy+u*w*sn+t*h*co)for u,t,l in v]
  geom([(a,b,height(a)+.000218)for a,b in xy],p,m)
 def mark(x0,x1,y,m='deepred'):
  pts=[(q,y+.00041*sin(q*361)+.00027*sin(q*154),height(q)+.000347)for q in seq(x0,x1,27)]
  tubepts(pts,.000247,m,5)
 with frame(x,y,z,a):
  slab(rounded(0,0,.319,.232,.004,4),0,.0019,'clBook')
  for s in (-1,1):
   n=81;a0=.001*s;v=[];p=[];m=[]
   for j in range(n+1):
    X=s*c*j/n;D=depth*.5;H=height(X)
    k=len(v);v.extend([(X,-D,H),(X,D,H),(X,D,.00192),(X,-D,.00192)])
    if j:
     for i in range(4):
      f=(k-4+i,k+i,k+(i+1)%4,k-4+(i+1)%4)
      p.append(f if s>0 else tuple(reversed(f)))
      m.append('paper'if i==0 else'clUphol')
   p.append(tuple(range(len(v)-4,len(v))));m.append('notebook')
   geom(v,p,m)
   for h in [.0029,.0041,.0059,.0071]:
    box(s*c,0,h,.00013,.2274,.00013,'linen')
   for y1 in [-.1141,.1141]:
    for r in [.33,.47,.61,.74]:
     linepts=[(s*q,y1,.0019+(height(q)-.0019)*r)for q in seq(0,c,22)]
     tubepts(linepts,.000082,'linen',4)
  onpage('古诗文研读',-.109,.1007,.054,.00592,'clBook','bold')
  onpage('高 中 语 文',.115,.1007,.046,.0053,'clBook','bold')
  for j in (-1,1):
   mark(j*.018,j*.143,.0946,'clBook')
   onpage('42' if j<0 else '43',j*.084,-.1036,.01021,.00512,'mathrust','bold')
  onpage('短 歌 行',-.078,.074,.062,.0154,'clCord','kai')
  onpage('曹  操',-.078,.056,.028,.00755,'clInk','song')
  poem=('对酒当歌，人生几何？','譬如朝露，去日苦多。','慨当以慷，忧思难忘。','何以解忧？唯有杜康。','青青子衿，悠悠我心。','但为君故，沉吟至今。','呦呦鹿鸣，食野之苹。','我有嘉宾，鼓瑟吹笙。','明明如月，何时可掇？','忧从中来，不可断绝。','越陌度阡，枉用相存。','契阔谈讌，心念旧恩。','月明星稀，乌鹊南飞。','绕树三匝，何枝可依？','山不厌高，海不厌深。','周公吐哺，天下归心。')
  for i,v in enumerate(poem):
   xx=-.075 if i<8 else .082;yy=(.0333 if i<8 else .074)-(i%8)*.016
   onpage(v,xx,yy,.111,.00935)
  mark(-.074,-.031,.0261)
  mark(-.125,-.084,.0101)
  mark(.027,.129,-.0281)
  onpage('思考',.0364,-.061,.023,.00821,'mathrust','bold')
  onpage('诗中写到了哪些意象？',.079,-.076,.097,.00693,'clInk','song')
  onpage('从何处读出求贤若渴？',.078,-.088,.097,.00651,'clInk','song')
  onpage('朝露',-.137,.015,.0149,.0078,'deepred','kai',7.)
  onpage('比兴',.135,.052,.017,.0083,'deepred','kai',-4.)
  for cx,cy in [(-.104,.017),(.050,-.006)]:
   pts=[(cx+.023*cos(t),cy+.00665*sin(t),height(cx+.023*cos(t))+.00039)for t in seq(0,tau,47)]
   tubepts(pts,.000261,'deepred',5,True)
  # Ribbon and a pair of notes curled over the outer margin
  box(.121,.002,.00158,.008,.249,.000663,'deepred')
  for xx,yy,h,m in ((-.154,.073,.0063,'clPale'),(.152,.008,.0046,'clSalmon')):
   box(xx,yy,h,.026,.021,.000401,m)
def pen_wallet(x,y,z,angle):
 with frame(x,y,z,angle):
  slab(rounded(0,0,.173,.083,.008,6),0.,.056,'clCase')
  edge(rounded(0,0,.17,.081,.009,4),.009,.0011,.007,'clRuler',True)
  # The folded envelope flap, its edge binding and the press stud.
  flap=[(-.082,.037),(.082,.037),(.082,.021),(.014,-.012),(.009,-.016),(-.009,-.016),(-.015,-.012),(-.082,.021)]
  slab(flap,.05601,.0023,'clCase');stroke(flap,.05843,.00105,'mathcyan',True)
  for i in range(25):box(-.077+.00638*i,.034,.05841,.0034,.00063,.00039,'chalk')
  cyl(.0,-.007,.05834,.0064,.0031,'clRuler',15)
  for j in range(19):box(-.078+j*.0085,-.0415,.05,.0038,.00077,.00074,'chalk')
  box(.037,-.0419,.014,.061,.0012,.019,'clBook')
  ink('读书笔记',.037,-.0427,.024,.046,.0106,'paper','kai')
def volumes(x,y,z,amount,w=.166,d=.214,angle=0.):
 titles=['语文','世界地理','数学','阅读与写作','古诗文精读','物理','随笔','英语']
 for j in range(amount):
  with frame(x+rnd(-.004,.004),y+rnd(-.004,.004),z,angle+rnd(-2.71,2.71)):
   h=rnd(.017,.024)
   wd=w+rnd(-.008,.001);dd=d+rnd(-.007,.009)
   key=pick(['mathcyan','clCord','clBook','deepred','mathrust','teal','navy'])
   box(0,0,0,wd,dd,.0009,key);box(0,.0019,.00091,wd-.003,dd-.004,h-.0019,'notebook')
   box(0,0,h-.001,wd,dd,.001,key);box(0,-dd*.5+.001,.0002,wd,.0031,h-.00031,key)
   box(-wd*.381,-dd*.5-.000731,.0025,wd*.117,.00071,h-.005,'clPale')
   t=titles[(j+amount)%len(titles)]
   ink(t,.008,-dd*.5-.000927,h*.5,.086 if len(t)>3 else .057,.0091,'chalk','song')
   if j==amount-1:printline(t,0,.024,h+.000137,wd*.616,.02313,'paper','kai')
   z+=h+.00019
 return z
def pen_mug(x,y,z):
 with frame(x,y,z):
  cyl(0,0,0,.038,.012,'clGlass',32)
  ring(0,0,.009,.039,.003,'clGlass',0,360,32,.088)
  for h in (.006,.078,.09):ring(0,0,h,.0396,.001,'clMetal',0,360,32,.0021)
  for i,(u,v)in enumerate([(.021,.01),(.0,-.019),(-.021,.0),(-.011,.014),(.002,.018),(.011,-.005),(.023,-.01),(-.011,-.011)]):
   col=pick(['paper','deepred','blueflat','clSky','teal','rubber','mathrust'])
   r=.0041;h=rnd(.139,.18)
   start=(u*.431,v*.431,.012);end=(u*1.681,v*1.658,h)
   rod(start,end,r,col,8)
   rod((u*1.681,v*1.658,h),(u*1.77,v*1.764,h+.0085),r,'frost'if i%2 else'paper',8)
  # Small desk timer leans on the front of the pencil cup.
  rod((0,-.035,.033),(0,-.048,.033),.033,'clGlass',36)
  rod((0,-.048,.033),(0,-.049,.033),.024,'clInk',36)
  for j in range(12):
   t=tau*j/12;u,v=sin(t),cos(t)
   rod((u*.018,-.05,.033+v*.018),(u*.022,-.05,.033+v*.022),.00066,'paper',5)
  rod((.0,-.051,.033),(.008,-.051,.052),.0011,'paper',6)
  rod((0,-.052,.033),(-.011,-.052,.034),.0012,'paper',6)
def varied_notes():
 z=.7732
 with asset('anthology301','301 · 短歌行 · 教材、批注、保温杯与天蓝色笔盒'):
  literature_book(.064,-.05,z,1.87)
  h=volumes(-.196,.033,z,5,.164,.23)
  pen_wallet(-.196,.018,h,1.21)
  gelpen(.256,-.081,z,-4.,'blueflat')
  flask(.254,.074,z,'clPale',.224,0)
  # Folded bookmark and a quiet legend in the back corner
  rb(-.147,-.126,z,.082,.037,.0005,-8.,'clSalmon')
  printline('温故知新',-.147,-.125,z+.0006,.062,.013,'clInk','kai',-8)
 with asset('staging301','301 · 黑色计时器、笔筒和便签'):
  study_notes(-.079,-.026,z,-1.,False,2)
  gelpen(-.008,-.043,z+.0081,4.,'clInk')
  pen_mug(.222,.072,z)
  ruler(.0,.157,z,-1.414)
  volumes(.173,-.078,z,3,.143,.17,1.66)
 for i in range(6):
  with asset('pile301'+str(i),'301 · 复习资料 '+str(i+1)):
   sign=-1 if i%2 else 1
   h=volumes(-.198*sign,.022,z,4+i%4,.157,.231,rnd(-4.,4.))
   if i%3==0:pen_wallet(-.198*sign,.011,h,4.63)
   if i%3==1:pouch(-.198*sign,-.014,h,rnd(-5.,5.),'clCase',.168,.064)
   if i%2==0:flask(sign*.239,.106,z,'clWhite'if i==2 else 'teal',rnd(.194,.253),i%2)
   if i==5:pen_mug(sign*.232,.10,z)
   open_notes(sign*.051,-.051,z,rnd(-3.,3.),.148,.202)
   gelpen(sign*.085,-.061,z+.01,rnd(-10.,9.),pick(['blueflat','clGlass','deepred','mathcyan']))
   rb(.059*sign,.122,z,.194,.061,.00213,rnd(-3.,3.),'clPale')
   ink('课 前 预 习',.056*sign,.123,z+.00228,.117,.015,'clCord','kai',0,True)
 changed=0
 for k,a in desk.items():
  found=[o for o in parents[a]if o.get('座位部件')=='桌面']
  if not found:continue
  if k==5:key='anthology301'
  elif k==4:key='staging301'
  elif k in (1,7,11,13,14,16,18,20,23,25,28,29,30,31,34,35,37,39,44,46,47,48,50,51,53,56):key='pile301'+str((k*11+3*(k//8))%6)
  else:continue
  p=found[0];p.data=LIB[key][0]
  p.name=f'301 桌面 · {k:02d} 席'
  changed+=1
 log('DESKTOP',changed,'study sets, including original text on curved pages')
varied_notes()
