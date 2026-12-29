# SPDX-License-Identifier: GPL-3.0-or-later
# Instances share the full campus meshes. On a cut plan, only mesh objects
# intersected by the section plane are replaced by a capped local copy.
CTRL='00   分层与剖切操作'
LAYERS='01   分层展示'
LENS='02   楼层相机'
LIGHT='03   模型底纸与光源'
for col0 in [CTRL,LAYERS,LENS,LIGHT]:getcol(col0)
def null(name,col=CTRL,size=.16):
 q=link(unlinked(None,name),col);q.empty_display_type='PLAIN_AXES';q.empty_display_size=size
 q.hide_select=True;return q
handle=null('00   主楼分层操作台  |  楼层范围、间距、剖切',size=.693)
handle.hide_select=False;handle.empty_display_type='CUBE';handle.show_in_front=True
handle.location=(-62.,12.,.1)
handle.lock_location=handle.lock_rotation=handle.lock_scale=(True,)*3
track=null('01   预设位置  |  时间轴')
state=null('02   当前展示状态')
# Physical model presets. Floor 7 is the upper gallery and service roof.
presets={}
def pose(i,g=0,dy=0,a=1,b=7,low=0,labels=0,tower=1):
 presets[i]=dict(gap=g,offset=dy,first=a,last=b,low=low,labels=labels,tower=tower)
pose(1);pose(2,9.65,6.17,1,7,0,1)
for i in range(3,8):pose(i,a=2,b=2,low=1,tower=int(i!=5))
for i in range(8,15):pose(i,a=i-7,b=i-7,low=int(i!=14))
pose(15,11.46,10.94,1,2,1,1);pose(16,6.04,3.479,1,3,0,1)
pose(17,0,0,1,2,0,0)
labels={}
def knob(key,title,default,lo,hi,tip,precision=0):
 labels[key]=title;handle[title]=float(default)
 handle.id_properties_ui(title).update(min=float(lo),max=float(hi),soft_min=float(lo),soft_max=float(hi),default=float(default),description=tip,precision=precision,step=1.)
knob('mode','00  时间轴预设',1,0,1,'1 随帧号显示预设。设为 0 后，用下面的数值调节整栋主楼。')
knob('gap','01  层间拉开',9.65,0,15,'各相邻楼层在原楼高以外的竖向间隔，单位米。',2)
knob('offset','02  逐层后移',6.17,0,16,'每高一层，向后移动的米数。后移可以减少上层对教室的遮挡。',2)
knob('first','03  起始楼层',1,1,7,'与终止层一起指定展示范围。两个数值相等时只显示该层。')
knob('last','04  终止楼层',7,1,7,'第 7 层是顶部走廊与屋面设备带。第 2 层为精细室内。')
knob('low','05  平面剖切',0,0,1,'1 切除上部墙体，保留柱网、家具、门扇及主要楼梯。')
knob('labels','06  楼层标牌',1,0,1,'显示楼层编号与空间索引。层间另拉开 3 米以上才显示。')
knob('tower','07  保留双塔',1,0,1,'隐藏双塔立面有助于从广场一侧看清中央门厅。')
for i,fields in presets.items():
 for k,v in fields.items():
  track[k]=float(v);track.keyframe_insert(data_path='["'+k+'"]',frame=i,group='分层预设')
for fc in track.animation_data.action.fcurves:
 for pt in fc.keyframe_points:pt.interpolation='CONSTANT'
track.animation_data.action.name='主楼 · 分层展示'
def drive(o,channel,expression,vars,index=None):
 fc=o.driver_add(channel)if index is None else o.driver_add(channel,index)
 drv=fc.driver;drv.type='SCRIPTED'
 for name,src,prop in vars:
  v=drv.variables.new();v.name=name;v.type='SINGLE_PROP'
  t=v.targets[0];t.id_type='OBJECT';t.id=src;t.data_path='["'+prop+'"]'
 drv.expression=expression
 assert drv.is_simple_expression,(o.name,expression)
def statevar(short,key):return (short,state,key)
for k in presets[1]:
 state[k]=float(presets[1][k])
 drive(state,'["'+k+'"]','a if b>=0.5 else u',[('a',track,k),('b',handle,labels['mode']),('u',handle,labels[k])])
var_a=statevar('a','first');var_b=statevar('b','last');var_g=statevar('g','gap');var_y=statevar('r','offset')
def bind(o,f,kind,origin=(-AX,-AY,-PZ)):
 o['楼层序号']=f;o['展示组']=kind
 o.location=origin
 # Compress the lower, omitted storeys only along the illustration axes.
 for j,var,symbol in [(1,var_y,'r'),(2,var_g,'g')]:
  drive(o,'location',f'{origin[j]:.6f}+{symbol}*({f}-floor(min(a,b)+0.5))',[var,var_a,var_b],j)
 args=[var_a,var_b]
 ex=f'min(a,b)>={f+.5} or max(a,b)<{f-.5}'
 if kind in ('整墙','低墙','整塔','低塔'):
  args.append(statevar('c','low'))
  ex+=' or c'+('>=0.5' if kind in ('整墙','整塔')else '<0.5')
 if '塔'in kind:
  args.append(statevar('u','tower'));ex+=' or u<0.5'
 if kind=='铭牌':
  args.extend([statevar('l','labels'),var_g]);ex+=' or l<0.5 or g<3.0'
 for prop in ['hide_viewport','hide_render']:drive(o,prop,ex,args)
 return o
