# SPDX-License-Identifier: GPL-3.0-or-later
"""Author two physically traversable 40-second camera tracks. Coordinates in Blender metres."""
from pathlib import Path
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
import json,math,numpy as np
W=Path(__file__).parent
fps=25
T=np.arange(1000)/fps
def tab(keys,s=.21):
 keys=np.array(keys,dtype=float)
 y=PchipInterpolator(keys[:,0],keys[:,1:],extrapolate=False)(np.clip(T,keys[0,0],keys[-1,0]))
 return gaussian_filter1d(y,s*fps,mode='nearest',axis=0)
def curve(keys,s=.24):
 return tab(keys,s).T[0]
def ramp(y):
 t=max(0,min(1,(y+31)/91.));floor=-4.18+(t*t*(3-2*t))*4.36+.012
 if y<=45.172:return floor
 if y>54.481:return .214
 t=(y-45.172)/9.309
 return ((2*t-3)*t*t+1)*(-.11838)+((t-2)*t+1)*t*9.309*.03932+(-2*t+3)*t*t*.214+(t-1)*t*t*9.309*.003
def sync(t,v):return .5*(1.+np.tanh((T-t)/v))
def walk(route):
 if route=='book':
  xy=tab([(0,-95.205,38.952),(.39,-95.204,38.963),(1.52,-95.16,40.003),(5,-94.998,45.159),(10,-94.719,52.893),(12.51,-94.579,56.696),(13.35,-94.572,57.944),(14.28,-94.909,59.215),(15.19,-95.784,60.231),(16.15,-97.06,60.602),(17.17,-98.482,60.712),(18.01,-99.638,60.748),(18.67,-100.56,60.617),(20.01,-102.418,60.115),(22,-105.251,59.827),(24.28,-108.437,59.813),(26.42,-111.395,59.856),(27.81,-113.221,59.767),(28.66,-114.155,59.489),(29.544,-114.584,58.956),(30.076,-114.64,58.581),(30.52,-114.648,58.276),(31.143,-114.657,57.809),(32.68,-114.657,56.251),(33.51,-114.644,55.439),(34.532,-114.616,54.362),(35.52,-114.226,53.792),(36.925,-113.108,53.676),(38.51,-111.927,53.618),(39.52,-111.712,53.601),(39.96,-111.704,53.601)],.183)
  yaw=curve([(0,87.7),(3.54,86.149),(8,88.36),(11.13,91.07),(12.71,99.17),(14.38,127.42),(15.9,160.8),(17.52,181.261),(18.36,192.04),(20.03,206.64),(22.62,228.52),(24.34,247.71),(25.568,258.342),(26.77,254.448),(28.075,258.031),(29.76,267.034),(31.543,269.05),(33.385,271.393),(34.49,279.11),(35.77,296.283),(36.991,318.92),(38.266,333.913),(39.52,335.47),(39.96,335.383)],.32)
  elev=curve([(0,4.63),(4.5,5.39),(10.1,2.23),(13.55,2.54),(15.7,4.57),(17.88,3.28),(20.7,4.216),(22.5,6.249),(24.51,8.52),(25.523,6.922),(27.29,1.16),(29.365,-6.757),(30.99,-3.706),(32.74,-.267),(34.81,-1.264),(36.068,-1.35),(38.49,-4.783),(39.96,-4.359)],.355)
  ground=np.array([ramp(y)for x,y in xy])+.119*sync(17.68,.255)-.065*sync(19.69,.26)+.151*sync(29.58,.224)+.134*sync(30.084,.209)+.134*sync(30.527,.211)+.011*sync(33.56,.167)
  foot=1.617
 else:
  xy=tab([(0,88.13,80.967),(.46,88.138,80.967),(1.5,89.189,80.966),(3.925,92.677,80.951),(6.24,96.124,80.945),(8.51,99.329,80.85),(9.475,100.319,81.115),(10.619,101.053,82.393),(12.17,102.124,84.223),(13.758,103.672,85.823),(16,106.703,87.157),(17.43,108.77,87.699),(20.35,113.155,87.827),(23.797,118.458,87.134),(26.065,121.927,86.613),(29.647,127.528,87.255),(31.408,130.108,87.592),(35.156,135.92,88.187),(37.64,139.739,88.297),(39.42,142.417,88.221),(39.919,142.81,88.209),(39.96,142.818,88.209)],.238)
  yaw=curve([(0,-.28),(4.421,.092),(6.38,.36),(8.33,1.59),(9.085,6.257),(10.614,37.87),(11.53,43.902),(13.397,28.85),(16.234,19.63),(19.187,18.42),(22.26,25.06),(25.527,24.032),(29.72,21.23),(32.884,19.27),(34.718,14.703),(36.867,-4.941),(38.515,-19.77),(39.74,-24.173),(39.96,-24.32)],.286)
  elev=curve([(0,1.77),(3.92,1.06),(6.075,2.536),(8.28,4.05),(9.68,2.643),(11.011,1.76),(12.37,1.372),(14.059,4.232),(16.209,4.62),(21.496,3.947),(24.948,3.19),(27.37,4.653),(29.67,5.983),(33.205,6.49),(35.366,5.84),(37.665,11.717),(39.893,14.34)],.319)
  ground=4.352+.038*sync(7.58,.26)-.006*sync(15.87,.36)+.012*sync(23.076,.47)
  foot=1.609
 dt=1./fps
 vel=np.gradient(xy,dt,axis=0);speed=np.linalg.norm(vel,axis=1)
 norm=vel/np.maximum(.21,speed)[:,None]
 amp=gaussian_filter1d(np.clip(speed/1.25,0,1),.21*fps)
 phase=2*np.pi*np.cumsum(.54+.417*amp)/fps
 # Damped optical stabilisation. Feet follow the ramp and independent stair nosings.
 body=xy+np.column_stack((-norm[:,1],norm[:,0]))*(.0096*amp*np.sin(phase))[:,None]
 eye=ground+foot-.00544*amp*np.cos(2*phase+.3)-.00196*amp*np.cos(phase+.671)
 shoulder=amp*np.sin(phase-.39)
 yaw=yaw+.071*shoulder
 elev=elev+.032*amp*np.sin(2*phase)+.021*shoulder
 roll=.064*shoulder-.018*np.gradient(yaw,dt)
 frames=np.column_stack((body,eye,yaw,elev,roll,ground))
 print(route,'distance',round(np.sum(speed)/fps,3),'peak speed',round(np.max(speed),3),'max yaw rate',round(np.max(abs(np.gradient(yaw,dt))),3),'max pitch rate',round(np.max(abs(np.gradient(elev,dt))),3))
 return np.round(frames,7).tolist()


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="重新计算两条 40 秒相机轨迹")
    parser.add_argument("--out", type=Path, default=Path("curves-new.json"))
    target = parser.parse_args().out
    with target.open("x", encoding="utf-8") as output:
        json.dump({q: walk(q) for q in ("book", "east")}, output, ensure_ascii=False)
