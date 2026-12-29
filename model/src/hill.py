# SPDX-License-Identifier: GPL-3.0-or-later
# Planted hillside behind the older buildings. Elevated sideline following the diagonal of the railway.
CAZ=4.871
HCT=(-212.821,350.46,-43.584)
HCZ=14.496
def ease01(t):
 t=min(1,max(0,t))
 return t*t*(3-2*t)
def shill(x,y):
 h=HZ-.194
 v1=ease01((y-233.25)/78.54)
 v2=ease01((max(0,-x-87.735))/13.365)
 # shrub-covered small knolls with a level terrace under the dining room
 h1=h+v1*(8.743+.61*sin(.083*x+.051*y)+.44*cos(.088*x-.023*y)+.351*sin(.124*x-.115*y))
 h2=h+ease01((y-236.718)/8.877)*(CAZ-.266-h)+ease01((y-273.)/39.308)*(7.3+1.08*sin(.067*x+.093*y)+.496*cos(.056*x-.166*y))
 h1=h1*(1-v2)+h2*v2
 # keep the building pads level
 if -91<x<24:
  for cx,cy,cz,ww in [(-61.771,239.058,4.21,38.6),(-6.266,233.743,4.172,54.01),(-64.707,264.537,7.361,38.171),(-13.996,259.595,6.925,32.81)]:
   scale=ease01((abs(x-cx)-ww*.5-1.)/5.271)+ease01((abs(y-cy)-9.992)/5.31)
   scale=min(scale,1)
   h1=min(h1,h1*scale+(cz-.25)*(1-scale))
 # transition to upper sports terrace
 u=ease01((-147.-x)/31.27)
 h1=h1*(1-u)+u*(13.93+.294*sin(y*.169)+.218*sin(x*.231))
 return h1
def hill_top(x):return min(rearline(x)-3.123,386.655+(x+279)*.954)
def hill_foot(x):return max(247.64,265.768+(-161.-x)*1.033) if x<=-153.82 else 192.883
def hill_surface():
 zone(H+'/H4   后山台地与林荫道')
 with part('台地 · 起伏林地和边缘断面'):
  xs=seq(-277.623,-153.851,61)+seq(-153.531,36.543,91)
  ny=76
  vs=[];fs=[];ms=[];sm=[]
  for ix,x in enumerate(xs):
   lo=hill_foot(x);hi=hill_top(x)
   if ix==61:lo=hill_foot(xs[60])
   for iy,y in enumerate(seq(lo,hi,ny+1)):
    j=len(vs)
    vs.append((x,y,shill(x,y)))
    if iy and ix:
     fs.append((j-ny-2,j-1,j,j-ny-1))
     ms.append('moss');sm.append(True)
  top=len(vs)
  for i in range(top):
   if i<ny+1 or i>=top-ny-1 or i%(ny+1)in (0,ny):
    # separate skirt for the site cut
    if i%(ny+1)==0 and i+ny+1<top:o=i+ny+1
    elif i>=top-ny-1 and i<top-1:o=i+1
    elif i%(ny+1)==ny and i>=ny+1:o=i-ny-1
    elif 0<i<=ny:o=i-1
    else:continue
    x,y,z=vs[i];xx,yy,zz=vs[o];h=len(vs)
    vs.extend([(x,y,-4.671),(xx,yy,-4.671)])
    fs.append((i,h,h+1,o));ms.append('plinth');sm.append(False)
  geom(vs,fs,ms,sm)
  level_patch([(-153.743,178.777),(-143.81,178.89),(-142.253,258.34),(-153.797,257.558)],HZ-.23,'moss')
  level_patch([(-99.533,179.895),(36.529,180.104),(36.401,227.438),(-101.633,245.217)],HZ-.245,'moss')
  level_patch([(-153.46,204.494),(-136.14,186.528),(-98.294,192.871),(-97.26,241.746),(-145.895,241.639)],HZ-.056,'walk')
  level_patch([(-149.5,241.123),(-94.391,241.105),(-95.061,272.986),(-150.672,273.106)],CAZ-.134,'walk')
def displace_track(a,b,w,mat='walk',h=.154,lips=.115,pitch=2.18,lines=False,project=shill):
 dx,dy=b[0]-a[0],b[1]-a[1];d=hypot(dx,dy)
 n=max(1,round(d/pitch))
 ux,uy=dy/d,-dx/d
 def pt(t,r,z=0):
  x=a[0]+dx*t+ux*r;y=a[1]+dy*t+uy*r
  return(x,y,project(x,y)+z+h)
 for i in range(n):
  t=i/n;t1=(i+1)/n
  v=[pt(t,-w/2),pt(t,w/2),pt(t1,w/2),pt(t1,-w/2)]
  geom([(x,y,z-.432)for x,y,z in v]+v,BOXF,mat)
  for edge in [-w/2,w/2]:
   beam(pt(t,edge,lips-.063),pt(t1,edge,lips-.063),.162,.13,'granite')
  if lines and i%2==0:beam(pt(t,0,.008),pt(t1,0,.008),.095,.016,'stripe')
  if mat=='walk':beam(pt(t,-.49*w,.004),pt(t,.49*w,.004),.024,.009,'granite')
