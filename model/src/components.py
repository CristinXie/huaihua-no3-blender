# SPDX-License-Identifier: GPL-3.0-or-later
# All facades use local -Y as their outside, zero level is the finished floor.
def opening_wall(x0,x1,y,z,h,t,ops,m):
 # ops holds opening centre, width, sill and clear height.
 cur=x0
 for x,w,s,k in sorted(ops):
  l=x-w/2;r=x+w/2
  if l-cur>.002:box((cur+l)/2,y,z,l-cur,t,h,m)
  if s>.001:box(x,y,z,w,t,s,m)
  if h-k-s>.001:box(x,y,z+s+k,w,t,h-k-s,m)
  cur=r
 if x1-cur>.001:box((cur+x1)/2,y,z,x1-cur,t,h,m)
def window(x,y,z,w,h,pane='win1',frameM='alum',n=3,trans=.29,bar=.056,hidden=0,trim=True,sill=True,deep=.085):
 b=bar
 if trim:
  for e in [-1,1]:box(x+e*(w-b)/2,y,z,b,deep,h,frameM)
  for a in [z,z+h-b]:box(x,y,a,w-2*b,deep,b,frameM)
 if sill:box(x,y-.025,z-.052,w+.16,.245,.059,'steps')
 if not hidden:
  mat=pick(WIN) if pane=='any' else pane
  # single thin faces transmit light once
  yy=y+.005
  face([(x-w/2+b*.60,yy,z+b*.5),(x+w/2-b*.6,yy,z+b*.5),(x+w/2-b*.6,yy,z+h-b*.5),(x-w/2+b*.60,yy,z+h-b*.5)],mat)
 if trans>0:box(x,y-.003,z+h*(1-trans)-b/2,w-2*b,deep,b,frameM)
 for i in range(1,n):
  box(x-w/2+b+(w-2*b)*i/n,y-.008,z+b,b*.88,deep*1.06,h-2*b,frameM)
def blind(x,y,z,w,h,m='darkalu',n=8):
 box(x,y,z,w,.055,h,'rebate')
 for zz in seq(z+.04,z+h-.04,n):box(x,y-.049,zz-.015,w,.07,.035,m)
def curtainwall(x,y,z,w,h,nx,ny,pal=SEA,frameM='darkalu',b=.052,out=True):
 for j in range(ny):
  for i in range(nx):
   xx=x-w*.5+(i+.5)*w/nx;zz=z+j*h/ny
   pane=pick(pal)if type(pal)!=str else pal
   if out:box(xx,y+.02,zz,w/nx-.003,.07,h/ny-.002,pane)
   else:face([(xx-w/nx*.5,y,zz),(xx+w/nx*.5,y,zz),(xx+w/nx*.5,y,zz+h/ny),(xx-w/nx*.5,y,zz+h/ny)],pane)
 for xx in seq(x-w/2,x+w/2,nx+1):box(xx,y-.057,z,b,.115,h,frameM)
 for zz in seq(z,z+h,ny+1):box(x,y-.049,zz-b/2,w,.116,b,frameM)
def door(x,y,z,w=1.04,h=2.25,m='darkwood',fr='board',op=0,hinge=1,long=False):
 for s in [-1,1]:box(x+s*(w/2-.04),y,z,.08,.23,h,fr)
 box(x,y,z+h-.076,w,.23,.076,fr)
 box(x,y,z,w,.19,.014,'steps')
 dd=w-.16
 with frame(x-hinge*dd/2,y,z+.012,op):
  xx=hinge*dd/2
  if long:
   box(xx,0,0,dd,.048,.25,m);box(xx,0,h-.24,dd,.048,.145,m)
   for s in [-1,1]:box(xx+s*(dd/2-.065),0,.25,.13,.048,h-.49,m)
   window(xx,0,.25,dd-.26,h-.49,'glass',fr,1,.0,.033,sill=False,deep=.045)
  else:
   box(xx,0,0,dd,.058,1.23,m)
   for s in [-1,1]:box(xx+s*(dd/2-.078),0,1.23,.156,.058,.71,m)
   box(xx,0,1.94,dd,.058,h-2.04,m)
   window(xx,0,1.23,dd-.31,.71,'glass',fr,1,0,.035,sill=False,deep=.058)
  for s in [-1,1]:
   xp=xx+hinge*(dd/2-.106)
   box(xp,s*.037,.899,.054,.022,.169,'chrome')
   rod((xp,s*.035,1),(xp,s*.092,1),.016,'chrome',9)
   rod((xp,s*.092,1),(xp-hinge*.13,s*.092,1),.014,'chrome',9)
