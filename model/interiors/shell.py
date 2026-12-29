# SPDX-License-Identifier: GPL-3.0-or-later
"""Repartition rounded solids at the actual window range. World axes before
the local hall transforms. No voids are made in roofs, reading room or bridge."""
sitegroup('01  北座墙体与开窗')
def halfspace(poly,k,end,side):
 out=[]
 def push(pt):
  if not out or math.dist(pt,out[-1])>.000011:out.append(pt)
 for a,b in zip(poly,poly[1:]+poly[:1]):
  a0=side*(a[k]-end);b0=side*(b[k]-end)
  if a0>=0:push(a)
  if (a0<0 and b0>=0)or(a0>=0 and b0<0):
   r=a0/(a0-b0)
   push((a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r))
 if len(out)>1 and math.dist(out[0],out[-1])<.00004:out.pop()
 if len(out)<3 or abs(area2(out))<.00001:return []
 return out
def difference(polygon,zlo,zhi,cut):
 u,v,w,x,y,z=cut
 zh=min(zhi,z);zl=max(zlo,w)
 if zh-zl<.00002:return [(polygon,zlo,zhi)]
 xmin,xmax=min(q[0]for q in polygon),max(q[0]for q in polygon)
 ymin,ymax=min(q[1]for q in polygon),max(q[1]for q in polygon)
 if xmin>=x-.00001 or xmax<=u+.00001 or ymin>=y-.00001 or ymax<=v+.00001:return [(polygon,zlo,zhi)]
 spans=[]
 if zl-zlo>.00004:spans.append((polygon,zlo,zl))
 if zhi-zh>.00004:spans.append((polygon,zh,zhi))
 inner=polygon
 for k,e,t in [(0,u,1),(0,x,-1),(1,v,1),(1,y,-1)]:
  other=halfspace(inner,k,e,-t)
  if other:spans.append((other,zl,zh))
  inner=halfspace(inner,k,e,t)
  if not inner:break
 return spans
def repartition():
 shell=unique('主体 · 天井周围藏书楼')
 portico=unique('图书馆 · 石材大台阶与馆名')
 # Additional north strip permits a tall window and a solid panel above.
 cuts=[(34.32,98.244,4.752,52.539,112.709,10.663),
       (34.32,111.397,4.752,53.929,112.796,12.257),
       (30.951,94.025,4.735,34.634,100.919,7.872),
       (32.469,98.602,4.735,34.634,104.443,8.739)]
 def overlaps(a,b,g):return bool(all(b[i]>g[i]+1.e-5 and a[i]<g[i+3]-1.e-5 for i in range(3)))
 log('SHELL',shell.name)
 bn=0
 with part('馆体 · 保留原轮廓的围护实体'):
  for o,front in [(shell,False),(portico,True)]:
   bm=bmesh.new();mat=o.matrix_world.copy();bm.from_mesh(o.data);bm.transform(mat)
   stats=Counter();remove=[]
   for vs in pieces_of(bm):
    pts=np.array([p.co[:]for p in vs]);mn=pts.min(0);mx=pts.max(0);size=mx-mn;mid=(mx+mn)*.5
    k=o.data.materials[next(iter(vs)).link_faces[0].material_index].name.rsplit('  ·  ',1)[-1]
    big=not front and len(vs)==72 and k=='tile'and mn[0]<52.5 and mx[0]>34.3 and mx[1]>98.23
    main=front and k=='slate'and np.allclose(size,[1.836,9.249,3.664],atol=.0001)
    if big or main:
     base=[tuple(q[:2])for q in pts if q[2]<mn[2]+.00004]
     p=sorted(base,key=lambda q:atan2(q[1]-mid[1],q[0]-mid[0]))
     assert len(p)==len(vs)//2
     pieces=[(p,mn[2],mx[2])]
     for cut in cuts:
      pieces=[part0 for data in pieces for part0 in difference(*data,cut)]
     for loop,a,b in pieces:slab(loop,float(a),float(b-a),k)
     bn+=1;remove+=list(vs);stats['structure']+=1;continue
    if front:
     if k=='steps'and abs(mid[0]-30.878)<.009 and abs(mx[2]-4.739)<.005:
      remove.extend(vs);stats['sill']+=1;continue
     if k in ('darkalu','win3','chrome')and 30.58<mid[0]<30.97 and 93.901<mid[1]<101.029 and mn[2]>=4.71 and mx[2]<=7.89:
      remove.extend(vs);stats['entry']+=1
     continue
    # Keep the vertical downpipe continuous. Recess it into the new cavity
    # behind the rear acoustic panels together with all anchoring clips.
    if k in ('pipe','steel','titanium')and abs(mid[0]-34.783)<.012 and abs(mid[1]-104.914)<.091:
     for v in vs:v.co.x-=.281
     stats['service']+=1;continue
    if 31.62<mid[0]<32.04 and 93.628<mid[1]<102.08 and 4.948<mn[2]<7.952 and mx[2]<8.121:
     remove.extend(vs);stats['side']+=1;continue
    if not any(overlaps(mn,mx,g)for g in cuts[:2]):continue
    # Preserve the visible parts of the long exterior band on either side.
    if mx[0]>53.945 and size[0]>6. and len(vs)==8 and mid[1]>111.481:
     for v in vs:
      if v.co.x<53.928:v.co.x=53.928
     stats['edge']+=1;continue
    if mid[0]>52.5 and mid[1]<111.46:
     if mn[0]<52.5 and size[0]>5. and len(vs)==8:
      for v in vs:
       if v.co.x<52.539:v.co.x=52.539
      stats['hidden edge']+=1
     continue
    if k=='tile' and len(vs)==8 and mn[2]<2.518 and 4.75<mx[2]<5.111:
     for v in vs:
      if v.co.z>4.75:v.co.z=4.749
     stats['underfloor']+=1;continue
    if mid[1]<98.235 or mn[2]<2.518:continue
    remove.extend(vs);stats['internal']+=1
   log('SHELL',o.name,stats)
   if front:assert stats['entry']==17 and stats['sill']==1,stats
   bmesh.ops.delete(bm,geom=remove,context='VERTS');bm.transform(mat.inverted());bm.to_mesh(o.data);bm.free();o.data.update()
 assert bn==4,bn
