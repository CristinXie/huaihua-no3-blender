# SPDX-License-Identifier: GPL-3.0-or-later
# Numerically fit each principal axonometric to all visible parts. Close plans
# deliberately extend past the two sides of their crop.
zone(LENS)
CAMS={}
def cam(key,caption,at,target,width,ev=-.265,fit=False,motion=False):
 n=len(CAMS)+1;label=f'{n:02d}  '+caption
 d=bpy.data.cameras.new(label);d.type='ORTHO';d.ortho_scale=width;d.clip_start=.016;d.clip_end=1200;d.display_size=.227;d.passepartout_alpha=1.
 q=link(unlinked(d,label))
 q.location=at;rot=(Vector(target)-Vector(at)).to_track_quat('-Z','Y')
 q.rotation_euler=rot.to_euler()
 q['view_id']=key;q['exposure']=ev;CAMS[key]=q
 sc.timeline_markers.new(label,frame=n).camera=q
 sc.view_settings.exposure=ev;sc.view_settings.keyframe_insert('exposure',frame=n)
 sc.frame_set(n);bpy.context.view_layer.update()
 if fit:
  m=np.asarray(q.matrix_world.inverted())
  select=[o for o in sc.objects if '展示组'in o and not o.hide_render]
  lo=np.full(2,np.inf);hi=-lo
  for obj in select:
   inst=obj.instance_collection
   for elem in (inst.objects if inst else [obj]):
    mm=obj.matrix_world@elem.matrix_world if inst else obj.matrix_world
    b=m@np.asarray(mm)
    uv=np.array(elem.bound_box)@b[:2,:3].T+b[:2,3]
    lo=np.minimum(lo,uv.min(0));hi=np.maximum(hi,uv.max(0))
  extent=hi-lo
  assert (extent>0).all(),(key,lo,hi)
  center=(lo+hi)*.5
  w=max(extent[0],extent[1]*1.6)/.903
  d.ortho_scale=w;d.shift_x=center[0]/w;d.shift_y=center[1]/w
  if motion:
   # Moving the elevation diagram uses no frame scripts.
   drive(d,'ortho_scale',f'max(156.0,{w:.5f}+(g-9.65)*8.9+(r-6.17)*3.6)',[var_g,var_y])
   drive(q,'location',f'{at[1]:.5f}+(r-6.17)*3.0',[var_y],1)
   drive(q,'location',f'{at[2]:.5f}+(g-9.65)*3.0',[var_g],2)
  log('FRAMING',n,key,len(select),round(w,2),round(float(d.shift_x),3),round(float(d.shift_y),3))
 return q
cam('facade','主楼整体 · 双塔与入口',(-74.,-182.,83.),(0,4.,14.),143,fit=True)
cam('floors','拉开七层 · 从南侧看',(-68.,-231.,153.),(-5.,18.51,45.27),206,fit=True,motion=True)
cam('index2','二层 · 全部教室与连廊',(0,0,245.),(0,0,4.9),126,fit=True)
cam('sweep2','二层 · 斜向俯视',(-53.,-117.,162.),(0,0,4.9),143,fit=True)
cam('west2','二层 · 端厅、阅读角与西梯',(-42.15,-20.48,85.),(-36.57,14.31,5.12),45.85)
cam('east2','二层 · 东翼转角与半月池侧',(-2.37,-15.816,98.),(47.18,-1.603,5.31),71.059)
cam('entry2','二层 · 双塔之间',(-6.1,-30.,51.),(0,12.06,4.117),30.23)
for f in range(1,8):
 z=fz(f)-PZ+1.007
 cam('plate'+str(f),'按层看 · '+names[f-1],(-62.,-97.,z+(159. if f<7 else 101.)),(0,0,z),139.51,fit=True)
cam('lower','一层与二层 · 主门前的高差',(-77.,-152.,94.),(-4.,4.,10.),162.,fit=True)
cam('triple','首三层 · 教室剖面与大台阶',(45.,-211.,63.),(-4.,8.,14.),159.,fit=True)
cam('porch2','两层合拢 · 从南廊看入',(-10.,-96.,34.),(-27.,9.,4.66),79.6)
for fc in sc.animation_data.action.fcurves:
 if fc.data_path=='view_settings.exposure':
  for pt in fc.keyframe_points:pt.interpolation='CONSTANT'
  fc.update()
sc.frame_set(2);sc.camera=CAMS['floors'];bpy.context.view_layer.update()
bpy.context.view_layer.objects.active=handle;handle.select_set(True)
sc['操作提示']='第 2 帧可观察整栋拆分。选择「00 主楼分层操作台」并把时间轴预设改为 0，手动调整楼层间距与剖切。'
sc['模型口径']='分层沿教学楼模型楼板划分。第七层包括顶部边廊、双塔顶部与屋面。细部与尺寸均为推定。'
txtfile=bpy.data.texts.new('04 · 主教学楼分层说明')
txtfile.write("""怀化三中   /   教学楼分层模型
构件使用全校模型的原生集合实例。原始可编辑构件在 01 全校场景教学楼集合内。

第 1 帧   看整栋主楼和中央台阶
第 2 帧   楼层立体分解，适合手动拉开和合拢
第 3 帧   二层平面，剖至窗台附近。室号、方向和图例均可关闭。
第 4 帧   二层整体轴测
第 5 帧   二层西段与端厅
第 6 帧   二层东翼转角
第 7 帧   大台阶、双塔与门厅
第 8 至 14 帧   从首层到顶廊和屋面，逐层查看
第 15 帧   一二层的衔接
第 16 帧   低三层外立面
第 17 帧   南廊方向

选中「00   主楼分层操作台」，在物体属性中展开自定义属性。
把「00  时间轴预设」切为 0 后，可按任意顺序输入两个楼层编号，手动控制范围。
两个编号相同只显示该层。间距为额外拉开的距离，不改变模型本身的层高。
含位置演示的机位切换前把时间轴预设恢复为 1。其他机位为独立静态构图。
第 3 帧的「08  平面注记」设为 0 即可移除图例和室号，可在预设模式下直接操作。
楼层标牌只在层间分开三米以上时显示。打开「平面剖切」后，保留主要楼梯，
其余多数墙体在楼面上约 1.34 米处剖开。平面图为展示性剖视，不能当作实测图。
双塔题字保持单个汉字的完整性，部分文字越过拆分线。七层含顶部走廊和屋面，
并非七层普通教室。端厅、备课室与阅读角用途均为推定。
""")
txtfile.use_fake_user=True;txtfile.current_line_index=0;txtfile.current_character=0
