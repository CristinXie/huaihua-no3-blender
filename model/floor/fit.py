# SPDX-License-Identifier: GPL-3.0-or-later
# Compose the still axonometrics from the projected, visible geometry.
def extent(cam,include):
 view=cam.matrix_world.inverted_safe()
 lo=np.full(2,np.inf);hi=-lo
 for o in sc.objects:
  if o.type!='MESH' or o.hide_render or '模组'not in o or not include(o):continue
  c=np.array([p[:] for p in o.bound_box])
  m=np.asarray(view@o.matrix_world)
  v=c@m[:2,:3].T+m[:2,3]
  lo=np.minimum(lo,v.min(0));hi=np.maximum(hi,v.max(0))
 if (lo>=hi).any():raise ValueError(cam.name)
 return np.r_[lo,hi]
sc.frame_start=1;sc.frame_end=255
for id,cam in CAMS.items():
 d=cam.data
 if d.type!='ORTHO' or id=='lift':continue
 sc.frame_set(cam['机位索引']);bpy.context.view_layer.update()
 p=extent(cam,(lambda o:o.get('分层')in['cover','gear','lining','hinge'])if id=='open' else (lambda o:True))
 ctr=(p[2:]+p[:2])*.5
 size=p[2:]-p[:2]
 target=0.924 if id not in ('service','open','spread')else .906
 w=max(size[0],size[1]*1.6)/target
 d.ortho_scale=w
 d.shift_x=ctr[0]/w
 d.shift_y=(ctr[1]+(.0 if id!='open'else -.375))/w
 # Track the visible group in manual mode as well.
 log('FIT',id,'%.2f'%w,'%.3f'%d.shift_x,'%.3f'%d.shift_y)
