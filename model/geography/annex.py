# SPDX-License-Identifier: GPL-3.0-or-later
"""Open the southern termination of the east arm. Retain the footprint,
window rhythm, six-storey glazing strip and roof from the campus model.
Fittings and internal use are inferred, including the glazed return stair."""
tipX=7.85;tipY=116.908
shaftX=6.413;turn=1.871;cy=3.831
yL=2.077;yR=5.585;runL=shaftX-turn
def open_return(f):
 o=unique('东翼 · 教室与外廊',floors[f].all_objects)
 assert o.data.users==1
 mat=o.matrix_world.copy();inv=mat.inverted();bm=bmesh.new();bm.from_mesh(o.data)
 z=fz(f);h=fz(f+1)-z
 tr=Matrix.Translation(Vector((-tipX,-tipY,-z)))@mat
 bm.transform(tr)
 seen=set();remove=[];found=Counter()
 slot=next((i for i,m in enumerate(o.data.materials)if m==MAT['glass']),None)
 if slot is None:slot=len(o.data.materials);o.data.materials.append(MAT['glass'])
 for v in bm.verts:
  if v in seen:continue
  island={v};q=[v]
  while q:
   a=q.pop()
   for e in a.link_edges:
    b=e.other_vert(a)
    if b not in island:island.add(b);q.append(b)
  seen.update(island)
  pts=np.array([q.co[:]for q in island])
  lo=pts.min(0);hi=pts.max(0);mid=(lo+hi)*.5;size=hi-lo
  kind=o.data.materials[v.link_faces[0].material_index].name.rsplit('  ·  ',1)[-1]
  if np.allclose(size,[13.38,34.5,.205],atol=.000126):
   if f>1:remove+=list(island)
   found['floor']+=1
  elif np.allclose(size,[12.3,6.9,h],atol=.000126):
   remove+=list(island);found['core']+=1
  elif np.allclose(size,[1.86,3.817,h],atol=.000126):
   remove+=list(island);found['projection']+=1
  elif mid[0]<.04 and abs(mid[1]-cy)<1.23 and kind in SEA:
   remove+=list(island);found['glass']+=1
  elif mid[1]<.235 and kind in WIN and len(island)==4:
   for face0 in v.link_faces:face0.material_index=slot
   found['pane']+=1
 assert found['core']==1 and found['projection']==1 and found['floor']==1 and found['glass']==9,(f,found)
 bmesh.ops.delete(bm,geom=remove,context='VERTS')
 bm.transform(tr.inverted());bm.to_mesh(o.data);bm.free();o.data.update()
 return found
def refill(f,h):
 with part(tag+' · 洞口楼板及窗间墙'):
  a=-.03;b=13.35;c=-.048;d=34.452
  if f>1:
   for l,r,u,v in [(a,b,c,yL),(a,b,yR,d),(shaftX,b,yL,yR)]:
    box((l+r)/2,(u+v)/2,-.203,r-l,v-u,.205,'chip')
  # Remaining 211 wall forms the north wall, a generous open passage connects
  # to the existing gallery. Avoid extending a wall through the first bay.
  box(8.076,6.983,.005,10.276,.096,h-.187,'whitewall')
  box(8.054,6.903,.003,10.129,.078,.122,'slate')
  box(8.078,6.877,h-.434,10.306,.159,.255,'whitewall')
  sites=[3.65,5.472,8.98,10.74]
  opening_wall(.967,13.276,.082,.002,h-.182,.218,[(x,1.19,.899,1.946)for x in sites],'tile2')
  box(13.176,3.507,.001,.194,6.968,h-.182,'tile2')
  box(1.071,.978,.002,.193,1.919,h-.185,'tile2')
  box(.513,1.998,.006,1.169,.173,h-.191,'tile2')
  # A glass strip on the outside of the two landings. The original frames
  # and mullions are retained. A single tinted pane transmits daylight.
  with frame(.031,cy,0,-90):
   opening_wall(-1.923,1.91,.011,0,h-.18,.201,[(0,2.27,.33,h-.54)],'tgray')
   face([(-1.13,-.082,.348),(1.13,-.082,.348),(1.13,-.082,h-.227),(-1.13,-.082,h-.227)],'glass')
   for u in [-.381,.381]:
    box(u,.034,.315,.042,.214,h-.551,'darkalu')
   for z in [.329,.33+(h-.54)/3,.33+(h-.54)*2/3,h-.222]:box(0,.025,z,2.287,.212,.048,'darkalu')
  for yy in (1.992,5.672):
   box(3.24,yy,.006,6.495,.172,h-.191,'whitewall')
   box(3.245,yy,h-.498,6.516,.213,.317,'tile2')
   box(6.462,yy,.002,.151,.222,h-.204,'porcelain')
  # Thin end guard at the turn of the upper-floor outer gallery.
  for x,y,w,d in [(.118,6.35,.227,1.331),(1.885,6.009,.115,.461)]:
   if x<.2:box(x,y,.004,w,d,h-.189,'tile2')
  if f>1:
   box(.166,6.976,0,.367,.186,1.16,'tile')
   box(.172,6.966,1.15,.401,.245,.078,'marble')
  for x in [1.968,2.654,6.96,11.86]:box(x,.243,0,.263,.16,h-.179,'whitewall')
  box(7.107,.237,.009,12.217,.067,.145,'slate')
  for x in sites:box(x,.214,.836,1.31,.246,.064,'marble')
  if f>1:
   for a0,b0 in [(6.426,13.047)]:
    for u in seq(a0,b0,13):box(u,3.568,.0023,.004,6.534,.0023,'pavegrey')
    for v in seq(.354,6.837,12):box(9.723,v,.0026,6.635,.004,.0023,'pavegrey')
   for a0 in seq(.331,6.411,12):
    box(a0,6.386,.0025,.005,1.244,.002,'pavegrey')
    if a0>1.1:box(a0,1.059,.0025,.005,1.854,.002,'pavegrey')
   for v in (6.004,6.576):box(3.342,v,.0024,6.207,.004,.002,'pavegrey')
  # Structural return over the entrance to the stairwell.
  box(6.508,3.844,h-.628,.267,3.879,.442,'whitewall')
  box(6.686,3.847,h-.474,.092,1.658,.294,'teal')
  with frame(6.743,3.847,h-.321,90):
   ink('东翼楼梯',0,0,0,1.061,.174,'chalk')
