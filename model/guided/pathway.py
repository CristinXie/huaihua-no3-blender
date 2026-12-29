# SPDX-License-Identifier: GPL-3.0-or-later
"""Single uninterrupted walk between two classrooms. Coordinates in scene
metres, seconds, compass heading east of north and signed pitch. Uses a
monotone cubic Hermite interpolator and the same stair as the ten-shot tour."""
from pathlib import Path
import math,sys
from math import cos,sin,pi,radians,degrees,hypot,dist
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'walk'))
from route import spline,ascent
FPS=24
START=1001
SECONDS=64.
END=START+int(SECONDS*FPS)-1
def at(t):
 return min(END,max(START,START+round(t*FPS)))
def timeof(n):return max(0.,min(SECONDS,(n-START)/FPS))
stairScale=1.237736
# Rear aisle of 204. The door rotates away from the viewer in the gap
# behind the last row, with the hinge against the side wall.
entry=[
 (0.,-82.192,158.886,7.998,90.,-4.12),
 (1.4,-82.192,158.886,7.998,90.,-4.12),
 (2.45,-82.188,158.504,8.015,115.,-6.79),
 (3.12,-82.185,157.928,8.032,150.,-7.93),
 (3.98,-82.164,156.892,8.025,167.,-7.68),
 (5.118,-82.075,155.561,8.022,167.71,-5.67),
 (5.469,-82.034,155.128,8.023,167.599,-5.39),
 (6.,-81.91,154.458,8.025,170.5,-4.15),
 (6.6,-81.735,153.763,8.026,153.26,-3.69),
 (7.23,-81.325,153.048,8.03,121.36,-2.12),
 (7.95,-80.476,152.771,8.041,97.133,-1.477),
 (9.4,-78.81,152.738,8.053,81.21,-1.31),
 (11.05,-76.724,152.733,8.029,77.83,-.22),
 (13.14,-74.153,152.752,8.021,103.35,-3.69),
 (14.55,-72.466,152.729,8.042,129.916,-6.7),
 (15.44,-71.291,152.764,8.044,126.232,-5.943),
 (16.75,-69.714,152.725,8.037,99.74,-4.271),
 (18.49,-67.487,152.704,8.017,70.16,-.077),
 (19.93,-65.838,152.749,8.014,64.775,1.876),
 (20.813,-64.797,152.826,8.019,52.376,2.042),
 (21.63,-64.001,153.162,8.033,27.298,2.08),
 (22.15,-63.759,153.684,8.036,11.684,3.04),
 (22.65,-63.693,154.248,8.033,4.607,4.113)]
# Spline time is the original distance parameter. Leave the landing toward
# the east, from the right-hand return flight into the third-floor gallery.
stairT=22.65-1.03*stairScale
def stairs_row(r):
 t,x,y,z,theta,pitch=r
 return stairT+t*stairScale,x,y,z,theta,pitch
middle=[stairs_row(r)for r in ascent if 1.73<=r[0]<=10.91]
arrival=[
 (35.77,-62.024,155.218,11.748,172.35,-2.41),
 (36.62,-61.937,154.192,11.746,158.81,-4.198),
 (37.254,-61.647,153.501,11.743,134.05,-5.049),
 (37.851,-61.071,153.009,11.741,108.57,-4.339),
 (38.583,-60.185,152.821,11.733,92.68,-2.921),
 (40.45,-57.841,152.771,11.747,79.119,-.12),
 (42.405,-55.46,152.763,11.753,87.077,-2.017),
 (44.419,-53.077,152.792,11.746,74.391,-1.467),
 (45.198,-52.086,152.778,11.737,56.902,-1.433),
 (46.058,-51.193,153.044,11.736,22.96,-1.94),
 (46.625,-51.019,153.646,11.74,4.043,-3.005),
 (47.171,-51.057,154.369,11.732,-1.824,-3.451),
 (47.85,-51.269,155.124,11.743,5.152,-4.322),
 (48.59,-51.344,155.944,11.755,24.531,-4.564),
 (49.596,-51.376,156.927,11.775,48.201,-6.759),
 (50.68,-51.369,157.994,11.767,70.262,-6.684),
 (51.616,-51.334,158.664,11.747,87.776,-6.115),
 (52.897,-51.285,158.839,11.723,91.562,-4.021),
 (54.496,-51.231,158.827,11.674,91.654,-3.273),
 (55.227,-51.194,158.723,11.625,96.608,-5.491),
 (56.588,-51.049,158.478,11.602,111.115,-25.341),
 (57.762,-50.908,158.245,11.567,104.748,-49.392),
 (58.86,-50.871,158.164,11.452,98.535,-56.742),
 (60.13,-50.866,158.144,11.449,96.51,-56.808),
 (61.749,-50.874,158.164,11.567,94.581,-25.543),
 (63.01,-50.901,158.219,11.723,92.244,-5.412),
 (64.,-50.901,158.219,11.723,92.244,-5.412)]
