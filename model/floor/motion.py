# SPDX-License-Identifier: GPL-3.0-or-later
# Presentation hinge at the north edge. The hinge and horizontal spacing are
# mechanisms of the physical scale model, not moving parts of a school building.
channels=[]
def null(name,col=CONTROL,size=.11,style='CUBE'):
 e=link(unlinked(None,name),col);e.empty_display_type=style;e.empty_display_size=size
 e.show_in_front=True;return e
def lock(o):o.lock_location=o.lock_rotation=o.lock_scale=(True,)*3
relocate(master,CONTROL)
master.name='01   课堂操作台  |  六扇门、三面板书与风扇'
master.location=(1.04,-7.668,.05);master.empty_display_size=.17;lock(master)
desk=null('00   拆解操作台  |  在物体属性中展开自定义属性',size=.18)
desk.location=(-1.04,-7.668,.05);lock(desk)
track=null('02   时间轴   |   拆解与合拢演示',size=.018,style='PLAIN_AXES')
track.location=(0,0,-.3);lock(track);track.hide_select=True
track['固定课件']=0.
for block in list(bpy.data.objects)+list(bpy.data.shape_keys)+list(bpy.data.lights):
 if not block.animation_data:continue
 for fc in block.animation_data.drivers:
  for var in fc.driver.variables:
   t=var.targets[0]
   if t.id==master and t.data_path=='["00  机位预设"]':
    t.id=track;t.data_path='["固定课件"]'
if '00  机位预设'in master:del master['00  机位预设']
def custom(k,code,v,m,text,steps=2):
 label[k]=code
 desk[code]=float(v)
 desk.id_properties_ui(code).update(min=0.,max=float(m),soft_min=0.,soft_max=float(m),default=float(v),description=text,precision=steps,step=.1 if m>3. else 1.)
label={}
custom('mode','00  时间轴预设',1,1,'1 随帧号演示，切到 0 可锁定手动调节的状态。选好机位再操作。',1)
custom('space','01  分段间距',0,5.0,'按横向柱网将四段分离，数值为相邻基座之间的米数。')
custom('angle','02  向后掀盖',102,118,'沿背面铰链掀起天花板的角度。配合显示屋盖使用。',1)
custom('service','03  灯具离板',.65,1.8,'吊装设备沿顶板法线分离的米数。开盖过程自动分配行程。')
custom('roof','04  显示屋盖',1,1,'显示可翻开的模型屋盖、吊灯、吊扇和相应支架。小于 0.5 时移除。',1)
custom('window','05  保留廊窗',1,1,'切到 0 时只保留面向外廊的矮窗台，以便查看座位。',1)
custom('label','06  索引铭牌',1,1,'设为 0 隐藏底部说明，保留独立基座。',1)
custom('detail','07  单独展示',0,4,'0 看全段，1 西梯，2 数学 204，3 语文 203，4 英语 202。',0)
custom('slice','08  剖开教室后墙',0,1,'从最后一排上方向讲台看时，把教室背面的展板及墙体换成低剖面。',1)
def position(space=0,angle=0,service=0,roof=0,window=0,label=1,detail=0,slice=0):
 return dict(space=space,angle=angle,service=service,roof=roof,window=window,label=label,detail=detail,slice=slice)
frames={
 1:position(),2:position(),3:position(2.11,window=1),4:position(1.91,110,.91,1,1),5:position(0,0,0,1,1),
 6:position(detail=2,slice=1),7:position(detail=3,slice=1),8:position(4.64,detail=1),9:position(detail=4,slice=1),
 10:position(0,0,0,0,1),11:position(4.64,detail=1),12:position(0,0,0,1,1,0),
 13:position(2.8,0,0,0,0,0),14:position(0,107,1.12,1,1,1,2),15:position(0,0,0,1,1,0),
 16:position(0,0,0,1,1),31:position(0,0,0,1,1),46:position(.491,0,0,1,1),
 75:position(1.91,37,0,1,1),109:position(1.91,99,0,1,1),135:position(1.91,110,.91,1,1),
 153:position(1.91,110,.91,1,1),177:position(1.91,99,0,1,1),210:position(1.91,37,0,1,1),
 237:position(.491,0,0,1,1),250:position(0,0,0,1,1),255:position(0,0,0,1,1)}
for f,data in frames.items():
 for k,v in data.items():
  track[k]=float(v);track.keyframe_insert(data_path='["'+k+'"]',frame=f,group='四段拆解')
track.animation_data.action.name='教学楼西段 · 组合、掀盖和复位'
for c in track.animation_data.action.fcurves:
 for key in c.keyframe_points:
  if key.co[0]<16:key.interpolation='CONSTANT'
  else:
   key.interpolation='BEZIER';key.handle_left_type='AUTO_CLAMPED';key.handle_right_type='AUTO_CLAMPED'
