# SPDX-License-Identifier: GPL-3.0-or-later
"""Rebind the two ordinary classroom furniture sets to books of the same
position, angle and height with board covers, page blocks and spines."""
def bookspines():
 meshes={ob.data for f in range(2,7)for ob in floors[f].all_objects if ob.type=='MESH'and ob.data.name.startswith('课桌椅 · 四组八列')}
 assert len(meshes)==2,len(meshes)
 count=0
 for n0,m0 in enumerate(sorted(meshes,key=lambda m:m.name)):
  bm=bmesh.new();bm.from_mesh(m0);remove=[];info=[]
  for vs in pieces_of(bm):
   if len(vs)!=8:continue
   v=next(iter(vs))
   if v.co.z<.77299 or v.co.z>.89:continue
   pts=np.asarray([p.co[:]for p in vs]);lo=pts.min(0);hi=pts.max(0)
   w,d,h=hi-lo
   if abs(h-.026)>.00003 and abs(h-.014)>.00003:continue
   if abs((lo[2]-.773)/.026-round((lo[2]-.773)/.026))>.0006:continue
   if not(.194<w<.231 and .232<d<.256):continue
   a=(hi+lo)*.5
   k=next((e.other_vert(v).co-v.co for e in v.link_edges if abs((e.other_vert(v).co-v.co).x)>.16),None)
   assert k is not None,(lo,hi)
   if k.x<0:k=-k
   color=m0.materials[v.link_faces[0].material_index].name.rsplit('  ·  ',1)[-1]
   assert color in BOOK+['paper']
   info.append((a[0],a[1],lo[2],degrees(atan2(k.y,k.x)),round(h,3),color));remove.extend(vs)
  assert len(info)>63,len(info)
  bmesh.ops.delete(bm,geom=remove,context='VERTS')
  with asset('caps'+str(n0),'书籍与作业纸'):
   for k,(x,y,z,ang,h,color) in enumerate(sorted(info)):
    with frame(x,y,z,ang):
     if h>.021:
      w=.196;d=.242
      # Thread-bound textbook. The page edges are recessed from the card.
      box(.002,.0,.0018,w-.007,d-.007,h-.0036,'notebook')
      for zz in [0,h-.0018]:box(.0006,0,zz,w-.0012,d,.0018,color)
      box(-w/2+.0023,0,.001,.0041,d,h-.002,color)
      rod((-.094,-.12,.0129),(-.094,.12,.0129),.0041,color,7)
      for v in [-.088,-.072,.054]:
       box(-.09829,v,.004,.0004,.006,.017,'paper')
      for j in range(3):
       box(-.019,.067-j*.012,h+.00006,.122-.017*j,.006,.00041,'linen')
      box(.018,-.081,h+.00006,.114,.0033,.00042,'linen')
      box(-.054,-.066,h+.00006,.014,.038,.00047,'linen')
     else:
      box(0,0,0,.2079,.234,.0012,'notegrid')
      box(0,.0,.001,.204,.231,.011,'linen')
      box(.0008,0,.012,.205,.233,.002,'paper')
      box(-.093,0,h+.00003,.004,.231,.0004,'notegrid')
      box(.002,.078,h+.00012,.113,.004,.00037,'noteink')
      for j in range(6):box(0,.043-j*.023,h+.00004,.156,.0016,.0004,'notegrid')
      if k%4==0:box(.054,-.082,h+.00011,.054,.002,.00042,'noteink')
  item=LIB['caps'+str(n0)][0]
  linkages={}
  for j,mt in enumerate(item.materials):
   if m0.materials.find(mt.name)<0:m0.materials.append(mt)
   linkages[j]=m0.materials.find(mt.name)
  for face0 in item.polygons:face0.material_index=linkages[face0.material_index]
  bm.from_mesh(item);bm.normal_update();bm.to_mesh(m0);bm.free();m0.update()
  count+=len(info)
 log('BOOKS',count)
bookspines()
