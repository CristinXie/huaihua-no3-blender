# SPDX-License-Identifier: GPL-3.0-or-later
"""Retain the originals of the complete teaching block, court, controls and
interior light fixtures. Model stand and perimeter planting for this edition."""
for s in list(bpy.data.scenes):
 if s!=sc:bpy.data.scenes.remove(s)
frames={2,8,9,10,11,12,13,29,39,40,41,42,43,44,45,46,47,48,49,57,58,60,61,62,63}|set(range(66,109))
orig={m.frame:m.camera for m in sc.timeline_markers if m.camera}
kept={orig[f]for f in frames}
for m in list(sc.timeline_markers):
 if m.frame not in frames:sc.timeline_markers.remove(m)
for k,c in C.items():
 if k not in (1,2,10,12,13,15,16,17,18):sc.collection.children.unlink(c)
destroy=[]
for k in (2,10,12,13,15,16,17,18):
 for a in C[k].all_objects:
  if a.type=='CAMERA':
   if a not in kept:destroy.append(a)
  elif a.type=='LIGHT'and a.data.type!='SUN':
   x,y,z=a.location
   if not(-96.<x<22. and 113.<y<166.):destroy.append(a)
  elif k==2 and a.name.startswith('东侧 · 图书馆方向'):destroy.append(a)
  elif k==10:
   x,y,z=a.location
   if x< -90.6 or x>10.82 or y<84.991 or y>148.06 or z<2.17 or z>4.12:
    destroy.append(a);continue
   if '近景'in a.data.name and len(a.data.vertices)>50000:
    # Tree families already supplied in two native mesh resolutions.
    prefix=a.data.name.split(' · ')[0]+' · 组团 '
    options=sorted([d for d in bpy.data.meshes if d.name.startswith(prefix)],key=lambda t:t.name)
    if not options:options=[m for m in bpy.data.meshes if m.name.startswith('桂树 · 组团')]
    if options:a.data=options[rng.randrange(len(options))]
bpy.data.batch_remove(destroy)
purge()
log('CROP',len(destroy),'removed',len(sc.objects),'objects',len(bpy.data.meshes),'meshes')
# The model base is a separate, unambiguous presentation element. It is
# disconnected from the actual walls so hidden room work stays local.
baseCol=col('00   主楼展示底座',sc.collection,4)
def panel(name,x,y,z,w,d,h,mat,edge=.035):
 vs=[(i*w/2,j*d/2,k*h)for k in [0,1]for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 fs=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4)for i in range(4)]
 mesh=bpy.data.meshes.new(name);mesh.from_pydata(vs,[],fs);mesh.materials.append(MAT[mat]);mesh.update()
 a=obj(name,mesh,baseCol);a.location=(x,y,z)
 if edge:fillet(a,edge,3)
 return a
panel('主楼底板 · 深青底沿',-35.5,126.5,-.03,124.,96.,1.3,'plinth',.275)
panel('主楼底板 · 亚光铜边',-35.5,126.5,1.237,123.76,95.76,.18,'brass',.068)
panel('主楼台基 · 浅石材',-35.5,126.5,1.37,123.54,95.54,.794,'pave',.142)
panel('楼后缓坡 · 庭荫带',-35.5,168.716,2.156,110.42,8.52,.16,'lawn',.076)
panel('西侧绿带',-94.,126.4,2.159,4.651,91.72,.128,'lawn',.059)
panel('东翼绿带',23.08,126.4,2.159,4.236,91.72,.128,'lawn',.059)
panel('临广场石材',-35.5,81.305,2.159,111.67,2.457,.044,'concrete',.02)
for j,y in enumerate((165.021,172.34)):
 panel('楼后石缘带 %d'%(j+1),-35.5,y,2.31,110.41,.123,.073,'stone',.018)