def parapet(x,y,z,w,d,h=.62,t=.16,m='tile',cap='parapet'):
 rect(x,y,z,w-t,d-t,t,h,m)
 rect(x,y,z+h,w-t,d-t,t+.09,.076,cap)
def flatroof(x,y,z,w,d,h=.60,m='tile2',cover='roof',seams=0):
 box(x,y,z-.115,w,d,.115,cover)
 parapet(x,y,z,w,d,h,.18,m)
 if seams:
  for i in range(1,ceil(w/seams)):
   box(x-w*.5+i*seams,y,z,.026,d-.43,.024,'storm')
def roofmetal(x,y,z,w,d,m='bluegrey',space=1.07,axis=0):
 with frame(x,y,z,axis):
  box(0,0,0,w,d,.11,m)
  for x in seq(-w/2,w/2,round(w/space)+1):box(x,0,.105,.039,d,.044,'frost')
def pitched(x,y,z,w,d,rise,m='tileD',ridge='slate',detail=True):
 with frame(x,y,z):
  extr=[(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0),(-w/2,0,rise),(w/2,0,rise)]
  geom(extr,[(0,3,2,1),(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)], [m,m,'tile2',m,'tile2'])
  for yy in [-d/2,d/2]:box(0,yy,-.14,w+.14,.14,.2,ridge)
  box(0,0,rise-.02,w+.3,.26,.15,ridge)
  if detail:
   for t in seq(-w/2,w/2,int(w/.84)+1):
    beam((t,-d/2,.01),(t,0,rise+.01),.058,.055,m)
    beam((t,d/2,.01),(t,0,rise+.01),.058,.055,m)
def railing(a,b,z,h=1.08,m='steel',pitch=1.6,detail=0,cap='chrome',zr=None):
 x0,y0=a;x1,y1=b
 if zr is None:zr=z
 def at(t,dz):return (x0+(x1-x0)*t,y0+(y1-y0)*t,z+(zr-z)*t+dz)
 L=hypot(y1-y0,x1-x0)
 if L<.03:return
 n=max(1,round(L/pitch))
 for i in range(n+1):beam(at(i/n,0),at(i/n,h),.063,.063,m)
 if detail:
  for i in range(1,ceil(L/.16)):beam(at(i/ceil(L/.16),.13),at(i/ceil(L/.16),h-.135),.019,.019,m)
 rod(at(0,h),at(1,h),.038,cap,9)
 for zz in ([.12,h-.14] if detail else [.22,.62]):beam(at(0,zz),at(1,zz),.027,.034,m)
def stone_bal(a,b,z,zr,h=.84,count=6):
 x0,y0=a;x1,y1=b
 def at(t,dz):return (x0+(x1-x0)*t,y0+(y1-y0)*t,z+(zr-z)*t+dz)
 beam(at(0,.12),at(1,.12),.25,.26,'granite')
 beam(at(0,h),at(1,h),.19,.133,'steps')
 for i in range(count+1):
  x,y,zz=at(i/count,0);box(x,y,zz-.08,.26,.27,h+.24,'steps')
  box(x,y,zz+h+.12,.3,.3,.11,'marble')
  orb(x,y,zz+h+.335,.117,.117,.116,'steps',2)
 for i in range(count):
  for j in range(1,6):
   x,y,zz=at((i+j/6)/count,0);box(x,y,zz+.19,.086,.083,h-.19,'granite')
