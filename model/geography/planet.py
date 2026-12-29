# SPDX-License-Identifier: GPL-3.0-or-later
# A free-spinning, self-contained globe. No imagery is wrapped around the ball.
# Natural Earth's outline is triangulated only over physical dry land.
px=1.164;py=3.252;pz=1.518;radius=.2616
axis_tilt=radians(23.44)
def globe_pos(lon,lat,scale=1.):
 r=radius*scale;a=radians(lon);b=radians(lat)
 return (r*sin(a)*cos(b),-r*cos(a)*cos(b),r*sin(b))
def make_shell():
 orb(.0,0,0,radius,radius,radius,'landOcean',5)
 landpts=[globe_pos(lon,lat,1.0037)for lon,lat in terrain['land']]
 triangles=terrain['faces'].tolist()
 # Reject polar degeneracies and use the outward winding on the sphere.
 xyz=np.array(landpts)[np.array(triangles)]
 normal=np.cross(xyz[:,1]-xyz[:,0],xyz[:,2]-xyz[:,0])
 dot=(normal*xyz[:,0]).sum(1)
 tri=[tuple(t) if s>0 else tuple(t[::-1])for t,s in zip(triangles,dot)if abs(s)>1.e-14]
 geom(landpts,tri,'landMass',True)
 for lat in range(-75,76,15):
  points=[globe_pos(lon,lat,1.0052)for lon in np.linspace(-180,180,145)[:-1]]
  tubepts(points,.000996 if lat==0 else .000448,'ceramic' if lat==0 else'gridSea',5,True)
 for lat in (-23.44,23.44,-66.56,66.56):
  tubepts([globe_pos(x,lat,1.0055) for x in range(-180,180,3)],.000693,'geoEnamel',5,True)
 for lon in range(-180,180,15):
  tubepts([globe_pos(lon,lat,1.0054) for lat in np.linspace(-89.5,89.5,85)],.00084 if lon==0 else .000464,'ceramic'if lon==0 else'gridSea',5)
 for lon,lat in [(109.987,27.555)]:
  a,b=globe_pos(lon,lat,1.004),globe_pos(lon,lat,1.046)
  rod(a,b,.0022,'locRed',10)
  orb(*b,.00528,.00528,.00528,'locRed',3)
 for lat in (-1,1):
  cyl(0,0,radius*lat-.006,.014,.012,'goldPin',16)
geo_zone('06  地球仪 · 经纬线与旋转地轴')
with asset('ball210','210 · 立体海陆轮廓与经纬网'):make_shell()
with room():
 # Stand and dial. Place the north pole and axle along the same fixed vector.
 with part('210 · 铜质子午环、地轴及刻度'):
  with frame(px,py,pz):
   a=sin(axis_tilt);c=cos(axis_tilt)
   pole=(a*.31,0,c*.31)
   rod(tuple(-v for v in pole),pole,.0061,'goldPin',14)
   for r in (-1.,1.):
    rod((r*a*.267,0,r*c*.267),(r*a*.316,0,r*c*.316),.011,'landEarth',17)
    rod((r*a*.301,0,r*c*.301),(r*a*.313,0,r*c*.313),.018,'goldPin',21)
   n=192
   def point(q,r,y):return (sin(q)*r,y,cos(q)*r)
   profile=[(.286,-.007),(.304,-.007),(.304,.006),(.286,.006)]
   vs=[];faces=[]
   for i in range(n):
    vs.extend([point(i*tau/n,r,y)for r,y in profile])
    for j in range(4):
     m=i*4;s=((i+1)%n)*4
     faces.append((m+j,s+j,s+(j+1)%4,m+(j+1)%4))
   geom(vs,faces,'landEarth')
   for i in range(180):
    t=i*tau/180
    r=.290 if i%5==0 else.295
    rod(point(t,r,-.0078),point(t,.302,-.0078),.00128 if i%5==0 else .000676,'ceramic',6)
   for r in [.285,.305]:hoopXZ(0,0,0,r,.00203,'goldPin',93)
   # Turned stand, on a short flared neck.
   for z,w,w2,h,m in [(-.462,.169,.172,.014,'geoDark'),(-.448,.177,.171,.009,'goldPin'),(-.439,.171,.134,.022,'landEarth'),(-.417,.134,.104,.014,'goldPin'),(-.403,.102,.059,.011,'geoDark'),(-.392,.056,.024,.043,'goldPin'),(-.349,.023,.043,.031,'landEarth'),(-.318,.048,.055,.013,'goldPin')]:
    cyl(0,0,z,w,h,m,44,w2)
   cyl(0,0,-.306,.026,.023,'landEarth',22)
   cyl(0,0,-.301,.037,.017,'goldPin',22)
 globe=role(inst('ball210',px,py,pz,name='210 · 地球仪 · 转动球面'),'地球仪')
 globe.rotation_mode='QUATERNION'
 # Rz(180°) Ry(23.44°) Rz(-longitude). Rotate with a constant pole,
 # never precessing around the vertical or leaving the support ring.
 angle='((110 if frame==93 and p>=0.5 else (-70 if frame==94 and p>=0.5 else a))*0.00872664626)'
 co=cos(axis_tilt/2.);si=sin(axis_tilt/2.)
 for i,(v,fun) in enumerate([(co,'sin'),(-si,'cos'),(-si,'sin'),(co,'cos')]):
  native(globe,'rotation_quaternion',f'{v:.11f}*{fun}({angle})',i,p='presets',a='east')
 globe['海陆轮廓']='Natural Earth 1:110m physical land，三角面切片，国界省略。'
 globe['图示位置']='红点标注怀化城区附近。绕倾斜的地轴旋转，地理课示意。'
