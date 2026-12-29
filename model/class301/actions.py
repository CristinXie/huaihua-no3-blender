# SPDX-License-Identifier: GPL-3.0-or-later
"""Simple Blender driver expressions only. No Python at playback time."""
controller.name='00   301 语文课堂  |  窗帘、绿板、风扇与时钟'
controller.id_properties_ui('00  机位预设').update(description='第 125 帧合帘，126 帧开帘，135 帧推开绿板。设为 0 可全程手动。')
for key,value,limit,detail,precision in [
 ('04  推板开度',0.,100.,'中间两块绿板。0 至 100 从合上到完全推开。第 135 帧默认推开。',0),
 ('05  吊扇转速',52.,180.,'每分钟的转数。播放时间轴带动四组扇叶，设 0 静止。',1),
 ('06  挂钟小时',10.,23.,'第 1 帧的整点数，24 小时计。',0),
 ('07  挂钟分钟',26.,59.,'第 1 帧的起始分钟数。',0),
 ('08  走时倍率',1.,120.,'24 帧每秒。默认 1 与现实同步，0 暂停，60 表示 1 秒走 1 分钟。',2)]:
 controller[key]=value
 controller.id_properties_ui(key).update(min=0.,max=limit,soft_min=0.,soft_max=limit,default=value,precision=precision,step=1.,description=detail)
def action301(o,field,index,channel,attrs,expr):
 dr=o.driver_add(field,index).driver;dr.type='SCRIPTED'
 for name,prefix in zip(channel,attrs):
  key=next(k for k in controller.keys()if k.startswith(f'{prefix:02d}  '))
  x=dr.variables.new();x.name=name;x.type='SINGLE_PROP';t=x.targets[0]
  t.id=controller;t.data_path='["'+key+'"]'
 dr.expression=expr
 assert dr.is_simple_expression,(expr,o.name)
 return dr
fps301=sc.render.fps/sc.render.fps_base
assert abs(fps301-24)<.00001,fps301
for ob,side in push301:
 rest=ob.location.y
 ob['初始纵坐标']=rest;ob['行程']=-side*1.149
 action301(ob,'location',1,'pa',[0,4],f'{rest:.10f}+({-side*1.149:.6f})*(1.0 if p>.5 and frame==135 else a*.01)')
for o in spinners301:
 rest=o.rotation_euler.z;o['初始方位']=rest
 action301(o,'rotation_euler',2,'v',[5],f"{rest:.10f} - (frame-1)*v*{tau*o['相对转速']/(60*fps301):.14f}")
for o,period in hands301:
 action301(o,'rotation_euler',1,'hmt',[6,7,8],f'(3600*h+60*m+t*(frame-1)/{fps301:.4f})*{tau/period:.15f}')
log('MOVING EQUIPMENT',len(push301),'sliding boards',len(spinners301),'blades',len(hands301),'hands',fps301,'fps')