def stair(x,y,z,w,run,rise,n,m='granite',cap='steps',solid=True,lips=.029):
 dy=run/n;dz=rise/n
 for j in range(n):
  top=z+dz*(j+1)
  if solid:
   box(x,y+(j+.5)*dy,z-.029,w,dy,top-z-.009,m)
  else:
   # One monolithic sawtooth on a continuous sloping soffit
   y0=y+j*dy;y1=y0+dy;a=x-w*.5;b=x+w*.5
   p0=top-dz-.104;p1=top-.104;q=top-.038
   geom([(a,y0,p0),(b,y0,p0),(b,y1,p1),(a,y1,p1),
         (a,y0,q),(b,y0,q),(b,y1,q),(a,y1,q)],BOXF,m)
  box(x,y+(j+.5)*dy-lips/2,top-.038,w+.008,dy+lips,.038,cap)
 if not solid:ramp(x-w/2,x+w/2,y,y+run,z-.101,z+rise-.101,.141,'whitewall')
def arch(x,y,z,w,h,d,m='tile2',rise=.44,edgeM='parapet',n=18):
 # spandrel, underside is a shallow parabola
 pts=[(x+(t-.5)*w,z+4*rise*t*(1-t))for t in seq(0,1,n+1)]
 extrudeXZ(pts+[(x+w/2,z+h),(x-w/2,z+h)],y,d,m)
 if edgeM:
  extrudeXZ(pts+[(u,v+.091)for u,v in pts[::-1]],y-d*.5-.026,.082,edgeM)
def archwin(x,y,z,w,h,p='seas',m='alum'):
 r=w*.5
 box(x,y,z,w,.076,h-r,p)
 pts=arc(x,z+h-r,r,0,180,16);extrudeXZ(pts,y,.076,p)
 for xx in [x-w/2,x+w/2]:box(xx,y-.058,z,.065,.087,h-r,m)
 box(x,y-.06,z,w+.16,.12,.081,m)
 for a,b in zip(pts,pts[1:]):beam((a[0],y-.052,a[1]),(b[0],y-.052,b[1]),.066,.081,m)
def area_light(name,pos,aim,energy,w,h,kel='FFF2D9',col=None):
 d=bpy.data.lights.new(name,'AREA');d.energy=energy;d.color=rgb(kel);d.shape='RECTANGLE';d.size=w;d.size_y=h
 d.specular_factor=.4
 o=link(unlinked(d,name),col or M);o.location=local(pos)
 o.rotation_euler=(Vector(local(aim))-o.location).to_track_quat('-Z','Y').to_euler()
 return o
def fluoro(x,y,height,size=1.28,drop=.12):
 box(x,y,height-drop-.085,size,.21,.075,'porcelain')
 for a in [-.34,.34]:
  rod((x+size*a,y,height-drop),(x+size*a,y,height),.007,'titanium',6)
 for b in [-.049,.049]:
  rod((x-size*.47,y+b,height-drop-.1),(x+size*.47,y+b,height-drop-.1),.022,'tube',9)
def ac(x,y,z,w=1.1,scale=1):
 h=scale*.67
 box(x,y-.19,z,w,.43,h,'linen')
 box(x,y-.422,z+.04,w-.081,.034,h-.08,'alum')
 rod((x-w*.1,y-.445,z+h*.5),(x-w*.1,y-.467,z+h*.5),h*.391,'storm',24)
 if scale>=.85:
  for r in [.1,.16,.21,.25]:hoopXZ(x-w*.1,y-.482,z+h*.5,r*scale,.009,'alum',22)
  for i in range(6):
   t=i*pi/3
   rod((x-w*.1,y-.485,z+h*.5),(x-w*.1+cos(t)*h*.4,y-.485,z+h*.5+sin(t)*h*.4),.008,'alum',5)
 box(x+w*.31,y-.445,z+h*.71,.16,.025,.048,'navy')
 for e in [-1,1]:
  box(x+e*w*.31,y-.22,z-.066,.065,.46,.066,'steel')
  beam((x+e*w*.31,y-.32,z-.055),(x+e*w*.31,y,z-.25),.04,.045,'steel')
