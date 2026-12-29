# SPDX-License-Identifier: GPL-3.0-or-later
"""Camera paths in model metres, designed for this campus. No interpolation of images."""
from math import sin,cos,pi,atan2,degrees,hypot,sqrt,dist
from bisect import bisect_right
from dataclasses import dataclass
from typing import Callable
FPS=24
def ease(q):
 q=min(max(0.,q),1.)
 return .43*q+.57*q*q*(3-2*q)
def mix(a,b,t):return tuple(v+(w-v)*t for v,w in zip(a,b))
def sight(pos,target):
 x,y,z=[b-a for a,b in zip(pos,target)]
 return degrees(atan2(x,y)),degrees(atan2(z,hypot(x,y))),dist(pos,target)
def slider(a,b,u,v=None,tilt=0):
 def pose(t,duration):
  q=ease(t/duration)
  pos=mix(a,b,q);point=mix(u,v,q)if v else u
  yaw,pitch,focus=sight(pos,point)
  return (*pos,yaw,pitch+tilt,focus)
 return pose
def spline(keys,straight=False):
 times=[row[0]for row in keys]
 spacing=[b-a for a,b in zip(times,times[1:])]
 rows=[r[1:]for r in keys]
 slopes=[[(v2-v1)/dt for v1,v2 in zip(p,q)]for dt,p,q in zip(spacing,rows,rows[1:])]
 def gradient(i,k):
  if i<=0:return slopes[0][k]*.48
  if i>=len(keys)-1:return slopes[-1][k]*.42
  a,b=slopes[i-1][k],slopes[i][k]
  if a*b<=0:return 0.
  w1=2*spacing[i]+spacing[i-1];w2=spacing[i]+2*spacing[i-1]
  return (w1+w2)/(w1/a+w2/b)
 deriv=[[gradient(i,k)for k,v in enumerate(row)]for i,row in enumerate(rows)]
 def pose(t,duration):
  t=t*times[-1]/duration
  i=min(len(spacing)-1,max(0,bisect_right(times,t)-1))
  h=spacing[i];s=max(0.,min(1.,(t-times[i])/h));e=s*s*(3-2*s)
  return tuple(a+e*(b-a)+h*s*(1-s)*((1-s)*g-s*g1)for a,b,g,g1 in zip(rows[i],rows[i+1],deriv[i],deriv[i+1]))
 return pose
def walk(path,step=1.81,amount=.007):
 f=spline(path)
 def pose(t,d):
  x,y,z,yaw,pitch=f(t,d)
  z+=amount*sin(2*pi*step*t)*min(1,t*1.5,(d-t)*1.5)
  return x,y,z,yaw,pitch,4.
 return pose
def classroom(cx,x,y,z):return (cx+y,158.73-x,6.4+z)
def studypos(x,y,z):return classroom(-78.25,x,y,z)
def litpos(x,y,z):return classroom(-69.13,x,y,z)
def engpos(x,y,z):return classroom(-56.56,x,y,z)
@dataclass
class Take:
 key:str
 name:str
 count:int
 pose:Callable
 lens:float
 ev:float
 shift:float=0
 dof:float=0
 light:str='day'
 first:int=0
 last:int=0
 def sample(self,n):
  assert self.first<=n<=self.last
  return self.pose((n-self.first)/FPS,(self.count-1)/FPS)
# The pivot of the west door is on its west jamb. Walk through the free side.
enter=[
 (0.,-80.453,152.634,8.028,-46.08,-4.01),
 (.55,-81.071,152.852,8.026,-30.6,-4.49),
 (1.20,-81.688,153.534,8.022,-8.6,-4.57),
 (1.91,-81.831,154.467,8.029,9.78,-4.68),
 (2.54,-82.013,155.299,8.037,26.9,-5.93),
 (2.73,-82.064,155.548,8.042,31.9,-6.36),
 (3.08,-82.201,156.075,8.046,41.27,-6.74),
 (4.28,-82.227,157.637,8.079,66.41,-7.08),
 (5.63,-82.201,159.303,8.098,88.1,-5.77),
 (6.55,-82.187,159.957,8.109,99.07,-4.33)]
