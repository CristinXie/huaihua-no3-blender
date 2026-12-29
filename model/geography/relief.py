# SPDX-License-Identifier: GPL-3.0-or-later
# A physically sectioned 24 x 16 kilometre terrain teaching aid. The projection
# uses true east/north metres on a local tangent plane. The map is oriented for
# reading from the student side, independently of the room's actual compass.
with np.load(GEO/'data/terrain.npz')as data:
  terrain={k:data[k]for k in data.files}
H=terrain['elev'].astype(float)
XE=terrain['easting'].astype(float)
YN=terrain['northing'].astype(float)
T=20000.;base_z=200.
assert H.shape==(129,193)and H.min()>base_z and H.max()<1200.
elev_colors=[(220,'82B2A1'),(231,'97B9A0'),(246,'A6C298'),(266,'B1C595'),(290,'BFC992'),(320,'C9C991'),(350,'D1CC96'),(389,'DEC999'),(443,'DDC08A'),(499,'D7AB7C'),(565,'CEA375'),(636,'C28C66'),(716,'AE775C'),(793,'A4694E'),(858,'9B5C47'),(930,'935545'),(973,'854E45'),(1020,'80443B')]
for i,(th,col) in enumerate(elev_colors):pigment('land%02d'%i,'地形分层设色 · %d 米'%th,col,.78)
for args in [('geoEnamel','教学台 · 琺琅绿','155855',.34,.15),('geoDark','岩石标本 · 深蓝','122D3B',.43,.08),('contour','地形图 · 等高线','715537',.66),('ceramic','标牌 · 象牙白','FFF4D7',.43),('locRed','图钉 · 朱红','C23B24',.4,.19),('goldPin','徽标 · 砂金','CE9736',.34,.66),('landOcean','海面 · 湖蓝','26789A',.289,.116),('landMass','陆地 · 金杏','F3BB65',.57,.11),('gridSea','经纬线 · 青白','AED4D4',.51),('landEarth','地轴 · 黄铜','B97739',.31,.67),('geoMint','讲义 · 薄荷绿','96C3AB',.74),('geoClay','图表 · 砂红','B8583D',.5)]:
 pigment(*args)
def elevmat(z):
 return 'land%02d'%min(np.searchsorted([k for k,_ in elev_colors],z),len(elev_colors)-1)
def label_flat(s,x,y,z,w,h,m='geoDark',font='bold',angle=0):
 ink(s,x,y,z,w,h,m,font,angle,True)
def rimflat(x,y,z,r,t,m,n=32):
 tubepts([(x+r*cos(i*tau/n),y+r*sin(i*tau/n),z)for i in range(n)],t,m,6,True)
def map_rose(x,y,z,scale=1.,letter=True):
 with frame(x,y,z):
  r=scale
  slab([(0,.041*r),(0,-.011*r),(-.014*r,-.023*r)],0,.001,'geoDark')
  slab([(0,.041*r),(.014*r,-.023*r),(0,-.011*r)],.0002,.001,'locRed')
  rimflat(0,0,0,.029*r,.00079*r,'geoDark',22)
  if letter:label_flat('北',0,-.046*r,.00061,.017*r,.017*r)
# A shaped solid rather than a texture plane. Scale around z=200m, the datum
# of the model. Its contours, centre mark and profile move in lockstep.
tx=-.808;ty=3.294;tz=1.101
elevexpr='(1.0 if p>0.5 and frame==91 else (5.45 if p>0.5 and frame==92 else k))'
def mount(o,label,contours=False):
 role(o,label);pivot(o,loc(tx,ty,tz))
 native(o,'scale',elevexpr,2,p='presets',k='factor')
 if contours:
  for prop in ('hide_viewport','hide_render'):native(o,prop,'c<0.5',c='contour')
 return o