def hillside_roads():
 zone(H+'/H4   后山台地与林荫道')
 with part('纵横支路 · T字林荫道与侧面花坛'):
  z=HZ+.003
  # east-west from the back parking court to the residential quarter
  gardenpath([(-136.932,198.829),(-94.814,198.829),(-39.507,198.831),(23.091,198.831)],z,5.916,'tarmac','steps',.109)
  gardenpath([(-96.109,179.314),(-94.754,199.331),(-94.944,240.819)],z+.011,6.27,'tarmac','steps',.126)
  gardenpath([(-35.818,178.715),(-39.114,198.74),(-38.973,227.463)],z+.024,5.362,'walk',None)
  gardenpath([(-137.282,221.731),(-94.302,221.731),(-39.213,222.716),(24.123,221.323)],z+.018,4.518,'tarmac','steps',.124)
  for y in seq(184.73,239.171,14):
   if min(abs(y-t)for t in [198.76,221.72])<3.39:continue
   quad(-94.876,y,z+.024,.141,2.112,'yellowline')
  for x in [-117.45,-94.811,-69.783,-39.365,-5.384,19.84]:
   for dx in seq(-1.252,1.252,5):
    quad(x+dx,198.821,z+.048,.29,5.441,'stripe')
  for i in range(7):
   x=-86.392+i*17.36
   if abs(x+39.114)<4:continue
   lamp_post(x,195.46,z,5.71)
   gardenbench(x+.847,194.958,z,180,1)
  for y in [185.635,204.673,216.614,233.192]:lamp_post(-91.321,y,z,5.385)
  for y in [184.8,188.844,192.991]:
   x=-37.018-(y-185.)*.161
   for a in [-.697,.697]:quad(x+a,y,z+.047,.879,.051,'pavegrey')
  for x,y in [(-94.78,198.791),(-94.832,221.713),(-39.447,198.732),(-39.075,222.618),(-35.636,179.341)]:
   for dx in [-1,1]:
    for dy in [-1,1]:
     box(x+2.74*dx,y+2.78*dy,z-.022,.475,.527,.119,'storm')
     for j in range(5):box(x+2.749*dx,y+2.58*dy+j*.094*dy,z+.096,.437,.029,.011,'titanium')
  # dining entrance and slope connecting the ground and service lane
  ramp(-98.024,-91.711,239.798,247.419,z+.021,CAZ-.076,.445,'tarmac')
  for x in [-97.984,-91.767]:
   ramp(x-.079,x+.079,239.799,247.416,z+.182,CAZ+.061,.251,'granite')
   railing((x,239.91),(x,247.306),z+.164,.957,'alum',1.5,1,'chrome',CAZ+.061)
  gardenpath([(-94.711,247.334),(-94.763,269.776)],CAZ-.067,6.041,'tarmac','granite',.128)
  box(-122.784,243.847,CAZ-.358,51.314,4.841,.311,'tarmac')
  box(-144.414,257.581,CAZ-.311,6.04,26.711,.268,'tarmac')
  for x in [-117.52,-145.172]:
   stair(x,238.912,HZ-.131,4.434,2.872,CAZ-HZ+.088,9,'granite','steps')
   for xx in [x-2.18,x+2.18]:railing((xx,238.952),(xx,241.806),HZ-.002,1.,'alum',1.319,1,'chrome',CAZ+.047)
  # Terraces crossed by the uphill paths leading to the circular clearing.
  for a,b,w,m in [((-39.117,227.448),(-37.92,260.71),4.117,'walk'),((-37.92,260.71),(-30.898,284.432),4.117,'walk'),((-94.82,269.376),(-111.597,310.194),3.937,'walk'),((-60.99,248.89),(-13.38,244.21),4.692,'tarmac'),((-107.187,276.212),(-61.39,280.075),4.236,'tarmac'),((-61.39,280.075),(-34.847,287.448),4.117,'tarmac'),((-22.843,288.107),(16.44,266.5),2.549,'walk'),((-37.617,290.778),(-83.836,302.24),3.133,'walk'),((-83.836,302.24),(-111.999,309.896),3.163,'walk'),((-111.797,310.107),(-158.78,316.41),3.146,'walk'),((-158.78,316.41),(-186.35,339.193),3.176,'walk')]:
   displace_track(a,b,w,m,.261,.093,1.271,m=='tarmac')
  for x,y in [(-37.91,260.711),(-111.753,310.118),(-61.233,280.126),(-158.903,316.232)]:cyl(x,y,shill(x,y)-.16,2.218,.514,'walk',24)
  for x,y in [(-35.336,246.465),(-41.6,260.662),(-38.143,276.763),(-50.184,293.338),(-65.123,300.736),(-85.981,305.723),(-106.442,312.238),(-122.153,309.994),(-150.981,312.161),(-162.803,322.51)]:
   lamp_post(x,y,shill(x,y),5.021)
hill_surface()
hillside_roads()