def return_stair(f,h):
 steps=12 if f==1 else 11
 rise=h*.5;dh=rise/steps;dy=runL/steps
 # x in this frame measures the position along the south-north stack.
 with frame(shaftX,cy,0,90):
  with part(tag+' · 双跑实踏及采光平台'):
   box(0,runL+.882,rise-.189,3.503,1.764,.206,'chip')
   box(0,runL+.877,rise+.015,3.477,1.745,.006,'floor')
   for k in range(7):box(-1.509+k*.503,runL+.875,rise+.021,.005,1.732,.002,'grout')
   for k in range(3):box(0,runL+.329+k*.538,rise+.021,3.474,.006,.002,'grout')
   for sign in (-1,1):
    x=sign*.912
    with frame(x,runL if sign>0 else 0,.012+(rise if sign>0 else 0),180 if sign>0 else 0):
     stair(0,0,0,1.632,runL,rise,steps,'granite','floor',False,.016)
     for j in range(steps):
      for dist,m in [(.031,'slate'),(.072,'yellowline' if j in [0,steps-1]else'titanium')]:
       box(0,j*dy+dist,(j+1)*dh+.0003,1.593,.017,.003,m)
   box(0,-.088,.002,3.525,.147,.015,'granite')
   for i in range(2):box(0,-.117-.046*i,.017,3.406,.016,.004,'yellowline'if i==0 else'iron')
   if f==1:
    box(.0,runL+.811,.006,3.499,1.837,rise-.198,'whitewall')
    box(.0,runL-.104,.006,3.497,.086,.786,'porcelain')
    railing((.152,.441),(1.711,.441),.006,1.01,'steel',.77,True,'board')
  with part(tag+' · 护栏杆、木扶手与转弯'):
   low=.016+dh*.59;mid=rise+.017;high=h+.015
   for side in (-1,1):
    x=side*.109
    z0,z1=(low,mid)if side<0 else(high,mid+dh*.62)
    railing((x,0),(x,runL),z0,.95,'darkalu',.57,True,'board',z1)
    for u in seq(0,1,9):
     t=u*runL
     z=z0+(z1-z0)*u
     box(x,t,z-.104,.065,.065,.204,'darkalu')
     box(x,t,z+.842,.077,.077,.069,'bronzeCap')
    # Rounded brushed steel wall grips and offsets.
    side_x=side*1.593
    rod((side_x,-.045,z0+.904),(side_x,runL+.048,z1+.904),.034,'chrome',13)
    for u in seq(.074,.932,5):
     t=u*runL;z=z0+(z1-z0)*u+.855
     rod((side_x,t,z+.032),(side*1.744,t,z-.047),.015,'titanium',9)
     rod((side*1.714,t,z-.047),(side*1.752,t,z-.047),.043,'chrome',15)
    for y0,z,q in [(0,z0,-1),(runL,z1,1)]:
     tubepts([(side_x+side*.139*(1-cos(t)),y0+q*(.044+.128*sin(t)),z+.904)for t in seq(0,pi*.5,10)],.034,'chrome',10)
   tubepts([(-.109*cos(t),runL+.147*sin(t),mid+.95+dh*.62*t/pi)for t in seq(0,pi,18)],.038,'board',13)
   if f>1:tubepts([(.109*cos(t),-.183*sin(t),.965+dh*.59*t/pi)for t in seq(0,pi,18)],.038,'board',13)
   railing((-1.677,runL+1.516),(1.677,runL+1.516),rise+.025,1.114,'darkalu',.834,True,'board')
   for k in [-1,1]:box(1.68*k,runL+.887,rise+.02,.081,1.724,.123,'slate')
 if f<6:
  area_light(tag+' · 转台天光',(.388,cy,h*.5+1.01),(3.211,cy,.935),44 if f==2 else 18,1.407,1.981,'DDEAFF')
