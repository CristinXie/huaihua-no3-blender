# SPDX-License-Identifier: GPL-3.0-or-later
def metalpane(x,y,z,w,h,m='Fmetal',glass='shopGlass',bar=.053):
 face([(x-w*.5,y,z),(x+w*.5,y,z),(x+w*.5,y,z+h),(x-w*.5,y,z+h)],glass)
 for k in (-1,1):
  box(x+k*.5*w,y,z-.5*bar,bar,.071,h+bar,m)
  box(x,y,z+(k+1)*h*.5-.5*bar,w,.071,bar,m)
def portals():
 # Height datum is the stone threshold. The midpoint of the main door is open to the path.
 for j in (-1,1):
  x=j*6.9715
  with frame(x,0,0):
   with part('知味堂 · '+('北门通道与开启的对开门'if j<0 else'南门器皿回收口与上亮窗'),.0038):
    for p in [-1,1]:
     box(p*2.389,.757,0,.066,.154,3.348,'Ftrim')
     box(p*2.395,1.655,0,.046,1.889,3.344,'Fcream')
     box(p*2.393,1.666,0,.062,1.884,.878,'Fmint')
     box(p*2.389,1.68,.873,.081,1.893,.047,'Fsea')
     box(p*2.392,1.68,0,.091,1.894,.094,'Ftrim')
    box(0,.737,2.438,4.833,.145,.124,'Ftrim')
    for k in range(4):
     metalpane((k-1.5)*1.194,.738,2.571,1.194,.752,'Fmetal',bar=.041)
    box(0,.74,3.321,4.821,.146,.069,'Ftrim')
    if j<0:
     for k in [-1,1]:
      metalpane(1.808*k,.732,.084,1.131,2.336)
      box(k*1.807,.703,1.023,1.126,.011,.057,'Fsea')
      box(k*1.81,.736,0,1.116,.081,.141,'Fmetal')
      box(k*1.202,.741,.01,.09,.123,2.432,'Ftrim')
      with frame(k*1.172,.727,.016,-k*78.):
       metalpane(-k*.572,0,.056,1.142,2.325,'Fmetal',bar=.062)
       box(-k*.571,0,.007,1.128,.083,.189,'Fmetal')
       box(-k*.572,0,1.009,1.089,.014,.041,'Fsea')
       for h in [-1,1]:
        cyl(-k*1.014,h*.116,.743,.0167,.688,'Fpolish',12)
        for z in (.797,1.386):
         rod((-k*1.014,h*.116,z),(-k*1.014,0,z),.0123,'Fmetal',10)
     box(0,.665,.001,2.278,.144,.012,'Fmetal')
    else:
     box(0,.57,.0,4.726,.678,.849,'Ftrim')
     for i in range(4):
      xx=(i-1.5)*1.159
      box(xx,.221,.068,1.149,.035,.732,'Fmetal')
      box(xx,.194,.689,.132,.024,.019,'Fink')
      metalpane(xx,.774,1.966,1.165,.408)
     box(0,.511,.826,4.799,.956,.063,'Fpolish')
     box(0,.974,.87,4.821,.042,.135,'Fmetal')
     for k in [-1,0,1]:box(k*2.321,.772,.883,.052,.091,1.121,'Fmetal')
     for k in [-1,1]:
      box(k*1.17,.747,2.249,.754,.026,.181,'Ftrim')
      ink('餐具回收',k*1.17,-.033+.747,2.339,.542,.111,'Fcream')
     for xx in (-1.635,-.724,.724,1.635):
      box(xx,.536,.89,.676,.431,.105,'Fink')
      box(xx,.536,.917,.719,.497,.068,'Fmetal')
      box(xx,.536,.98,.588,.404,.02,'Ftrim')
def gridwall(x,y,width,zheight,ang=0,trim=True):
 with frame(x,y,0.,ang):
  box(0,.055,0,width,.103,zheight,'Fcream')
  box(0,-.009,0,width,.027,1.038,'Fmint')
  box(0,-.028,0,width,.033,.096,'Ftrim')
  box(0,-.029,1.026,width,.021,.055,'Fsea')
  box(0,-.033,1.083,width,.014,.016,'Fmetal')
  if trim:
   for k in range(1,5):box(0,-.022,.08+k*.193,width,.004,.003,'Fback')
   for k in range(1,int(width/.365)+1):box(-.5*width+k*.365,-.022,.083,.003,.003,.952,'Fback')