# The rear row creates an outlook through the north classroom windows.
plants=unique('J1',C[10].children)
sampletrees=sorted({o.data for o in plants.all_objects if '组团'in o.data.name and '灌木'not in o.data.name},key=lambda o:o.name)
assert len(sampletrees)>0,[(o.name,o.data.name,len(o.data.vertices))for o in list(plants.all_objects)[:4]]
rowTrees=col('北窗外 · 庭荫带',plants,4)
if sampletrees:
 for j in range(13):
  proto=sampletrees[(j*17+3)%len(sampletrees)]
  u=obj('北窗外 · 树荫 %02d'%(j+1),proto,rowTrees)
  u.rotation_euler=(0,0,rng.uniform(-pi,pi));s=rng.uniform(1.02,1.304);u.scale=(s*.841,s*.84,s)
  u.location=(-85.14+8.31*j,168.71+rng.uniform(-.55,.62),2.313)
log('ENV',len(C[10].all_objects),'plantings',len(C[13].all_objects),'fixtures')
# A matte shadow receiver rolls up behind the model and out to both sides.
# This is part of the display stand. It cannot get selected by accident.
def receiver():
 c=col('00   展台 · 承影面',baseCol,4)
 m=bpy.data.materials.new('承影面 · 浅石灰')
 m.use_nodes=True;m.diffuse_color=(.672,.706,.692,1.0);m.roughness=.86
 nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
 bs.inputs['Base Color'].default_value=m.diffuse_color;bs.inputs['Roughness'].default_value=m.roughness
 bs.inputs['Specular IOR Level'].default_value=.092
 # Quad strips reach a tangent at both ends for a clean elevation background.
 ring=[(236.,-.045)]
 for j in range(1,25):
  a=j*pi/48;ring.append((236.+57.*sin(a),-.045+57.*(1.-cos(a))))
 ring.append((293.,156.))
 # Larger than the model so even shallow angles from classroom windows see it.
 n=88;verts=[(-35.5+rho*cos(j*2*pi/n),126.5+rho*sin(j*2*pi/n),h) for rho,h in ring for j in range(n)]
 faces=[tuple(range(n))]
 for k in range(len(ring)-1):
  for j in range(n):
   a=k*n+j;b=k*n+(j+1)%n;faces.append((a+n,b+n,b,a))
 mesh=bpy.data.meshes.new('圆形无缝承影面');mesh.from_pydata(verts,[],faces);mesh.materials.append(m);mesh.update()
 for f in mesh.polygons:f.use_smooth=True
 o=obj('展台 · 承影面与无缝圆弧',mesh,c)
 o.hide_select=True;o.visible_diffuse=False;o.visible_shadow=False
 o.hide_viewport=True
 # Keep the curved portion in studio elevations, allow ordinary sky views elsewhere.
 # Hide the distant wrap in low perspective views by moving just the outer rim down.
 keybase=o.shape_key_add(name='展台',from_mix=False)
 keyday=o.shape_key_add(name='水平地平线',from_mix=False)
 for i,p in enumerate(keyday.data):
  if i>=n:p.co.z=-.045
 for fr,v in [(1,0.),(2,1.),(4,0.),(5,1.),(6,0.),(8,1.)]:
  keyday.value=v;keyday.keyframe_insert('value',frame=fr)
 for fc in mesh.shape_keys.animation_data.action.fcurves:
  for kp in fc.keyframe_points:kp.interpolation='CONSTANT'
 # Extend the flat apron far enough to fill the horizon through classroom glass.
 for p in list(keyday.data)[-n:]:
  p.co.x=(p.co.x+35.5)*4.1-35.5;p.co.y=(p.co.y-126.5)*4.1+126.5
 for p in list(keyday.data)[-2*n:-n]:
  p.co.x=(p.co.x+35.5)*1.49-35.5;p.co.y=(p.co.y-126.5)*1.49+126.5
 return o
backdrop=receiver()
C[18].name='18   楼上 · 教室与回廊机位'
