# SPDX-License-Identifier: GPL-3.0-or-later
"""Sports jackets draped over the back tube. The front and back panels
form a cloth saddle. The same profile can be independently placed on either
finish of the chair, with its sleeves hanging outside the seat edge."""
def sport_coat(style):
 def cord(u,t):
  # Follow the support over the top. Gently scallop the hanging edges
  # but preserve a minimum clearance around the ridge.
  phase=.791*style
  z0=.800
  bend=max(0.,min(1.,(t-.41)/.18))
  fr=max(0.,(.41-t)/.41);ba=max(0.,(t-.59)/.41)
  fall=fr+ba
  yaw=bend*pi
  width=.212+.022*fall+.004*cos(5.6*t+phase)
  x=u*width+.0035*sin(phase+t*3.)+.0061*fall**2*sin(phase+7.3*t)
  y=-.204+.063*cos(yaw)
  z=z0+.063*sin(yaw)
  y+=.004*sin(15*u+2.9*phase-3.6*t)+.0023*cos(23.6*u+3.1*t)
  y+=fall**.741*(.007*sin(7.53*u+phase+3.8*t)+.009*sin(15*u-4.*t))
  y+=.062*fr**2+.011*ba**1.8
  z-=fr*(.292+.017*sin(phase+3*u)+.012*u)+ba*(.402+.036*math.cos(4.5*u+phase)-.038*u)
  z+=.0023*cos(14*u+4.5*t+phase)+.002*(u+.6)
  if y<-.229:y=-.229+.515*(y+.229)
  return x,y,z
 def make_sleeve(sign):
  n=22;ringcount=35;v=[];f=[];ms=[]
  def at(t,a):
   u=(1.-t)
   xc=sign*(.246+.018*sin(pi*t)+.011*t*sin(style*1.8+5.*t))
   yc=-.18-.026*t+.014*sin(style+4.86*t)
   zc=.834-.52*t+.025*cos(style*pi*.4+sign)*t
   width=(.0403-.010*t)*(1.+.093*cos(39*t+style)*t+.04*cos(62*t+.5*style)+.043*sin(3*a+2*t))
   if t<.105:width*=.79+2*t
   if t>.894:width*=.876
   return xc+sign*width*cos(a),yc+width*1.025*sin(a),zc+.01*cos(a)*u+.004*t*sin(5*a+14*t)
  for j in range(ringcount+1):
   for i in range(n):
    v.append(at(j/ringcount,tau*i/n));k=j*n+i;kk=j*n+(i+1)%n
    if j:
     loop=(k-n,kk-n,kk,k)
     f.append(loop if sign<0 else tuple(reversed(loop)))
     m='clNavy' if style!=1 else 'fleece'
     if i in (0,1,2,19,20,21):m='clSky'if style!=2 else'clWhite'
     elif i in (3,18):m='clWhite'
     if j>=33:m='clZipper'
     ms.append(m)
  geom(v,f,ms,True)
  for a in (19,3):tubepts([at(t,a*tau/n)for t in seq(.031,.923,26)],.00171,'clWhite',5)
  for t in (.909,.937,.967,.998):
   tubepts([at(t,a*tau/n)for a in range(n)],.00256,'clZipper',5,True)
  # A shallow, dark cuff lining.
  loop=[at(1.,a*tau/n)for a in range(n)]
  face(loop,'clZipper')
 with asset('coat'+str(style),'校服 · 搭在椅背上的运动外套 '+str(style+1)):
  n=48
  vs=[];fs=[];ms=[]
  levels=seq(0,.41,14)+seq(.41,.59,17)[1:]+seq(.59,1.,17)[1:]
  for j,t in enumerate(levels):
   for i in range(n+1):
    u=i/(n/2.)-1.
    vs.append(cord(u,t));k=len(vs)-1
    if i*j:
     fs.append((k-n-2,k-1,k,k-n-1))
     m='clNavy'if style!=1 else'fleece'
     if abs(u)>.764 and .216<t<.749:m='clSky' if style!=2 else'clWhite'
     if (abs(u)>.913 and t<.642)or j in (1,len(levels)-1):m='clZipper'
     if j in (20,21,22)and style==1:m='clWhite'
     if .65<abs(u)<.707 and .217<t<.734:m='clWhite'
     ms.append(m)
  geom(vs,fs,ms,True)
  for sign in (-1,1):
   make_sleeve(sign)
   for u in (.749,.934):
    tubepts([cord(u*sign,t)for t in levels],.0021 if u>.9 else .00121,'clZipper'if u>.9 else'clWhite',5)
   # Side gussets overlap the tucked shoulders at the sleeve seam.
   p0=cord(.936*sign,.436)
   p1=(sign*.232,-.166,.824)
   p2=(sign*.246,-.192,.794)
   beam(p0,p1,.023,.028,'clSky')
   beam(p1,p2,.031,.034,'clSky')
  for t in (0.,.998,.953):tubepts([cord(u,t)for u in seq(-1,1,37)],.0023,'clZipper',5)
  tubepts([(.083*cos(a),-.188+.043*sin(a),.869+.0067*cos(a*2+.39*style)) for a in seq(0,tau,36)],.0101,'clNavy',8,True)
  tubepts([(.084*cos(a),-.188+.044*sin(a),.876+.0067*cos(a*2+.39*style)) for a in seq(0,tau,36)],.0031,'clWhite',6,True)
  # The hanging zipper remains on the pupil side and away from the wall.
  for sign in (-1,1):
   tubepts([cord(sign*.018,t)for t in seq(.021,.39,26)],.00126,'clRuler',5)
def reset_coats():
 for v in range(3):sport_coat(v)
 old=[o for o in W.all_objects if o.type=='MESH'and o.data.name.startswith('椅背上的校服外套 ')]
 assert len(old)==12,[(o.name,o.data.name)for o in old]
 for o in old:
  n=int(o.name[:3]);k=int(o.name.split(' ')[-1]);chair=sc.objects[f'{n} 座位 {k:02d}']
  assert (where(o)-where(chair)).length<.01,(o.name,where(o),where(chair))
  o.data=LIB['coat'+str(1+(k+n)%2)][0]
  regroup(o,chair.users_collection[0])
  parent_local(o,chair)
  o.name=f'{n} 校服 {k:02d}';o['座位部件']='校服';o['教室']=n;o['席号']=k
 # Additional school jackets in the dedicated classroom. Leave some desks empty.
 for k in (2,4,7,9,14,19,21,24,33,38,42,51,56):
  a=chairs[k];m=LIB['coat'+str(2 if k in (4,24)else k%2)][0]
  o=unlinked(m,f'301 校服 {k:02d}');a.users_collection[0].objects.link(o)
  parent_local(o,a);o['座位部件']='校服';o['教室']=301;o['席号']=k
reset_coats()