def foyer():
 with part('前厅 · 侧墙、地砖与顶板'):
  for j in [-1,1]:
   box(j*11.461,5.49,-.086,4.454,5.861,3.501,'redHall')
   gridwall(9.218*j,5.429,5.858,3.383,-90*j)
   box(4.566*j,2.614,0,.081,.352,3.229,'Fcream')
   box(4.566*j,2.614,0,.098,.353,1.032,'Fmint')
   box(4.566*j,2.614,1.019,.111,.353,.058,'Fsea')
   box(4.566*j,2.614,0,.123,.354,.096,'Ftrim')
  # Original supports either side of the entrances determine these openings.
  for j in [-1,1]:
   box(6.969*j,1.93475,-.172,4.896,1.5215,.172,'Faisle')
   box(6.968*j,1.716,3.235,4.852,2.514,.27,'Fcream')
   box(6.969*j,.878,3.214,4.829,.279,.163,'Fcream')
   box(6.974*j,2.781,2.923,4.862,.276,.457,'Fcream')
  box(0,5.562,-.149,18.596,5.733,.149,'Faisle')
  box(0,5.557,3.257,18.718,5.733,.176,'Fcream')
  gridwall(0,2.779,9.143,3.394,180)
  gridwall(0,8.298,18.449,3.405)
  box(0,7.365,.001,10.472,1.814,.006,'Fslip')
  # Flush tread inserts, shadow joints and ceiling-edge recess.
  for y in [2.909,8.12]:box(0,y,.001,18.418,.075,.006,'Fback')
  for x in [-8.971,8.971]:box(x,5.521,.003,.078,5.252,.005,'Fback')
  for y in (2.96,8.047):
   box(0,y,3.104,18.492,.192,.231,'Fcream')
   box(0,y+(.114 if y<5 else -.114),3.208,18.499,.049,.084,'Ftrim')
  for k in range(31):
   box((k-15)*.602,5.54,3.249,.011,5.56,.017,'Fback')
  for k in range(9):
   box(0,3.112+.604*k,3.25,18.393,.009,.012,'Fback')
 with part('前厅 · 对称侧柱与防撞护角',.005):
  for j in [-1,1]:
   for y in [3.087,7.886]:
    x=4.515*j
    box(x,y,0,.343,.352,3.201,'Fcream')
    box(x,y,0,.361,.379,1.197,'Fmint')
    box(x,y,.002,.389,.393,.101,'Ftrim')
    box(x,y,1.172,.387,.391,.069,'Fsea')
    for i in (-1,1):box(x+.17*i,y-.195,.1,.025,.02,1.068,'Fmetal')
   box(4.514*j,5.457,3.087,.354,5.651,.222,'Fcream')
   box(4.519*j,5.457,3.062,.26,5.651,.033,'Fclear')
 with part('前厅 · 条形顶灯与回风篦',.004):
  for i,x in enumerate([-7.44,-3.047,0.,3.047,7.44]):
   for y in (3.718,5.529,7.338):
    box(x,y,3.186,1.151,.231,.076,'Fmetal')
    box(x,y,3.169,1.119,.196,.031,'Flamp')
   if i!=2:
    for y in (4.627,6.436):
     box(x+(-.218 if i<2 else .218),y,3.231,.512,.353,.036,'Fmetal')
     for k in range(10):
      box(x+(-.218 if i<2 else .218),y+(k-4.5)*.031,3.218,.454,.014,.022,'Fink')
  for j in [-1,1]:
   cyl(j*6.967,1.786,3.175,.139,.071,'Fmetal')
   cyl(j*6.967,1.786,3.166,.108,.043,'Flamp',24)
 for i,x in enumerate((-6.9,-2.32,2.32,6.9)):
  data=D.lights.new('前厅 · 散射面灯 '+str(i+1),'AREA')
  data.energy=128. if i in (0,3)else 146.
  data.color=(1.,.941,.83);data.shape='RECTANGLE';data.size=3.47;data.size_y=3.4
  ob=link(unlinked(data,data.name))
  ob.location=local((x,5.47,3.039));ob.rotation_euler.z=direction()
  data.cycles.max_bounces=3
