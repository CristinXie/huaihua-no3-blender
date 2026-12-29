# SPDX-License-Identifier: GPL-3.0-or-later
"""Recoverable, individually selectable seating. Preserve four distinctive
rooms. For ordinary classrooms install the same model of adjustable desk at
the original indexed chair positions. All coordinates are native metres."""
dg=bpy.context.evaluated_depsgraph_get()
pool=[o for o in W.all_objects if o.type=='MESH']
names={o.name:o for o in pool}
def detail_mesh(k,style):
 no=204 if style=='蓝色'else 203
 a=names[f'{no} {k} 01']
 m=bpy.data.meshes.new_from_object(a.evaluated_get(dg),preserve_all_data_layers=True,depsgraph=dg)
 m.name='分体 · '+k+'  /  '+style
 return m
# Finish the feet and attach the wire book rack to both uprights before
# creating the shared beveled geometry. The writing height stays unchanged.
def add_fittings(mesh):
 import bmesh
 bm=bmesh.new();bm.from_mesh(mesh)
 metal=next(i for i,m in enumerate(mesh.materials) if m.name.endswith('steel'))
 pipe=next(i for i,m in enumerate(mesh.materials) if m.name.endswith('pipe'))
 def fixture(point,dims,index):
  verts=bmesh.ops.create_cube(bm,size=1.)['verts']
  for v in verts:
   v.co=Vector(tuple(j+h*k for j,h,k in zip(point,dims,v.co)))
   for face in v.link_faces:face.material_index=index
 for x in [-.267,.267]:
  # Collar around the height-adjustment foot and a stamped side strip
  # linking the three rails of the wire carrier to the square leg.
  fixture((x,.043,.0815),(.052,.096,.036),metal)
  fixture((x,.026,.176),(.019,.268,.018),pipe)
  fixture((x,.154,.220),(.016,.018,.101),pipe)
  fixture((x,.056,.176),(.057,.034,.032),metal)
 bm.to_mesh(mesh);bm.free();mesh.update()
def ground(no):
 return .0032 if no==210 else (.0022 if no%100>=9 else .0002)
for mesh in {names[f'{n} 课桌 01'].data for n in special}:
 low=min(v.co.z for v in mesh.vertices)
 assert .0089<low<.0091,(mesh.name,low)
 chosen=[v for v in mesh.vertices if abs(v.co.z-low)<.000005]
 assert len(chosen)==16,(mesh.name,len(chosen))
 for v in chosen:v.co.z=0.
 mesh.update()
 add_fittings(mesh)
bpy.context.view_layer.update()
kit={(k,style):detail_mesh(k,style)for k in ('课桌','座位')for style in ('蓝色','木色')}
# Compact shared geometry. The front and rear walls, window lights and
# classroom installations are untouched by this operation.
consoles=sorted({o.data for o in pool if o.data.name.startswith('课本、笔记与水杯 ')},key=lambda m:m.name)
assert len(consoles)>=20
# These are the independent geometries already used in 204 and 202.
consoles=[m for m in consoles if not m.name.endswith(' 1')]
def get_key(o):
 if o.data.name.startswith('课桌椅 · 四组八列'):return 'bank'
 if o.name.endswith(' · 学生文具'):return 'items'
 if o.data.name.startswith('标准教室 · 前后黑板'):return 'fixtures'
 return ''
old=collections.defaultdict(dict)
for o in pool:
 kind=get_key(o)
 if kind:
  num=numfor(o);assert num not in special and kind not in old[num],(num,kind,o.name)
  assert (o.location-xy(num,0,0)).length<.016,(o.name,xy(num,0,0),o.location)
  old[num][kind]=o
assert len(old)==51 and all(len(v)==3 for v in old.values()),(len(old),collections.Counter(k for v in old.values()for k in v))
log('PROTOTYPES',[(m.name,len(m.vertices))for m in kit.values()],len(consoles),'desk arrangements')
def attach(a,desk):
 mat=a.matrix_world.copy();dm=desk.matrix_world.copy()
 a.parent=desk;a.matrix_parent_inverse=Matrix.Identity(4)
 a.matrix_basis=dm.inverted()@mat
