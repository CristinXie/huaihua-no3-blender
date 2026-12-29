# SPDX-License-Identifier: GPL-3.0-or-later
"""Theatre seat construction. Fixed slipcover and shared stanchions are
separate from the folding pan. The pan pivots around its actual crossbar."""
sitegroup('04  观众席与评委桌')
pitch=.598
def expo(t,k):return (1 if t>=0 else -1)*abs(t)**k
def swept(rings,m,cap=True):
 n=len(rings[0]);N=len(rings)
 pts=[p for r in rings for p in r]
 faces=[]
 for j in range(N-1):
  for i in range(n):
   l=j*n+i;r=j*n+(i+1)%n
   faces.append((l,r,r+n,l+n))
 if cap:faces+= [tuple(reversed(range(n))),tuple(range((N-1)*n,N*n))]
 geom(pts,faces,m,[True]*(len(faces)-(2 if cap else 0))+([False,False] if cap else []))
def make_back():
 # The cover narrows slightly under the folded upper corners, with an
 # upholstered double curve in plan. Each successive ring carries less slack.
 with asset('lectureback','学术厅 · 布面靠背'):
  v=[]
  for j,(z,rx,d)in enumerate([(.382,.235,.037),(.389,.259,.055),(.406,.266,.058),(.492,.267,.061),(.568,.269,.066),(.654,.27,.066),(.751,.269,.064),(.847,.267,.061),(.934,.265,.056),(.994,.25,.052),(1.031,.221,.049),(1.053,.19,.043),(1.061,.163,.027),(1.066,.114,.014)]):
   row=[]
   for i,(u,v0)in enumerate(wheel(32)):
    x=rx*expo(u,.536)
    p=expo(v0,.536)
    factor=max(0.,min(1.,(z-.398)/.598))
    y=-.251-.158*(z-.422)+.026*(x/.27)**2+d*p
    ripple=.0017*sin(12*x+2.*z)+.0025*cos(47*x-8*z)+.0014*sin(104*x+5*z)
    y+=p*(.011*cos(pi*factor)*(.72-factor)+ripple*(1.-factor*.9))
    zz=z+.006*sin(x*32)*(1.-factor)if j<=1 else z
    row.append((x,y,zz))
   v.append(row)
  swept(v,'frBk')
  tubepts(v[2],.0027,'frSeat',6,True)
  tubepts(v[9],.0019,'frBk',5,True)
  # Underframe and small back storage pocket.
  for side in [-1,1]:
   beam((side*.211,-.171,.291),(side*.211,-.254,.637),.04,.021,'iron')
  box(.0,-.203,.355,.478,.036,.051,'frPorch')
  box(.0,-.29,.427,.29,.019,.094,'frSeat')
  for x in [-.131,.131]:box(x,-.303,.43,.003,.004,.092,'frBk')
  box(0,-.306,.508,.287,.005,.006,'frBk')
  rod((-.278,-.11,.413),(.278,-.11,.413),.021,'darkalu',10)
 with asset('lecturepan','学术厅 · 翻折座面'):
  v=[]
  for z,rx,ry in [(-.062,.219,.151),(-.059,.238,.17),(-.046,.246,.182),(-.011,.251,.188),(.021,.252,.19),(.045,.245,.186),(.058,.218,.163),(.061,.151,.137)]:
   row=[]
   for i,(u,t)in enumerate(wheel(28)):
    x=rx*expo(u,.493);y=.165+ry*expo(t,.477)
    row.append((x,y,z+.011*(.17-y)-.0026*cos(x*22.11)*sin(14.*y)))
   v.append(row)
  swept(v,'frSeat')
  tubepts(v[3],.0023,'frBk',6,True)
  slab(rounded(0,.176,.468,.336,.064),-.081,.024,'frOak')
  for sg in [-1,1]:
   rod((sg*.239,.0,.0),(sg*.269,.0,.0),.039,'iron',12)
   rod((sg*.266,.0,.0),(sg*.277,.0,.0),.021,'brass',12)
 with asset('lecturepost','学术厅 · 扶手立柱'):
  box(.0,-.017,.002,.089,.334,.021,'iron')
  for y in [-.121,.078]:cyl(0,y,.022,.012,.009,'chrome',8)
  box(0,-.026,.015,.056,.106,.518,'iron')
  slab(rounded(0,-.024,.067,.431,.026),.512,.038,'frOil')
  slab(rounded(0,-.024,.061,.397,.025),.546,.013,'frRose')
  box(0,-.128,.389,.056,.174,.053,'darkalu')
 with asset('lectureend','学术厅 · 排端软包'):
  box(0,-.034,.136,.044,.392,.364,'frSide')
  box(.0,-.032,.493,.061,.414,.026,'frOak')
  for y in [-.239,.17]:box(.0,y,.146,.052,.018,.357,'frOil')
  rod((.0,-.214,.283),(.0,.166,.283),.011,'iron',7)
