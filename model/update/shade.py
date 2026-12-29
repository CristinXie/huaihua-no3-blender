# SPDX-License-Identifier: GPL-3.0-or-later
"""Hand-shaped foreground tree. The roots stay below the perforated pavement."""
def bark_material(k,a,b):
 ma=material(k,'香樟 · 树皮',a,.835,spec=.208)
 n=ma.node_tree;con=n.links.new
 bs=n.nodes.get('Principled BSDF');bs.location=(504,262);n.nodes.get('Material Output').location=(857,240)
 loc=mk(n,'NewGeometry',-1060,170,'树皮与涂层')
 v=mk(n,'VectorMath',-837,151,'纵向树纹');v.operation='MULTIPLY';con(loc.outputs[0],v.inputs[0]);v.inputs[1].default_value=(2.022,2.022,.548)
 no=mk(n,'TexNoise',-620,81,'裂隙');no.inputs['Scale'].default_value=12.319;no.inputs['Detail'].default_value=6.339;no.inputs['Roughness'].default_value=.734;no.inputs['Distortion'].default_value=.461;con(v.outputs[0],no.inputs[0])
 cells=mk(n,'TexNoise',-626,464,'深色斑点');cells.inputs['Scale'].default_value=4.031;con(loc.outputs[0],cells.inputs[0])
 mix=mk(n,'MixRGB',-355,299,'垂向生长');mix.inputs[0].default_value=.24;con(no.outputs[0],mix.inputs[1]);con(cells.outputs[0],mix.inputs[2])
 cv=mk(n,'ValToRGB',-92,366,'木栓层');cc=cv.color_ramp
 cc.elements[0].position=.381;cc.elements[0].color=rgba(a)
 cc.elements[1].position=.639;cc.elements[1].color=rgba(b)
 con(mix.outputs[0],cv.inputs[0]);con(cv.outputs[0],bs.inputs['Base Color'])
 b=mk(n,'Bump',173,-123,'纵沟');b.inputs['Strength'].default_value=.681;b.inputs['Distance'].default_value=.0126;con(no.outputs[0],b.inputs['Height']);con(b.outputs[0],bs.inputs['Normal'])
bark_material('cracked','140F0C','463D35')
bark_material('limeOld','918C7E','F4F3E6')
bark_material('publicBark','1B1816','564637')
def limb(ps,rads,n=13,white=False):
 # An irregular continuous wood grain, no trim seams at curved joints.
 vs=[];fs=[];m=[];pts=list(map(Vector,ps));widths=[rnd(.934,1.075)for i in range(n)]
 b=Vector((1,0,0))
 for idx,p in enumerate(pts):
  t=(pts[min(idx+1,len(pts)-1)]-pts[max(idx-1,0)]).normalized()
  b=(b-t*b.dot(t)).normalized()
  if b.length<.5:b=t.orthogonal().normalized()
  v=t.cross(b)
  for i,(c,s)in enumerate(wheel(n)):
   q=p+(c*b+s*v)*(rads[idx]*(widths[i]+rnd(-.03,.03)))
   if white and idx==4:q.z+=rnd(-.064,.069)
   vs.append(tuple(q))
   if idx:
    lo=(idx-1)*n
    fs.append((lo+i,lo+(i+1)%n,lo+n+(i+1)%n,lo+n+i))
    m.append('limeOld' if white and idx<=4 else'cracked')
 fs.append(tuple(range(len(vs)-n,len(vs))));m.append('cracked')
 geom(vs,fs,m,True)
def foreground_leaves(sprays):
 # Lanceolate, folded laminae under the low branches, paired around short sunlit twigs.
 pr=random.Random(RNG.getrandbits(32))
 for i,(x,y,z,rx,ry,rz,bias) in enumerate(sprays):
  # Prune the lower limbs near the eaves so that the cantilevered gallery stays visible.
  if i<240 and i%3:continue
  if i>=240 and z<6.146 and i%4:continue
  count=11 if i<240 else 15
  hue=round(bias+pr.uniform(-.78,.63))
  ph=pr.uniform(0,tau)
  for k in range(count):
   th=ph+2.399*k
   radius=pr.uniform(.206,1.062)
   origin=Vector((x+rx*cos(th)*radius,y+ry*sin(th)*radius,z+rz*pr.uniform(-1.041,1.061)))
   a=th+pr.uniform(-.899,.899);length=pr.uniform(.061,.143)
   v=Vector((cos(a),sin(a),pr.uniform(-.893,.589))).normalized()*length
   tilt=pr.uniform(-.79,.79)
   side=Vector((-sin(a)*cos(tilt),cos(a)*cos(tilt),sin(tilt))).normalized()*length*pr.uniform(.136,.241)
   col=max(0,min(6,hue+pr.choice([-1,0,0,1,1])))
   if not k%4 and i<240:rod((x,y,z),origin,.00168,'publicBark',4)
   mid=origin+v*.44+Vector((0,0,length*.056))
   pts=[origin,origin+v*.21+side*.659,origin+v*.491+side,origin+v*.797+side*.61,origin+v+Vector((0,0,-.01)),origin+v*.797-side*.61,origin+v*.491-side,origin+v*.21-side*.659,mid]
   geom([tuple(p)for p in pts],[(0,1,2,8),(8,2,3,4),(8,4,5,6),(0,8,6,7)],'camphor'+str(col))