def model_surface():
 X0,Y0=np.meshgrid(XE/T,YN/T);Z0=(H-base_z)/T
 coords=np.column_stack([X0.ravel(),Y0.ravel(),Z0.ravel()])
 n=len(XE);m=len(YN)
 faces=[];materials=[];heights=[]
 # Choose the shorter height diagonal on each cell.
 for j in range(m-1):
  for i in range(n-1):
   k=j*n+i;q=k+n
   pair=((k,k+1,q+1),(k,q+1,q))if abs(H[j,i]-H[j+1,i+1])<=abs(H[j,i+1]-H[j+1,i])else((k,k+1,q),(k+1,q+1,q))
   for f in pair:faces.append(f);heights.append(sum(coords[t,2]for t in f)/3)
 colors=np.searchsorted(np.array([k for k,_ in elev_colors]),np.array(heights)*T+base_z)
 materials=['land%02d'%i for i in colors]
 geom(coords.tolist(),faces,materials,True)
 ring=[i for i in range(n-1)]+[j*n+n-1 for j in range(m-1)]+[(m-1)*n+i for i in reversed(range(1,n))]+[j*n for j in reversed(range(1,m))]
 rim=coords[ring]
 rimz=rim.copy();rimz[:,2]=-.00012
 k=len(ring)
 # The riser is deliberately a different substrate to make the clipped
 # surface and the physical rim legible in profile.
 geom(np.concatenate([rim,rimz]).tolist(),[(i,k+i,k+(i+1)%k,(i+1)%k) for i in range(k)],'goldPin')
def map_contours():
 paths=terrain['xy'];offsets=terrain['offsets']
 for j,level in enumerate(terrain['levels']):
  path=paths[offsets[j]:offsets[j+1]]
  if len(path)<3:continue
  xy=path/T
  # The thin raised lines follow the physical surface, rather than a decal.
  z=(level-base_z)/T+.00054
  pts=[(u,v,z) for u,v in xy]
  tubepts(pts,.000397 if level%200 else .000526,'contour',5)
 for i in range(0,len(XE)-2,4):
  pts=[(XE[t]/T,0,(H[64,t]-base_z)/T+.00034)for t in range(i,i+3)]
  tubepts(pts,.00053,'locRed',5)
def scale_bar(x,y,z):
 for j in range(6):
  box(x+.025+.05*j,y,z,.05,.011,.0014,'geoDark'if not j%2 else'ceramic')
  for sign in (-1,1):box(x+.025+.05*j,y+.0057*sign,z,.05,.00088,.0016,'geoDark')
 for j in range(7):box(x+.05*j,y,z,.00083,.012,.0019,'geoDark')
 for j in (0,2,4,6):label_flat(str(j),x+.05*j,y-.021,z+.0006,.01,.014)
 label_flat('千米',x+.343,y,z+.0006,.045,.018)
