# SPDX-License-Identifier: GPL-3.0-or-later
"""Details along the north edge of the square. The bust is an unlabelled placeholder based on our own campus sculpture set."""
import bpy,math,sys
from pathlib import Path
from mathutils import Vector
D=bpy.data;C=bpy.context
root=Path(__file__).resolve().parent
def mat(end):return next(m for m in D.materials if m.name.endswith('  ·  '+end))
def seat_mesh():
 # Lathed, capped, with a slight weathered edge to the granite coping.
 me=D.meshes.new('广场北缘 · 圆形石凳与树池')
 for m in ['granite','steps','slate','treeLawn']:me.materials.append(mat(m))
 prof=[(.969,0.,2),(.981,.011,0),(.981,.269,0),(1.019,.281,1),(1.042,.297,1),(1.042,.361,1),(1.027,.378,1),(.856,.378,1),(.832,.356,0),(.832,.267,3)]
 N=56
 verts=[];faces=[];slots=[]
 for r,h,m in prof:
  for j in range(N):
   a=math.tau*j/N;verts.append((r*math.cos(a),r*math.sin(a),h))
 faces.append(tuple(reversed(range(N))));slots.append(2)
 for i in range(len(prof)-1):
  for j in range(N):
   a=i*N+j;b=i*N+((j+1)%N)
   faces.append((a,b,b+N,a+N));slots.append(prof[i][2])
 faces.append(tuple(range(N*(len(prof)-1),N*len(prof))));slots.append(3)
 me.from_pydata(verts,[],faces);me.polygons.foreach_set('material_index',slots);me.update()
 assert not me.validate()
 return me
def add_foreground(trial):
 col=D.collections.new('02   广场北沿 · 铜像与树荫')
 D.collections['庭荫与照明'].children.link(col)
 col.color_tag='COLOR_04'
 seat=seat_mesh()
 base=2.328
 entries=[(-59.942,142.26,7.96,.891,1.073,'桂树 · 近景 2',1.073),(-67.944,143.011,6.554,.808,-.479,'桂树 · 近景 1',1.),(-72.138,143.185,7.169,.755,.817,'桂树 · 近景 2',1.031)]
 if trial==2:entries=[(-60.338,142.76,7.197,.909,1.112,'桂树 · 近景 2',1.064),(-67.41,143.063,6.639,.713,.749,'桂树 · 近景 1',1.),(-71.619,143.22,6.773,.774,-.453,'桂树 · 近景 2',.974)]
 for j,(x,y,h,w,a,key,r) in enumerate(entries):
  def obj(n,me,loc,sc=1.):
   ob=D.objects.new(n,me);col.objects.link(ob)
   ob.location=loc;ob.scale=(sc,sc,sc);return ob
  box=obj('广场北侧 · 树池 %02d'%(j+1),seat,(x,y,base));box.scale.x=box.scale.y=r
  top=obj('广场北侧 · 桂树 %02d'%(j+1),D.meshes[key],(x,y,base+.247))
  top.scale=(w*h*.1,w*h*.1,h*.1);top.rotation_euler.z=a
  for t in range(7):
   q=math.tau*(t/7)+.431*j
   ob=obj('广场北侧 · 修剪冬青',D.meshes['常绿灌木 · 组团 '+str(1+(t+j)%2)],(x+.576*r*math.cos(q),y+.576*r*math.sin(q),base+.251))
   ob.rotation_euler.z=q;ob.scale=(.529*r,.527*r,.45+.089*math.cos(q*3))
 # The pose, plinth and details are deliberately generic. No identity or inscription is inferred.
 original=D.objects['石质基座与人物胸像 01']
 statue=original.copy()
 statue.name='广场 · 铜像与石座（示意）';col.objects.link(statue)
 bottom=min(x[2]for x in original.bound_box)
 statue.location=(-63.826,141.866,base-bottom*1.018);statue.scale=(.867,.867,1.018)
 # Warm rubbed bronze in the highlights, darker oxide in the folds.
 for sl in statue.material_slots:
  if sl.material.name.endswith('  ·  statue'):
   fresh=sl.material.copy();fresh.name='广场铜像 · 暗金铜锈';sl.link='OBJECT';sl.material=fresh
   b=fresh.node_tree.nodes.get('Principled BSDF')
   b.inputs['Roughness'].default_value=.332
   b.inputs['Metallic'].default_value=.774
   for nt in fresh.node_tree.nodes:
    if nt.type=='VALTORGB':
     nt.color_ramp.elements[0].color=(.054,.027,.008,1.);nt.color_ramp.elements[-1].color=(.492,.305,.11,1.)
 statue['校准说明']='照片 6 下缘只见顶部。采用校园通用铜像轮廓，人物身份与铭牌内容未知。'
 C.view_layer.update()
 print('PLAZA',len(col.objects),[(ob.name,list(round(n,3)for n in ob.dimensions))for ob in col.objects if ob.name.startswith(('广场 · 铜像','广场北侧 · 桂树'))],flush=True)
 return col
