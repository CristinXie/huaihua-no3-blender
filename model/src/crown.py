# SPDX-License-Identifier: GPL-3.0-or-later
# Fine tree crowns with suspended sprigs and grouped leaves. Built once per variant.
def leaf_cluster(cloud,kind,seed):
 nr=np.random.default_rng(seed)
 nsp=18 if kind not in ('scarlet','ginkgo') else 16
 cloud=np.asarray(cloud)
 if not len(cloud):return
 c=np.repeat(cloud,nsp,axis=0);count=len(c)
 cent=c[:,:3];ext=c[:,3:6]
 theta=nr.uniform(0.,tau,count);h=nr.uniform(-1.,1.,count)
 cc=np.cos(theta);ss=np.sin(theta);r=np.sqrt(1.-h*h)
 orient=np.stack([r*cc,r*ss,h],axis=1)
 v=np.stack([-ss,cc,np.zeros(count)],axis=1)
 u=np.cross(orient,v)
 dist=nr.uniform(.41,.98,count)
 branch=ext*orient*dist[:,None]
 start=cent+branch*.095
 ends=cent+branch
 # Tapered twig spines on alternating sprays. Leaves form legible clusters rather than solid cores.
 stride=2
 ids=np.arange(0,count,stride)
 st=start[ids];out=ends[ids]
 t=nr.uniform(.0028,.0056,len(ids))[:,None];dx=v[ids]*t;dy=u[ids]*t*.86
 vs0=np.stack([st-dx-.5*dy,st+dx-.5*dy,st+dy,out],axis=1).reshape((-1,3))
 fs0=np.arange(len(ids))[:,None,None]*4+np.array([[[0,1,3],[1,2,3],[2,0,3]]])
 geom(vs0.tolist(),fs0.reshape(-1,3).tolist(),'twig')
 n=7
 xyz=np.zeros((count,n,3))
 lengths=nr.uniform(.104,.203,(count,n,1))
 if kind=='osmanthus':lengths*=.931
 if kind=='ginkgo':lengths*=1.147
 width=nr.uniform(.172,.344,(count,n,1))
 if kind=='ginkgo':width*=1.279
 th1=nr.uniform(0,tau,(count,1))+np.arange(n)[None,:]*2.3999651
 tilts=nr.uniform(.273,1.561,(count,n,1))
 tilts[:,-1]=.099
 fan0=(np.cos(th1)[:,:,None]*v[:,None,:]+np.sin(th1)[:,:,None]*u[:,None,:])
 vec=orient[:,None,:]*np.cos(tilts)+fan0*np.sin(tilts)
 vec[:,:,2]+=nr.uniform(-.635,.382,(count,n))
 vec/=np.maximum(.01,np.linalg.norm(vec,axis=2,keepdims=True))
 a=np.arange(n)[None,:]
 tt=.229+.752*a/(n-1)+nr.uniform(-.058,.058,(count,n))
 root=cent[:,None,:]+tt[:,:,None]*branch[:,None,:]+nr.normal(0,.011,(count,n,1))*fan0
 tip=root+lengths*vec
 side0=np.cross(vec,orient[:,None,:])
 side0/=np.maximum(.01,np.linalg.norm(side0,axis=2,keepdims=True))
 roll=nr.uniform(-.88,.88,(count,n,1))
 side=np.cos(roll)*side0+np.sin(roll)*np.cross(vec,side0)
 centre=root+lengths*vec*(.513 if kind!='ginkgo' else .731)
 centre[:,:,2]+=lengths[:,:,0]*.063
 tilt=lengths*width*side
 bend=lengths*.094*np.cross(vec,side)
 # Slight color relationship inside each sprig
 col=c[:,6,None]+h[:,None]*.64+nr.normal(0,.52,(count,1))+nr.normal(0,.41,(count,n))+a*.075-.111
 idx=np.clip(np.rint(col).astype(int),0,6).reshape(-1)
 vs=np.stack([root,centre-tilt+bend,tip,centre+tilt+bend],axis=2).reshape((-1,3))
 fs=np.arange(count*n)[:,None,None]*4+np.array([[[0,1,2],[0,2,3]]])
 mats=[kind+str(i)for i in range(7)]
 geom(vs.tolist(),fs.reshape((-1,3)).tolist(),[mats[i]for i in np.repeat(idx,2)])
def extra_courtyard():
 # Closely planted trees in the shaded recess on the west side of the front steps.
 oldstate=RNG.getstate();RNG.seed(736244)
 with part('教学楼前 · 两翼香樟与桂花',col=B+'/庭荫与照明'):
  for i,(x,y,z0,ht,wd) in enumerate([(-67.02,138.243,PZ,13.77,1.163),(-61.21,142.13,PZ,12.668,.854),(-49.834,142.203,PZ,10.191,.886),(-24.307,142.184,PZ,9.728,.859),(-15.184,140.646,PZ,11.244,.871)]):
   rim_planter(x,y,z0,1.04,.322,'granite','steps')
   tree(x,y,z0+.316,ht,'camphor'if i!=4 else'osmanthus',wd)
   for s,t in wheel(6):bush(x+.556*s,y+.556*t,z0+.319,.683,.517,'shrub')
 # Maintain variation in the old mixed canopy
 RNG.setstate(oldstate)
extra_courtyard()
