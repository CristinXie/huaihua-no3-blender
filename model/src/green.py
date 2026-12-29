# SPDX-License-Identifier: GPL-3.0-or-later
# Native botanical geometry with shared mesh data. Small leaves and irregular crowns,
# trunk flare, whitewashed base, and a more economical second level for the far hillside.
import hashlib
def garden_materials():
 palettes={
 'camphor':('樟树',['182F25','284329','39562D','506930','627939','789344','99B35E']),
 'osmanthus':('桂树',['1A352B','244633','315031','45642B','63782F','728638','93A443']),
 'scarlet':('红枫',['4B292A','6C3033','82383C','9F4844','B85A3E','C97642','D68748']),
 'ginkgo':('银杏',['5E612A','738336','9D9235','B79D35','CEA445','E1BD59','EAC96D']),
 'plane':('悬铃木',['384530','4A6232','627932','788F43','93AB55','B0BA69','BFC978']),
 'pine':('雪松',['163427','214534','2A5340','335941','467152','5D8157','71985F']),
 'shrub':('冬青',['23402B','2E5235','3C673D','457832','60853D','85A44A','AABA54']),
 'flower':('红花檵木',['451E2D','5C2637','762E44','833950','AB4C5C','C4576C','DD8B88'])}
 for key,(cn,cols)in palettes.items():
  for i,color in enumerate(cols):
   ma=material(key+str(i),cn+' · 叶片 '+str(i+1),color,.61,spec=.21)
   nn=ma.node_tree.nodes;ll=ma.node_tree.links.new;dst=nn.get('Material Output')
   bs=nn.get('Principled BSDF');bs.inputs['Sheen Weight'].default_value=.032
   # Restrained two-sided leaf scattering
   leaf=nn.new('ShaderNodeBsdfTranslucent');leaf.location=(62,-510)
   leaf.inputs['Color'].default_value=rgba(cols[min(i+1,6)])
   mix=nn.new('ShaderNodeMixShader');mix.location=(365,0);mix.inputs[0].default_value=.134
   ll(bs.outputs[0],mix.inputs[1]);ll(leaf.outputs[0],mix.inputs[2]);ll(mix.outputs[0],dst.inputs[0]);dst.location=(613,89)
 material('limewash','树干石灰水涂层','C9C8AD',.96,noise=(33,'EFEEE6'),bump=(11,.013,.34))
 material('branch','枝干深色','473A30',.87)
 material('twig','细枝','56412D',.87)
 return palettes
def add_foliage(sprays,kind,typ=0):
 seed=RNG.getrandbits(32);nr=np.random.default_rng(seed)
 # Leaf cards are individually oriented and creased at the spine in close views.
 cloud=np.array(sprays);cnt=len(cloud)
 if not cnt:return
 if typ==0 and kind!='pine':
  leaf_cluster(cloud,kind,seed);return
 num=(101 if typ==0 else 32 if typ==1 else 34 if typ==2 else 25)
 # group related leaf orientations and colour to avoid random speckle
 centres=np.repeat(cloud,num,axis=0);count=len(centres)
 r=nr.random(count)**.34
 th=nr.uniform(0,tau,count);c=np.cos(th);s=np.sin(th)
 h=nr.uniform(-1,1,count);q=np.sqrt(1-h*h)
 x,y,z,rx,ry,rz,bias=centres.T
 core=np.column_stack((x+c*r*q*rx,y+s*r*q*ry,z+h*r*rz))
 length=nr.uniform(.106,.273,count)*(.719 if typ==0 else 1.223 if typ==1 else .502 if typ==2 else .92)
 if kind in ('pine','ginkgo'):length*=.85
 heading=th+nr.normal(.0,.71,count)
 slope=.355*h+nr.normal(.07,.48,count)
 dx=np.cos(heading);dy=np.sin(heading)
 u=np.column_stack((dx*np.cos(slope),dy*np.cos(slope),np.sin(slope)))
 tilt=nr.uniform(-1.44,1.44,count)
 if kind=='pine':tilt*=.525
 v=(np.column_stack((-dy,dx,np.zeros(count)))*np.cos(tilt)[:,None]+np.column_stack((-dx*np.sin(slope),-dy*np.sin(slope),np.cos(slope)))*np.sin(tilt)[:,None])
 thick=nr.uniform(.203,.406,count)
 if kind=='pine':thick*=.5
 width=(length*thick)[:,None]*v
 da=(length*.46)[:,None]*u
 db=(length*.598)[:,None]*u
 colors=np.clip(np.round(bias+h*.74+nr.normal(.0,.832,count)),0,6).astype(int)
 # Manually batch vertices to Blender to keep BVH and file size small.
 if typ==0:
  vs=np.stack((core-da,core-width,core+db,core+width),axis=1).reshape(-1,3)
  f=np.arange(count)[:,None,None]*4+np.array([[[0,1,2],[0,2,3]]])
  # gentle bend about the midrib
  vs[::4,2]+=.03*length;vs[2::4,2]-=.08*length;vs[1::4,2]+=.077*length;vs[3::4,2]+=.077*length
  f=f.reshape(-1,3)
  colors=np.repeat(colors,2)
 else:
  vs=np.stack((core-da,core-width,core+db,core+width),axis=1).reshape(-1,3)
  f=np.arange(count*4).reshape(-1,4)
 mats=[kind+str(i)for i in range(7)]
 geom(vs.tolist(),f.tolist(),[mats[j]for j in colors])