def ac_bank(x,y,z,n):
 for i in range(n):
  xx=x+i*1.61
  box(xx,y,z,1.2,.95,.135,'concrete');box(xx,y,z+.13,1.08,.9,.89,'alum')
  cyl(xx,y,z+1.02,.38,.044,'storm',20)
  for j in range(8):box(xx,y-.456,z+.235+j*.083,.98,.03,.038,'steel')
def shadow_gap(x,y,z,w,d,m='slate'):box(x,y,z,w,d,.071,m)
def lamp_post(x,y,z,h=5.25,m='alum',slope=0):
 cyl(x,y,z,.215,.14,'slate',12);cyl(x,y,z+.13,.137,.45,m,12,.094)
 cyl(x,y,z+.58,.087,h-.58,m,12,.051)
 rod((x,y,z+h-.64),(x+.8,y,z+h),.042,m)
 rod((x+.8,y,z+h),(x+1.26,y,z+h),.039,m)
 box(x+1.34,y,z+h-.043,.69,.3,.099,'titanium')
 box(x+1.35,y,z+h-.065,.59,.263,.036,'lamp')
def porch_roof(x,y,z,w,d,glassM='glass',frameM='steel'):
 box(x,y,z,w,d,.064,glassM)
 rect(x,y,z-.15,w,d,.156,.21,frameM)
 for xx in seq(x-w/2,x+w/2,int(w/1.4)+1):
  box(xx,y,z-.157,.074,d,.17,frameM)
 for k in [-1,1]:
  xx=x+k*w*.36
  rod((xx,y-d*.4,z+.05),(xx,y+d*.5,z+2.36),.04,'chrome',8)
def soffit_light(x,y,z,r=.15):
 cyl(x,y,z-.029,r,.04,'darkalu')
 cyl(x,y,z-.036,r*.8,.016,'lamp')
def roofrails(x,y,z,w,d):
 for yy in [y-d*.5,y+d*.5]:railing((x-w*.5,yy),(x+w*.5,yy),z,.86,'steel',2.1,0,'frost')
 for xx in [x-w*.5,x+w*.5]:railing((xx,y-d*.5),(xx,y+d*.5),z,.86,'steel',2.1,0,'frost')
def signrow(s,x,y,z,spacing,size,m='textgold',font='kai',depth=.055):
 for i,c in enumerate(s):
  if c.strip():txt(c,x+(i-(len(s)-1)*.5)*spacing,y,z,size,size,m,font,depth)
def leafblade(a,b,w,mat,lift=.03,curve=.03):
 p=Vector(a);q=Vector(b);v=q-p
 u=Vector((-v.y,v.x,0.)).normalized()*w;mid=p+v*.52+Vector((0,0,lift))
 vs=[tuple(p),tuple(mid+u),tuple(q),tuple(mid-u),tuple(mid+Vector((0,0,curve)))]
 geom(vs,[(0,4,1),(1,4,2),(2,4,3),(3,4,0)],mat)
def indoor_plant(x,y,z,size=1,pot='porcelain',n=34):
 s=size
 cyl(x,y,z,.141*s,.35*s,pot,23,.205*s)
 cyl(x,y,z+.324*s,.213*s,.047*s,pot,23)
 cyl(x,y,z+.368*s,.188*s,.012*s,'soil',19)
 cyl(x,y,z+.016*s,.148*s,.019*s,'brass',20)
 cyl(x,y,z+.282*s,.196*s,.015*s,'brass',20,.199*s)
 for k in range(n):
  a=k*2.39996;t=k/n
  r=(.361-.19*t)*rnd(.57,1.14)*s
  u=cos(a);v=sin(a);h=(.069+.68*t)*s
  ba=(x+.067*s*u,y+.067*s*v,z+.37*s)
  ed=(x+u*r,y+v*r,z+.368*s+h)
  stem=Vector(ba).lerp(Vector(ed),.28)
  rod(ba,stem,.005*s,'grass3',5)
  leafblade(stem,ed,rnd(.03,.066)*s,pick(['green','grass3','hedge','leaflow','grass4']),.132*s,.02*s)