def tag(a,no,k,what):
 a['教室']=int(no);a['席号']=int(k);a['座位部件']=what
def move_to(o,container):
 for x in list(o.users_collection):x.objects.unlink(o)
 container.objects.link(o)
def info(d,no,n):
 tag(d,no,n,'课桌')
 d['编组']=f'{no} / {n:02d}'
# Separate top-level floor collections ensure that a row remains easy to
# find after selecting a classroom or searching by room and desk number.
def make_rows(no,style):
 group=col(f'{no}   逐席编辑 · {style}',None,6 if style=='蓝色'else 2)
 group['教室']=no;group['编排']='从教室后排开始计数。朝向黑板时，由左往右。'
 rows=[col(f'{no}  第 {j+1} 排   /   {8*j+1:02d}–{8*j+8:02d}',group,4)for j in range(7)]
 return group,rows
def make_links(parent,no):
 x=col(f'{no}   设备、黑板与门窗',parent,3)
 f=no//100
 for a in list(floors[f].all_objects):
  if a.type!='MESH' or a.name.endswith(' · 学生文具'):continue
  if (a.name.startswith(f'{no} · ')and not a.name.endswith(' · 56席'))or a==old[no]['fixtures']:
   move_to(a,x)
 if no%100>=9:old[no]['fixtures'].name=f'{no} · 教室设施'
def root_move():
 # Relocate the five loose bags that otherwise constrict the primary aisle.
 # Narrow side sits parallel to the metal desk frame, at its actual scale.
 bags=[o for o in floors[2].all_objects if '书包'in o.name and 158.23<o.matrix_world.translation.y<159.28]
 assert len(bags)==5,len(bags)
 for b in bags:
  x=b.matrix_world.translation.x
  paired=[]
  for o in pool:
   if ' 课桌 'not in o.name or o.location.z>7.4:continue
   pts=[o.matrix_world@Vector(v)for v in o.bound_box]
   a0=min(v.x for v in pts);a1=max(v.x for v in pts);y=min(v.y for v in pts)
   if a0<x<a1 and 159.<y<159.324:paired.append(y)
  assert len(paired)==1,(b.name,paired)
  b.rotation_euler=(0,0,0);b.location.y=paired[0]-.159
 bpy.context.view_layer.update()
 return bags
