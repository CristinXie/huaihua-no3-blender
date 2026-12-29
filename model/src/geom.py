# SPDX-License-Identifier: GPL-3.0-or-later
# Batch primitives by editable element. Model linked meshes once for large repeated details.
IDENT=(0.,0.,0.,1.,0.)
TR=IDENT
ACTIVE=None
LIB={}
OBJ=[]
RECORD=[]
FONTS={}
for nm,fn in [('kai','brush.ttf'),('bold','sans.otf'),('song','serif.otf')]:
 FONTS[nm]=bpy.data.fonts.load(str(ASSETS/fn),check_existing=True)
def local(pt,tf=None):
 x,y,z=pt;a,b,c,u,v=tf or TR;return (a+x*u-y*v,b+x*v+y*u,c+z)
def direction():return atan2(TR[4],TR[3])
@contextmanager
def frame(x=0,y=0,z=0,deg=0):
 global TR
 old=TR;pos=local((x,y,z));th=radians(deg)+direction()
 TR=(*pos,cos(th),sin(th))
 try:yield
 finally:TR=old
@contextmanager
def absolute():
 global TR
 old=TR;TR=IDENT
 try:yield
 finally:TR=old
class MeshSet:
 def __init__(self,name,bev=0,col=None,asset=None,segments=2):
  self.name=name;self.bev=bev;self.asset=asset;self.col=col or here;self.seg=segments
  self.v=[];self.f=[];self.ms={};self.idx=[];self.smooth=[]
 def add(self,vs,fs,m,smooth=False):
  j=len(self.v);a,b,c,u,v=TR
  if TR==IDENT:self.v.extend(vs)
  else:self.v.extend((a+x*u-y*v,b+x*v+y*u,c+z) for x,y,z in vs)
  if j==0:self.f.extend(fs)
  else:self.f.extend(tuple(k+j for k in f)for f in fs)
  if type(m)==str:self.idx.extend([self.ms.setdefault(m,len(self.ms))]*len(fs))
  else:self.idx.extend(self.ms.setdefault(mm,len(self.ms))for mm in m)
  if type(smooth)==bool:self.smooth.extend([smooth]*len(fs))
  else:self.smooth.extend(smooth)
 def end(self):
  if not self.v or not self.f:return
  if len(self.idx)!=len(self.f) or len(self.smooth)!=len(self.f):raise ValueError(('Face attribute count',self.name,len(self.idx),len(self.f),len(self.smooth)))
  m=bpy.data.meshes.new(self.name)
  if self.asset:orig=(0,0,0)
  else:
   a=np.array(self.v,dtype=np.float64)
   orig=(a.min(axis=0)+a.max(axis=0))*.5
   self.v=(a-orig).tolist()
  m.from_pydata(self.v,[],self.f)
  for k in self.ms:m.materials.append(MAT[k])
  if len(self.ms)>1:m.polygons.foreach_set('material_index',np.asarray(self.idx,dtype=np.int32))
  if any(self.smooth):m.polygons.foreach_set('use_smooth',np.array(self.smooth,dtype=np.bool_))
  m.update()
  if self.asset:
   LIB[self.asset]=(m,self.bev,self.seg)
   return
  self.o=place_mesh(m,self.name,orig,0,(1,1,1),self.col,self.bev,self.seg)
def place_mesh(m,name,pos,rad,scale,col,bev=0,segments=2):
 o=link(unlinked(m,name),col)
 o.location=pos;o.rotation_euler.z=rad;o.scale=scale
 if bev:
  b=o.modifiers.new('圆角 · 边缘高光','BEVEL')
  b.width=bev;b.segments=segments;b.limit_method='ANGLE';b.angle_limit=.59
  b.harden_normals=True;b.use_clamp_overlap=True
  b.miter_outer='MITER_SHARP'
 return o
@contextmanager
def part(name,bev=0,col=None,segments=2):
 global ACTIVE
 prev=ACTIVE;o=MeshSet(name,bev,col,None,segments);ACTIVE=o
 try:yield o
 except:raise
 else:o.end()
 finally:ACTIVE=prev
