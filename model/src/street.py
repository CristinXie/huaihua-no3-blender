# SPDX-License-Identifier: GPL-3.0-or-later
# Street frontage, viaduct retaining walls and campus vehicles. No brands or plate numbers.
def car_asset(key,paint,style=0):
 with asset(key,'校园车辆 · '+['小轿车','两厢车','休旅车'][style],.016 if False else 0):
  h=[1.467,1.573,1.691][style]
  l=[4.564,4.138,4.727][style]
  width=1.814 if style!=2 else 1.92
  cabin=[3.034,3.196,3.473][style]
  def loop(x,y,z,w,d,r):
   return [(px,py,z)for px,py in rounded(x,y,w,d,r,5)]
  def rings3(loops,mats):
   n=len(loops[0]);fs=[];ms=[]
   for i in range(len(loops)-1):
    for j in range(n):
     a=i*n+j;b=i*n+(j+1)%n
     fs.append((a,b,b+n,a+n));ms.append(mats[i])
   fs.extend([tuple(range(n-1,-1,-1)),tuple(range((len(loops)-1)*n,len(loops)*n))])
   geom([p for loop in loops for p in loop],fs,ms+[mats[0],mats[-1]],True)
  rings3([loop(0,0,.196,width-.179,l-.246,.224),loop(0,0,.321,width,l-.024,.284),
          loop(0,.0,.648,width+.037,l,.326),loop(0,.007,.795,width-.021,l-.155,.371),
          loop(0,.05,.852,width-.073,l-.359,.363)],
         ['rubber',paint,paint,paint])
  a=.211 if style!=2 else .249
  dy=.352 if style==0 else .292
  top=cabin-(1.25 if style==0 else .873)
  rings3([loop(0,a,.842,width-.117,cabin,.233),loop(0,a,.918,width-.134,cabin-.039,.207),
          loop(0,a+dy*.96,h-.123,width-.396,top+.038,.199),loop(0,a+dy,h-.068,width-.406,top,.194),
          loop(0,a+dy,h,width-.511,top-.195,.225)],
          [paint,'win3',paint,paint])
  for s in [-1,1]:
   for t in [-1,1]:
    beam((s*(width/2-.178),a+t*(cabin/2-.083),.889),(s*(width/2-.284),a+dy+t*(top/2-.08),h-.089),.119,.089,paint)
    xx=s*(width/2-.099);yy=t*(l/2-.893)
    rod((xx-s*.121,yy,.327),(xx+s*.136,yy,.327),.327,'rubber',24)
    rod((xx+s*.132,yy,.327),(xx+s*.144,yy,.327),.223,'alum',24)
    rod((xx+s*.144,yy,.327),(xx+s*.147,yy,.327),.193,'steel',24)
    for u,v in wheel(5):
     beam((xx+s*.155,yy,.327),(xx+s*.155,yy+.218*u,.327+.218*v),.04,.027,'alum')
    rod((xx+s*.155,yy,.327),(xx+s*.161,yy,.327),.071,'chrome',12)
   for yq in [a+.051,a+top*.5+.062]:beam((s*(width/2-.072),yq,.913),(s*(width/2-.208),yq+.086,h-.104),.076,.061,paint)
   beam((s*(width/2-.061),a+.64,.862),(s*(width/2-.044),a-1.002,.862),.036,.031,'chrome')
   for yy in [-.125,.94]:box(s*(width/2+.015),yy,.71,.026,.188,.041,'chrome')
   orb(s*(width/2+.061),-.691,.914,.14,.091,.073,paint,2)
   orb(s*.548,-l/2+.048,.639,.276,.068,.107,'clearp',2)
   box(s*.559,l/2-.018,.565,.446,.074,.134,'red')
   box(s*.559,l/2+.017,.606,.226,.017,.05,'redlight')
  box(0,-l/2+.017,.359,.841,.07,.171,'iron')
  box(0,-l/2+.014,.592,.581,.051,.131,'iron')
  for zz in [.641,.584,.529]:box(0,-l/2-.021,zz,.553,.021,.016,'alum')
  for s in [-1,1]:box(0,s*(l/2+.024),.414,.419,.034,.131,'sky' if style!=1 else 'green')
def vehicle_group():
 zone(K+'/K3   道路车辆')
 for i,(c,s)in enumerate([('milk',0),('tileD',0),('bluegrey',1),('whitewall',2),('deepred',1),('navy',2),('steel',0)]):
  car_asset('car'+str(i),c,s)
 for x,y,z,a,c in CARS:
  inst('car'+str(RNG.randrange(7)if c==None else int(c)),x,y,z,a)