def bb(o):
 m=o.matrix_world
 v=np.array([(m@Vector(p))[:]for p in o.bound_box])
 return v.min(0),v.max(0)
def trim(bm,z,direction,matindex):
 elems=bm.verts[:]+bm.edges[:]+bm.faces[:]
 if not elems:return
 r=bmesh.ops.bisect_plane(bm,geom=elems,dist=.000017,plane_co=(0,0,z),plane_no=(0,0,direction),clear_outer=True)
 es=[e for e in r['geom_cut']if isinstance(e,bmesh.types.BMEdge)and e.is_valid and e.is_boundary]
 if es:
  for poly in bmesh.ops.holes_fill(bm,edges=es,sides=0)['faces']:
   poly.material_index=matindex;poly.normal_update()
   if poly.normal.z*direction<0:poly.normal_flip()
cache={}
def cut_part(o,bottom,upper,link_name,ind=None):
 src=o.data
 m=o.matrix_world.copy();m_inv=m.inverted()
 # Many regular classes use one master. Their cut geometry may also be shared.
 plain=abs(m[2][0])+abs(m[2][1])<.000001
 key=(src.as_pointer(),tuple(round((a-m[2][3])/m[2][2],4) if a is not None else None for a in [bottom,upper]),ind) if plain else (o.as_pointer(),bottom,upper,ind)
 if key not in cache:
  bm=bmesh.new();bm.from_mesh(src);bm.transform(m)
  if ind is not None:
   centres,bay=ind
   pts=[v for v in bm.verts if min(range(len(centres)),key=lambda k:abs(centres[k]-v.co.z))!=bay]
   bmesh.ops.delete(bm,geom=pts,context='VERTS')
  if bottom is not None:trim(bm,bottom,-1,len(src.materials))
  if upper is not None:trim(bm,upper,1,len(src.materials))
  if not bm.faces:
   cache[key]=None;bm.free();return
  bm.normal_update();bm.transform(m_inv)
  mesh=bpy.data.meshes.new('剖切 · '+o.name)
  for material in src.materials:mesh.materials.append(material)
  mesh.materials.append(MAT['steps'])
  bm.to_mesh(mesh);bm.free();mesh.update()
  cache[key]=mesh
 mesh=cache[key]
 if not mesh:return
 a=unlinked(mesh,link_name+o.name);a.matrix_world=m
 return a
units={}
for f in range(1,8):
 name=LAYERS+'/L'+str(f)+'   '+('首层与大台阶'if f==1 else'顶廊与屋面'if f==7 else f'第 {f} 层')
 parts={k:bpy.data.collections.new(f'L{f} · '+k+' · 源构件')for k in ('固定','整墙','低墙','整塔','低塔')}
 def put(k,ob):
  if ob is not None and ob.name not in parts[k].objects:parts[k].objects.link(ob)
 lower=slabbase(f)-.0002;upper=slabbase(f+1)-.0002 if f<7 else 100.
 limit=fz(f)+1.337
 layer=list(floors[f].all_objects)
 if f==2:layer+=[ob for ob in rig.all_objects if ob.type=='MESH']
 for ob in layer:
  if ob.type!='MESH':continue
  if ob.name.startswith('屋顶 · 卷材'):continue
  v,w=bb(ob)
  flight=any(q in ob.name for q in ['内梯','梯间细部','转折梯','台阶','梯井','双跑','弯头','栏杆、','楼层号','梯口','台石栏','入口 · 石栏','休息平台'])
  if w[2]<limit+.0001 or flight or f==7:
   put('固定',ob);continue
  put('整墙',ob)
  if v[2]>=limit-.0002 or ob.data.shape_keys or ob.get('动作')in('旋转','投影','下拉','平移','布帘'):continue
  put('低墙',cut_part(ob,None,limit,'低剖 · '))
 # The downpipes run through the entire building. Trim these and the towers at
 # each slab joint instead of leaving disconnected vertical poles on the roof.
 top=unique('屋顶 · 卷材',floors[7].all_objects)
 put('固定',cut_part(top,lower,upper,'落水管与檐口 · '))
 for ob in floors[8].all_objects:
  if ob.type!='MESH':continue
  v,w=bb(ob)
  if ob.name.startswith(('门廊 ·','主入口 ·')):
   if f==2:put('整塔',ob)
   continue
  if ob.name.startswith(('教学楼 · 金属','塔身 · 强国')):
   heights=(22.86,19.12,15.44)if ob.name.startswith('教学楼')else(27.93,24.115,20.3,16.485)
   for j,z0 in enumerate(heights):
    if lower<=z0<upper:put('整塔',cut_part(ob,None,None,'原字 · ',(heights,j)))
   continue
  if w[2]<lower or v[2]>upper:continue
  put('整塔',cut_part(ob,lower,upper,'塔 · '))
  put('低塔',cut_part(ob,lower,limit,'低塔 · '))
 for kind,group in parts.items():
  if not len(group.objects):
   bpy.data.collections.remove(group);continue
  proxy=null(f'{f}F · '+kind+'构件',name,.36)
  proxy.instance_type='COLLECTION';proxy.instance_collection=group
  bind(proxy,f,kind)
  units[(f,kind)]=proxy
 log('STACK',f,{k:len(ob.instance_collection.objects)for (n,k),ob in units.items()if n==f})
sc.frame_start=1;sc.frame_end=len(presets)
sc.frame_set(2);bpy.context.view_layer.update()
