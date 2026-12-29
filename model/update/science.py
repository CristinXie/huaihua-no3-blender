# SPDX-License-Identifier: GPL-3.0-or-later
"""Rebuild the north-facing elevation of the science block. South rooms and lab contents stay intact."""
exec('def planted('+read('site').split('def planted(')[1].split('def plantedpath')[0])
def tree(*args,**kw):return None
def bush(*args,**kw):return None
def inactive(*args,**kw):return None
material('westBlue','科教楼 · 钴蓝窗','21417B',.232,.39,noise=(1.302,'192F57'),coat=.164)
material('westSmalt','科教楼 · 宝蓝内帘','2D519D',.307,.215,noise=(1.117,'1E3976'),coat=.163)
material('greenLab','科教楼 · 磨砂绿玻璃','547861',.337,.151,noise=(1.026,'456658'))
material('greenFrame','科教楼 · 浅色窗框','B0BBB0',.314,.426)
material('bronzePost','科教楼 · 门柱','5F5142',.282,.66)
material('oldRedLetter','科教楼 · 红铜字','9F2C33',.264,.34,emit=.17)
material('silverGray','球顶 · 银灰板','A3ADB5',.313,.772)
material('paleAg','球顶 · 浅银板','D1D6DA',.264,.768,emit=.089)
material('paleLight','球顶 · 珍珠银板','E4E3DB',.26,.569,emit=.271)
material('labPane','科教楼 · 实验室蓝窗','1F3D5B',.191,.422,noise=(.869,'294E6C'),coat=.183)
material('blueMetal','烤蓝铝条','3C5262',.28,.382)
material('localDark','球顶 · 拉丝暗银','74818C',.288,.676)
def science_front():
 c2=take('C2 ')
 for o in list(c2.objects):discard(o)
 # Keep the architrave, real curved glazing and the walkable passage, revise the dimensions.
 front=read('science').split(" zone(C+'/C2")[1].split(" zone(C+'/C3")[0]
 front="def entry_new():\n zone(C+'/C2"+front
 front=front[:front.index('   for k in [-1,1]:\n    box(k*5.389')]+front[front.index('  for x,wid in [(-61.808'):]
 front=front[:front.index(" for x,ss in")]
 front=front.replace('通廊入口 · 宽阶、金色柱与门联','科教楼 · 外廊宽阶、弧窗和门柱').replace("'oldpeach'","'whiteBig'").replace("'brass'","'bronzePost'").replace("'sign'","'bronzePost'").replace("'tile'","'whiteBig'").replace("'seas'","'blueRoom'").replace("2.35,SEA","2.35,('blueRoom','westBlue','blueRoom')").replace("'sead'","'westBlue'").replace('13.704','11.364').replace('13.719','11.379').replace('4.382','3.918').replace('[6.74]', '[5.599]').replace('6.13','5.112')
 front=front.replace('14.81','11.772').replace('14.672','11.716').replace('14.802','11.758').replace('10.48','7.437').replace('5.21,5.21','3.719,3.719').replace('*7.315','*5.827')
 exec(front+'\nentry_new()',globals())
 zone(C+'/'+c2.name+'/01   楼名、通窗和大屏')
 with part('科教楼 · 方形主屏、压框与支架'):
  with frame(-45.82,81.786,0,180):
   box(0,.482,12.39,7.711,1.343,4.967,'sash')
   box(0,-.222,12.465,7.593,.049,4.786,'blackScreen')
   plate(0,-.262,12.395,7.756,4.927,.061,.114,'steelGrey')
   for x in [-3.787,3.781]:
    for z in [12.421,16.972]:box(x,.293,z,.118,1.449,.23,'iron')
   for x in [-3.003,-.041,2.88]:
    box(x,-.416,12.342,.397,.361,.121,'darkalu')
    box(x,-.568,12.331,.353,.048,.068,'lamp')
 with part('科教楼 · 蓝色横窗和圆角端头'):
  with frame(-46.04,80.857,0,180):
   # Taller left wing is offset from this wall, as are the projecting end rooms to the right.
   for lo,hi in [(-27.561,-3.066),(3.066,18.988)]:
    box((lo+hi)*.5,.287,3.539,hi-lo,.617,20.107,'whiteBig')
   box(0,.26,7.164,6.162,.614,16.395,'whiteBig')
   for j in range(5):
    z=3.54+3.84*j
    if j==4:
     for x,w in [(-23.711,1.952),(-19.455,5.616),(-12.93,5.843),(-6.261,6.036)]:
      window(x,-.128,z+1.094,w,1.838,'greenLab'if w>3 else'mirror5','greenFrame'if w>3 else'sash',max(2,round(w/.671)),.371,.045,sill=False)
      if w>3:
       for s in [-1,1]:
        if x<-18 and s<0 or x>-7 and s>0:
         maskx=x+w*.5*s
         for b in [-1,1]:
          # corner cover is a quadrant outside the glazed corner
          r=.68;h=z+2.936 if b==1 else z+1.086
          arcpt=[(maskx-s*r+s*r*cos(t),h-b*r+b*r*sin(t))for t in seq(.0,pi/2,10)]
          extrudeXZ([(maskx+s*.044,h+b*.048)]+arcpt,-.236,.12,'whiteBig')
     for x in [-20.33,-11.294,-2.94]:louvered_ac(x,-.065,z+.129,1.11,.926)
     for x in [1.254,5.95,10.624,15.306]:window(x,-.111,z+.647,4.022,2.338,'westBlue','sash',5,.211,.047)
    else:
     for x,w in [(-20.51,3.098),(-16.771,3.788),(-12.18,4.249),(-7.039,5.029),(-1.935,4.548),(2.921,4.267),(7.962,4.865),(13.197,4.977)]:
      if (not j and abs(x)<4.301)or (j==1 and abs(x)<5.976):continue
      y=-.124;z0=z+.891
      if x<-19.996:
       edgeX=x-w/2
       rr=1.064
       for q in [-1,1]:
        y0=z0+1.069+q*1.064
        arcpt=[(edgeX+rr-rr*cos(t),y0+q*(rr*sin(t)-rr))for t in seq(.0,pi/2,12)]
        extrudeXZ([(edgeX-.056,y0+q*.072)]+arcpt,-.229,.103,'whiteBig')
      color=pick(['westBlue','westSmalt','blueLab','westSmalt'])if j>0 and j<3 else'mirror5'if j==0 else'blueLab'
      window(x,y,z0,w,2.137,color,'blueMetal',max(2,round(w/.784)),.215,.055,sill=False)
      if j==0:iron_grille(x,-.231,z0,w,2.124)
      for s in [-1,1]:
       if j==0 or (x<-20. and s==-1):continue
       box(x+s*(w/2+.092),-.232,z0-.623,.117,.539,3.568,'whiteBig')
      if j>0 and (int(x*19)+j)%4==0:box(x+.163,-.166,z0+.044,.674,.034,1.589,'nightDoor')
    for x in [-23.477,-14.437,-4.397,4.988,10.631,15.91]:
     if j==4 or (j<2 and -5<x<6):continue
     box(x,-.17,z+.009,.266,.538,3.839,'whiteBig')
   box(-4.355,.019,23.501,46.948,.492,.328,'whiteBig')
   for xx in [-26.519,-23.911,14.147]:drainpipe(xx,-.086,3.524,20.088,.065,'silverTrim')
   for xx,s in [(-16.118,'书声琅琅'),(10.053,'朗朗乾坤')]:
    with part('科教楼 · '+s,.003)as tt:
     signrow(s,xx,-.512,15.069,2.708,1.076,'oldRedLetter','song',.119)
    tt.o['题字']=s
   # Sheltered side door
  with frame(-24.872,84.123,3.54,180):
   roundband(0,2.026,2.961,6.384,4.612,.468,1.253,'whiteBig')
   box(0,3.142,0,5.764,2.37,3.131,'whiteBig')
   archwin(0,1.88,.007,2.056,2.677,'mirror5','sash')
  with frame(-13.868,83.848,0,180):
   box(.347,.183,3.521,12.978,.604,19.436,'whiteBig')
   box(4.156,1.627,3.461,5.561,3.566,19.496,'whiteBig')
   box(.034,.851,22.867,13.571,2.599,.237,'whiteBig')
   for j in range(5):
    z=3.54+j*3.84
    for u,w,n in [(-5.518,.959,1),(-3.209,3.088,3),(-.763,.937,1)]:
     window(u,-.194,z+.963,w,2.159,'mirror5'if j else 'closedPane','sash',n,.154,.031)
    box(1.09,-.164,z+.178,.091,.119,3.631,'tile2')
   for j in [0,1]:
    for u in [-4.591,-1.31]:
     iron_grille(u,-.259,4.614+j*3.84,1.934,2.028)
  with frame(-13.868,83.848,0,180):
   with part('左翼 · 科教楼立字',.005)as word:
    txt('科教楼',1.912,-.317,17.269,.935,8.184,'inkStone','kai',.133,vert=True,space=.424,res=6)
   word.o['楼名']='科教楼'
  with frame(-68.341,84.133,0,180):
   box(0,1.928,3.513,15.294,3.899,19.379,'whiteBig')
   box(.041,1.879,22.79,15.436,4.059,.247,'whiteBig')
   for j in range(5):
    z=3.54+j*3.84
    for x,w in [(-5.227,2.267),(-1.578,4.416),(2.166,2.423),(5.621,1.563)]:
     window(x,-.167,z+.831,w,2.598,'labPane'if j>0 else'mirror5','sash',round(w/.728),.283,.061,sill=False)
     box(x,-.113,z+.698,w+.189,.208,.099,'marble')
     if j in [2,3,4]:louvered_ac(x+min(.717,w*.181),-.114,z-.222,1.018,.818)
   for x in [-6.946,.818,6.654]:drainpipe(x,-.126,3.541,19.166,.049,'dust')
   for x in [-5.581,4.586]:cyl(x,1.863,23.007,.039,1.445,'silverTrim',9)
 zone(C+'/'+take('C3 ').name+'/01   天线、碟形反射面与测站')
 with part('屋面 · 碟形反射面、接收头与机房窗带'):
  with frame(-60.437,79.191,0,180):
   box(.0,.121,22.751,13.531,.256,4.281,'whiteBig')
   for x in [-4.415,-.696,3.303]:window(x,-.06,23.465,2.61,2.697,'blueLab','sash',3,.145)
   box(.0,-.014,26.813,13.786,.394,.296,'whiteBig')
  for x,y,z,r in [(-73.01,79.941,23.11,1.292),(-68.773,78.367,23.19,1.154)]:
   with frame(x,y,z,38.291):
    cyl(0,0,.002,.733,.14,'concrete',18)
    cyl(0,0,.142,.081,1.098,'titanium',10)
    for q in [-1,1]:beam((0,q*.514,.143),(0,0,1.142),.051,.064,'steel')
    def loc(u,t):
     q=u*r
     return (cos(t)*q,sin(t)*q,1.223+.349*q*q-.273*q*sin(t))
    for j in range(6):
     for a in range(32):face([loc(j/6,a*tau/32),loc((j+1)/6,a*tau/32),loc((j+1)/6,(a+1)*tau/32),loc(j/6,(a+1)*tau/32)],'silverTrim')
    tubepts([loc(1,t)for t in seq(0,tau,45)],.019,'oldWhite',6)
    for a in range(3):rod(loc(1,a*tau/3),(0,.21,2.231),.014,'steelGrey',6)
    cyl(0,.21,2.219,.069,.223,'darkalu',9)
  for x,y,h in [(-62.197,77.978,3.291),(-65.706,76.155,3.161),(-64.982,73.452,3.993)]:
   cyl(x,y,26.824,.067,h,'silverTrim',9,.03)
   for i in range(3):rod((x+1.097*cos(i*tau/3),y+1.212*sin(i*tau/3),26.831),(x,y,26.808+h*.643),.009,'steel',6)
   cyl(x,y,26.824+h-.169,.044,.066,'red',8)
 # Revise only the hemispherical cap, preserve the original observation room.
 dome=db.objects['天文圆顶 · 三角形银色蒙皮、环带与角柱']
 strip_mesh(dome,lambda x,y,z:z>29.803 and hypot(x+60.326,y-71.228)<3.777)
 with part('天文台 · 独立银色三角分板与不锈钢压边'):
  with frame(-60.326,71.228,26.714):
   pts,faces=icoForms(3);vs=[Vector((a*3.662,b*3.662,3.466+c*3.662))for a,b,c in pts];ed=set()
   for f in faces:
    if max(vs[j].z for j in f)<3.014:continue
    p,q,r=[vs[j]for j in f];mid=(p+q+r)/3
    color=pick(['silverGray','radome','localDark','paleAg'])if mid.z<4.104 else pick(['paleLight','paleAg','radome','paleLight'])
    center=mid+(mid-Vector((0,0,3.466))).normalized()*.059
    for a,b in zip(f,f[1:]+f[:1]):
     face([tuple(vs[a]),tuple(vs[b]),tuple(center)],color)
     if (b,a) in ed:continue
     ed.add((a,b));rod(vs[a],vs[b],.024,'silverGray',8)
   ring(0,0,2.994,3.654,.128,'silverGray',n=60,h=.143)
science_front()
if (U/'plaza.py').exists():rev('plaza')