@contextmanager
def asset(key,name,bev=0,segments=2):
 global ACTIVE
 prev=ACTIVE;o=MeshSet(name,bev,None,key,segments);ACTIVE=o
 with absolute():
  try:yield o
  except:raise
  else:o.end()
  finally:ACTIVE=prev
def inst(key,x,y,z,deg=0,scale=1.,name=None,col=None):
 m,bev,seg=LIB[key]
 if isinstance(scale,(float,int)):scale=(scale,)*3
 return place_mesh(m,name or m.name,local((x,y,z)),direction()+radians(deg),scale,col or here,bev,seg)
def geom(vs,fs,m,sm=False):ACTIVE.add(vs,fs,m,sm)
def face(vs,m):geom(vs,[tuple(range(len(vs)))],m)
BOXF=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
def bounds(x0,x1,y0,y1,z0,z1,m):
 geom([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],BOXF,m)
def box(x,y,z,w,d,h,m):
 a=.5*w;b=.5*d
 bounds(x-a,x+a,y-b,y+b,z,z+h,m)
def rb(x,y,z,w,d,h,deg,m):
 with frame(x,y,z,deg):box(0,0,0,w,d,h,m)
def quad(x,y,z,w,d,m):
 a=w*.5;b=d*.5;face([(x-a,y-b,z),(x+a,y-b,z),(x+a,y+b,z),(x-a,y+b,z)],m)
def area2(ps):
 return sum(x*y1-y*x1 for (x,y),(x1,y1) in zip(ps,ps[1:]+[ps[0]]))
def slab(ps,z,h,m,side=None):
 ps=list(ps)
 if area2(ps)<0:ps.reverse()
 n=len(ps);v=[(x,y,z)for x,y in ps]
 if h<=0:face(v,m);return
 v+=[(x,y,z+h)for x,y in ps]
 geom(v,[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]+[(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)],m if not side else [side,m]+[side]*n)
def extrudeXZ(ps,y,d,m):
 ps=list(ps)
 if area2(ps)<0:ps.reverse()
 n=len(ps)
 v=[(x,y-d/2,z) for x,z in ps]+[(x,y+d/2,z)for x,z in ps]
 geom(v,[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n)for i in range(n)],m)
def ramp(x0,x1,y0,y1,z0,z1,h,m):
 geom([(x0,y0,z0-h),(x1,y0,z0-h),(x1,y1,z1-h),(x0,y1,z1-h),(x0,y0,z0),(x1,y0,z0),(x1,y1,z1),(x0,y1,z1)],BOXF,m)
def incline(x0,x1,y0,y1,z0,z1,h,m):
 geom([(x0,y0,z0-h),(x1,y0,z1-h),(x1,y1,z1-h),(x0,y1,z0-h),(x0,y0,z0),(x1,y0,z1),(x1,y1,z1),(x0,y1,z0)],BOXF,m)
@lru_cache(maxsize=128)
def wheel(n):return tuple((cos(tau*i/n),sin(tau*i/n))for i in range(n))
@lru_cache(maxsize=128)
def tubeforms(n,sm=True,caps=True):
 return ([(i,(i+1)%n,(i+1)%n+n,i+n)for i in range(n)]+([tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]if caps else []),[sm]*n+([False,False] if caps else []))
def cyl(x,y,z,r,h,m,n=16,r2=None,sm=True):
 if r2 is None:r2=r
 v=[(x+a*r,y+b*r,z)for a,b in wheel(n)]+[(x+a*r2,y+b*r2,z+h) for a,b in wheel(n)]
 fs,s=tubeforms(n,sm);geom(v,fs,m,s)
def disk(x,y,z,r,m,n=48):face([(x+r*a,y+r*b,z)for a,b in wheel(n)],m)
def rod(a,b,r,m,n=8,r2=None,sm=True,caps=True):
 p=Vector(a);q=Vector(b);d=q-p
 if d.length<.000003:return
 if r2 is None:r2=r
 u=d.orthogonal().normalized();v=d.normalized().cross(u)
 off=[u*c+v*s for c,s in wheel(n)]
 vs=[tuple(p+x*r)for x in off]+[tuple(q+x*r2)for x in off]
 fs,sh=tubeforms(n,sm,caps);geom(vs,fs,m,sh)
