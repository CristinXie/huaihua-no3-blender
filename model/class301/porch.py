# SPDX-License-Identifier: GPL-3.0-or-later
"""A second gallery study spot. It faces across the gallery, leaving the open
side clear. The published portrait contains a blue desk with a metal basket.
A freshly drawn exercise on refraction sits on the writing surface."""
def hall_optics():
 z=.7733
 with asset('halloptics','301 外廊 · 折射作图和练习册'):
  with frame(.009,-.004,z,-1.52):
   # Open spread and printed title bars. The diagram is constructed in the
   # plane of the right page, including the normal and both angle arcs.
   slab(rounded(0,0,.376,.268,.005,5),0,.002,'mathcyan')
   for side in [-1,1]:
    x=side*.093
    box(x,0,.002,.184,.261,.011,'notebook')
    box(x,.001,.01305,.182,.261,.00046,'paper')
    box(x,.109,.01358,.163,.021,.00041,'clBook')
    ink('作  图  练  习'if side<0 else'光的折射',x,.109,.01415,.084,.0101,'paper','bold',0,True)
    box(x,-.116,.01362,.156,.00071,.00027,'clBook')
    ink('28'if side<0 else'29',x,-.122,.01404,.01052,.00447,'clInk','song',0,True)
    for t in range(8):box(x,-.13,.003+t*.001175,.184,.00147,.000269,'linen')
   box(0,0,.008,.0016,.259,.004,'linen')
   for j,t in enumerate(['一   画出界面的法线','二   标明折射角','三   比较两个角']):
    yy=.077-j*.064
    ink(t,-.095,yy,.01396,.129,.0106,'clInk','song',0.,True)
    for v in (1,2,3):line(-.165,yy-.0121*v,-.024,yy-.0121*v,.01389,.00033,'notegrid')
   ink('空气',.042,.072,.01392,.027,.0083,'clInk','bold',0,True)
   quad(.094,-.032,.01384,.151,.077,'clPoster')
   ink('水',.036,-.053,.0141,.012,.0096,'clInk','bold',0,True)
   line(.018,.0065,.17,.0065,.01405,.000918,'mathcyan')
   for t in np.linspace(-.068,.072,15):line(.093,t,.093,t+.0061,.01411,.00044,'clInk')
   # A ray travels 45 degrees from the normal and refracts into water.
   x0,y0=.093,.0065
   alpha=math.asin(math.sin(pi/4)/1.333)
   for angle,sign,col in [(pi/4,-1,'clGouache'),(alpha,1,'mathcyan')]:
    dx,dy=sign*sin(angle),-sign*cos(angle)
    line(x0,y0,x0+.082*dx,y0+.082*dy,.01421,.00166,col)
    tx,ty=x0+dx*.062,y0+dy*.062
    for side in (-1,1):line(tx,ty,tx-dx*sign*.009+dy*side*.0029,ty-dy*sign*.009-dx*side*.0029,.01446,.00145,col)
    stroke([(x0+.024*sign*sin(t),y0-.024*sign*cos(t))for t in seq(0,angle,17)],.01457,.000841,'clGlass')
    ink('i' if sign<0 else 'r',x0+.039*sign*sin(angle*.51),y0-.039*sign*cos(angle*.51),.01481,.0049,.00824,'clInk','song',0,True)
   ink('光从空气射入水中',.093,-.089,.01404,.113,.0098,'clCord','kai',0,True)
   ink('折射角小于入射角',.093,-.105,.01404,.099,.0073,'clGlass','song',0,True)
   ink('法线',-.13,.06,.01441,.029,.01,'clInk','kai',-7.,True)
   stroke([(-.129,-.019),(-.12,-.024),(-.111,-.011)],.01423,.00094,'deepred')
  gelpen(.218,-.021,z,-4.,'teal')
  gelpen(.247,-.031,z,1.24,'navy',True)
  ruler(.001,.159,z,2.29)
  rb(-.237,.093,z,.063,.041,.015,-7.,'paper')
  rb(-.237,.093,z+.0151,.034,.041,.00092,-7.,'mathcyan')
zone('3/三层 · 外廊自习桌')
hall_optics()
with room():
 with frame(5.184,.473,.00065,-90.):
  halltable=place_mesh(desk[1].data,'301 外廊 · 蓝色自习桌',local((0.,0.,0.)),direction(),(1.,1.,1.),here)
  hallchair=place_mesh(chairs[1].data,'301 外廊 · 书写椅',local((0.,0.,0.)),direction(),(1.,1.,1.),here)
  parent_local(hallchair,halltable,(-.002,-.389,0.),radians(1.33))
  homework=inst('halloptics',0,0,0,name='301 外廊 · 光学作图练习')
  parent_local(homework,halltable)
  halltable['说明']='移动课桌，椅子和光学练习册会一并跟随。走廊自习位未列入教室席号表。'
 with part('301 外廊 · 白色线槽、卡箍与转接线',.00127):
  for y in seq(-4.39,4.39,9):
   box(4.676,y,3.027,.177,.048,.312,'tile2')
   box(4.697,y,3.041,.251,.031,.027,'steel')
   rod((4.698,y,3.049),(4.706,y,3.197),.0079,'steel',8)
  box(4.663,0,3.157,.212,8.856,.098,'milk')
  box(4.669,0,3.147,.218,8.897,.019,'tile2')
  for y in [-1.94,1.94]:
   box(4.543,y,2.742,.098,.207,.15,'cream')
   tubepts([(4.71,y,3.13),(4.729,y,2.983),(4.657,y,2.887),(4.557,y,2.854),(4.548,y,2.883),(4.548,y,2.831)],.0074,'darkalu',7)
# Match the mineral tone on the third-floor gallery slab. Grout lines are
# already modelled, so no overlapping surface is added.
for poly in mesh.polygons:
 w=block.matrix_world@poly.center
 if poly.normal.z>.999 and abs(w.z-Z0)<.0011 and 152.<w.y<154. and abs(w.x-AX)<.11:
  poly.material_index=list(mesh.materials).index(MAT['clTile'])

# Existing fluorescent fittings are visible in the central bridge. Add
# their diffuse contribution where the deep return blocks lateral daylight.
for disp in (-4.735,0.,4.735):
 area_light('三层 · 中廊漫射灯',(AX+disp,152.876,Z0+2.86),(AX+disp,152.97,Z0+.47),81.,3.107,.691,'FEF6ED',M)
 area_light('三层 · 中廊天花反射',(AX+disp,152.935,Z0+2.089),(AX+disp,153.016,Z0+3.46),45.,3.153,1.095,'F4F7FF',M)
