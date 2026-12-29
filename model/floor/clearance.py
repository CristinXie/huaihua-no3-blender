# SPDX-License-Identifier: GPL-3.0-or-later
"""Motion clearance of the segmented ceiling against stationary objects."""
def run_clearance():
 sweep_value(desk,{'00':0,'01':0,'02':0,'03':1.8,'04':1,'05':1,'06':1,'07':0,'08':0})
 step(5)
 # Physical moving equipment vs. each room's stationary furnishings and shell.
 # Cover overlays, axle plates and their own bearings intentionally meet.
 fixed=[o for o in meshes if o['分层'] not in ('gear','lining','cover','hinge','label','bay')and not o.hide_render and bbox(o)[1][2]>2.68]
 fixed_bounds={o:bbox(o)for o in fixed}
 tcache={}
 def fixed_tree(o):
  if o not in tcache:tcache[o]=tri(o,eval=o.get('动作')=='布帘')
  return tcache[o]
 moving=[o for o in meshes if o['分层']in ('gear','lining','cover')]
 warnings=defaultdict(list)
 joints=defaultdict(list)
 testcount=0
 for angle in [0,.3,.7,1.2,1.8,2.6,3.5,4.5,5.5,7,9,11,14,18,23,28,34,41,48,55,62,70,80,90,100,110,118]:
  sweep_value(desk,{'02':angle});step(5)
  for item in moving:
   if item.hide_render:continue
   a=bbox(item)
   tree=None
   for fixed_obj,b in fixed_bounds.items():
    if not intersects(a,b):continue
    testcount+=1
    if tree is None:tree=tri(item)
    ix=tree.overlap(fixed_tree(fixed_obj))
    if not ix:continue
    # Exclude bearing-face seams and the fit of the plaster return up to
    # 32 mm inside a beam. These stop as the panel is opened.
    contact= min(a[1][2],b[1][2])-max(a[0][2],b[0][2])
    ident=(item.name,fixed_obj.name)
    join=item['分层']=='cover' and ('墙体与外廊' in fixed_obj.name or '廊窗与外侧' in fixed_obj.name or '后排墙与板报' in fixed_obj.name or '梁切面'in fixed_obj.name)
    if join and contact<.103 and angle<27:joints[ident].append((angle,len(ix)))
    else:warnings[ident].append((angle,len(ix)))
 log('CLEARANCE','27 angular settings',len(fixed),'fixed parts',len(moving),'equipment and panels',testcount,'pairs',len(joints),'panel interfaces',len(warnings),'warnings')
 for k,a in joints.items():log('JOIN',k,len(a),a[0],a[-1])
 for k,a in warnings.items():verify(False,'overlap',k,len(a),a[0],a[-1])
 sweep_value(desk,{'00':1});step(1)
run_clearance()
