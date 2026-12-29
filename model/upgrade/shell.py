# SPDX-License-Identifier: GPL-3.0-or-later
# Building coordinates are in metres. These extensions are interpretations of
# the publicly visible north, east and west facade rhythm.
def open_east(f):
 # Remove only those connected pieces of the front parapet crossing the
 # junction with the return wing. Keep slab edges, pilasters and beam sofits.
 z=fz(f)
 l,r=8.166,10.578
 changed=0
 for o in list(floors[f].all_objects):
  if o.type!='MESH' or not o.name.startswith(('南廊 · 护墙','廊上设备 · 釉砖','外廊 · 排水')):continue
  mat=o.matrix_world.copy();inv=mat.inverted()
  bm=bmesh.new();bm.from_mesh(o.data);bm.transform(mat);bm.verts.ensure_lookup_table()
  touched=set();delete=[];new=[]
  for a in bm.verts:
   if a in touched:continue
   x,y,h=a.co
   if not (150.865<y<151.914 and z-.036<h<z+1.26):continue
   queue=[a];piece={a}
   while queue:
    v=queue.pop()
    for edge in v.link_edges:
     other=edge.other_vert(v)
     if other not in piece:piece.add(other);queue.append(other)
   touched.update(piece)
   p=np.array([v.co[:]for v in piece])
   lo=p.min(0);hi=p.max(0)
   # The last fourth-floor motto panel occupied the join. Keep all the
   # original lettering together, on the previous solid stretch of parapet.
   if f==4 and o.name.startswith('外廊 · 排水') and lo[0]>7.676 and hi[0]<9.04 and hi[1]<151.397 and lo[2]>z+.08 and hi[2]<z+1.17:
    for v in piece:v.co.x-=1.909
    continue
   if hi[0]<l or lo[0]>r:continue
   if lo[1]<150.87 or hi[1]>151.929 or lo[2]<z-.049 or hi[2]>z+1.25:continue
   if hi[2]<z+.034:continue
   delete.extend(piece);changed+=1
   if lo[0]<l or hi[0]>r:
    # These are the full-length extrusion and the tiling reveals.
    assert len(piece)==8,(o.name,len(piece),lo,hi)
    midx=next(iter(a.link_faces)).material_index
    for x0,x1 in [(lo[0],l),(r,hi[0])]:
     if x1-x0<.0002:continue
     new.append((x0,x1,lo,hi,midx))
  if delete or f==4:
   if o.data.users>1:o.data=o.data.copy()
   bmesh.ops.delete(bm,geom=delete,context='VERTS')
   for x0,x1,lo,hi,mi in new:
    vs=[bm.verts.new((x,y,z0))for z0 in (lo[2],hi[2])for x,y in ((x0,lo[1]),(x1,lo[1]),(x1,hi[1]),(x0,hi[1]))]
    for face0 in BOXF:bm.faces.new(tuple(vs[i]for i in face0)).material_index=mi
   bm.transform(inv);bm.normal_update();bm.to_mesh(o.data);o.data.update()
  bm.free()
 assert changed>=5,(f,changed)
 log('PASSAGE',f,changed,'pieces',r-l)
def glazed(x,y,w,bottom,height,n=3,g='glass',inside=True):
 # Window frame fitted into the opening, with a continuous stone sill, drip,
 # an inner bead and two handles. Outside is local -Y.
 window(x,y,bottom,w,height,g,'alum',n,.303,.049,deep=.098)
 if not inside:return
 for edge in (-1,1):
  box(x+edge*(w/2-.013),y+.077,bottom,.029,.07,height,'whitewall')
  xx=x+edge*(w*.5-w/n-.075) if n>2 else x+edge*.063
  box(xx,y+.06,bottom+.626,.024,.024,.166,'steel')
  box(xx+edge*.018,y+.081,bottom+.686,.06,.028,.024,'titanium')
 box(x,y+.114,bottom-.065,w+.107,.131,.073,'marble')
 box(x,y-.131,bottom-.062,w+.131,.037,.041,'alum')
 box(x,y+.053,bottom+height-.033,w-.052,.032,.031,'cream')
def outside(a,b,ops,h,color='tile',d=.213):
 # All apertures are real holes in the wall, also visible from the stair.
 opening_wall(a,b,0,0,h,d,[(x,w,m,t)for x,w,m,t,n in ops],color)
 for x,w,sill,height,n in ops:glazed(x,0,w,sill,height,n)