def rim_planter(x,y,z,r,d=.37,m='pavered',trim='marble'):
 cyl(x,y,z,r,d,m,36,r*.978)
 ring(x,y,z+d-.04,r*.968,.195,trim,0,360,48,.082)
 disk(x,y,z+d+.018,r*.91,'soil')
def emblem(x,y,z,r,detail=1):
 # Ring and three overlapping ribbon shapes based on the school badge on the gateway.
 with frame(x,y,z):
  # Enamel band around an open centre. Three calligraphic leaves in white wire.
  if detail!=2:rod((0,.006,0),(0,-.055,0),r*.982,'porcelain',64)
  vs=[];fs=[]
  for i,(co,si)in enumerate(wheel(80)):
   j=i*4;ju=((i+1)%80)*4
   for rad,y0 in [(.634,-.021),(.982,-.021),(.982,-.073),(.634,-.073)]:
    vs.append((co*r*rad,y0,si*r*rad))
   for v in range(4):
    fs.append((j+v,ju+v,ju+(v+1)%4,j+(v+1)%4))
  geom(vs,fs,'badge')
  for rad in [.635,.982]:hoopXZ(0,-.075,0,rad*r,.018*r,'alum',64)
  for i in [-1,1,0]:
   wc=.165 if i else .189
   hh=.292 if i else .414
   bend=.153 if i else .216
   vs=[];fs=[];mats=[];n=32
   def leafedge(t,s):
    # The outline has low curvature through the middle and a curl at each tip
    q=1-2*t;dx=-bend*(.414*q+.586*q**5)
    z0=hh*q+.018*(s-1)*q**4
    w1=wc*(1-.256*abs(q)**3)
    return ((dx+s*w1+.332*i)*r,(-.108 if i else -.128),r*(z0-.037*i))
   for v in range(n+1):
    vs.extend((leafedge(v/n,-1),leafedge(v/n,1)))
    if v<n:
     fs.append((v*2+2,v*2+3,v*2+1,v*2))
     mats.append('ribbon' if i else 'crest'+str(int(14*v/n)))
   geom(vs,fs,mats)
   ps=vs[0::2]+vs[1::2][::-1]
   tubepts(ps,r*.0139,'porcelain',7,True)
  if detail:
   for s,t0,t1,sz in [('怀化市第三中学',161,19,.158),('HUAIHUA NO.3 MIDDLE SCHOOL',189,351,.098)]:
    for ch,t in zip(s,seq(t0,t1,len(s))):
     th=radians(t)
     if ch.strip():txt(ch,.804*r*cos(th),-.096,.804*r*sin(th),r*sz*(.634 if ch.isascii()else 1),sz*r,'chalk','song',.007,t*0,t-90 if t0<180 else t-270,res=2)

# Segmented metal-frame curtain walls and rounded floor bands.
def curved_windows(x,y,z,r,a,b,n,h,pane='gg',frameM='darkalu',nleaf=2,trans=.24,bar=.061,inner=False,trim=True):
 da=(b-a)/n
 for i in range(n):
  th=radians(a+da*(i+.5))
  u=cos(th);v=sin(th);rr=r*cos(radians(da/2))
  with frame(x+rr*u,y+rr*v,z,degrees(th)+(270 if inner else 90)):
   window(0,0,0,2*r*sin(radians(abs(da)/2))+.015,h,(pick(pane)if not isinstance(pane,str)else pane),frameM,nleaf,trans,bar,sill=False,trim=trim)
def roundband(x,y,z,w,d,h,r,m,n=8):
 slab(rounded(x,y,w,d,r,n),z,h,m)
def vertical_louvre(x,y,z,w,h,m='alum',n=8):
 box(x,y,z,w,.065,h,'darkalu')
 for xx in seq(x-w*.48,x+w*.48,n):rb(xx,y-.097,z,.058,.137,h,25,m)