repartition()
# Four deep window bays are cut through the north wall. The upper lights
# remain clear over the high panels. Curtains are modeled with folds later.
tops=5.387
WINS=[-6.874,-3.512,-.15,3.212]
with auditorium():
 with part('北座 · 贯穿窗洞、上亮与外墙'):
  box(-6.941,-.174,5.406,.637,17.953,2.083,'tile')
  box(-6.941,9.729,.0,.637,1.55,7.476,'tile')
  with frame(-halfroom-.324,0,0,90):
   openings=[(x,2.236,.979,3.889)for x in WINS]
   opening_wall(-9.141,9.013,0,-.016,tops+.024,.581,[(a,b,c+.016,d)for a,b,c,d in openings],'tile2')
   for x,w,sill,h in openings:
    window(x,.217,sill,w,h,'glass','alum',3,.361,.052,trim=True,sill=False,deep=.111)
    box(x,.117,3.108,w,.268,.933,'frPanel')
    for z in [3.075,4.027]:box(x,-.003,z,w+.018,.068,.053,'frToffee')
    for k in range(11):box(x+(k-5)*.19,.296,1.036,.018,.018,3.775,'steel')
    for z in [1.648,2.392,4.449]:box(x,.294,z,w,.023,.029,'steel')
    box(x,.083,sill-.065,w+.263,.728,.083,'marble')
   for z in (5.493,7.032):
    box(.559,.329,z,19.476,.144,.138,'tile2')
    box(.559,.411,z+.037,19.485,.03,.034,'slate')
  # A shallow south wall behind the sound panels. Do not collide with
  # the large stone entry roof near the southwest corner of the volume.
  box(halfroom+.059,.11,-.025,.163,17.773,5.489,'whitewall')
  box(.0,8.958,-.033,13.441,.209,5.514,'tile2')
  box(.0,.0,5.344,13.336,17.871,.184,'whitewall')
  # Back wall entry raised with the last row.
  opening_wall(-halfroom-.078,halfroom+.046,YBACK,-.038,tops+.091,.202,[(rearpos,LEAF,LAST+.038,2.436)],'whitewall')
  box(-2.911,YBACK-.203,0,7.618,.236,tops,'tile2')