effective=null('03   解析后的模型状态',size=.02,style='PLAIN_AXES')
effective.location=(0,0,-.3);effective.hide_select=True
def drive(o,channel,expr,args,index=None):
 fc=o.driver_add(channel)if index is None else o.driver_add(channel,index)
 d=fc.driver;d.type='SCRIPTED'
 for name,src,prop in args:
  v=d.variables.new();v.name=name;v.type='SINGLE_PROP'
  t=v.targets[0];t.id_type='OBJECT';t.id=src;t.data_path='["'+prop+'"]'
 d.expression=expr
 assert d.is_simple_expression,(o.name,channel,expr)
 channels.append(fc)
 return fc
for k in frames[1]:
 effective[k]=float(frames[1][k])
 drive(effective,'["'+k+'"]','a if b>=0.5 else x',[('a',track,k),('b',desk,label['mode']),('x',desk,label[k])])
def value(name,k):return (name,effective,k)
HINGE_Y=163.305-Y;HINGE_Z=3.72
nodes={}
for j,k in enumerate(BAYS):
 b=null(k+' · 柱网定位',SECTS[k],.047,'PLAIN_AXES');b.hide_select=True
 b.location=(C[k]-OX,0,0)
 drive(b,'location',f'{C[k]-OX:.7f}+({j-1.5})*g',[value('g','space')],0)
 if k!='西梯':
  # Pivot at the rear edge. The light and fan rack follows the underside
  # before it can be spaced away from the ceiling plane.
  u=null(k+' · 顶板转轴',SECTS[k],.035,'ARROWS');u.hide_select=True
  u.parent=b;u.location=(0,HINGE_Y,HINGE_Z)
  drive(u,'rotation_euler',f'-a*{pi/180:.14f}',[value('a','angle')],0)
  v=null(k+' · 吊装架法向',SECTS[k],.035,'ARROWS');v.hide_select=True;v.parent=u
  drive(v,'location','-s * min(1.0, max(0.0,(a-60.0)/40.0))',[value('s','service'),value('a','angle')],2)
 else:u=v=None
 nodes[k]=(b,u,v)
def configure(o,k,partname,original=True,extra=''):
 parent=nodes[k][0];off=Vector((C[k],Y,Z)) if original else Vector((0,0,0))
 if partname in ('gear','cover','lining'):
  off+=Vector((0,HINGE_Y,HINGE_Z));parent=nodes[k][2 if partname=='gear'else 1]
 assert parent is not None,(k,o.name)
 # Retarget absolute location drivers into the new bay's frame. Rotation and
 # dimensionless controls (e.g. curtain shape keys) already use local units.
 if original and o.animation_data:
  for fc in o.animation_data.drivers:
   if fc.data_path=='location':
    delta=off[fc.array_index]
    fc.driver.expression=f'({fc.driver.expression})-({delta:.9f})'
    assert fc.driver.is_simple_expression
    log('RETARGET',o.name,fc.array_index,delta)
 o.location-=off
 o.parent=parent;o.matrix_parent_inverse=Matrix.Identity(4)
 o['模组']=k;o['分层']=partname
 if '操作'in o:o['操作']='在「01   课堂操作台」的自定义属性里调节本扇门的角度。'
 if o.users_collection and getcol(slot(k,partname))not in o.users_collection:relocate(o,slot(k,partname))
 # A single spacing property isolates the stair for its close-up views.
 # It is applied to geometry as a whole, preserving door and board controls.
 n={'西梯':1,'204':2,'203':3,'202':4}[k]
 flags=[f'(t>=0.5 and (t<{n-.5} or t>={n+.5}))'];args=[value('t','detail')]
 if partname=='back':
  flags.append('u>=0.5');args.append(value('u','slice'))
 if partname=='lowback':
  flags.append('u<0.5');args.append(value('u','slice'))
 if partname=='lining':
  # The navy display layer is visible only with the rack spaced away.
  flags.append('p<0.5 or s*min(1.0,(a-60.0)/40.0)<0.186 or a<70.0')
  args.extend([value('p','label'),value('s','service'),value('a','angle')])
 if partname=='window':
  flags.append('w<0.5');args.append(value('w','window'))
 if partname=='half':
  flags.append('w>=0.5');args.append(value('w','window'))
 if partname in ('cover','gear','lining','hinge'):
  flags.append('h<0.5');args.append(value('h','roof'))
 if partname=='label':
  flags.append('p<0.5');args.append(value('p','label'))
 if o.type=='LIGHT':
  flags.append('h<0.5');args.append(value('h','roof'))
 if extra:raise ValueError(extra)
 if flags:
  for prop in ('hide_viewport','hide_render'):drive(o,prop,' or '.join(flags),args)
 return o
def mounted(k,name,tag,bev=0,segments=2):
 # A context manager for newly made elements expressed in the bay's local frame.
 @contextmanager
 def mount():
  with part(k+' · '+name,bev,slot(k,tag),segments)as batch:yield batch
  if hasattr(batch,'o'):configure(batch.o,k,tag,False)
 return mount()
sc.frame_set(1);bpy.context.view_layer.update()
