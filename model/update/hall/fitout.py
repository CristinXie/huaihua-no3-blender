# SPDX-License-Identifier: GPL-3.0-or-later
"""Modelled recesses replace shallow facade backings at the two doors.
Only the portion in front of the back building is interpreted. All interior finishes are conjectural."""
from pathlib import Path
import bpy,sys,math,time,os,random,numpy as np,bmesh
from math import sin,cos,tan,radians,degrees,sqrt,pi,tau,atan2,floor,ceil,hypot
from mathutils import Vector, Matrix, Euler, Quaternion,geometry
from contextlib import contextmanager
from functools import lru_cache
PTH=Path(__file__).resolve().parent
ROOT=PTH.parents[1]
SRC=ROOT/'src'
ASSETS=ROOT/'assets'
exec((PTH/'metric.py').read_text(encoding='utf8'))
source=Path(D.filepath)
trial=source.name=='eastsubset.blend'
assert trial or source.name=='arrival.blend'
assert D.objects[roots[0]].data.users==1
if not trial:
 assert len(D.scenes)==9 and len(D.actions)==648
 assert C.scene.name.startswith('08  ')and C.scene.frame_current==4
 assert not D.fonts
nominal=Vector((151.48+66.117*cos(h0)-1.027*sin(h0),109.57+66.117*sin(h0)+1.027*cos(h0),4.35))
location=(float(nominal.x)+12.14*sin(ang),float(nominal.y)-12.14*cos(ang),4.35)
def note(*x):print('HALL',*x,flush=True)
MAT={m.name.rsplit('  ·  ',1)[-1]:m for m in D.materials if '  ·  'in m.name}
RNG=random.Random(1957)
def seq(a,b,n):return [a+(b-a)*i/(n-1)for i in range(n)]
created=[]
here=D.collections['02   知味堂 · 正立面']
parent=next(c for c in D.collections if here.name in c.children)
def collection(name):
 c=D.collections.new(name)
 parent.children.link(c);c.color_tag='COLOR_04'
 return c
exterior=collection('03   门前宣传栏与不锈钢玻璃门')
lobby=collection('04   知味堂前厅 · 推定布置')
counter=collection('05   取餐窗口与回收台 · 示意')
seats=collection('06   前厅座席与餐具 · 示意')
def link(ob,col=None):
 (col or here).objects.link(ob);created.append(ob);return ob
def unlinked(d,n):return D.objects.new(n,d)
exec((SRC/'geom.py').read_text(encoding='utf8'))
exec((SRC/'letter.py').read_text(encoding='utf8').split('def pin(')[0])
def rgb0(h):return tuple(((int(h[k:k+2],16)/255+.055)/1.055)**2.4 for k in [0,2,4])+(1.,)
def paint(id,desc,c,r=.54,metal=0.,lit=0.,tile=None,grain=False):
 m=D.materials.new('知味前厅 · '+desc+'  ·  ft_'+id)
 m.diffuse_color=rgb0(c);m.use_nodes=True
 nt=m.node_tree;linker=nt.links.new
 bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=rgb0(c);bs.inputs['Metallic'].default_value=metal
 bs.inputs['Roughness'].default_value=r
 if lit:
  bs.inputs['Emission Color'].default_value=rgb0(c);bs.inputs['Emission Strength'].default_value=lit
 if tile or grain:
  def make(s,x,y,name):
   n=nt.nodes.new('ShaderNode'+s);n.location=(x,y);n.label=name;return n
  g=make('NewGeometry',-1561,96,'真实尺寸')
  loc=make('VectorMath',-1338,96,'一层门口');loc.operation='SUBTRACT';loc.inputs[1].default_value=location
  linker(g.outputs['Position'],loc.inputs[0])
  a=make('VectorRotate',-1098,95,'前厅方向');a.rotation_type='Z_AXIS';a.inputs['Angle'].default_value=-ang
  linker(loc.outputs[0],a.inputs['Vector'])
  tex=make('TexNoise',-869,-183,'细砂');tex.inputs['Scale'].default_value=58.04 if tile else 18.926
  tex.inputs['Detail'].default_value=3.52;tex.inputs['Roughness'].default_value=.718
  linker(a.outputs[0],tex.inputs[0])
  bump=make('Bump',-265,-236,'漫反射与细微起伏');bump.inputs['Strength'].default_value=.169;bump.inputs['Distance'].default_value=.00124 if tile else .0003
  linker(tex.outputs['Fac'],bump.inputs['Height'])
  linker(bump.outputs[0],bs.inputs['Normal'])
  if tile:
   alt,grout,gap,tw=tile
   br=make('TexBrick',-796,212,'地砖接缝');br.offset=0.;br.squash=1.
   for k,v in [('Scale',1.),('Brick Width',tw),('Row Height',tw),('Mortar Size',gap),('Mortar Smooth',.042),('Color1',rgb0(c)),('Color2',rgb0(alt)),('Mortar',rgb0(grout))]:
    br.inputs[k].default_value=v
   linker(a.outputs[0],br.inputs[0])
   mix=make('MixRGB',-273,135,'石英颗粒');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.237
   linker(br.outputs[0],mix.inputs[1]);linker(tex.outputs[0],mix.inputs[2]);linker(mix.outputs[0],bs.inputs['Base Color'])
 MAT['F'+id]=m
