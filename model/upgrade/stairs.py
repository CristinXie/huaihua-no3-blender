# SPDX-License-Identifier: GPL-3.0-or-later
def hall_stairs(f,s,h):
 # Half-storey stair slab on a continuous soffit with a narrow open well.
 x=s*1.842;fw=1.904;y=155.26;run=5.373
 rise=h*.5;steps=12 if f==1 else 11;inc=run/steps;dh=rise/steps
 dense=f<=4
 with part(tag+' · 双跑、折返平台与防滑槽'):
  # The landing and floor lips differ in elevation by exactly one half-storey.
  box(x,y+run+1.174,rise-.197,4.139,2.353,.209,'chip')
  box(x,y+run+1.136,rise+.011,4.144,2.29,.008,'floor')
  for j in (-1,1):
   mid=x+j*1.093
   with frame(mid,y if j<0 else y+run,.012 if j<0 else .012+rise,0 if j<0 else 180):
    stair(0,0,0,fw,run,rise,steps,'granite','floor',False,.018)
    for k in range(steps):
     ht=(k+1)*dh
     box(0,k*inc+.036,ht,fw-.027,.023,.004,'slate')
     box(0,k*inc+.076,ht,fw-.027,.028,.004,'yellowline'if k in (0,steps-1)else'pavegrey')
     if dense:
      box(0,k*inc+.054,ht+.001,fw-.028,.004,.003,'steel')
      for r in (-1,1):box(r*(fw*.5-.111),k*inc-.001,ht-.09,.084,.003,.026,'porcelain')
  for a in (-1,1):
   xx=x+a*.711
   for i in range(4):box(xx,y+run+.566+i*.469,rise+.019,1.311,.006,.0018,'grout')
   for q in (x+a*1.866,x+a*.078):box(q,y+run+1.151,rise+.019,.029,2.125,.002,'granite')
  # Joins to the previous flight and the shared hall floor.
  box(x,155.204,.002,4.082,.095,.008,'steps')
  box(x,155.146,.008,4.052,.026,.007,'yellowline')
  for d in [-.114,-.169]:box(x,155.181+d,.006,4.069,.009,.006,'pavegrey')
  if f==1:
   # Beneath the return flight the headroom runs out. Close the low, unused part.
   box(x+1.084,161.769,.019,1.97,2.281,rise-.218,'whitewall')
   box(x-1.073,161.769,.019,2.103,2.281,rise-.218,'whitewall')
   box(x-1.073,160.606,.014,2.097,.052,.74,'porcelain')
   box(x+1.084,160.605,.014,1.97,.052,.74,'porcelain')
  if f==6:
   # Guard the open top landing even when the roof is visible as a cut.
   railing((x-1.965,y-.163),(x-.135,y-.163),h+.014,1.117,'darkalu',.85,1,'board')
 with part(tag+' · 中央栏杆、弯头及墙托'):
  # Two parallel flights have a continuous U-shaped grip at the return.
  for j in (-1,1):
   a=.014+dh*.66 if j<0 else h+.013
   b=rise+.016 if j<0 else rise+.012+dh*.68
   px=x+j*.093
   railing((px,y),(px,y+run),a,.937,'darkalu',.734,1,'board',b)
   for u in seq(0,1,8):
    yy=y+run*u
    zz=a+(b-a)*u
    box(px,yy,zz-.083,.071,.073,.181,'darkalu')
    box(px,yy,zz+.861,.071,.077,.067,'bronzeCap')
    if dense:
     box(px,yy,zz+.696,.072,.074,.015,'titanium')
     for d in (-1,1):rod((px+d*.036,yy,zz+.069),(px+d*.041,yy,zz+.069),.014,'steel',7)
   xx=x+j*(1.902 if j!=s else 1.81)
   a0=.026 if j<0 else h+.024;b0=rise+.024
   start=a+.93;end=b+.932
   rod((xx,y,start),(xx,y+run,end),.033,'chrome',14)
   for yy,zz,r in [(y,start,-1),(y+run,end,1)]:
    tubepts([(xx+j*.111*(1-cos(t)),yy+r*.118*sin(t),zz)for t in seq(0,pi/2,9)]+[(xx+j*.191,yy+r*.118,zz)],.032,'chrome',11)
   for t in (seq(.054,.954,5)if j!=s else []):
    yy=y+t*run;zz=start+(end-start)*t
    rod((xx,yy,zz),(xx,yy,zz-.084),.014,'chrome',8)
    rod((xx,yy,zz-.084),(xx+j*.171,yy,zz-.084),.015,'steel',9)
    rod((xx+j*.129,yy,zz-.084),(xx+j*.171,yy,zz-.084),.037,'chrome',12)
   if j==s:
    # At openings, a balustrade fixed to the treads replaces wall brackets.
    for k in range(steps):
     t=(k+.48)/steps
     yy=y+t*run
     zz=(k+1)*dh+.012 if j<0 else h-k*dh+.012
     target=start+(end-start)*t
     cyl(xx,yy,zz,.043,.016,'titanium',12)
     rod((xx,yy,zz+.011),(xx,yy,target),.019,'chrome',9)
     rod((xx,yy,target-.143),(xx,yy,target-.097),.026,'bronzeCap',9)
     if dense:
      for dx in [-.293,.293]:
       y1=yy+dx*inc
       rod((xx,y1,zz),(xx,y1,start+(end-start)*(y1-y)/run-.147),.0093,'darkalu',7)
    rod((xx,y,start-.153),(xx,y+run,end-.153),.017,'darkalu',9)
   # Low fitted wall skirting. The taller return uses an open window guard.
   wall=x+j*2.047
   ramp(wall-.031,wall+.031,y,y+run,a0+.251,b0+.251,.346,'porcelain')
   ramp(wall-.032,wall+.032,y,y+run,a0+.277,b0+.277,.026,'granite')
   if dense:
    for t in seq(.054,.962,11):
     yy=y+t*run;zz=a0+(b0-a0)*t
     box(wall,yy,zz+.004,.064,.005,.247,'grout')
  tubepts([(x+.093*cos(t),y+run+.093*sin(t),rise+1.008+.058*cos(t))for t in seq(pi,0,17)],.038,'board',12)
  railing((x-1.972,162.744),(x+1.951,162.744),rise+.023,1.092,'darkalu',.729,1,'board')
  # End cheeks close the small crescent alongside the floor opening.
  for j in [-1,1]:box(x+j*2.016,161.749,rise-.187,.06,2.25,.356,'porcelain')
 if f<5:
  with part(tag+' · 窗边绿植与平台保护线'):
   indoor_plant(x+(1.539 if s<0 else -1.539),162.241,rise+.022,1.065,'ivory',27)
   box(x,162.624,rise+.024,3.895,.018,.003,'pavegrey')
