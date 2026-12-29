# SPDX-License-Identifier: GPL-3.0-or-later
# Small study and reading props. Printed marks are polygon contours. No bitmap
# textures, web assets or font files are required when opening the blend.
BOOK=[k for k in ['bk'+str(i)for i in range(13)]if k in MAT]
assert len(BOOK)>6
def volume(x,y,z,w=.177,d=.248,h=.023,a=0,color=None,pattern=True):
 m=color or pick(BOOK)
 with frame(x,y,z,a):
  box(.001,.0,.0017,w-.003,d-.007,h-.0034,'paper')
  for zz in [0,h-.0017]:box(0,0,zz,w,d,.0019,m)
  box(.002-w/2,0,0,.004,d,h,m)
  if pattern:
   for i in range(3):box(-w*.058,d*(.23-i*.061),h+.00015,w*(.674-.071*i),.005,.00045,'paper')
   box(w*.139,.012-d*.5,h+.00017,w*.54,.004,.00043,'paper')
def pages(x,y,z,a=0,w=.141,d=.202):
 with frame(x,y,z,a):
  for side in [-1,1]:
   box(side*w*.5,0,0,w-.001,d,.012,'paper')
   for i in range(13):
    n=.712 if i%7==0 else .834
    box(side*w*.5-w*.05*(i%7==0),d*(i*.062-.391),.0121,n*w,.00091,.00036,'win3')
   box(side*w*.5-.019,d*.369,.0122,.563*w,.003,.00044,'navy')
  rod((-.002,-d/2,.006),(-.002,d/2,.006),.005,'linen',5)
  rod((w*.555,-.089,.016),(w*.784,.054,.016),.0036,'deepred',8)
  rod((w*.555,-.089,.016),(w*.545,-.097,.016),.0034,'honey',7,.0003)
def thermos(x,y,z,mat='teal',h=.205):
 cyl(x,y,z,.034,h-.033,mat,16,.032);cyl(x,y,z+h-.033,.032,.015,'chrome',16)
 cyl(x,y,z+h-.017,.033,.022,mat,16)
 cyl(x,y,z+.011,.0345,.004,'steel',16)
def spine_row(w,z,detail=True,teal=False):
 a=-w*.5+.032;end=w*.5-.016
 while end-a>.027:
  wid=min(end-a,rnd(.019,.045))
  h=rnd(.17,.256)
  if teal:h*=1.112
  yy=rnd(-.052,-.025)
  m=pick(BOOK+(['teal','navy','deepred']if teal else []))
  box(a+wid*.5,yy,z,wid-.0008,.156,h,m)
  if detail:
   box(a+wid*.5,yy-.079,z+.027,wid*.777,.003,.023,'paper')
   if wid>.023:
    box(a+wid*.5,yy-.079,z+h-.025,wid*.8,.002,.003,'paper')
    for j in range(4):box(a+wid*.5,yy-.079,z+h-.043-.012*j,wid*.424,.002,.006,'paper')
   box(a+wid*.5,yy,z+h,wid-.0049,.143,.00093,'paper')
  a+=wid+.001
def low_shelf(x,y,z,w,rows=2,angle=0,detail=True,wood='honey'):
 with frame(x,y,z,angle):
  top=rows*.308+.082
  box(0,.141,.036,w-.025,.024,top-.051,'darkwood')
  box(0,0,.012,w-.071,.268,.056,'wood2')
  for a in (-1,1):box(a*(w/2-.011),0,.039,.022,.338,top-.036,wood)
  divs=max(1,round(w/.66));length=(w-.045)/divs
  for i in range(1,divs):box((i-divs/2)*length,0,.057,.021,.326,top-.06,wood)
  for row in range(rows):
   base=.064+row*.308
   box(0,0,base-.017,w-.034,.336,.024,wood)
   for i in range(divs):
    with frame((i-(divs-1)/2)*length,0):
     if i%4==row+1:
      box(0,0,base+.008,length-.066,.284,.243,'linen')
      box(0,-.146,base+.092,.13,.003,.038,'brass')
      box(0,-.148,base+.099,.112,.003,.026,'paper')
      box(0,-.145,base+.185,.102,.005,.021,'darkwood')
     else:spine_row(length-.047,base+.008,detail,i%2==1)
  box(0,0,top-.024,w+.019,.363,.034,wood)
  box(0,-.181,top-.022,w-.016,.003,.003,'brass')
def chair(x,y,z,a=0,paint='honey',legs='darkalu',soft=False):
 with frame(x,y,z,a):
  for u in (-1,1):
   for v in (-1,1):
    rod((u*.194,v*.184,.017),(u*.171,v*.141,.427),.017,legs,10,.019)
    cyl(u*.194,v*.184,0,.019,.028,'rubber' if 'rubber' in MAT else 'darkalu',10)
   rod((u*.171,-.144,.41),(u*.171,-.232,.844),.016,legs,10)
   rod((u*.188,-.175,.162),(u*.188,.167,.162),.011,legs,9)
  rod((-.176,.132,.305),(.176,.132,.305),.012,legs,8)
  slab(rounded(0,.003,.464,.419,.057,4),.418,.031,paint)
  if soft:slab(rounded(0,.003,.452,.414,.062,4),.449,.021,'navy')
  for i in range(2):
   box(0,-.19-i*.022,.611+i*.118,.44,.042,.099,paint)
   for xx in (-.171,.171):rod((xx,-.17-i*.022,.657+i*.118),(xx,-.163-i*.022,.657+i*.118),.0071,'brass',9)
def laptop(x,y,z,tilt=0):
 with frame(x,y,z,tilt):
  slab(rounded(0,0,.333,.227,.008,3),0,.011,'steel')
  box(0,-.05,.011,.097,.053,.001,'slate')
  for yy in range(5):
   for xx in range(14):box((xx-6.5)*.022,.008+yy*.018,.011,.019,.015,.002,'darkalu')
  def leaf(xc,y0,z0,w,h,c):
   face([(xc-w/2,y0,z0),(xc+w/2,y0,z0),(xc+w/2,y0+.23*h,z0+h),(xc-w/2,y0+.23*h,z0+h)],c)
  leaf(0,.113,.008,.332,.213,'darkalu')
  leaf(0,.112,.016,.314,.196,'steel')
  leaf(0,.113,.027,.197,.172,'paper')
  for side in [-1,1]:
   beam((side*.16,.11,.009),(side*.16,.159,.219),.012,.008,'darkalu')
  beam((-.163,.158,.216),(.163,.158,.216),.012,.008,'darkalu')
  leaf(0,.146,.182,.093,.005,'teal')
  for u in range(13):
   b=.044+u*.01
   leaf(-.007,.104+(b-.008)*.23,b,.138 if u%4 else .113,.0019,'win2')
def computer_set(x,y,z,angle,id):
 with frame(x,y,z,angle):
  laptop(-.126,.033,0)
  pages(.245,-.026,.001,rnd(-6,8),.116,.206)
  for i in range(3):volume(-.493,rnd(-.029,.061),i*.023,a=rnd(-8,7))
  if id%2:thermos(.514,.104,0,pick(['slate','blueflat','deepred']))
  else:
   cyl(.497,.106,0,.052,.087,'paper',18)
   for j in range(9):rod((.497,.106,.038),(.497+.039*cos(j),.106+.039*sin(j),rnd(.128,.191)),.004,pick(BOOK),7)