def movie_foreground(col):
 # As in the original evening scene, the materials resolve to the existing animated palette.
 import collections
 film=next(s for s in D.scenes if s.name.startswith('05 '))
 dest=next(c for c in film.collection.children_recursive if c.name.startswith('庭荫与照明.'))
 tmp=D.collections.new('05 · 广场北沿 · 铜像与树荫');dest.children.link(tmp)
 def base(s):return s[:-4] if s[-4:-3]=='.'and s[-3:].isnumeric()else s
 opts=collections.defaultdict(collections.Counter)
 for ob in film.objects:
  for m in ob.material_slots:
   if m.link=='OBJECT'and m.material:opts[base(m.material.name)][m.material]+=1
 for first in list(col.objects):
  duplicate=first.copy();duplicate.name='05 · '+first.name;tmp.objects.link(duplicate)
  duplicate['实景模型']=first.name
  for m in duplicate.material_slots:
   if m.material and base(m.material.name)in opts:
    chosen=opts[base(m.material.name)].most_common(1)[0][0];m.link='OBJECT';m.material=chosen
  assert not any(sl.material is None for sl in duplicate.material_slots)
 print('MOVIE',dest.name,len(tmp.objects),flush=True)
def run_trial(v):
 s=C.scene;add_foreground(v)
 s.camera=next(o for o in s.objects if o.name.startswith('07 · 06  广场'))
 s.render.resolution_x=1368;s.render.resolution_y=1824;s.render.resolution_percentage=61
 s.render.use_border=True;s.render.border_min_x=0.;s.render.border_max_x=1.;s.render.border_min_y=0.;s.render.border_max_y=.345
 s.render.use_crop_to_border=True;s.cycles.samples=4;s.cycles.denoising_prefilter='FAST'
 s.render.filepath=str(root/('north%d.png'%v));bpy.ops.render.render(write_still=True)
def save(v):
 assert Path(D.filepath).name=='refined.blend'
 assert C.scene.name.startswith('08  ')and C.scene.frame_current==4
 new=add_foreground(v);movie_foreground(new)
 info=D.texts['00  实景修订 · 阅读我.txt']
 info.from_string(info.as_string().replace('远景建筑仅作环境参照。','第 6 张照片下缘的铜像仅见顶部，采用未署名的校园胸像示意。远景建筑仅作环境参照。'))
 for s in D.scenes:
  if int(s.name[:2]) in (1,6,7,8):assert '广场 · 铜像与石座（示意）'in s.objects
 assert not bpy.utils.blend_paths(absolute=True,packed=False)
 out=Path(D.filepath).parent/'campus.blend';temp=out.with_name('replaza.blend')
 C.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(temp),compress=True,relative_remap=False)
 assert temp.stat().st_size>211000000
 temp.replace(out)
 print('PLAZA READY',out,out.stat().st_size,flush=True)
arg=sys.argv[sys.argv.index('--')+1:]
if '--publish' in arg:save(int(arg[0]))
else:run_trial(int(arg[0]))
