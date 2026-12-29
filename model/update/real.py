# SPDX-License-Identifier: GPL-3.0-or-later
"""Photo survey revision, applied to an in-memory copy of HH3-Edition.
+X is the long axis of the main pitch. No runtime dependencies in the deliverable.
"""
from pathlib import Path
U=Path(__file__).resolve().parent
ROOT=U.parent;SRC=ROOT/'src';ASSETS=ROOT/'assets'
def read(fn):return (SRC/(fn+'.py')).read_text(encoding='utf8')
exec(read('build').split('bpy.ops.wm.read_factory_settings')[0].replace('ROOT=Path(__file__).resolve().parents[1]','ROOT=U.parent'))
def rev(fn):
 p=U/(fn+'.py');log('实景校正',fn)
 exec(compile(p.read_text(encoding='utf8'),str(p),'exec'),globals())
db=bpy.data;ctx=bpy.context
sc=next(x for x in db.scenes if x.name.startswith('01  怀化三中'))
ctx.window.scene=sc
production='--master'in ARGS
if production:assert len(db.scenes)==6 and len(sc.objects)==15214 and Path(db.filepath).name=='HH3-Edition.blend'
else:assert Path(db.filepath).name=='compact.blend'
RNG=random.Random(20260819)
exec('def pick(seq)'+read('build').split('def pick(seq)')[1].split('for i,nm in enumerate([TOP')[0])
exec('here=TOP'+read('build').split('here=TOP')[1].split('for m in (')[0])
COLS={v.name:v for v in sc.collection.children}
def register_children(c,p):
 for item in c.children:
  name=p+'/'+item.name
  COLS[name]=item
  register_children(item,name)
for group in sc.collection.children:register_children(group,group.name)
exec(read('materials').split('simple("""')[0])
for mat in db.materials:
 if '  ·  ' in mat.name:MAT[mat.name.rsplit('  ·  ',1)[-1]]=mat
WIN=('win1','win2','win3','win1','win3','win4')
SEA=('sea','seab','sea','seas','sead')
exec(read('site').split('zone(TOP')[0])
exec(read('senior').split('def redwing')[0])
run('geom');run('components');run('letter')
exec(read('sports').split('def hoop_unit')[0])
exec(read('terrain').split('def townblock')[0])
exec('def townblock'+read('terrain').split('def townblock')[1].split('def street')[0].split('def outer')[0].split('\ndef perimeter')[0].split('\n zone(K+')[0].split('\ndef ')[0])
exec(read('living').split('def backstreet')[0])
exec('def poster'+read('classroom').split('def poster')[1].split('\ndef ')[0])
def discard(o):
 if isinstance(o,str):o=db.objects[o]
 db.objects.remove(o,do_unlink=True)
def strip_mesh(o,predicate):
 # Remove selected disconnected building pieces from older batched meshes.
 bm=bmesh.new();bm.from_mesh(o.data)
 rot=o.matrix_world.copy()
 killing=[v for v in bm.verts if predicate(*(rot@v.co))]
 if killing:
  bmesh.ops.delete(bm,geom=killing,context='VERTS')
  bm.to_mesh(o.data);o.data.update()
 bm.free()
def take(col):
 return next(x for x in sc.collection.children_recursive if x.name.startswith(col))
def room_mesh(n,x,y,z,angle=0,scale=1,title=None):
 mesh=db.meshes[n];LIB[n]=(mesh,0,2)
 return inst(n,x,y,z,angle,scale,name=title)
def plant(x,y,z,h,kind='樟树',width=1,detail=True,name=None):
 typ='近景' if detail else '组团'
 k=RNG.randint(1,5 if detail and kind=='樟树' else 4 if kind=='樟树' else 3)
 return room_mesh(f'{kind} · {typ} {k}',x,y,z-.023,rnd(0,360),(h/10*width,h/10*width,h/10),name)
def hedge(x,y,z,w,h,d=None):
 return room_mesh('常绿灌木 · 组团 '+str(RNG.randint(1,3)),x,y,z-.018,rnd(-7,7),(w,w*.917 if d==None else d,h),'庭荫 · 冬青')
def plate(x,y,z,w,h,b,t,m,back=None):
 if back:box(x,y+.5*t,z,w,t,h,back)
 for sign in [-1,1]:
  box(x+sign*(w-b)*.5,y,z,b,t,h,m)
  box(x,y,z+(.5+.5*sign)*(h-b),w-2*b,t,b,m)
def placard(words,x,y,z,w,h,m='castGold',font='bold',d=.058,res=4,bev=.003):
 with part(words,bev)as item:
  txt(words,x,y,z,w,h,m,font,d,res=res)
 item.o['文字']=words
 return item.o
def pane(x,y,z,w,h,glass,metal='sash',bar=.044):
 plate(x,y,z,w,h,bar,.065,metal)
 face([(x-w/2+bar*.5,y,z+bar*.5),(x+w/2-bar*.5,y,z+bar*.5),(x+w/2-bar*.5,y,z+h-bar*.5),(x-w/2+bar*.5,y,z+h-bar*.5)],glass)
def district(i):
 return G+'/'+take(f'G{i} ').name
def prefix(c,k):return [o for o in c.objects if o.name.startswith(k)]
def eframe(x=0,y=0,z=0,turn=0):return frame(*east_at(x,y,z),SANG+turn)
def back(x,y,z=0):return((x-SAX)*cos(radians(SANG))+(y-SAY)*sin(radians(SANG)),-(x-SAX)*sin(radians(SANG))+(y-SAY)*cos(radians(SANG)),z-SZ)
R=Path(db.filepath).parent
rev('surfaces')
for unit in ('east','wings','sports','science','bookshop','cameras','finish'):
 if production and unit=='finish':rev('film')
 rev(unit)
