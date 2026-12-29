# SPDX-License-Identifier: GPL-3.0-or-later
# Split the original composited shell by the construction grid. Individual
# desks, chairs, bags, screens and curtain shape keys remain native instances.
def world_bb(o):
 v=np.array([(o.matrix_world@Vector(p))[:]for p in o.bound_box])
 return v.min(0),v.max(0)
def components(o):
 m=o.data
 p=np.empty(3*len(m.vertices),'f');m.vertices.foreach_get('co',p)
 mtx=np.asarray(o.matrix_world,dtype='f')
 p=p.reshape(-1,3)@mtx[:3,:3].T+mtx[:3,3]
 e=np.empty(2*len(m.edges),'i');m.edges.foreach_get('vertices',e);e=e.reshape(-1,2)
 group=np.arange(len(p),dtype='i')
 for _ in range(128):
  a,b=group[e].T
  q=a!=b
  if not q.any():break
  c,d=a[q],b[q]
  np.minimum.at(group,np.maximum(c,d),np.minimum(c,d))
  group=group[group]
 else:raise ValueError(o.name)
 _,sample=np.unique(group,return_inverse=True);sample=sample.ravel();n=int(sample.max())+1
 lo=np.full((n,3),np.inf,'f');hi=-lo
 np.minimum.at(lo,sample,p);np.maximum.at(hi,sample,p)
 return sample,lo,hi
def member(x):
 for i,k in enumerate(BAYS):
  if X[i]-.00005<=x<X[i+1]+.00005:return k
 return None
def clip(bm,x,direction):
 elems=bm.verts[:]+bm.edges[:]+bm.faces[:]
 if not elems:return
 r=bmesh.ops.bisect_plane(bm,geom=elems,dist=.000011,plane_co=(x,0,0),plane_no=(direction,0,0),clear_outer=True)
 es=[e for e in r['geom_cut'] if isinstance(e,bmesh.types.BMEdge)and e.is_valid and e.is_boundary]
 if es:
  for f in bmesh.ops.holes_fill(bm,edges=es,sides=0)['faces']:
   f.material_index=0;f.normal_update()
   if f.normal.x*direction<0:f.normal_flip()
def make_pieces(o,what,grid=False):
 ids,lo,hi=components(o);kind=defaultdict(list)
 for j in range(len(lo)):
  v,b=lo[j],hi[j]
  if grid:
   if v[0]>X[-1]+.001 or b[0]<X[0]-.001:continue
   if b[0]-v[0]>3.:
    bins=[k for i,k in enumerate(BAYS)if v[0]<X[i+1]-.0003 and b[0]>X[i]+.0003]
   else:
    bay=member((v[0]+b[0])*.5);bins=[bay]if bay else []
  else:bins=[o['模组']]
  for k in bins:
   tag=what(k,v,b)
   if tag:kind[k,tag].append(j)
 names={'back':'后排墙与板报','lesson':'教室陈设','window':'廊窗与外侧','structure':'墙体与外廊','gear':'吊装组','cover':'顶板','tools':'窗扇与壁扇'}
 for (k,tag),pieces in kind.items():
  cut=grid
  sel=np.isin(ids,pieces)
  bm=bmesh.new();bm.from_mesh(o.data)
  bm.verts.ensure_lookup_table()
  unused=[v for v in bm.verts if not sel[v.index]]
  if unused:bmesh.ops.delete(bm,geom=unused,context='VERTS')
  bm.transform(o.matrix_world)
  if tag=='cover' or (tag=='gear' and current_name.startswith('204 · 地砖')):
   # Each demountable ceiling insert fits inside the wall beams, with a
   # 12 mm shadow reveal around it. Preserve its real fixture elevation.
   for zt in bm.verts:
    q=zt.co
    q[0]=min(C[k]+4.312,max(C[k]-4.312,q[0]))
    q[1]=min(Y+5.643,max(Y-2.4,q[1]))
  if cut:
   i=BAYS.index(k)
   if lo[pieces,0].min()<X[i]-.0002:clip(bm,X[i],-1)
   if hi[pieces,0].max()>X[i+1]+.0002:clip(bm,X[i+1],1)
  if not len(bm.faces):bm.free();continue
  l=np.asarray([v.co[:]for v in bm.verts])
  u,v=l.min(axis=0),l.max(axis=0)
  origin=(u+v)*.5;bm.transform(Matrix.Translation(-Vector(origin)))
  n=k+' · '+names.get(tag,tag)+' · '+o.name.split('·')[-1].strip()
  d=bpy.data.meshes.new(n)
  for m in o.data.materials:d.materials.append(m)
  bm.normal_update();bm.to_mesh(d);bm.free()
  d.update()
  a=link(unlinked(d,n),slot(k,tag));a.location=origin
  configure(a,k,tag)
  if '--verbose'in argv:log('PIECE',k,tag,len(d.polygons),n,tuple(np.round(v-u,3).tolist()))
 bpy.data.objects.remove(o,do_unlink=True)