def hall_shell(f,s,h):
 head=h-.19
 with part(tag+' · 梯井与转角楼板'):
  if s<0:
   # The existing corridor slab ends at 151.305. No coplanar covering.
   box(0,148.099,-.194,8.32,6.416,.194,'chip')
   box(0,148.131,.0003,8.213,6.353,.005,'floor')
  box(0,154.82,-.193,8.317,.882,.193,'floor')
  box(-s*2.197,159.005,-.194,3.931,7.505,.194,'floor')
  box(0,163.085,-.205,8.364,.261,.205,'tile2')
  box(s*4.047,157.199,-.193,.227,11.822,.193,'tile2')
  if s<0:
   for offset in (-4.054,4.054):
    box(offset,148.205,-.196,.219,6.487,.201,'tile2')
    box(offset,148.203,.014,.219,6.499,.102,'marble')
   box(0,144.994,-.193,8.327,.244,.198,'tile2')
  if f==6 and s<0:
   # Close the reading alcove at the roof of the two-storey return.
   box(0,148.099,h-.193,8.34,6.421,.202,'chip')
 with part(tag+' · 端墙、落地灰缝和采光窗'):
  side0=145.001 if s<0 else 151.338
  location=157.35
  centres=([146.555,149.659]if s<0 else [])+[153.423,157.205,160.881]
  ops=[(s*(y-location),2.081 if y<151.36 else 2.27,.95,1.864,3)for y in centres]
  with frame(s*4.05,location,0,s*90):
   ends=(s*(side0-location),s*(163.188-location))
   outside(min(ends),max(ends),ops,head)
   span=max(ends)-min(ends);mid=sum(ends)/2
   box(mid,.119,.016,span,.028,.081,'slate')
   box(mid,-.119,head-.176,span,.048,.123,'tile2')
   # Thin safety rails on the room side of upper stair windows.
   for a,w,z0,ht,_ in ops:
    if z0+ht<2.3:continue
    for xx in [a-w/2+.031,a+w/2-.031]:
     rod((xx,.09,z0+.049),(xx,.09,z0+.522),.024,'steel',8)
    rod((a-w/2+.011,.09,z0+.516),(a+w/2-.011,.09,z0+.516),.028,'titanium',12)
    for t in range(1,12):
     xx=a-w/2+t*w/12
     rod((xx,.09,z0),(xx,.09,z0+.501),.0085,'darkalu',7)
  with frame(0,163.078,0,180):
   ops=[(-u,1.754,.961,1.848,2)for u in(-2.494,0.,2.494)]
   outside(-4.152,4.152,ops,head)
   box(0,-.124,.023,8.324,.065,.088,'marble')
  if s<0:
   with frame(0,145.007):
    ops=[(-2.54,1.185,.91,1.87,2),(-.94,1.17,.91,1.87,2),(.674,1.183,.91,1.87,2),(2.25,1.153,.91,1.87,2)]
    outside(-4.16,4.16,ops,head)
    box(0,-.122,0,8.368,.098,.124,'marble')
    box(0,.121,.008,8.209,.062,.116,'slate')
    for a,w,base,hei,n in ops:rod((a-w/2,.143,base+.175),(a+w/2,.143,base+.175),.019,'chrome',9)
   with frame(4.054,148.202,0,90):
    outside(-3.202,3.144,[(-1.695,2.036,.97,1.9,3),(1.061,2.012,.97,1.9,3)],head)
    box(0,.122,.014,6.23,.042,.102,'slate')
   # Proper corner post joining the two outside faces and hiding the return.
   box(4.021,151.227,-.009,.271,.303,head+.015,'tile2')
   box(-4.014,151.26,0,.265,.244,head,'tile2')
  else:
   # North side of the perpendicular teaching wing. Leave the inside corner
   # open to that wing's corridor, which is to the west of this panel.
   box(0,151.459,0,8.23,.154,head,'whitewall')
   box(0,151.556,.017,8.215,.031,.099,'slate')
  # Private side of the inner teaching room, with its own actual doorway.
  box(-s*4.081,158.957,0,.149,8.161,head,'whitewall')
  box(-s*.312,158.964,0,.167,7.791,head,'whitewall')
  a,b=sorted([-s*.265,-s*4.131])
  door_x=-s*3.276;win_x=-s*1.487
  opening_wall(a,b,154.978,0,head,.174,[(door_x,1.115,0.,2.619),(win_x,1.711,.947,1.668)],'whitewall')
  door(door_x,154.983,0.,1.115,2.222,'darkwood','board',0,1)
  window(door_x,154.997,2.222,1.113,.39,'glass','darkwood',2,0,.035,sill=False)
  glazed(win_x,154.978,1.711,.947,1.668,3)
  for side in (-1,1):box(-s*2.223,154.981+.104*side,2.719,3.915,.04,.076,'tile2')
  box(-s*.303,154.971,0,.259,.31,head,'tile2')
  box(-s*.296,154.896,0,.302,.341,.919,'porcelain')
  box(-s*.283,154.885,.921,.31,.361,.046,'marble')
 # Inset finish, joining the existing floor grid.
 if f in (2,3):
  with part(tag+' · 走廊与休息厅地砖'):
   if s<0:
    for x0 in seq(-3.847,3.874,13):box(x0,148.256,.0055,.006,6.099,.0017,'grout')
    for y0 in seq(145.266,151.196,10):box(0,y0,.0053,7.953,.006,.002,'grout')
    box(0,151.336,.006,7.942,.112,.003,'pavegrey')
    for xx in (-3.826,3.826):box(xx,148.25,.0064,.058,6.128,.002,'granite')
    for yy in (145.252,151.196):box(0,yy,.0064,7.688,.058,.002,'granite')
   for xx in seq(-3.803,3.848,13):box(xx,153.327,.001,.005,3.637,.004,'pavegrey')
   for yy in seq(151.801,154.931,6):box(0,yy,.002,7.964,.005,.004,'pavegrey')
   box(0,154.83,.005,8.044,.062,.003,'granite')
   if s>0:
    box(-6.563,151.453,.006,2.386,.45,.007,'steps')
    for j in [0,1]:box(-6.563,151.312+.272*j,.014,2.364,.017,.002,'grout')