paint('cream','石白釉面','EDECE4',.355)
paint('mint','青瓷砖','BDDBCF',.394)
paint('trim','深青色金属框','234951',.434,.29)
paint('sea','青蓝釉面','3E817D',.384)
paint('oak','山毛榉色木饰','B67945',.482)
paint('clear','乳白色桌面','F3EDDD',.353,grain=True)
paint('teak','米金色木格栅','D39E64',.46)
paint('metal','磨砂不锈钢','B1B9BD',.298,.721,grain=True)
paint('polish','冲压餐盘','C4CAC8',.227,.809)
paint('pt','印刷深蓝','25435C',.66)
paint('blue','湖蓝','4B86AE')
paint('cyan','湖蓝浅色','DDEEEF')
paint('spice','胡萝卜橙','D87A37')
paint('maize','谷物黄','ECC358')
paint('chili','西红柿红','C44537')
paint('pea','青菜绿','81AB5E')
paint('back','窗内墙面','9FAFAA')
paint('arm','坐凳外壳','307887',.317)
paint('rim','坐凳包边','539DA1',.287)
paint('ink','不锈钢黑边','253137',.449,.316)
paint('lamp','暖白漫射灯管','FFFAE9',.31,.0,6.8)
paint('menu','灯箱文字','FDF9E6',.68,.0,.653)
paint('aisle','浅灰防滑地砖','C6C7BE',.418,tile=('D5D2CD','767F7F',.00159,.5))
paint('slip','深灰防滑砖','6D7876',.512,tile=('879290','47524D',.00232,.25))
def clear_old_facade():
 wall=D.objects[roots[0]]
 mat=hi@wall.matrix_world
 inv=mat.inverted()
 for v in list(wall.data.vertices)[:4]:
  vt=mat@v.co;assert abs(vt.z+.021)<.002
  vt.z=3.479
  v.co=inv@vt
 wall.data.update()
 for i,name in enumerate(roots[1:]):
  ob=D.objects[name]
  bm=bmesh.new();bm.from_mesh(ob.data);bm.verts.ensure_lookup_table()
  old=len(bm.verts);M=hi@ob.matrix_world;I=M.inverted()
  if i==0:
   remove=list(bm.verts)[80:-8]
   assert all(-.616<(M@v.co).y<-.529 and abs((M@v.co).x)<3.96 for v in remove)
  else:
   remove=[]
   for v in list(bm.verts)[:8]:
    co=M@v.co
    if co.z>.04:co.z=.064
    v.co=I@co
   done=set()
   for v in list(bm.verts)[24:]:
    if v in done:continue
    same={v};q=[v]
    while q:
     u=q.pop()
     for e in u.link_edges:
      w=e.other_vert(u)
      if w not in same:same.add(w);q.append(w)
    done.update(same)
    if min((M@u.co).z for u in same)<3.452:
     assert max((M@u.co).z for u in same)<3.71
     remove.extend(same)
  bmesh.ops.delete(bm,geom=remove,context='VERTS')
  bm.to_mesh(ob.data);bm.free();ob.data.update()
  assert not ob.data.validate()
  note('trim',name,old,len(ob.data.vertices))
  if i:ob.name=name.replace('玻璃门扇与门楣','门前石阶与门楣')
clear_old_facade()
for group in ['board','joinery','dining','detail']:
 exec(compile((PTH/(group+'.py')).read_text(encoding='utf8'),str(PTH/(group+'.py')),'exec'),globals())
with frame(*location,degrees(ang)):
 here=exterior
 newspaper()
 with frame(0,0,.064):
  portals()
  here=lobby;foyer()
  here=counter;serving()
  here=seats;dining_sets()
  here=lobby;accessories()
C.view_layer.update()
for f in list(D.fonts):
 assert not any(o.type=="FONT" and o.data.font==f for o in D.objects)
 note("outline typeface",f.name,f.users)
 D.fonts.remove(f,do_unlink=True)
for ob in created:
 if ob.type=='MESH':
  mesh=ob.data
  assert not mesh.validate(),mesh.name
  assert all(m for m in mesh.materials)
 ob['场所']='知味堂一层'
 ob['取材']='按照片推定的宣传栏与前门细节'if ob.users_collection[0]==exterior else '由入口尺度延伸的前厅示意，未见室内实景。'
note('new objects',len(created),'mesh data',len({o.data for o in created if o.type=='MESH'}),'facts',len(D.objects),len(D.meshes),len(D.materials))
exec(compile((PTH/'power.py').read_text(encoding='utf8'),str(PTH/'power.py'),'exec'),globals())
exec(compile((PTH/'save.py').read_text(encoding='utf8'),str(PTH/'save.py'),'exec'),globals())