def shell(k,lo,hi):
 x,y,z=(lo+hi)*.5
 if current_name.startswith('西段'):
  # Entire wall faces are separated at masonry joints, not cut through glass.
  if k=='西梯':return None
  if hi[0]<C[k]-4.20 and hi[1]-lo[1]>7.0:return 'back'
  return 'window' if hi[1]<155.16 else 'structure'
 if current_name.startswith('外廊 · 排水'):
  if z>Z+3.025 and 152.1<y<153.69:return ('gear' if k!='西梯'else None)
  if z>Z+1.07 and y>153.46:return ('window'if k!='西梯'else None)
  return 'structure'
 if current_name.startswith('廊上设备'):
  if y>153.48 and k!='西梯':return 'window'
  if z>Z+1.17 and k=='西梯':return None
  if z>Z+1.16 and y<153.:return None
  return 'structure'
 if current_name.startswith('西廊'):
  if y>153.56 and z>Z+1.18 and k!='西梯':return 'window'
  return 'structure'
 return 'structure'
def top_parts(k,lo,hi):
 if lo[2]>Z+3.45 and hi[0]-lo[0]>7. and hi[1]-lo[1]>6.:
  # The ceiling finish travels with the slab.
  return 'cover'
 if lo[2]>Z+2.89:return 'gear'
 return 'lesson'
def regular(o):
 n=o.name
 if o.type=='LIGHT':return 'light'
 if '后墙板报' in n:return 'back'
 if '投影仪' in n or '吊扇叶'in n:return 'gear'
 if '廊侧布帘' in n:return 'window'
 if '活动门扇' in n:return 'structure'
 if o.get('动作')or o.get('教室'):return 'tools'
 if '课桌 'in n or '座位 'in n or '学生椅'in n:return 'desk'
 if any(t in n for t in ('课本与笔记','书包','桌面 ·','桌面练习','校服','教材和文具','课文摘抄')):return 'kit'
 return 'lesson'
for ob in initial:
 k=ob['模组'];current_name=ob.name
 if k in ('control','sun'):continue
 if k=='西梯':
  # Trim just the window coping to the new module's saw kerf.
  for v0 in ob.data.vertices:
   if abs(v0.co.x+ob.location.x-C[k])>1.72501:
    v0.co.x=min(1.722,max(-1.722,v0.co.x+ob.location.x-C[k]))-ob.location.x+C[k]
  ob.data.update()
  configure(ob,k,'structure');continue
 if k=='shell':
  if current_name.startswith(('外廊 · 课桌','外廊 · 学生椅','外廊 · 翻开')):
   configure(ob,'203','structure')
  elif current_name.startswith('外廊 · 窗沿'):
   make_pieces(ob,lambda k,a,b:'window',True)
  else:make_pieces(ob,shell,True)
  continue
 if current_name.startswith('202 · 荣誉墙'):
  make_pieces(ob,lambda k,a,b:'back'if b[0]<C[k]-3.08 and b[2]>Z+.104 and a[2]>Z+.089 else 'lesson')
  continue
 if current_name.startswith(('204 · 地砖','204 · 吊灯','204 · 讲桌控制台','203 · 吊灯','202 · 照明')):
  make_pieces(ob,top_parts)
  continue
 configure(ob,k,regular(ob))
bpy.context.view_layer.update()
for k in BAYS:
 log(k,'partition',dict(Counter(o.get('分层')for o in sc.objects if o.get('模组')==k)))
del master["模组"]