make_back()
def bank(name,row,centre,y,z,qty):
 reg='中央'if not name else('左'if name<0 else'右')
 first=centre-(qty-1)*pitch*.5
 pos={0:4,-1:1,1:14}[name]
 for i in range(qty):
  x=first+i*pitch
  caption='%02d 排 %02d 座'%(row,i+pos)
  back=inst('lectureback',x,y,z,name=caption+' · 椅背')
  back['报告厅椅背']=row*100+i+pos
  pan=inst('lecturepan',x,y-.11,z+.413,name=caption+' · 翻折座面')
  pan['报告厅座面']=row*100+i+pos;pan['操作']='请到 00   学术报告厅操作台 调节座面收起比例。'
  pan.lock_scale=pan.lock_location=pan.lock_rotation=(True,)*3
  # Frame 116 folds all cushions. Turn off the guide to operate by hand.
  native(pan,'rotation_euler','1.276 if p>0.5 and frame==116 else v*0.01276',0,p='demo',v='chairs')
 for j in range(qty+1):
  x=first+pitch*(j-.5)
  o=inst('lecturepost',x,y,z,name='%02d 排 · %s扶手 %02d'%(row,reg,j+1))
  if j in (0,qty):
   sg=-1 if j==0 else 1
   inst('lectureend',x+.009*sg,y,z,name='%02d 排 · %s排端'%(row,reg))
   with part('%02d 排 · %s排号'%(row,reg)):
    with frame(x+sg*.036,y-.02,z,-90*sg):
     box(0.,0,.306,.166,.012,.082,'frOak')
     ink('%02d 排'%row,.0,-.008,.347,.111,.044,'frGold')
with auditorium():
 for j in range(9):
  y=ROWONE-j*ROWPITCH;z=j*RISE+.002
  sitegroup(f'04  观众席与评委桌/第 {j+1:02d} 排')
  bank(-1,j+1,-4.937,y,z,3);bank(0,j+1,0,y,z,10);bank(1,j+1,4.937,y,z,3)
 sitegroup('04  观众席与评委桌/评委席')
 with part('评委席 · 长桌、穿线口与文具挡沿',.0039):
  for x in [-2.392,-1.196,.0,1.196,2.392]:
   box(x,2.138,.718,1.19,.619,.057,'frOil')
   box(x,2.416,.116,1.15,.039,.614,'frOak')
   box(x,2.45,.183,1.06,.026,.498,'frRose')
   for sign in [-1,1]:
    box(x+sign*.536,2.121,.012,.061,.576,.711,'frRose')
    box(x+sign*.536,2.127,.012,.083,.609,.046,'frOil')
   box(x,2.423,.767,1.19,.047,.042,'frRose')
   cyl(x+.017,2.314,.778,.031,.007,'brass',17)
   cyl(x+.017,2.314,.782,.022,.008,'black',17)
   box(x,1.866,.638,1.179,.032,.08,'frOil')
 for j,x in enumerate(seq(-2.691,2.691,10)):
  with frame(x,2.094,.776):
   with part('评委席 · 评分表及水杯 %02d'%(j+1)):
    if j not in (0,9):
     with frame(-.037,-.004,.001,rnd(-9,9)):
      for layer in range(4):
       rb(.002*layer,-.001*layer,layer*.001,.247,.318,.001,rnd(-4,4),'notebook')
      ink('教学展示   记录单',.0,.103,.0051,.176,.017,'noteink','song',flat=True)
      ink('图书馆   学术报告厅',.0,.078,.0051,.128,.008,'slate','bold',flat=True)
      for n in range(9):box(0,.049-n*.021,.005,.214,.00081,.0003,'steel')
      for u in [-.107,-.054,.063,.107]:box(u,-.035,.005,.00076,.168,.0003,'steel')
      for k,t in enumerate(['内容','板书','设计','说明']):ink(t,-.081,.038-k*.021,.0058,.029,.01,'slate','song',flat=True)
      gelpen(.002,-.119,.006,72,'black')
     if j in [3,4,7]:
      volume(-.227,-.01,.001,.108,.163,.012,3,'teal')
    with frame(.208,.117,.001):
     cyl(0,0,.0,.033,.026,'glass',15,.036)
     cyl(0,0,.025,.036,.136,'clear',15,.035)
     cyl(0,0,.027,.033,.118,'glass',15)
     cyl(0,0,.158,.035,.031,'clear',15,.016)
     for u in [.033,.048,.136,.147]:cyl(.0,.0,u,.037,.0046,'clear',16)
     cyl(.0,.0,.055,.037,.068,'teal',16)
     for u in [.064,.118]:cyl(.0,.0,u,.0378,.003,'frWhite',16)
     cyl(0,0,.187,.014,.017,'clear',14)
     cyl(.0,.0,.199,.016,.018,'milk',14)
    if j in (0,9):
     tissue_col='darkalu'if not j else'frPorcelain'
     box(-.041,.041,.001,.237,.107,.065,tissue_col)
     box(-.041,.041,.066,.103,.032,.005,'frPorch')
     face([(-.098,.041,.068),(.0,.045,.067),(.056,.047,.136),(-.063,.025,.159),(-.13,.044,.127)],'notebook')
log('SEATS',sum('报告厅座面'in o for o in sc.objects))