def arching_tree():
 zone(BOOKSHOP+'/01   上坡西侧 · 路面与树池')
 with frame(-99.786,59.625,.341,121.726):
  with part('近景香樟 · 石灰涂白、修枝节与分叉树皮'):
   limb([(0,0,-.156),(0,0,.109),(-.008,.019,.372),(-.019,.052,.781),(-.015,.035,1.123),(-.025,.053,1.437),(-.052,.027,1.819),(-.042,-.023,2.097),(-.09,.046,2.347),(-.068,.024,2.593),(-.093,.121,2.85),(-.146,.133,3.267),(-.121,.177,3.843),(-.117,.239,4.386),(-.16,.466,5.466),(-.201,.567,6.633)],[.198,.171,.164,.149,.153,.16,.161,.167,.179,.149,.136,.12,.103,.084,.068,.039],29,True)
   arms=[
    [(-.044,.032,2.342),(-.279,.027,2.644),(-.578,.042,2.849),(-.713,.028,3.164),(-.908,.075,3.453),(-1.389,.136,3.879),(-1.606,.182,4.632),(-2.221,.711,5.226)],
    [(-.064,.023,2.463),(.161,-.04,2.808),(.217,-.039,3.169),(.436,.054,3.521),(.713,.127,3.784),(1.113,.155,4.128),(1.597,.078,4.438),(2.417,.087,5.061)],
    [(-.124,.108,3.102),(-.276,.29,3.51),(-.307,.467,3.758),(-.554,.582,4.143),(-.639,.826,4.745),(-.669,1.077,5.506),(-.479,1.362,6.322),(-.545,1.461,7.313)],
    [(-.117,.137,3.715),(-.416,-.006,3.986),(-.623,-.211,4.154),(-.641,-.461,4.565),(-.736,-.744,4.941),(-.924,-1.069,5.422),(-1.211,-1.557,5.933),(-1.425,-1.676,6.621)],
    [(-.087,.151,3.966),(.021,-.135,4.169),(.058,-.368,4.473),(.067,-.794,4.891),(.387,-1.127,5.419),(.529,-1.527,5.673),(.644,-1.631,6.345),(.708,-1.781,7.135)]]
   for j,p in enumerate(arms):
    limb(p,[v*(1.0 if j<2 else .741) for v in [.114,.092,.082,.067,.06,.047,.039,.029]],16)
   for x,y,z,r in [(-.01,-.094,1.913,.139),(-.159,-.036,2.06,.079),(-.185,.016,1.622,.044)]:
    orb(x,y,z,r*.886,r*.775,r*1.037,'cracked',2,True,.116)
    rod((x,y-r*.553,z),(x-.01,y-r*.93,z+.016),r*.734,'bark',13,r*.581)
   # Secondary twigs under the canopy. Most of the leaves stay above the camera.
   sprays=[]
   def twig(p,d,r,n):
    q=p+d;mid=(p+q)*.5+Vector((rnd(-.12,.12),rnd(-.122,.122),rnd(-.126,.102)))
    limb([p,mid,q],[r,r*.691,r*.511],7)
    if n>0:
     for k in range(2):
      th=rnd(0,tau)
      v=(d.normalized()+Vector((cos(th),sin(th),rnd(-.57,.627)))).normalized()*d.length*rnd(.606,.902)
      twig(q,v,r*.524,n-1)
    else:
     for k in range(3):sprays.append((q.x+rnd(-.119,.135),q.y+rnd(-.14,.126),q.z+rnd(-.056,.12),.262,.227,.166,rnd(1.646,4.771)))
   for l in arms:
    for j in [3,5,6,7]:
     th=rnd(.0,tau);length=rnd(.366,1.012)
     twig(Vector(l[j]),Vector((length*cos(th),length*sin(th),rnd(.246,.851))),.021 if j>4 else .018,2)
   for i in range(11):
    th=i*2.386;l=rnd(.9,2.349)
    p=Vector((-.13,.415,4.596+i*.167))
    twig(p,Vector((l*cos(th),l*sin(th),rnd(.861,1.975))),.057,3)
   for ii in range(313):
    t=rnd(0,tau);r=sqrt(RNG.random())*3.494
    x=cos(t)*r;y=sin(t)*r;z=rnd(6.781,9.297)-.186*r*r
    sprays.append((x,y,z,.385,.413,.309,rnd(1.741,4.942)))
   foreground_leaves(sprays)
   # Dense upper canopy above the lower branches. Keep the first landing visible below.
   upper=[]
   for j in range(453):
    a=rnd(0,tau);r=sqrt(RNG.random())*3.303
    xx=r*cos(a);yy=r*sin(a)
    upper.append((xx,yy,rnd(7.875,10.603)-.104*r*r,.53,.493,.373,rnd(2.612,5.123)))
   add_foliage(upper,'camphor',1)
arching_tree()
# Lower the roots into the circular covers. Make independent copies only for the three trees in this small yard.
for ob in list(getcol(BOOKSHOP+'/01   上坡西侧 · 路面与树池').objects):
 if not ob.name.startswith('书屋树池'):continue
 orig=ob.data;me=orig.copy();me.name=ob.name+' · 修剪';ob.data=me
 for i,m in enumerate(me.materials):
  key=m.name.split('  ·  ')[-1]
  if key=='bark':me.materials[i]=MAT['publicBark']
  if key=='limewash':me.materials[i]=MAT['limeOld']
 for v in me.vertices:
  x,y,z=v.co
  if z<.38:
   v.co.z-=.196*(1-min(1,z/.38))
   if abs(x)+abs(y)>.48:v.co.z-=.157
  elif z>1.981:
   # Maintain an open band between the steps and the first branches.
   amt=min(1.,(z-1.981)/4.946)
   a=ob.rotation_euler.z
   u=x*cos(a)-y*sin(a)
   w=x*sin(a)+y*cos(a)
   w*=1.-(.124 if w>=0 else .468)*amt
   u*=1.-.155*amt
   v.co.x=u*cos(a)+w*sin(a)
   v.co.y=-u*sin(a)+w*cos(a)
   v.co.z+=1.251*amt
 me.update()