def branch_trunk(x,y,dz,rbase,top,kind,white=True):
 # trunk has an irregular fluted taper, roots fan into the planter.
 base=.042;x1,y1=top
 for k in range(7):
  a=k*2.397
  end=rbase*rnd(2.876,4.724)
  rod((x+cos(a)*rbase*.55,y+sin(a)*rbase*.55,.225),(x+cos(a)*end,y+sin(a)*end,-.007),rbase*rnd(.257,.489),'bark',7,.019)
 levels=[(-.211,1.67),(.035,1.42),(.246,1.12),(.742,1.058),(1.245,1.01),(1.287,1.018),(max(dz*.827,1.479),.879),(dz,.794)]
 n=11;vs=[];fs=[];cols=[]
 rr=[rnd(.91,1.117)for i in range(n)]
 for j,(z,k)in enumerate(levels):
  t=max(z/dz,0)
  for i,(c,s)in enumerate(wheel(n)):
   r=k*rbase*(.92+(.96 if j>1 else 1.831)*(rr[i]-.92)+rnd(-.026,.028))
   vs.append((x+(x1-x)*t+.049*sin(t*6.)+c*r,y+(y1-y)*t+.057*sin(t*4.)+s*r,z+(rnd(-.08,.08)if j==5 else 0.)))
   if j:
    fs.append(((j-1)*n+i,(j-1)*n+(i+1)%n,j*n+(i+1)%n,j*n+i))
    cols.append('limewash' if j<=5 and white else 'bark')
 geom(vs,fs,cols,True)