def frontage():
 zone(K+'/K1   迎丰中路')
 with part('迎丰中路 · 路面、人行道和路缘'):
  # A strip of street follows the slight curve at the south edge.
  def roadpoint(x,d,z):return (x,bend(x)+d,z)
  def band(x0,x1,d0,d1,z,mat,h=.0):
   ps=[(x0,bend(x0)+d0),(x0,bend(x0)+d1),(x1,bend(x1)+d1),(x1,bend(x1)+d0)]
   slab(ps,z-h,h,mat)
  xlist=seq(-153.7,177.786,119)
  for i,(a,b)in enumerate(zip(xlist,xlist[1:])):
   x=(a+b)*.5
   band(a,b,-28.642,-6.167,GZ-.128,'tarmac',.336)
   if not (-104.92<x<-88.96):
    band(a,b,-6.852,-.122,GZ-.012,'walk',.271)
    band(a,b,-6.978,-6.721,GZ+.006,'granite',.182)
    if x<-110 or x>-85.43:band(a,b,-4.227,-3.872,GZ-.003,'cream')
    for z in [-5.66,-2.783,-1.616]:band(a,b,z,z+.03,GZ-.007,'granite')
    for u in [a,(a+b)/2]:
     line(u,bend(u)-6.813,u,bend(u)-.118,GZ-.004,.022,'granite')
   else:
    band(a,b,-6.852,-.122,GZ-.014,'tarmac',.29)
    band(a,b,-6.978,-6.763,GZ-.076,'granite',.156)
   for yy in [-8.231,-27.91]:band(a,b,yy,yy+.122,GZ-.119,'stripe')
   for yy in [-17.67,-17.93]:band(a,b,yy,yy+.121,GZ-.119,'yellowline')
   if i%2==0:
    for y in [-11.313,-14.573,-21.336,-24.613]:
     band(a,b,y,y+.149,GZ-.116,'stripe')
   band(a,b,-34.228,-28.685,GZ-.028,'walk',.277)
   band(a,b,-28.922,-28.497,GZ+.016,'steps',.196)
  for x in [-117.36,6.416,94.023]:
   a=degrees(atan2(bend(x+2)-bend(x-2),4))
   with frame(x,bend(x)-17.677,GZ-.112,a):
    for y in seq(-9.331,9.671,22):
     quad(0,y,0,4.491,.42,'stripe')
    for s in [-1,1]:
     quad(s*3.678,s*4.751,0,.269,9.012,'stripe')
  for x in [-133.511,-73.87,-54.763,-3.039,47.771,81.761,108.966,153.147]:
   for y in [-12.937,-22.918]:
    with frame(x,y+bend(x),GZ-.112,degrees(atan2(bend(x+2)-bend(x-2),4))+(90 if y<-15 else -90)):
     quad(0,-.822,0,.274,3.17,'stripe')
     slab([(-.617,.269),(0,2.173),(.617,.269)],.001,0.,'stripe')
  for x in seq(-148.17,168.342,28):
   y=bend(x)
   if abs(x+96.6)<11:continue
   planted(x,y-5.594,GZ-.023,1.733,1.721,'moss','granite',.075)
   tree(x,y-5.599,GZ+.032,rnd(6.81,10.311),'plane',.917,'迎丰中路西' if x<-61 else'迎丰中路')
  for x in seq(-143.81,142.14,12):
   if abs(x+96.6)<8:continue
   with frame(x,bend(x)-6.112,GZ-.011,-90):lamp_post(0,0,0,6.985)
  for x in seq(-143.922,161.03,33):
   y=bend(x)-30.477
   if abs(x+96.11)<12.11:continue
   planted(x,y,GZ-.039,2.004,1.759,'lawn','granite',.112)
   tree(x,y,GZ+.041,rnd(7.574,11.606),pick(['camphor','plane','plane']),.907,'迎丰中路')
  for x,y in [(-133.31,-9.821),(-68.66,-13.061),(-25.57,-16.188),(36.13,-9.962),(41.24,-9.964),(74.612,-13.026),(142.513,-16.211),(-111.54,-19.618),(-91.93,-22.878),(12.25,-19.646),(60.807,-25.935),(106.258,-19.527),(134.318,-22.835),(163.487,-19.863)]:
   car(x,bend(x)+y,GZ-.119,degrees(atan2(bend(x+1)-bend(x-1),2))+(90 if y<-17 else -90))
  for x in [-8.329,2.514]:
   with frame(x,bend(x)-4.997,GZ):
    box(0,1.193,.233,6.938,.12,2.293,'gg')
    for xx in [-3.195,-.619,1.921,3.402]:
     box(xx,1.241,.002,.129,.174,2.864,'darkalu')
    box(0,.701,2.649,7.234,2.48,.208,'navy')
    box(0,-.563,2.566,7.369,.117,.431,'sky')
    txt('怀化三中',0,-.648,2.806,1.671,.269,'chalk','bold',.026)
    for xx in [-1.936,.62]:
     poster(xx,1.014,1.462,2.201,1.841,'paper','teal','公交线路','darkalu',10)
    for xx in [-2.,1.661]:
     box(xx,.38,.433,2.219,.459,.111,'frost')
     for sx in [-.77,.77]:box(xx+sx,.38,0,.126,.371,.455,'steel')
frontage()
