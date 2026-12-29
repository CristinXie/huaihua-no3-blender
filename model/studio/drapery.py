# SPDX-License-Identifier: GPL-3.0-or-later
"""Twelve shaped textile panels. Each ring, stitched edge and weighted hem
travels with its fold as the paired curtains draw together."""
def drape_panel(room,window,side,closed):
 # Global campus X points along the curtain rail. The classroom local x axis
 # therefore measures depth into the room and y measures travel on the rail.
 color={204:'silk',203:'curtain',202:'foldlight'}[room]
 edgeM={204:'linen',203:'cream',202:'sunfold'}[room]
 n={204:11,203:10,202:12}[room];nx=n*10+1;nz=25
 top={204:3.073,203:3.061,202:3.087}[room]
 foot={204:.39,203:.36,202:.494}[room]
 u0={204:-4.056,203:-4.062,202:-4.047}[room]
 anchor=1.952*window+side*1.711
 run=1.701 if closed else (.347 if window!=side else .449)
 amplitude=.0444 if closed else .0627
 vi=[];faces=[];mats=[]
 seed=room*1.9167+.7491*window+.198*side
 def vert(t,q):
  a=t*n*tau
  drift=.024*math.sin(12.31*t+seed)*q+.011*q*math.cos(seed)
  depth=u0+.012+(amplitude+q*.0036)*sin(a+q*(.69*sin(5*t+seed)+.25))
  depth+=.014*q*cos(4*pi*t+seed*.47)+.013*sin(pi*q)*cos(pi*t+seed)
  travel=anchor-side*t*run
  # Gently vary the weight of the folds between the ties and the hem.
  travel+=sin(pi*t)*drift+(1.-closed)*(-side*.048*q**2*t-side*.033*sin(pi*q)*t)
  h=top+(foot-top)*q+.0114*cos(.5*a+.64*seed)*q**1.78+.0057*q*sin(23*t+seed)
  return depth,travel,h
 for i in range(nz):
  # Reserve slim bands at the hem and along the rail.
  q=([0,.013]+[.024+.947*j/(nz-5) for j in range(nz-4)]+[.985,1.])[i]
  for j in range(nx):
   t=j/(nx-1);vi.append(vert(t,q))
   if i*j:
    m=i*nx+j
    f=(m-1,m,m-nx,m-nx-1)
    faces.append(f if side<0 else tuple(reversed(f)))
    mats.append(edgeM if i in (1,nz-1)or j in(1,nx-1) else color)
 geom(vi,faces,mats,True)
 # One hanging ring per fold. Rings, swivel clamps and a sewn leading edge.
 for j in range(n+1):
  u,v,z=vert(j/n,0)
  hoopXZ(u0,v,top+.012,.034,.0038,'frost',14)
  box(u,v,top-.018,.024,.018,.029,'boardrim')
  box(u+.009,v,top-.013,.011,.011,.016,'frost')
 for t in [0,1]:
  pts=[tuple(x+(.0018 if k==0 else 0)for k,x in enumerate(vi[i*nx+(nx-1)*t]))for i in range(nz)]
  tubepts(pts,.0031,edgeM,6)
 tubepts(vi[-nx:],.0034,edgeM,6)
 # Narrow woven pull stripe and a rounded bottom stop
 for j in range(15):
  q=.35+j*.011
  u,v,z=vert(1.,q)
  rod((u+.0012,v,z),(u+.0059,v,z),.0041,edgeM,7)
def doubled_panel(room,window,side):
 label=('左窗'if window<0 else'右窗')+' · '+('左扇'if side<0 else'右扇')
 name=f'{room} · {label}'
 with part(name)as m:drape_panel(room,window,side,0)
 global ACTIVE
 cache=ACTIVE
 try:
  target=MeshSet('合帘')
  ACTIVE=target;drape_panel(room,window,side,1)
 finally:ACTIVE=cache
 o=mark(m.o,room,label,'布帘')
 assert len(o.data.vertices)==len(target.v) and len(o.data.polygons)==len(target.f)
 o['窗组']=window;o['固定侧']=side
 o.shape_key_add(name='敞开',from_mix=False)
 morph=o.shape_key_add(name='合帘',from_mix=False)
 morph.data.foreach_set('co',np.asarray(np.asarray(target.v)-np.array(o.location[:]),dtype=np.float32).ravel())
 morph.slider_min=0.;morph.slider_max=1.
 drive(morph,'value',str(room)+'c','.01*V')
 mod=o.modifiers.new('布面 · 双层包边','SOLIDIFY')
 mod.thickness=.00135;mod.offset=0;mod.use_even_offset=False
def drapes():
 for room in [204,203,202]:
  zone(path(room,'北窗 · 窗帘与轨道'))
  if room==202:
   old=pickobj('202 · 姜黄遮光帘')
   bpy.data.objects.remove(old,do_unlink=True)
  else:
   old=pickobj(str(room)+' · 北窗布帘')
   delete_faces(old,lambda p,m,f:m in ('silk','curtain'))
   old.name=f'{room} · 北窗壁扇与挂轴'
  with roomframe(room):
   with part(f'{room} · 窗帘支座与限位')as rail:
    u0={204:-4.056,203:-4.062,202:-4.047}[room]
    top={204:3.073,203:3.061,202:3.087}[room]
    if room==202:rod((u0,-4.114,top+.012),(u0,4.114,top+.012),.021,'chrome',14)
    for y in [-3.963,0,3.963]:
     rod((u0,y,top+.012),(-4.241,y,top+.012),.016,'steel',10)
     rod((-4.209,y,top+.012),(-4.241,y,top+.012),.052,'alum',12)
     rod((u0,y-.035,top+.012),(u0,y+.035,top+.012),.031,'alum',14)
    for y in [-3.718,3.718]:
     rod((u0,y-.017,top+.012),(u0,y+.017,top+.012),.032,'brass',12)
   mark(rail.o,room,'窗帘支座')
   for window in (-1,1):
    for side in (-1,1):doubled_panel(room,window,side)
 bpy.context.view_layer.update()
 log('Curtains complete',len(bpy.data.shape_keys),'shape keys')