def beam(a,b,w,d,m,roll=0):
 p=Vector(a);q=Vector(b);e=(q-p)
 if e.length<.000001:return
 e.normalize()
 u=Vector((0,0,1)).cross(e)
 if u.length<.0001:u=Vector((1,0,0))
 u.normalize()
 if roll:u.rotate(Quaternion(e,radians(roll)))
 v=e.cross(u)*(d/2);u*=w*.5
 vs=[tuple(t+s)for t in (p,q)for s in (-u-v,u-v,u+v,-u+v)]
 geom(vs,BOXF,m)
def seg(a,b,z,w,h,m):
 x,y=a;X,Y=b;dx=X-x;dy=Y-y
 if hypot(dx,dy)<.00001:return
 rb((x+X)/2,(y+Y)/2,z,hypot(dx,dy),w,h,degrees(atan2(dy,dx)),m)
def polyline(points,r,m,n=7,closed=False):
 for a,b in zip(points,points[1:]+([points[0]]if closed else [])):rod(a,b,r,m,n)
def edge(ps,z,w,h,m,closed=True):
 for a,b in zip(ps,ps[1:]+([ps[0]]if closed else [])):seg(a,b,z,w,h,m)
def rect(x,y,z,w,d,t,h,m):
 box(x,y-d/2,z,w+t,t,h,m);box(x,y+d/2,z,w+t,t,h,m)
 box(x-w/2,y,z,t,d-t,h,m);box(x+w/2,y,z,t,d-t,h,m)
def line(x0,y0,x1,y1,z,w,m):
 l=hypot(x1-x0,y1-y0)
 if l<.0001:return
 a=(y1-y0)*w/(2*l);b=(x0-x1)*w/(2*l)
 face([(x0+a,y0+b,z),(x1+a,y1+b,z),(x1-a,y1-b,z),(x0-a,y0-b,z)],m)
def stroke(ps,z,w,m,closed=False):
 for a,b in zip(ps,ps[1:]+([ps[0]]if closed else [])):line(*a,*b,z,w,m)
def rectline(x,y,z,w,d,t,m):
 quad(x,y-d/2,z,w+t,t,m);quad(x,y+d/2,z,w+t,t,m)
 quad(x-w/2,y,z,t,d-t,m);quad(x+w/2,y,z,t,d-t,m)
def arc(x,y,r,a=0,b=360,n=48,ry=None):
 return [(x+r*cos(t),y+(ry if ry is not None else r)*sin(t))for t in seq(radians(a),radians(b),n+1)]
def ring(x,y,z,r,w,m,a=0,b=360,n=56,h=0):
 ro=r+w/2;ri=r-w/2;ts=seq(radians(a),radians(b),n+1)
 if h>0:
  v=[(x+R*cos(t),y+R*sin(t),zz)for t in ts for R,zz in ((ri,z),(ro,z),(ro,z+h),(ri,z+h))]
  fs=[(i*4+j,(i+1)*4+j,(i+1)*4+(j+1)%4,i*4+(j+1)%4)for i in range(n)for j in range(4)]
  if abs(b-a)<359.999:fs.extend([(0,3,2,1),(4*n,4*n+1,4*n+2,4*n+3)])
  geom(v,fs,m)
 else:
  v=[(x+R*cos(t),y+R*sin(t),z)for t in ts for R in (ri,ro)]
  geom(v,[(i,i+1,i+3,i+2)for i in range(0,n*2,2)],m)
def frustum(x,y,z,w,d,h,w2,d2,m):
 a=w/2;b=d/2;s=w2/2;t=d2/2
 geom([(x-a,y-b,z),(x+a,y-b,z),(x+a,y+b,z),(x-a,y+b,z),(x-s,y-t,z+h),(x+s,y-t,z+h),(x+s,y+t,z+h),(x-s,y+t,z+h)],BOXF,m)