keys=entry+middle+arrival
assert all(b[0]>a[0]for a,b in zip(keys,keys[1:]))
curve=spline(keys)
def smooth(t,a,b):
 x=max(0.,min(1.,(t-a)/(b-a)))
 return x*x*(3.-2*x)
def signature(t):
 x,y,z,yaw,pitch=curve(t,SECONDS)
 # A light natural motion is linked to distance along each flight.
 u=(t-stairT)/stairScale
 if 1.53<u<5.3:phase=(y-155.64)/(5.03/11)
 elif 7.72<u<11.35:phase=(160.67-y)/(5.03/11)
 else:phase=t*1.876
 falloff=smooth(t,1.8,3.)*(1.-smooth(t,50.25,52.))*(1.-.8*smooth(t,44.6,45.9)*(1.-smooth(t,47.0,48.5)))
 if 0.<u<13.:
  # Cross-fade the small heave at the two landings.
  for turn in (1.53,5.3,7.72,11.35):falloff*=smooth(abs(u-turn),0.,.44)
 z+=.00613*cos(2*pi*phase)*falloff
 page=smooth(t,55.3,58.79)*(1.-smooth(t,60.36,62.9))
 board=smooth(t,50.29,53.147)*(1.-smooth(t,54.74,56.6))
 leaving=1.-smooth(t,1.,3.9)
 stairs=smooth(t,20.56,23.021)*(1.-smooth(t,35.03,37.78))
 end=smooth(t,61.59,63.5)
 lens=19.77+9.75*board+18.1*page+4.7*leaving-1.76*stairs+7.9*end
 exposure=.179+.321*stairs+.051*smooth(t,6.,7.5)-.213*smooth(t,46.32,48.55)
 # Both leaves are local to this shot and obey their modelled hinges.
 door204=-89.75*smooth(t,3.345,4.692)
 door301=-89.75*smooth(t,43.18,44.696)
 return x,y,z,yaw,pitch,lens,exposure,door204,door301
def sample(n):return signature(timeof(n))
stops=[
 (0.,'204 · 课后'),(3.9,'数学教室后门'),(8.44,'二层南廊'),(14.4,'从外廊看广场'),(19.935,'经过 203'),
 (23.15,'西内梯入口'),(25.437,'第一跑'),(29.609,'半层平台'),(32.89,'第二跑'),
 (36.216,'到达三楼'),(41.86,'经过 302'),(45.56,'301 门前'),(49.88,'沿后排进入'),
 (53.837,'语文课堂'),(59.371,'第 05 席的课本'),(63.248,'抬头看黑板')]
if __name__=='__main__':
 print(START,END,len(stops))
 q=[signature(i/FPS)for i in range(END-START+1)]
 for i in range(5):
  print('axis',i,'speed',max((round(abs(a[i]-b[i])*FPS,2),k/FPS)for k,(a,b)in enumerate(zip(q,q[1:]))))
 print('path',sum(dist(a[:3],b[:3])for a,b in zip(q,q[1:])))
