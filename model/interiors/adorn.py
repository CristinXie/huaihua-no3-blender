# SPDX-License-Identifier: GPL-3.0-or-later
"""Cobalt underglaze decoration, hand-tied ribbon and side writing tables.
Dimensions deform around the same radial profile as the flared rim."""
def bluework(pos):
 def trail(ts,r=.00219,mat='frInkDeep',off=.004):
  tubepts([pos(t,z,off)for t,z in ts],r,mat,5)
 def loop(t,z,w,h,m='frInkDeep',off=.0052,n=13):
  ts=wheel(n);co=[pos(t,z,off+.0007)]+[pos(t+w*x,z+y*h,off)for x,y in ts]
  geom(co,[(0,i+1,(i+1)%n+1)for i in range(n)],m,True)
 for i in range(12):
  a=i*tau/12
  for z,bias in [(.295,.045),(1.392,-.091)]:
   trail([(a+bias*u,z+u*.061)for u in seq(-1,1,8)],.00193,'frPearl',.0053)
   for u in [-1.,1.]:
    trail([(a+bias*v+u*.079*sin((v+.24)*3.8),z+v*.053)for v in seq(-.21,.603,6)],.0013,'frCobalt',.0057)
  for d in (-.24,.24):
   loop(a+d,.392,.016,.0047)
  if i%2==0:
   # Petal veins and seed pod.
   for k in range(-2,3):
    z=.646-.021*abs(k);w=.104-.014*abs(k)
    trail([(a+k*.137+v*.083*k+.012*sin((v+1)*2),z+v*w)for v in seq(-.88,.82,9)],.00231,'frCobalt',.0061)
   loop(a,.538,.089,.0128,'frInkDeep')
   for j in [-1,0,1]:loop(a+j*.044,.536,.008,.0026,'frPearl',.0062)
   for k in [-1,1]:
    # Join the central flower to two in-turned tendrils.
    trail([(a+k*(.04+.43*v),.524-.043*sin(v*tau))for v in seq(0.,1.,22)],.00334)
    trail([(a+k*(.347+.114*cos(v)*(.98-.119*v)),.695+.034*sin(v)*(.98-.119*v))for v in seq(.0,6.82,39)],.00239,'frInk',.0048)
  else:
   # Small daisy medallions on the shoulders.
   for zz in [.492,.859]:
    for k in range(8):
     t=k*tau/8
     loop(a+.092*cos(t),zz+.021*sin(t),.042,.009,'frInk',.0045,9)
    loop(a,zz,.038,.009,'frCobalt',.0053,9)
   for off in [-.038,.038]:loop(a+off,.675,.016,.0043,'frInkDeep',.0045,9)
   trail([(a+v*.192,.604+.025*cos(pi*v))for v in seq(-1.,1.,14)],.0021,'frInkDeep')
  v=a+tau/24
  # Continuous cloud-scroll collar between lip and base.
  for z,amp in [(1.018,.021),(.088,.014)]:
   trail([(v+.216*cos(q)*(1-.123*q),z+amp*sin(q)*(1-.123*q))for q in seq(0,6.55,21)],.00252,'frInk',.0043)
def knot(pos):
 # Silk band, rosette and two free tails. Vertices follow the vessel.
 t0=-.249
 swept([[pos(t,z,.0078)for t in seq(0,tau,65)[:-1]]for z in (1.084,1.099,1.112)],'frKnot')
 for sign in [-1,1]:
  p=[pos(t0+sign*.435*(.5-.5*cos(f)),1.101+.027*sin(f)+.023*sin(f*.5),.012+.071*sin(f*.5))for f in seq(0,tau,31)]
  tubepts(p,.012,'frSilk',7)
  vv=[];ff=[]
  for j,u in enumerate(seq(0.,1.,24)):
   th=t0+sign*(.032+u*.241+.054*sin(u*5.3))
   for k in [-1,0,1]:
    z=1.093-u*(.211 if sign<0 else .262)+(.013*abs(k)*u**5)
    vv.append(pos(th+k*.091*(1-.36*u),z,.018+.006*sin(u*7.56+k*2.4)))
   if j:
    for k in (0,1):
     n=(j-1)*3+k;ff.append((n,n+1,n+4,n+3))
  geom(vv,ff,'frKnot'if sign<0 else 'frSilk',True)
 rod(pos(t0,1.104,.007),pos(t0,1.104,.049),.029,'frKnot',14,.016)
def tables():
 # Leave a clear path from the two landing doors across the rear of the stage.
 for sign in (-1,1):
  with frame(sign*4.457,6.103,.574,90*sign):
   with part('舞台 · 侧桌与木饰面收边',.0042):
    box(0,0,.746,1.491,.737,.072,'frRose')
    box(0,0,.818,1.515,.742,.018,'frOak')
    box(0,.32,.118,1.414,.047,.635,'frRose')
    box(0,.317,.688,1.411,.066,.043,'frOil')
    for u in [-.681,.681]:
     box(u,0,.022,.058,.681,.726,'frOak')
     box(u,0,.0,.067,.687,.039,'frPorch')
    box(0,0,.573,1.374,.597,.027,'frOil')
    box(0,0,.591,1.282,.532,.011,'frRose')
    # The return edges catch the light from the screen.
    for t in [-.702,.702]:box(t,0,.793,.003,.711,.014,'frToffee')