def band_pier(x,y,z,w,d,h,m='tile',cap='steps'):
 box(x,y,z,w,d,h,m)
 box(x,y,z,w+.09,d+.09,.217,cap)
 box(x,y,z+h-.216,w+.096,d+.096,.226,cap)
def drainpipe(x,y,z,h,r=.074,mat='pipe'):
 cyl(x,y,z,r,h,mat,10)
 for zz in seq(z+.39,z+h-.57,max(3,ceil(h/2.94))):
  cyl(x,y,zz,r+.014,.043,'titanium',9)
  box(x,y+.07,zz,.173,.162,.038,'steel')
def iron_grille(x,y,z,w,h):
 for xx in seq(x-.49*w,x+.49*w,1+round(w/.144)):box(xx,y,z,.015,.03,h,'iron')
 for zz in seq(z+.064,z+h-.058,3):box(x,y-.018,zz,w,.017,.025,'steel')
def flag_wave(x,y,z,width,rot=0,stars=False,mat='redlight',ripple=1,slack=0):
 h=width*2/3 if stars else width*.666
 def loc(t,u,bias=0):
  xp=t*width*(.988-.023*sin(3.74*t+u*.55)**2)
  yp=width*(sin(t*10.2-.77+u*.85)*.049+sin(t*4.6+.58)*.096)*t*ripple+bias
  zp=-h*(u+.169*t**1.177+.071*t*cos(t*5.23+.3*u))
  if slack:
   # Gravitational drape rotates the free tip and gathers the lower edge
   xp*=1.-slack*(.289+.273*u)
   yp+=width*slack*(.104*sin(t*14.+u)-.08*sin(t*6.2+u*1.7))*t**.69
   zp-=slack*width*(.556*t**.942-.247*u*t)
  return xp,yp,zp
 with frame(x,y,z,rot):
  n,k=38,18
  vs=[loc(i/n,j/k)for j in range(k+1)for i in range(n+1)]
  a=n+1;fs=[(j*a+i,j*a+i+a,j*a+i+a+1,j*a+i+1)for j in range(k)for i in range(n)]
  geom(vs,fs,mat,True)
  if stars:
   for ix,iy,r in [(5,5,3),(10,2,1),(12,4,1),(12,7,1),(10,9,1)]:
    angle=pi/2 if r==3 else atan2(iy-5,5-ix)
    verts=[(ix/30,iy/20)]
    for k in range(10):
     t=angle+k*pi/5;rr=r*(.381966 if k%2 else 1)
     verts.append(((ix+cos(t)*rr)/30,(iy-sin(t)*rr)/20))
    for side in [-1,1]:
     for j in range(10):
      a,b,c=verts[0],verts[j+1],verts[(j+1)%10+1]
      v=[];f=[];k=0
      for p in range(7):
       for q in range(7-p):
        uv=[a[e]+(b[e]-a[e])*p/6+(c[e]-a[e])*q/6 for e in [0,1]]
        v.append(loc(*uv,side*width*.0025))
        if p+q<6:f.append((k,k+7-p,k+1))
        if p+q<5:f.append((k+1,k+7-p,k+8-p))
        k+=1
      geom(v,f,'yellow',True)
def flagstaff(x,y,z,h=13.24,w=3.,angle=8,stars=True):
 cyl(x,y,z,.173,.251,'steel',18)
 cyl(x,y,z+.219,.118,1.042,'chrome',18,.087)
 cyl(x,y,z+1.25,.087,h-1.25,'chrome',16,.045)
 cyl(x,y,z+h-.17,.053,.17,'gold',14)
 orb(x,y,z+h+.035,.086,.086,.088,'gold',2)
 rod((x+.059,y,z+1.142),(x+.059,y,z+h-.198),.009,'linen',6)
 flag_wave(x+.038,y,z+h-.26,w,angle,stars)