def tree_build(kind,idx,near):
 R=.189*rnd(.837,1.231)
 radius,base,wide={'camphor':(3.874,2.672,1.),'osmanthus':(3.734,2.102,1.),'scarlet':(4.083,2.406,.905),'ginkgo':(2.943,2.998,1.179),'plane':(3.976,3.004,.977),'pine':(2.946,1.795,1.286)}[kind]
 base*=rnd(.899,1.121);radius*=rnd(.844,1.067)
 o=Vector((rnd(-.18,.23),rnd(-.25,.19),base))
 branch_trunk(0,0,base,R,(o.x,o.y),kind,near or idx%3)
 sprays=[]
 def branch(a,b,r0,r1,m,n=7):
  rod(a,b,r0,m,n,r1,True,False)
 def puff(x,y,z,rx,ry,rz,bias):
  sprays.append((x,y,z,rx,ry,rz,bias))
  if near and rnd(0,1)<.76:return
  # a rough irregular core representing darker foliage
  vs,fs=icoForms(1)
  pts=[]
  for u,v,w in vs:
   t=rnd(.26,.71) if near else rnd(.275,.649)
   pts.append((x+u*t*rx,y+v*t*ry,z+w*t*rz))
  mats=[kind+str(max(0,min(6,int(bias+rnd(-1.372,.44)))))for f in fs]
  if not near:geom(pts,fs,mats,True)
 if kind=='pine':
  branch(o,(0,0,9.704),.152,.018,'bark',11)
  for i in range(16):
   h=base+.32+i*(8.147-base)/14
   d=radius*(1.-i/17.)**.719*rnd(.897,1.074)
   for j in range(7):
    t=j*tau/7+i*2.39996+rnd(-.273,.273);c=cos(t);s=sin(t)
    dd=d*rnd(.773,1.143)
    p=Vector((0,0,h)).lerp(Vector((o.x,o.y,h)),max(0,1-h/8))
    q=Vector((dd*c,dd*s,h-.201+rnd(-.181,.084)))
    branch(p,q,.061,.014,'bark')
    for v in [.38,.751,1.]:
     a=p.lerp(q,v)
     puff(a.x,a.y,a.z+.121,.329+d*.179,.369+d*.155,.26+rnd(-.046,.151),rnd(1.787,3.946))
  for z in [8.871,9.213,9.531]:puff(0,0,z,.415,.427,.748,3.043)
 else:
  n=10 if near else 9
  breeze=Vector((rnd(-.51,.48),rnd(-.719,.624),0))
  hub=o+Vector((breeze.x*.34,breeze.y*.23,1.738))
  branch(o,hub,R*.711,R*.472,'bark',10)
  for i in range(n):
   t=(i+.93)/n;ang=idx+.663+i*2.3999651+rnd(-.31,.295)
   c=cos(ang);s=sin(ang)
   H=(base+(9.093-base)*(.29+t*.733))
   r=radius*sqrt(max(.067,1.-max(0,(t-.103)*1.017)**2))*rnd(.711,.918)
   if kind=='ginkgo':r*=.932-.406*t
   end=Vector((c*r,s*r,H))+breeze*t
   start0=o.lerp(hub,max(0,t*1.441-.453)) if i>3 else o
   a=start0.lerp(end,.32)+Vector((rnd(-.281,.266),rnd(-.28,.26),.355+.46*t))
   b=o.lerp(end,.636)+Vector((rnd(-.19,.28),rnd(-.169,.28),rnd(-.13,.36)))
   branch(start0,a,R*rnd(.374,.599),.085,'bark',9)
   branch(a,b,.092,.062,'bark',8)
   branch(b,end,.068,.021,'bark')
   for j in range(5):
    th=ang+(j-2)*.766+rnd(-.21,.262)
    v=b.lerp(end,rnd(.421,.985)) if abs(j-2)<1.5 else a.lerp(b,rnd(.29,.784))
    dx,dy=cos(th),sin(th)
    dist=rnd(.529,1.182)
    p=v+Vector((dx*dist,dy*dist,rnd(.331,1.479) if j!=3 else rnd(-.768,.459)))
    p.z=min(9.196,p.z)
    start=a if (j==0 or j==4) else b
    branch(start,p,.044,.014,'branch',6)
    for k in range(5 if near else 4):
     th2=th+2.399963*k+rnd(-.283,.226)
     q=p+Vector((cos(th2)*rnd(.299,.846),sin(th2)*rnd(.339,.867),rnd(-.496,.913)))
     q.z=min(9.547,q.z)
     if near:branch(p,q,.014,.005,'twig',5)
     f=rnd(.724,1.248)
     bias=rnd(1.32,3.141)+q.z*.162
     puff(q.x,q.y,q.z,f*rnd(.623,.898),f*rnd(.61,.867),f*rnd(.521,.826),bias)
     if near and k%2==1:
      q=p.lerp(q,.47)
      puff(q.x,q.y,q.z,rnd(.607,.837),rnd(.641,.882),rnd(.327,.567),bias-.624)
 add_foliage(sprays,kind,0 if near else 1)
