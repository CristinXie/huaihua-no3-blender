# SPDX-License-Identifier: GPL-3.0-or-later
"""The relief, projection, profile and handouts share the same elevation grid."""
geo_zone('07  地理课 · 板书与课件')
pigment('proPaper','投影幕 · 米白','F8F6EA',.76,.0,.317)
pigment('projDark','投影字 · 靛蓝','193D4A',.72,.0,.035)
pigment('blackSl','粉笔字 · 青灰','406361',.78)
def note(q,x,z,w,h,color='chalk',font='kai',y=4.274):
 ink(q,x,y,z,w,h,color,font)
def chart(q,x,z,w,h,color='projDark',font='bold',y=4.085):
 ink(q,x,y,z,w,h,color,font)
def grade_profile(x,y,z,width,height):
 # Cut along the same row as line AB on the map. West to east, in metres.
 row=H[H.shape[0]//2]
 assert row.min()>200 and row.max()<600.
 for h in range(200,601,100):
  q=z+(h-200)*height/400.
  box(x+width/2,y,q,width,.00072,.0016,'notegrid')
  chart(str(h),x-.041,q,.058,.021,'projDark','bold',y-.008)
 for i in range(0,25,6):
  px=x+i*width/24
  box(px,y,z,.00113,.00098,height,'notegrid')
  chart(str(i),px,z-.031,.018 if i<10 else .033,.02,'projDark','bold',y-.008)
 points=[(x+width*i/(len(row)-1),y-.004,z+(u-200.)*height/400.)for i,u in enumerate(row)]
 geom([(a,b+.001,c)for a,b,c in points]+[(a,b+.001,z)for a,b,c in points],[(i,i+len(row),i+1+len(row),i+1)for i in range(len(row)-1)],'geoMint')
 tubepts(points,.0034,'geoEnamel',6)
 rod((x,y-.004,z),(x+width,y-.004,z),.0018,'geoDark',6)
 rod((x,y-.004,z),(x,y-.004,z+height),.0018,'geoDark',6)
 chart('A',x+.006,z+.131,.029,.033,'locRed','bold',y-.012)
 chart('B',x+width-.007,z+height-.085,.029,.033,'locRed','bold',y-.012)
 chart('海拔 / 米',x+.019,z+height+.057,.137,.031,'projDark','bold',y-.008)
 chart('距离 / 千米',x+width-.054,z-.081,.184,.029,'projDark','bold',y-.008)
def map_2d(x,y,z,w,detail=True):
 # Full plan in the vertical XZ plane, positive north at the top.
 a=2 if detail else 4
 h=w*2/3
 elev=H[::a,::a];ny,nx=elev.shape
 coords=[(x+i*w/(nx-1),y,z+j*h/(ny-1))for j in range(ny)for i in range(nx)]
 quads=[(i,i+1,i+nx+1,i+nx)for i in range(nx*ny-nx)if i%nx<nx-1]
 bands=(elev[1:,1:]+elev[:-1,1:]+elev[1:,:-1]+elev[:-1,:-1])*.25
 cut=np.searchsorted([k for k,v in elev_colors],bands.ravel())
 geom(coords,quads,['land%02d'%k for k in cut])
 if detail:
  for i,lev in enumerate(terrain['levels']):
   off=terrain['offsets'];pts=terrain['xy'][off[i]:off[i+1]]
   points=[(x+w*(.5+u/24000),y-.0021,z+h*(.5+v/16000))for u,v in pts[::2]]
   if len(points)>3:tubepts(points,.00089 if lev%200 else .0012,'contour',4)
  for dx in (0,w):box(x+dx,y-.004,z,.003,.001,h,'geoEnamel')
  for dz in (0,h):box(x+.5*w,y-.004,z+dz,w,.001,.003,'geoEnamel')
 # The 24 km red transect is identical on both models.
 for j in range(32):box(x+(j+.38)*w/32,y-.005,z+h*.5,w*.022,.0008,.0034,'locRed')
 if detail:
  for i,caption in [(0,'A'),(1,'B')]:
   xx=x+.054+(w-.108)*i
   box(xx,y-.008,z+h/2+.014,.064,.002,.053,'ceramic')
   chart(caption,xx,z+h/2+.041,.032,.031,'locRed','bold',y-.0097)
  rod((x+w*.5,y-.005,z+h*.5),(x+w*.5,y-.011,z+h*.5),.009,'locRed',20)
  box(x+w/2,y-.011,z+h/2+.041,.259,.004,.059,'geoEnamel')
  chart('怀化城区',x+w/2,z+h/2+.071,.193,.035,'ceramic','bold',y-.014)
  x0=x+.072;z0=z+h-.141
  face([(x0,y-.009,z0+.079),(x0-.027,y-.009,z0-.026),(x0,y-.009,z0-.013)],'geoDark')
  face([(x0,y-.009,z0+.079),(x0,y-.009,z0-.013),(x0+.027,y-.009,z0-.026)],'locRed')
  chart('北',x0,z0-.061,.036,.036,'geoDark','bold',y-.009)
  for i in range(4):box(x+.046+(i+.5)*w/24,y-.009,z+.041,w/24,.004,.021,'ceramic'if i%2 else'geoDark')
  chart('4 千米',x+.046+w/6+.066,z+.052,.108,.028,'geoDark','bold',y-.013)
def project():
 # Movable blank roller and weighted bar. The projection illuminates only
 # when the roller reaches its lower stop. The screen fabric stays taut.
 top=2.604
 with part('210 · 电动图幕 · 传动箱及轨道',.0028):
  box(0,4.128,top+.003,2.773,.145,.134,'cream')
  box(0,4.101,top-.009,2.582,.074,.017,'iron')
  for s in [-1,1]:
   box(s*1.373,4.126,top,.041,.161,.143,'alum')
   box(s*1.319,4.274,top+.026,.054,.269,.068,'darkalu')
   rod((s*1.317,4.389,top+.052),(s*1.317,4.41,top+.052),.048,'steel',10)
  ink('地理 · 210',1.149,4.053,top+.069,.271,.029,'geoDark')
 with part('210 · 电动图幕 · 幕布')as shade:
  box(0,4.118,1.003,2.594,.008,1.603,'geoDark')
  box(0,4.111,1.039,2.516,.005,1.541,'proPaper')
 pivot(shade.o,loc(.0,4.118,top+.002));role(shade.o,'投影幕')
 native(shade.o,'scale','.001+.00999*x',2,x='slate')
 with part('210 · 电动图幕 · 配重圆杆')as hem:
  rod((-1.337,4.118,1.005),(1.337,4.118,1.005),.022,'storm',16)
  for s in (-1,1):rod((s*1.301,4.118,1.005),(s*1.349,4.118,1.005),.026,'iron',12)
  tubepts([(.044*cos(t),4.107,1.002-.058*sin(t))for t in seq(0,pi,11)],.004,'chrome',6)
 pivot(hem.o,loc(.0,4.118,1.005));role(hem.o,'配重杆')
 native(hem.o,'location',f'{Z+1.005:.5f}+(1-x*.01)*1.6014',2,x='slate')
 with part('210 · 地理投影 · AB 剖面与分层设色图')as img:
  box(0,4.103,2.334,2.509,.006,.244,'geoEnamel')
  box(-1.177,4.091,2.389,.017,.006,.131,'goldPin')
  chart('怀化城区与周边地形',-.627,2.458,.971,.105,'ceramic')
  chart('地理   /   地形图判读',.759,2.455,.731,.06,'ceramic')
  map_2d(-1.176,4.099,1.282,1.441)
  chart('等高距 100 米',-.99,1.187,.324,.043,'geoEnamel')
  chart('高',.182,1.188,.036,.04)
  chart('低',-.67,1.188,.036,.04)
  for i in range(18):box(-.623+(i+.5)*.042,4.101,1.166,.042,.003,.052,'land%02d'%i)
  grade_profile(.481,4.102,1.638,.622,.42)
  chart('A — B   地形剖面',.722,2.235,.625,.06,'geoEnamel')
  box(.739,4.1,1.451,.829,.002,.0032,'geoEnamel')
  chart('城区位于哪一段？',.727,1.344,.638,.057,'geoClay')
  chart('比较两侧山地的坡度',.726,1.219,.698,.054,'projDark')
  chart('依据公开高程数据绘制',.734,1.103,.453,.023,'contour')
 role(img.o,'投影图')
 for prop in ('hide_viewport','hide_render'):native(img.o,prop,'x<99.995',x='slate')
def lesson_wall():
 with part('210 · 绿板、粉笔与山地地形图例'):
  box(0,4.37,1.002,5.747,.084,1.58,'brass')
  for j in range(4):
   x=(j-1.5)*1.396
   box(x,4.303,1.036,1.401,.053,1.504,'blackboard')
   for side in [-1,1]:
    box(x+side*.691,4.254,1.034,.045,.047,1.522,'boardrim')
  for z in [1.008,2.525]:
   box(0,4.258,z,5.65,.076,.052,'boardrim')
   box(0,4.216,z+.032,5.66,.012,.008,'brass')
  box(0,4.231,.968,5.753,.18,.055,'steel')
  box(0,4.134,.956,5.771,.017,.085,'titanium')
  for s in (-1,1):
   box(s*2.853,4.25,.958,.058,.096,1.614,'brass')
   box(s*1.953,4.204,1.023,.172,.086,.036,'storm')
   box(s*1.953,4.204,1.059,.177,.09,.014,'wood2')
   for i,c in enumerate(['chalk','cream','mint','chalk','petal']):
    u=s*(2.119+i*.142)
    rod((u,4.164,1.038),(u+s*rnd(.064,.119),4.186,1.038),.009,c,9)
  for i,(txt0,wd0) in enumerate([('等高线',.832),('等高距',.732),('同一条线上',.973),('海拔相等',.843)]):
   note(txt0,-2.091,[2.291,1.934,1.587,1.318][i],wd0,.184 if i<2 else.144,'chalk'if i!=1 else'ivory')
  box(-2.097,4.268,2.123,1.009,.009,.009,'ivory')
  note('山 间 盆 地',2.084,2.28,1.188,.176,'ivory')
  note('中部低',2.092,1.535,.737,.157)
  note('四周高',2.097,1.256,.728,.146)
  profile=[(1.543,2.049),(1.688,1.991),(1.829,1.781),(2.113,1.76),(2.251,1.785),(2.434,1.981),(2.54,2.069),(2.663,1.97)]
  tubepts([(x,4.26,z) for x,z in profile],.009,'chalk',6)
  note('读 图 方 法',0,2.254,1.366,.173,'cream')
  for i,(q,d) in enumerate([('图名与图例','比例尺'),('等高线密集','坡度较陡'),('等高线稀疏','坡度较缓')]):
   note(q,-.694,1.952-.332*i,1.031,.136)
   note(d,.682,1.952-.332*i,.873,.138,'ivory')
  # The title clears the electric screen and ceiling cornice.
  flagboard(0,4.343,2.97,.567)
  txt('读万卷书',-1.738,4.368,2.959,1.884,.226,'deepred','kai',.021,res=3)
  txt('行万里路',1.738,4.368,2.959,1.884,.226,'deepred','kai',.021,res=3)
  wallclock(2.989,4.326,2.931,.206)
  for s in (-1,1):
   wallfan(s*3.597,4.305,2.661)
   framed_board(s*3.441,4.351,1.671,.756,1.46,'cream','wood2')
   for i,q in enumerate(('观天察地'if s<0 else'知行合一')):
    ink(q,s*3.441,4.311,2.108-.284*i,.191,.043 if q=='一'else .194,'deepred','kai')
  for r in range(7):box(-3.483,4.307,1.107+r*.029,.011,.004,.009,'geoDark')
  indoor_plant(-3.701,3.69,.012,1.318,'porcelain',38)
 project()
with room():lesson_wall()
with room():
 geo_zone('08  后墙 · 班务栏与读图练习')
 with frame(0,-4.361,0,180):
  with part('210 · 后墙板报、班务和挂图'):
   framed_board(0,0,1.907,5.621,1.479,'blackboard','boardrim')
   note('地理角',-.005,2.297,.812,.237,'ivory','kai',-.05)
   note('一方水土养一方人',.002,1.933,1.84,.158,'chalk','kai',-.05)
   for i,topic in enumerate(['本周观察','读图练习']):
    u=-1.832+i*3.684
    box(u,-.052,1.422,1.327,.009,.741,'cream')
    note(topic,u,2.391,1.047,.146,'ivory','kai',-.071)
    if not i:
     for j in range(5):
      box(u,-.065,2.057-j*.117,1.179,.003,.009,'notegrid')
      note(['日期','云量','气温','风向','记录'][j],u-.459,2.106-j*.117,.18,.069,'teal','bold',-.072)
     for k in range(6):box(u+.627-.198*k,-.066,1.548,.007,.005,.541,'notegrid')
    else:map_2d(u-.51,-.063,1.461,1.009,False)
   for i,txt0 in enumerate(['丘陵','山地','盆地']):
    note(txt0,(i-1)*.697,1.466,.441,.166,'ivory','kai',-.058)
   txt('公    笃    诚    勇',0,-.067,2.942,3.74,.227,'deepred','kai',.012,res=3)
   for x in (-3.484,3.462):
    framed_board(x,0,1.897,.833,1.682,'linen','darkwood')
    table_poster(x,-.048,1.949,.765,1.489,'课程表'if x>0 else '值日表','teal')
log('LESSON','blackboard and transect')