# Opening leaves have a real pivot on the outer face of the jamb. Rotation around local Z
# closes or opens them. The rest of the room can be edited without recutting the facade.
def classroom_leaf(room,x,y,z,side,angle,section=False):
 key='leaf_w'+str(side)
 if key not in LIB:
  with asset(key,'木门 · '+('左合页' if side==1 else '右合页'),.0018):
   wid=.904;u=side*(wid*.5+.005);dy=.036
   box(u,dy,.0,wid,.05,1.219,'darkwood')
   for s in [-1,1]:
    xx=u+s*(wid/2-.076)
    box(xx,dy,1.219,.152,.05,.712,'darkwood')
    box(xx,dy-.028,1.231,.105,.011,.692,'darkwood')
   box(u,dy,1.931,wid,.05,.181,'darkwood')
   window(u,dy,1.219,wid-.304,.712,'glass','board',1,0,.033,sill=False,deep=.064)
   for s in [-1,1]:
    # dark framed kick plate, shallow carved panels and latch screws
    yy=dy+s*.028
    box(u,yy,.032,.834,.006,.133,'titanium')
    for dx in [-.37,.37]:
     for zz in [.061,.132]:rod((u+dx,yy,zz),(u+dx,yy+s*.005,zz),.0047,'steel',7)
    for dx in [-.316,.316]:box(u+dx,yy,.25,.019,.009,.847,'board')
    for zz in [.242,1.09]:box(u,yy,zz,.65,.009,.019,'board')
    for dx in [-.29,.29]:box(u+dx,yy,.271,.007,.009,.808,'wood2')
    for zz in [.267,1.067]:box(u,yy,zz,.588,.009,.008,'wood2')
    xp=side*.829
    box(xp,yy,.864,.063,.018,.211,'chrome')
    rod((xp,yy,.992),(xp,yy+s*.065,.992),.018,'chrome',12)
    rod((xp,yy+s*.065,.992),(xp-side*.134,yy+s*.065,.992),.013,'chrome',12)
    orb(xp-side*.134,yy+s*.065,.992,.013,.013,.013,'chrome',2)
    rod((xp,yy+s*.009,.917),(xp,yy+s*.011,.917),.014,'brass',12)
    box(xp,yy+s*.011,.909,.0028,.002,.013,'iron')
    for zz in [.884,1.061]:rod((xp,yy+s*.006,zz),(xp,yy+s*.011,zz),.0045,'iron',7)
   for zz in [.116,.985,1.887]:
    cyl(0,0,zz,.0143,.102,'chrome',10)
    box(side*.023,.012,zz,.041,.01,.105,'titanium')
   for side1 in [1,-1]:
    x0=u-side*.169
    box(x0,dy+side1*.027,1.977,.165,.011,.075,'brass')
    txt('推'if side1==1 else'拉',x0,dy+side1*.035,2.013,.041,.043,'darkwood','bold',.004,180 if side1==1 else 0,res=2)
 for s in [-1,1]:
  box(x+s*.498,y,z,.08,.229,2.218,'board')
  box(x+s*.498,y-.122,z,.075,.021,2.231,'darkwood')
  box(x+s*.498,y+.119,z,.092,.016,2.226,'darkwood')
  for h1 in [.133,1.002,1.904]:
   if s==-side:box(x+s*.478,y-.119,z+h1,.04,.012,.108,'titanium')
 box(x,y,z+2.142,1.076,.23,.076,'board')
 for s in [-1,1]:box(x,y+s*.122,z+2.133,1.097,.021,.097,'darkwood')
 box(x,y,z,1.07,.217,.014,'steps')
 name=('剖 · 'if section else '')+str(room)+' · 活动门扇 · '+('后门' if side>0 else '前门')
 ob=inst(key,x-side*.458,y-.131,z+.018,angle,name=name)
 ob.lock_location=(True,True,True);ob.lock_rotation=(True,True,False);ob.lock_scale=(True,True,True)
 ob['操作']='选中后按 R Z 旋转。Alt R 合上。'
 ob['初始转角（度）']=angle
 return ob