# A compact raised lectern with slide shelf, keys and cable panel.
with room():
 with frame(.897,3.23,.142):
  with part('210 · 实物演示台与地球仪底座',.0024):
   box(0,0,0,1.386,.751,.058,'darkwood')
   box(0,0,.056,1.33,.696,.757,'wood2')
   box(0,-.362,.109,1.206,.033,.636,'honey')
   for k in range(21):box((k-10)*.052,-.381,.145,.007,.006,.57,'wood2')
   box(0,0,.797,1.419,.785,.094,'honey')
   box(0,0,.889,1.471,.812,.026,'wood2')
   slab(rounded(.0,0,1.468,.81,.035),.914,.0018,'cream')
   box(-.006,-.395,.792,1.301,.017,.022,'goldPin')
   box(0,-.39,.299,.997,.025,.255,'geoEnamel')
   txt('地球的运动',0,-.408,.446,.654,.085,'ceramic','song',.006,res=3)
   ink('经线   纬线   地轴',0,-.409,.355,.522,.039,'ceramic')
   for side in [-1,1]:
    for dh in [.329,.524]:rod((side*.465,-.406,dh),(side*.465,-.394,dh),.008,'goldPin',8)
   cyl(.274,.016,.913,.196,.0012,'honey',48)
  with part('210 · 指示棒、图例、图钉与笔筒'):
   x=-.446;y=.127
   cyl(x,y,.915,.062,.126,'geoEnamel',34)
   rimflat(x,y,1.04,.062,.0027,'goldPin')
   cyl(x,y,1.042,.056,.001,'geoDark',24)
   for i in range(9):
    t=i*tau/9
    a=x+.053*cos(t);b=y+.053*sin(t);u=rnd(1.095,1.157)
    rod((x+.028*cos(t),y+.028*sin(t),1.02),(a,b,u),.0059,pick(['red','navy','iron','cream','yellow']),10)
    rod((a,b,u),(a,b,u+.011),.0055,'wood',9,.0001)
   for c in range(4):
    dy=.152*c-.255
    cyl(-.542,dy,.917,.011,.004,'goldPin',13)
   box(.245,-.242,.917,.411,.102,.008,'geoEnamel')
   label_flat('地轴倾角约 23.44°',.245,-.233,.926,.318,.027,'ceramic')
   label_flat('相对于公转轨道面的垂线',.245,-.27,.926,.295,.015,'geoMint')
   rod((-.627,-.343,.924),(.596,-.329,.924),.0057,'steel',11)
   rod((-.631,-.343,.925),(-.429,-.341,.926),.009,'darkalu',11)
   rod((.547,-.33,.925),(.608,-.33,.925),.008,'locRed',13)
   for j in range(3):volume(-.177,.092,.916+j*.023,.173,.235,.023,j*2-7,color=('bk11','bk3','bk8')[j])
   label_flat('地理',-.178,.135,.9858,.102,.04,'cream','song',-3)
   label_flat('教学参考',-.179,.042,.986,.083,.017,'ceramic','bold',-3)
log('GLOBE',len(globe.data.vertices),len(globe.data.polygons))