geo_zone('05  怀化地形 · 高差可调沙盘')
with room():
 with part('210 · 讲台木地板与护角',.0026):
  box(0,3.487,.007,5.60,1.703,.117,'wood2')
  for i in range(15):
   box((i-7)*.37,3.482,.124,.3683,1.68,.018,'wood'if i%4 else'honey')
  box(0,2.652,.116,5.578,.033,.027,'brass')
  box(.0,2.631,.019,5.579,.016,.062,'darkwood')
  for q in [-1,1]:box(q*2.789,3.486,.12,.029,1.71,.024,'darkwood')
 with frame(tx,ty,tz):
  with part('210 · 怀化周边地形模型 · 木台、边尺与定位点',.0015):
   for x in (-.631,.631):
    for y in (-.468,.468):
     box(x,y,-.951,.074,.073,.852,'wood2')
     box(x,y,-.956,.077,.077,.082,'brass')
   for r in (-1,1):
    box(r*.626,0,-.826,.049,.924,.719,'honey')
    box(r*.647,0,-.865,.011,.928,.029,'wood2')
   box(0,.0,-.933,1.376,1.017,.091,'wood2')
   box(0,-.455,-.853,1.234,.033,.776,'geoEnamel')
   box(0,-.477,-.782,1.134,.013,.626,'geoDark')
   box(0,-.493,-.689,1.062,.015,.444,'geoEnamel')
   box(0,-.508,-.601,1.009,.011,.297,'ceramic')
   box(0,-.517,-.582,.981,.01,.262,'geoEnamel')
   txt('怀化周边地形',0,-.527,-.412,.759,.108,'ceramic','song',.003,res=2)
   ink('地理   /   等高线与剖面',0,-.531,-.527,.601,.046,'gold')
   box(0,0,-.112,1.473,1.106,.071,'honey')
   box(0,0,-.041,1.469,1.103,.036,'wood2')
   box(0,0,-.005,1.412,1.043,.004,'ceramic')
   for r in (-1,1):
    box(r*.719,.0,-.035,.038,1.112,.045,'wood2')
    box(.0,r*.535,-.036,1.414,.036,.044,'wood2')
    box(r*.704,.0,.006,.0036,1.077,.007,'brass')
    box(.0,r*.518,.0054,1.38,.0032,.007,'brass')
    box(0,r*.403,-.007,1.216,.006,.009,'goldPin')
    box(r*.603,0,-.006,.006,.8,.008,'goldPin')
  with part('210 · 盆地与丘陵 · 分层设色立体沙盘')as relief:model_surface()
  relief=mount(relief.o,'地貌');relief['平面范围']='24 × 16 千米，约以怀化城区为中心。'
  relief['数据说明']='Mapzen Terrain Tiles · Skadi。横向 125 米取样，垂直夸张围绕海拔 200 米的基准面。'
  with part('210 · 100 米等高线与东西剖面线')as curves:map_contours()
  contours=mount(curves.o,'等高线',True)
  with part('210 · 立体地形 · 面板注记与图例'):
   label_flat('怀 化 周 边 地 形',-.402,-.449,.0001,.361,.033,'geoDark','bold')
   label_flat('中心城区 · 山间盆地',-.41,-.481,.0001,.271,.019,'geoEnamel','song')
   scale_bar(-.133,-.452,.0002)
   label_flat('每厘米对应 200 米',.453,-.459,.0001,.272,.022,'geoDark')
   label_flat('等高距 100 米',.476,-.493,.0001,.187,.016,'contour')
   map_rose(-.651,.332,0,.99)
   for s in [-1,1]:
    label_flat(('A'if s<0 else'B'),.641*s,0,.0001,.017,.021,'locRed')
    label_flat('西' if s<0 else'东',.641*s,-.034,.0001,.021,.02,'geoDark')
    for j in range(17):box(.615*s,(j-8)*.05,-.0006,.015 if j%4==0 else .008,.0015,.0019,'geoDark')
    for j in range(25):box((j-12)*.05,.414*s,-.0006,.0015,.012 if j%4==0 else .007,.0019,'geoDark')
   label_flat('海拔分层',-.514,.466,.0001,.134,.023,'geoDark')
   for i,col in enumerate([0,3,5,7,9,10,12,14,16]):
    x=-.386+i*.108
    box(x,.474,-.0001,.106,.034,.0028,'land%02d'%col)
    label_flat(str(elev_colors[col][0]),x,.4395,.0008,.041,.014,'geoDark')
   label_flat('米',.564,.468,.0005,.019,.02)
   cyl(0,0,.0001,.0034,.066,'goldPin',16)
   orb(0,0,.069,.009,.009,.009,'locRed',3)
   cyl(.0,0,.067,.0023,.025,'brass',12)
   box(0,0,.083,.167,.009,.041,'locRed')
   ink('怀化城区',0,-.0056,.104,.125,.024,'ceramic')
   for x in [-.679,.679]:
    for y in [-.492,.499]:cyl(x,y,-.002,.006,.0037,'brass',10)
log('TERRAIN',len(relief.data.vertices),len(relief.data.polygons),'contour bands',len(terrain['levels']),H.min(),H.max())