def tubepts(pts,r,m,n=8,loop=False):
 if loop and (Vector(pts[0])-Vector(pts[-1])).length<1e-5:pts=pts[:-1]
 p=[Vector(i)for i in pts];vs=[];fs=[];N=len(p);u=None
 for i,t in enumerate(p):
  d=(p[(i+1)%N if loop else min(i+1,N-1)]-p[i-1 if i or loop else 0]).normalized()
  if u is None:u=d.orthogonal().normalized()
  v=d.cross(u).normalized();u=v.cross(d).normalized()
  vs.extend(tuple(t+(u*a+v*b)*r)for a,b in wheel(n))
  if i<N-1 or loop:
   k=(i+1)%N
   fs.extend((i*n+j,i*n+(j+1)%n,k*n+(j+1)%n,k*n+j)for j in range(n))
 geom(vs,fs,m,True)
def hoopXZ(x,y,z,r,t,m,n=48):
 vs=[];fs=[]
 for i,(a,b) in enumerate(wheel(n)):
  for c,d in wheel(8):
   vs.append((x+(r+c*t)*a,y-d*t,z+(r+c*t)*b))
  k=(i+1)%n
  for j in range(8):fs.append((8*i+j,8*k+j,8*k+(j+1)%8,8*i+(j+1)%8))
 geom(vs,fs,m,True)
@lru_cache(maxsize=10)
def icoForms(level):
 bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=level,radius=1.)
 bm.verts.index_update()
 vs=[v.co[:]for v in bm.verts];fs=[tuple(v.index for v in f.verts)for f in bm.faces]
 bm.free()
 return vs,fs
def orb(x,y,z,a,b,c,m,l=2,sm=True,rough=0):
 vs,fs=icoForms(l)
 if rough:vs=[tuple((1+RNG.uniform(-rough,rough))*Vector(p))for p in vs]
 geom([(x+a*u,y+b*v,z+c*w)for u,v,w in vs],fs,m,sm)
def rounded(x,y,w,d,r,n=6):
 pts=[]
 for i,(a,b)in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
  pts+=arc(x+(w/2-r)*a,y+(d/2-r)*b,r,90*i,90*i+90,n)
 return pts
@lru_cache(maxsize=1000)
def glyph(s,f,res=4):
 d=bpy.data.curves.new('_字模','FONT');d.font=FONTS[f];d.size=1.;d.body=s;d.extrude=.01;d.resolution_u=res
 o=unlinked(d,'_型');m=o.to_mesh()
 v=np.array([u.co[:]for u in m.vertices]);ps=[p.vertices[:]for p in m.polygons]
 if len(v)==0:raise ValueError('缺字 '+s)
 dv=v.max(axis=0)-v.min(axis=0);v=(v-v.min(axis=0))/np.maximum(dv,1e-9)-.5
 o.to_mesh_clear();bpy.data.objects.remove(o,do_unlink=True);bpy.data.curves.remove(d)
 return v.tolist(),ps,float(dv[0]/max(dv[1],.001))
def txt(s,x,y,z,w,h,m='gold',font='bold',depth=.04,deg=0,roll=0,flat=False,res=4,vert=False,space=.83):
 if vert:
  for j,ch in enumerate(s):
   if ch.strip():txt(ch,x,y,z+((len(s)-1)*.5-j)*h/len(s),w,h/len(s)*space,m,font,depth,deg,roll,flat,res)
  return
 vs,ps,rat=glyph(s,font,res)
 if w==0:w=h*rat
 if h==0:h=w/rat
 a=cos(radians(roll));b=sin(radians(roll))
 with frame(x,y,z,deg):
  if flat:pts=[(u*w*a-v*h*b,u*w*b+v*h*a,t*depth)for u,v,t in vs]
  else:pts=[(u*w*a-v*h*b,-t*depth,u*w*b+v*h*a)for u,v,t in vs]
  geom(pts,ps,m)
def meshcount():
 return (sum(len(o.vertices)for o in bpy.data.meshes),sum(len(o.polygons)for o in bpy.data.meshes))
