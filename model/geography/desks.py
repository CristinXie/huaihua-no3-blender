# SPDX-License-Identifier: GPL-3.0-or-later
"""A working exercise in the third row. Figures share the source grid."""
def handout(x,y,z,a,full):
 with frame(x,y,z,a):
  # Hem, paper colour variations, central gutter and index marks.
  box(0,0,0,.302,.221,.0041,'teal')
  for side in (-1,1):
   u=.0746*side
   box(u,0,.0041,.147,.218,.0037,'notebook')
   box(u,0,.0079,.146,.217,.00056,'paper')
   for i in range(13):
    quad(u,.027-.009*i,.0085,.127,.00036,'notegrid')
   quad(u,.073,.0086,.125,.002,'geoEnamel')
   quad(u-.052,.086,.0086,.021,.005,'geoClay')
   for v in (-.083,-.04,0,.04,.085):quad(side*.003,v,.00869,.0016,.005,'notegrid')
  quad(.0,.0,.006,.002,.216,'linen')
  if not full:return
  # Facing pages. A/B from the same hillshade and height row as the large aid.
  a=.124
  b=a*2./3
  x0=-.1365;y0=-.021
  zz=.008732
  quad(-.074,.019,zz,.129,.088,'notebook')
  h=H[::4,::4]
  ny,nx=h.shape
  v=[(x0+i*a/(nx-1),y0+j*b/(ny-1),zz+.00012)for j in range(ny)for i in range(nx)]
  q=[(i,i+1,i+nx+1,i+nx)for i in range(nx*ny-nx)if i%nx<nx-1]
  bands=(h[1:,1:]+h[:-1,1:]+h[1:,:-1]+h[:-1,:-1])*.25
  m=np.searchsorted([k for k,vv in elev_colors],bands.ravel())
  geom(v,q,['land%02d'%k for k in m])
  for j in range(19):quad(x0+(j+.35)*a/19,y0+b/2,zz+.00022,.0043,.00051,'locRed')
  for j,q in enumerate(['A','B']):label_flat(q,x0+.005+(a-.01)*j,y0+b/2+.006,zz+.00032,.0042,.0047,'geoDark','bold')
  for i in range(5):quad(x0+.006+i*.007,y0+.006,zz+.00023,.007,.0023,'paper'if i%2 else'geoDark')
  label_flat('怀化周边地形',-.062,.087,.00885,.083,.0102,'geoEnamel','song')
  label_flat('剖面练习',.086,.087,.00885,.071,.0101,'geoEnamel','song')
  label_flat('东西向  /  山间盆地',-.074,-.044,.00888,.107,.0068,'noteink','kai',1.9)
  label_flat('等高距   100 米',-.084,-.07,.00888,.087,.0073,'noteink','kai',-1.)
  label_flat('地势起伏',.063,-.035,.00888,.077,.009,'noteink','kai',2.1)
  label_flat('西  →  东',.061,-.056,.00889,.063,.009,'noteink','kai',-1.3)
  label_flat('先降后升',.069,-.081,.00888,.073,.0087,'noteink','kai',-2.2)
  quad(.075,.031,.00873,.126,.072,'notebook')
  for j in range(9):quad(.075,.003+.0074*j,.008813,.118,.0003,'notegrid')
  for i in range(13):quad(.016+.00975*i,.032,.00882,.00028,.061,'notegrid')
  points=[(.016+.118*k/192,.002+(v-200.)*.000151,.00902) for k,v in enumerate(H[64]) if k%2==0]
  for a0,b0 in zip(points,points[1:]):line(*a0[:2],*b0[:2],.00901,.000792,'noteink')
  line(.016,.062,.016,.002,.008911,.00051,'iron')
  line(.016,.002,.136,.002,.00891,.00061,'iron')
  for x0,k in [(.021,'A'),(.129,'B')]:label_flat(k,x0,-.009,.00892,.004,.006,'noteink','song')