def return_top():
 with frame(shaftX,cy,0,90):
  with part(tag+' · 双跑上口防护'):
   railing((-1.69,-.006),(.084,-.006),.02,1.115,'darkalu',.531,True,'board')
   box(-.805,-.029,.009,1.774,.115,.126,'slate')
def taps(f,h):
 # Stainless waste basket, taps, sloping drain and a continuous basin.
 with frame(13.056,3.707,.001,-90):
  with part(tag+' · 洗手区与墙砖',.0021):
   box(0,-.021,.008,5.848,.048,2.453,'porcelain')
   box(0,-.047,.041,5.91,.035,.093,'slate')
   for i in range(9):
    box(0,-.049,.117+i*.267,5.831,.005,.004,'grout')
   for u in seq(-2.902,2.901,16):box(u,-.049,1.172,.005,.005,1.272,'grout')
   box(0,-.056,1.167,5.839,.021,.088,'geoEnamel')
   for x in [-2.377,-1.214,0,1.214,2.377]:
    framed_board(x,-.097,1.821,1.077,.955,'lookingglass','alum')
   box(0,-.051,.579,5.794,.261,.273,'porcelain')
   box(0,-.656,.602,5.788,.114,.236,'porcelain')
   box(0,-.661,.836,5.817,.139,.036,'marble')
   box(0,-.411,.572,5.786,.446,.071,'porcelain')
   for side in (-1,1):
    box(2.832*side,-.367,.632,.105,.654,.231,'porcelain')
    box(2.831*side,-.357,.853,.129,.641,.022,'marble')
   for x in [-2.364,-1.229,-.039,1.213,2.359]:
    box(x,-.314,.016,.122,.552,.59,'porcelain')
    if f in (1,2,3):
     for u in (x-.297,x+.289):
      cyl(u,-.404,.645,.035,.006,'chrome',18)
      for i in [-1,0,1]:box(u+.014*i,-.403,.651,.004,.034,.0015,'iron')
   for x in seq(-2.436,2.436,6):
    cyl(x,-.095,.851,.043,.022,'chrome',21)
    cyl(x,-.098,.874,.025,.211,'chrome',16)
    rod((x,-.1,1.056),(x,-.357,1.056),.027,'chrome',12)
    cyl(x,-.35,1.006,.026,.073,'chrome',12)
    cyl(x,-.348,.991,.029,.021,'steel',12)
    box(x,-.139,1.084,.046,.129,.02,'steel')
    box(x,-.171,1.096,.021,.026,.011,'bluegrey')
   for ix in (-1,1):
    box(ix*2.487,-.099,1.351,.179,.096,.272,'ceramic')
    box(ix*2.487,-.163,1.389,.126,.027,.059,'teal')
   box(0,-.023,2.57,3.26,.079,.376,'geoEnamel')
   ink('节约用水   随手关好水龙头',0,-.068,2.762,2.746,.174,'ceramic')
  with part(tag+' · 不锈钢线性地漏'):
   box(0,-1.062,.0039,5.457,.09,.0037,'steel')
   for i in range(84):box(-2.692+i*.06489,-1.062,.008,.018,.059,.002,'iron')
 with part(tag+' · 层号与走廊端头'):
  for u,v in [(8.113,1.734),(8.08,5.011),(11.359,1.691),(11.359,5.221),(3.671,6.356)]:
   pendant(u,v,h-.225,90 if u>7 else 0,23 if f==2 else 8)
  with frame(6.637,5.618,2.252,90):
   box(0,0,-.133,.641,.059,.571,'teal')
   ink(str(f)+' F',0,-.034,.188,.424,.196,'chalk')
   ink('教学楼 · 东翼',0,-.035,-.025,.477,.079,'chalk')
  with frame(4.108,5.788,1.631,180):
   framed_board(0,0,.0,1.738,.605,'teal','alum')
   ink('楼梯   →',0,-.043,.0,1.022,.234,'chalk')
  if f<=3:indoor_plant(12.423,6.538,.016,1.356,'porcelain',29)
  for i in range(2):
   x=9.342+i*.85
   box(x,6.659,.033,.668,.422,1.056,'titanium')
   box(x,6.628,1.082,.676,.486,.119,'storm')
   for xx in [x-.17,x+.17]:box(xx,6.378,.404,.293,.05,.528,'iron')
   box(x,6.404,.288,.628,.118,.119,'steel')
   box(x,6.349,.971,.411,.009,.066,'teal')
  if f<=2:
   indoor_plant(2.227,.702,.014,1.12,'ivory',31)
   indoor_plant(6.564,.59,.014,.87,'ivory',21)
for f in range(1,7):
 tag='东翼尽端 · %dF'%f
 found=open_return(f)
 zone(str(f)+'/东翼南端 · 采光楼梯及盥洗区')
 with frame(tipX,tipY,fz(f)):
  h=fz(f+1)-fz(f)
  refill(f,h)
  if f<6:return_stair(f,h)
  else:return_top()
  taps(f,h)
 log('RETURN',f,dict(found))