bags=root_move()
allseats={};specialnote=0;packs=0
for no in special:
 t=names[f'{no} 课桌 01'];style='木色'if '木色'in t.data.name else '蓝色'
 group,rows=make_rows(no,style)
 # Use the original axes for notes and packs, then bind to the desk without
 # changing the world-space geometry, even for the east wing.
 desks={k:names[f'{no} 课桌 {k:02d}']for k in range(1,57)}
 allseats[no]=desks
 for k,desk in desks.items():
  ch=names[f'{no} 座位 {k:02d}'];c=rows[(k-1)//8]
  info(desk,no,k);tag(ch,no,k,'座椅')
  attach(ch,desk);move_to(desk,c);move_to(ch,c)
  display={204:f'桌面 · 第 {k:02d} 席',203:f'203 桌面练习 {k:02d}',202:f'202 课本与笔记 {k:02d}',210:f'210 地理讲义 · 第 {k:02d} 席'}[no]
  if display in names:
   note=names[display];assert (note.location-desk.location).length<.014,(no,k)
   attach(note,desk);move_to(note,c);tag(note,no,k,'桌面');specialnote+=1
   if no==204:note.name='204 '+note.name
 for a in pool:
  if a.parent or not a.data.name.startswith(('帆布书包','210 · 背包款式'))or numfor(a)!=no:continue
  k=min(desks,key=lambda j:(desks[j].location-a.location).length_squared)
  assert (desks[k].location-a.location).length<.73,(a.name,no,k)
  attach(a,desks[k]);tag(a,no,k,'书包');move_to(a,rows[(k-1)//8]);packs+=1
  if no==204:a.name=f'204 书包 {k:02d}'
  if no==210 and k in (50,51):
   a.location.x=(.485 if k==50 else -.485)
   a.location.y=(.145 if k==50 else -.254)
   a.rotation_euler.z=radians(92.5 if k==50 else -85.)
  a.location.z=.0011
 # Keep the chair back from grazing the neighbouring writing surface.
 # Turn two packs parallel to the desk legs, in offset positions.
 for k,desk in desks.items():
  desk.location.z=layout[no][2]+ground(no)
  if no==210 and k==32:names[f'{no} 座位 32'].location.y=-.293
 floors[2].children.link(group)
log('PRESERVE',sum(map(len,allseats.values())),'seats',specialnote,'notebooks',packs,'bags')
# A dedicated collection for every classroom. Object origins are at each
# student's position on the finished floor. Children use the axis of that desk.
new_count=0;new_notes=0;discard=[];templates=[]
xvals=(-3.365,-2.697,-1.422,-.754,.553,1.221,2.46,3.129)
for no,rec in sorted(old.items()):
 bank=rec['bank'];rowid=no//100
 f,east=rowid,(no%100>8)
 style='蓝色'if'蓝色'in bank.data.name else'木色'
 discard.extend([bank,rec['items']])
 group,rows=make_rows(no,style)
 make_links(group,no)
 ss={}
 # Small, independent offsets leave realistic gaps without allowing adjacent
 # desks to overlap at the narrower paired positions in the eastern return.
 local_rng=random.Random(95219+no*3169)
 schedule=list(range(len(consoles)))
 local_rng.shuffle(schedule)
 for j,y in enumerate(np.linspace(-3.04,2.03,7)):
  for i,x in enumerate(xvals):
   k=j*8+i+1
   desk=obj(f'{no} 课桌 {k:02d}',kit['课桌',style],rows[j]);info(desk,no,k)
   delta=.00047 if east else .0044
   dx=x*(.94 if east else 1.)+local_rng.uniform(-delta,delta)
   dy=y+local_rng.uniform(-.0019,.0019)
   pitch=.20 if east else .68
   desk.location=xy(no,dx,dy,ground(no))
   desk.rotation_euler=(0,0,radians(layout[no][3]+local_rng.uniform(-pitch,pitch)))
   ss[k]=desk
   ch=obj(f'{no} 座位 {k:02d}',kit['座位',style],rows[j]);tag(ch,no,k,'座椅')
   ch.parent=desk;ch.location=(local_rng.uniform(-.011,.011),local_rng.uniform(-.323,-.315),0.)
   ch.rotation_euler.z=radians(local_rng.uniform(-.93,.93))
   new_count+=1
   if (k*11+no*7+j)%17 not in (0,1,2):
    if k%len(schedule)==0:local_rng.shuffle(schedule)
    idx=schedule[(k+no)%len(schedule)]
    m=consoles[idx]
    note=obj(f'{no} 桌面课本 {k:02d}',m,rows[j]);note.parent=desk;tag(note,no,k,'桌面')
    new_notes+=1
 allseats[no]=ss;templates.append((f,group))
# Link in one go. Avoid rebuilding the dependency graph for every chair.
bpy.data.batch_remove(discard)
for f,c in templates:floors[f].children.link(c)
bpy.context.view_layer.update()
log('FURNISH',new_count,new_notes,'all desks',sum(len(v)for v in allseats.values()))
assert new_count==2856 and len(allseats)==55
# Delete only empty grouping remnants left behind by the regrouped furniture.
for _pass in range(4):
 free=[c for c in bpy.data.collections if not c.children and not c.objects and not c.use_fake_user]
 if not free:break
 bpy.data.batch_remove(free)