def compass210(x,y,z):
 # Map compass, pivot, compass rose and safety latch.
 with frame(x,y,z,-16):
  slab(rounded(0,0,.079,.071,.013),.0,.012,'geoDark')
  cyl(0,0,.012,.031,.004,'goldPin',36)
  cyl(0,0,.016,.029,.002,'cream',36)
  rimflat(0,0,.018,.029,.00138,'landEarth')
  for i in range(32):
   a=i*tau/32
   r=.0234 if i%4==0 else .0253
   line(r*cos(a),r*sin(a),.0275*cos(a),.0275*sin(a),.01814,.000622 if i%4 else .0011,'navy')
  for theta,q in enumerate('东北西南'):
   label_flat(q,.0181*cos(theta*pi*.5),.0181*sin(theta*pi*.5),.01826,.0053,.0053,'geoDark')
  with frame(0,0,.0186,16):
   face([(-.003,0,0),(.003,0,0),(0,.025,0)],'locRed')
   face([(-.003,0,0),(0,-.025,0),(.003,0,0)],'geoEnamel')
  cyl(0,0,.0187,.00261,.0017,'goldPin',14)
  for dx in [-.006,.006]:box(dx,-.037,.004,.005,.008,.004,'goldPin')
  tubepts([(.0081*cos(t),-.04-.01*sin(t),.0061) for t in seq(0,pi,15)],.00129,'goldPin',6)
def make_packs():
 for j in range(15):
  with asset('geoPack'+str(j),'210 课桌 · 讲义与文具 %02d'%j):
   z=.7728
   if j==0:
    # The study view is aligned with the opened third-row workbook.
    handout(.017,-.016,z,-1.85,True)
    for k,topic in enumerate([0,2,6]):
     hardcover(-.218,.028,z+.022*k,.163,.223,.022,3.22-.87*k,topic,k==2)
    compass210(.228,.123,z)
    gelpen(.205,-.016,z,-5.1,'navy')
    ruler(-.037,-.177,z,-7)
    flask(.258,-.113,z,'teal',.183,0)
    continue
   if j%3!=2:handout(.060,-.034,z,rnd(-7,6.2),False)
   for k in range(1+j%4):
    x=-.179+rnd(-.012,.012)
    volume(x,.021,z+k*.018,.163,.219,.018,rnd(-9.,8.),color=pick(BOOK),pattern=False)
   if j%3==2:
    hardcover(.102,-.031,z,.178,.245,.021,rnd(-8.,6.),6,False)
    if j in [2,11]:pouch(.104,.154,z,rnd(-5,6),'reeds')
   elif j%4==1:gelpen(.114,-.009,z+.0086,67,'navy')
   elif j%3==0:pouch(.012,.149,z,rnd(-5,4),pick(['teal','navy','reeds']))
   if j%5!=0:flask(.253,.126,z,pick(['teal','cream','navy','azur','storm']),rnd(.162,.237),j%3)
   if j in (6,9,12):compass210(-.176,-.156,z)
   elif j%2:ruler(.001,-.18,z,rnd(-2,4.1))
 # Reuse original desk/chair meshes. Their positions are independent.
 for i in range(4):
  with asset('pupilbag'+str(i),'210 · 背包款式 %d'%i):
   satchel(0,0,0,['navy','deepred','greybag','geoEnamel'][i])
make_packs()
geo_zone('09  分体木色桌椅')
deskSrc=unique('203 课桌 01')
chairSrc=unique('203 座位 01')
def item(src,name,point,angle,k):
 o=role(place_mesh(src.data,name,local(point),direction()+radians(angle),(1,1,1),here,.0018,2),k)
 return o
with room():
 for j,y in enumerate(seq(-3.02,1.849,7)):
  for i,x in enumerate([-3.339,-2.663,-1.427,-.751,.537,1.213,2.343,3.019]):
   ident=j*8+i+1;focus=(ident==19)
   shift=0 if focus else rnd(-1.2,1.2)
   dx=x if focus else x+rnd(-.009,.009)
   dy=y if focus else y+rnd(-.012,.012)
   with frame(dx,dy,.0025,shift):
    desk=item(deskSrc,'210 课桌 %02d'%ident,(0,0,0),0,'课桌')
    chair210=item(chairSrc,'210 座位 %02d'%ident,(rnd(-.009,.009),rnd(-.337,-.318),0),rnd(-3.4,3.4),'座位')
    if ident not in [1,8,24,25,38,42,48,50]:
     idx=0 if focus else 1+(i*7+j*3+rnd(0,2.2))//1%14
     pack=inst('geoPack%d'%idx,0,0,0,name='210 地理讲义 · 第 %02d 席'%ident,col=key210+'/10  教材与文具')
     role(pack,'桌面')
    if ident in [3,6,11,14,18,23,25,31,35,38,50,51]:
     bag=inst('pupilbag'+str(ident%4),-.526 if i%2==0 else .535,-.101,.006,rnd(-17,23),name='210 课包 · %02d'%ident,col=key210+'/10  教材与文具');role(bag,'背包')
log('SEATS',56,'individual pairs')
