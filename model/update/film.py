# SPDX-License-Identifier: GPL-3.0-or-later
"""The independent 50s journey keeps its own animated light/material overrides.
Only the landscape, science facade and new dome are added to this version."""
import collections as _collect
def sync_day_night():
 old=next(s for s in db.scenes if s.name.startswith('05 '))
 orig={o.name for c in old.collection.children if c.name.startswith('01 ') for o in c.all_objects}
 lookup={c.name:c for c in old.collection.children_recursive}
 def basename(n):
  return n[:-4] if n[-4:-3]=='.' and n[-3:].isdecimal() else n
 refs=_collect.defaultdict(_collect.Counter)
 for o in old.objects:
  if o.type!='MESH':continue
  for slot in o.material_slots:
   if slot.material and slot.link=='OBJECT':
    refs[basename(slot.material.name)][slot.material]+=1
 use={k:v.most_common(1)[0][0] for k,v in refs.items()}
 def pair(name):return lookup[name+'.001']
 def transfer(src,dst,include=True):
  if include:
   for obj in src.objects:
    assert obj.type=='MESH'
    out=obj.copy();dst.objects.link(out);out.name='05 · '+obj.name
    for s in out.material_slots:
     new=use.get(basename(s.material.name))
     if new and new!=s.material:s.link='OBJECT';s.material=new
    out['实景模型']=obj.name
  for child in src.children:
   d=db.collections.new('05 · '+child.name)
   d.color_tag=child.color_tag;dst.children.link(d)
   transfer(child,d)
 for n in ['教学平台 · 广场与门厅','庭院 · 树池、花台与沿廊绿篱','教学楼前 · 两翼香樟与桂花','天文圆顶 · 三角形银色蒙皮、环带与角柱']:
  origob=db.objects[n];so=old.objects[n+'.001']
  assert so.data==origob.data
 for name in ['广场石材铺装',take('C2 ').name]:
  dst=pair(name)
  for o in list(dst.objects):
   assert not o.name in sc.objects and not o.animation_data
   discard(o)
  transfer(db.collections[name],dst)
 for name in ['庭荫与照明','广场出入口',take('C3 ').name]:transfer(db.collections[name],pair(name),False)
 # These canopies have different names and share their mesh data. Match the original transform.
 count=0
 visible={tuple(round(v,2)for v in o.location):o for o in sc.objects if o.type=='MESH'and o.name.startswith(('樟树','桂树','悬铃木','红花檵木','常绿灌木'))}
 for o in list(old.objects):
  if not o.name.startswith(('樟树','桂树','悬铃木','红花檵木','常绿灌木')):continue
  x,y,z=o.location
  if not (-90<x<-51 and 93<y<147):continue
  match=visible.get(tuple(round(v,2)for v in o.location))
  if match:
   o.scale=match.scale.copy()
  elif plaza_hits(x,y,z):discard(o);count+=1
 assert orig=={o.name for c in old.collection.children if c.name.startswith('01 ') for o in c.all_objects}
 new=[q for q in old.objects if '实景模型' in q.keys()]
 assert len(new)>=77
 log('漫游 · 实景校正',len(new),'更新材质槽',sum(sum(s.link=='OBJECT'for s in q.material_slots)for q in new),'清除树冠',count,'保留主楼',len(orig))
 old['实景修订']='仅更新广场、铺装、步道、树池和科教楼。沿用本场景的黄昏材质与灯光动画。'
sync_day_night()