# Eye level follows the stair pitch at a constant offset, with the turn on the landing.
ascent=[
 (0.,-63.432,152.702,8.022,1.9,3.1),
 (.85,-63.579,153.962,8.028,.32,4.2),
 (1.75,-63.671,155.382,8.061,-.04,6.01),
 (2.,-63.676,155.741,8.141,-.06,7.09),
 (3.42,-63.678,157.877,8.963,.3,8.2),
 (4.92,-63.655,160.146,9.807,5.5,3.45),
 (5.44,-63.612,160.874,9.894,19.6,-1.27),
 (5.92,-63.47,161.407,9.898,42.95,.07),
 (6.46,-62.961,161.743,9.899,81.,2.77),
 (7.05,-62.273,161.535,9.897,129.67,2.068),
 (7.50,-62.102,161.061,9.899,158.45,1.44),
 (7.85,-62.029,160.623,9.983,170.04,6.44),
 (8.26,-62.008,159.999,10.226,177.92,7.51),
 (9.75,-62.015,157.741,11.047,180.21,6.73),
 (10.91,-62.018,155.965,11.709,183.7,1.08),
 (11.33,-62.04,155.302,11.751,189.88,-2.4),
 (11.98,-62.188,154.261,11.755,213.99,-4.14),
 (12.53,-62.513,153.514,11.748,241.51,-5.49),
 (13.25,-63.478,152.881,11.74,264.83,-4.44)]
climb=spline(ascent)
def threshold(turn,low,high):
 for _ in range(32):
  mid=.5*(low+high)
  if (climb(mid,13.25)[1]-160.67)*turn<0:low=mid
  else:high=mid
 return .5*(low+high)
corner_in=threshold(1,4.,6.)
corner_out=threshold(-1,6.5,8.6)
def stride(t,d):
 u=13.25*t/d
 y=climb(u,13.25)[1]
 if u<corner_in:return (y-155.64)/(.626 if y<155.64 else 5.03/11)
 if u<corner_out:return 11+5*(u-corner_in)/(corner_out-corner_in)
 if y>=155.64:return 16+(160.67-y)/(5.03/11)
 return 27+(155.64-y)/.617
def stair_camera(t,d):
 # Vertical movement and sound both refer to these step phases.
 x,y,z,yaw,pitch=climb(t,d)
 phase=stride(t,d)
 z+=.0093*cos(2*pi*phase)*min(1.,t*1.5,(d-t)*1.5)
 return x,y,z,yaw,pitch,4.
takes=[
 Take('main','广场与双塔',84,slider((-43.761,90.883,4.383),(-40.153,96.086,4.754),(-35.67,147.21,9.15),(-35.67,149.05,10.197)),22.72,-.201,.101),
 Take('enter','从南廊走入 204',162,walk(enter,1.724,.005),19.78,.178),
 Take('notes','课本与课堂笔记',72,slider(studypos(-2.307,-2.111,1.35),studypos(-2.646,-2.097,1.482),studypos(-2.718,-1.369,.807),studypos(-2.662,-1.407,.808)),44.38,.179,0,7.6),
 Take('teacher','讲台回望',66,slider((-74.468,156.252,8.199),(-74.336,157.679,8.26),(-80.962,159.579,7.681),(-80.763,159.386,7.706)),20.574,.227),
 Take('corridor','沿着南向外廊',102,slider((-79.55,152.72,8.017),(-73.344,152.709,8.055),(-64.775,153.582,7.744),(-61.36,153.916,7.842)),23.81,.264),
 Take('poetry','203 语文课堂',72,slider(litpos(2.301,-3.806,1.599),litpos(.275,-3.808,1.692),litpos(-.874,3.605,1.253),litpos(-.067,3.97,1.411)),20.64,.171),
 Take('english','202 英语演讲课',72,slider(engpos(-2.813,-.304,1.6),engpos(-2.013,.273,1.653),engpos(.128,3.974,1.775),engpos(.104,4.123,1.772)),25.426,.124),
 Take('stairs','从二层沿西梯到三层',396,stair_camera,18.47,.529),
 Take('late','晚自习的灯光',84,slider(studypos(.519,-3.851,1.557),studypos(-.739,-3.821,1.621),studypos(-.345,3.303,1.337),studypos(-.359,3.77,1.426)),21.36,.38,light='evening'),
 Take('dusk','暮色中的教学楼',90,slider((-40.371,95.74,4.214),(-45.568,91.473,4.168),(-35.711,145.41,9.79),(-36.12,145.212,10.167)),23.119,1.653,.096,light='evening')
]
cursor=1
for e in takes:
 e.first=cursor;e.last=cursor+e.count-1;cursor=e.last+1
total=cursor-1
night=next(a.first for a in takes if a.light=='evening')
def shot(n):return next(t for t in takes if t.first<=n<=t.last)
bykey={s.key:s for s in takes}
if __name__=='__main__':
 for t in takes:
  poses=[t.sample(i)for i in range(t.first,t.last+1)]
  maxspeed=max(dist(a[:3],b[:3]) for a,b in zip(poses,poses[1:]))*FPS
  maxrot=max(abs(a[3]-b[3]) for a,b in zip(poses,poses[1:]))*FPS
  print('%s %4d-%4d %5.2fs %.2fm/s max, %.2f°/s max'%(t.key,t.first,t.last,t.count/FPS,maxspeed,maxrot))
 print(total,total/FPS)