def hedge_build(kind,idx):
 sprays=[]
 for j in range(18):
  t=j/18
  a=2.399963*j;u=cos(a);v=sin(a)
  r=.369*sqrt(1-t)*rnd(.804,1.051)
  p=(u*r,v*r,.235+t*.528)
  rod((.036*u,.036*v,.006),p,.014,'bark',5,.005)
  sprays.append((*p,.221,.236,.226,rnd(1.937,4.14)))
  orb(p[0],p[1],p[2],.186,.174,.221,kind+str(1+j%4),1,False,.158)
  if kind=='flower' and j%2:
   for i in range(3):
    u0=p[0]+rnd(-.129,.117);v0=p[1]+rnd(-.134,.128)
    orb(u0,v0,p[2]+.192,.051,.044,.043,pick(('petal','petal2','petal2')),1)
 add_foliage(sprays,kind,2)
def landscape():
 catalog=garden_materials()
 zone(J+'/J1   乔木')
 groups={}
 for tx,ty,tz,h,species,w,location in TREES:
  fine=location in ['中心广场','科教楼','正门','入校大道','主楼后庭','操场北侧','迎丰中路西','西校区'] and species!='pine'
  if species!='pine'and ((-161<tx<-89 and 224<ty<281) or (ty>92 and ty<130 and abs(tx-50)<41) or (-99<tx<27 and ty>142 and ty<203)):fine=True
  if '--lo' in ARGS:fine=False
  nvar=(5 if fine else 4) if species=='camphor' else 3 if species=='osmanthus' else 2
  nr=RNG.randrange(nvar)
  key='TREE_'+species+str(nr)+'_'+str(int(fine))
  groups.setdefault(key,(species,nr,fine,[]))[3].append((tx,ty,tz,h,w,location,rnd(0,360)))
 for k in ['shrub','flower']:
  for nr in range(3):groups['BUSH_'+k+str(nr)]=(k,nr,False,[])
 log('景观',len(TREES),'株乔木',len(BUSHES),'组灌木',len(groups),'种共享模型')
 # Cache repeatable tree meshes during development, appending with no file link.
 sig=hashlib.sha256((SRC/'green.py').read_bytes()+(SRC/'crown.py').read_bytes()).hexdigest()[:10]
 cache=ROOT/'cache';cache.mkdir(exist_ok=True)
 names={}
 old_state=RNG.getstate()
 for key,(species,nr,fine,records)in groups.items():
  path=cache/(sig+'_'+key+'.blend')
  m=None
  if path.exists() and '--native' not in ARGS:
   with bpy.data.libraries.load(str(path),link=False)as(dfrom,dto):dto.meshes=dfrom.meshes[:1]
   m=dto.meshes[0]
   for j,m0 in enumerate(m.materials):
    matid=m0.name.rsplit('  ·  ',1)[-1].split('.')[0]
    if matid in MAT:m.materials[j]=MAT[matid]
   LIB[key]=(m,0,2)
  if m is None:
   name=('常绿灌木' if species=='shrub' else catalog[species][0])+(' · 近景' if fine else ' · 组团')+f' {nr+1}'
   RNG.seed('1958-campus'+key)
   with asset(key,name)as data:
    if key.startswith('TREE_'):tree_build(species,nr,fine)
    else:hedge_build(species,nr)
   m=LIB[key][0]
   if '--native' not in ARGS:bpy.data.libraries.write(str(path),{m},fake_user=True,compress=True)
  m.use_fake_user=False
  for x,y,z,ht,wd,loc,rot in records:
   scale=ht*.1
   inst(key,x,y,z-.023,rot,(scale*wd,scale*wd,scale),col=J+'/J1   乔木/'+loc)
 RNG.setstate(old_state)
 for x,y,z,wd,ht,kind,location in BUSHES:
  key='BUSH_'+('flower'if kind=='flower'else'shrub')+str(RNG.randrange(3))
  inst(key,x,y,z-.009,rnd(0,360),(wd,wd*rnd(.759,1.08),ht),col=J+'/J2   花坛与灌木/'+location)
if '--bare' not in ARGS:landscape()
