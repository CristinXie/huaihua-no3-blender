# SPDX-License-Identifier: GPL-3.0-or-later
# The rotor islands come from the full original geometry. Place the rotation
# origin at the spindle centre, leaving the cage, axle and bracket in place.
def take_rotor(source,center,axis,wall,name,room):
 center=Vector(center)
 def take(bm):
  d=source.data;transform=source.matrix_world
  def blade(v):
   q=transform@v.co-center
   dist=q[axis];q[axis]=0
   if wall:return abs(abs(dist)-.0085)<.000033 and .023<q.length<.244
   return min(abs(dist),abs(dist-.012))<.000033 and .024<q.length<.624
  verts=[v for v in bm.verts if blade(v)]
  index={v:i for i,v in enumerate(verts)}
  polys=[f for f in bm.faces if all(v in index for v in f.verts)]
  assert len(verts)==30 and len(polys)==21,(name,center,len(verts),len(polys),source.name)
  assert len(set(p.material_index for p in polys))==1
  m=bpy.data.meshes.new(name)
  m.from_pydata([tuple(transform@v.co-center)for v in verts],[],[tuple(index[v]for v in f.verts)for f in polys])
  m.materials.append(d.materials[polys[0].material_index]);m.update()
  o=link(unlinked(m,name));o.location=center
  bevel=o.modifiers.new('压边','BEVEL');bevel.width=.0019;bevel.segments=2;bevel.limit_method='ANGLE'
  bmesh.ops.delete(bm,geom=verts,context='VERTS')
  mark(o,room,'壁扇'if wall else'吊扇','旋转')
  o['转轴']=axis
  k='fans'if wall else str(room)+'s'
  speed=1 if wall else 1.+.027*((room+ord(name[-1]))%5-2)
  o['相对转速']=speed
  drive(o,'rotation_euler',k,f'-(frame-1)*V*{tau*speed/(sc.render.fps*60):.12f}',axis)
 edit(source,take)
def spinners():
 for room,ref,xs,ys,z,front,xc,dh,ph in [
   (204,'204 · 吊灯',1.34,[-1.583,1.52],3.355,'204 · 班级布置与课程表',3.155,4.322,2.715),
   (203,'203 · 吊灯',1.414,[-1.444,1.468],3.324,'203 · 木讲台与诗文板书',3.527,4.312,2.732),
   (202,'202 · 照明',1.39,[-1.438,1.516],3.293,'202 · 前墙、灯带',3.553,4.342,2.766)]:
  zone(path(room,'吊扇与壁扇'))
  source=pickobj(ref);c=1
  for xx in [-xs,xs]:
   for yy in ys:
    take_rotor(source,pos(room,xx,yy,z-.316),2,False,f'{room} · 吊扇叶 {c:02d}',room);c+=1
  source=pickobj(front)
  for j in (-1,1):
   take_rotor(source,pos(room,xc*j,dh-.32,ph+.226),0,True,f'{room} · 壁扇叶 {1 if j<0 else 2:02d}',room)
  if room!=202:
   source=pickobj(str(room)+' · 北窗壁扇')
   x0,h0=(-4.048-.133+.32,2.696+.226) if room==204 else (-4.062-.106+.32,.013+2.623+.226)
   take_rotor(source,pos(room,x0,0,h0),1,True,f'{room} · 壁扇叶 03',room)
 log('Ceiling and wall fans complete')
