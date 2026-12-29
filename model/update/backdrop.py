# SPDX-License-Identifier: GPL-3.0-or-later
"""Distant residential skyline visible above the science block. Context only, separate from campus geometry."""
def blocks():
 for key,cn,color in [('cityMist','楼群 · 远灰','8B98AC'),('cityLilac','楼群 · 冷灰','7888A1'),('cityPale','楼群 · 淡白','B2BAC5'),('cityBronze','楼群 · 灰粉','B79E9F'),('cityWhite','楼群 · 白栏','D4D6D7'),('citySmoke','远楼 · 蓝灰窗','5D6879'),('cityWarm','远楼 · 砖红色带','BF917E'),('cityPea','远楼 · 绿釉板','94B3B1')]:
  material(key,cn,color,.477,.146,emit=.155)
 def apartments(style,levels):
  wd=31.64 if style==1 else 23.18
  height=levels*3.133+.914
  wall='cityPale' if style!=2 else 'cityBronze'
  box(0,0,0,wd,18.525,height,wall)
  for j in range(levels):
   z=.375+j*3.133
   for off,ty in [(0,-9.413),(180,9.413)]:
    with frame(0,ty,z,off):
     if style==2:box(0,0,-.01,wd,.07,3.137,['cityLilac','cityPea','cityWarm','cityPale'][min(3,int(4*j/levels))])
     if style==1 or j%6==5:box(0,-.139,2.903,wd+.141,.42,.209,'cityWhite')
     for x in seq(-wd*.433,wd*.433,11 if style==1 else 8):
      box(x,-.061,.419,2.137,.161,2.164 if style else 1.772,pick(['citySmoke','citySmoke','cityLilac','cityMist']))
      box(x,-.177,.494,.109,.173,2.063,'cityPale')
     if style==1:
      for xx in [-12.891,0,12.891]:
       box(xx,-.751,-.041,4.867,1.518,3.143,'cityMist')
       box(xx,-1.556,.175,4.524,.115,2.429,'citySmoke')
       box(xx,-1.609,.189,.137,.181,2.451,'cityPale')
       box(xx,-1.521,2.741,4.927,.514,.331,'cityWhite')
   for sign in [-1,1]:
    box(wd*.5*sign,.0,z+.635,.212,13.835,1.661,'cityMist' if style==1 else 'cityLilac')
    for yy in seq(-6.62,6.62,6):box(wd*.507*sign,yy,z+.634,.154,.368,1.654,wall)
  for d in [-1,1]:
   for x in [-.483,-.293,.293,.483]:
    box(x*wd,d*9.361,.0,.584,.813,height+.222,'cityWhite')
   for y in [-7.032,-2.706,2.706,7.032]:box(d*(wd/2),y,.0,.611,1.08,height+.112,'cityPale')
  box(0,0,height-.005,wd+.783,19.845,.697,'cityWhite')
  box(0,-.343,height+.642,10.282,8.55,4.184,'cityMist')
  if style==1:
   for j in [-1,1]:
    for k in [-1,1]:
     beam((j*12.55,k*7.578,height+.713),(0,0,height+9.64),.817,.736,'cityPale')
   cyl(0,0,height+.764,.582,13.911,'cityWhite',9,.156)
  else:
   for j in [-1,1]:
    for k in [-1,1]:box(j*7.218,k*6.121,height+.61,.791,.817,4.497,'cityWhite')
   box(0,0,height+4.909,18.232,14.471,.861,'cityWhite')
   if style==2:
    for x in [-6.207,0,6.207]:box(x,-4.614,height+5.01,.463,.493,3.596,'cityMist')
    box(0,-4.943,height+8.131,15.887,.283,2.533,'cityPale')
 for j,(style,levels) in enumerate([(0,35),(0,30),(1,25),(1,27),(2,31),(2,24)]):
  with asset('cityPlan'+str(j),'远景 · 居住楼轮廓 '+str(j)):apartments(style,levels)
 for zoneNum,data in enumerate([[(235,-92,1,1.07,-29),(212,-101,0,.978,-25),(196,-111,1,.983,-25),(171,-128,1,.876,-17),(143,-142,2,.905,-19),(116,-142,3,.887,-21),(88,-143,2,.865,-16),(61,-148,3,.852,-12)], [(-115.2,-129,5,.77,13),(-138.4,-141,5,.879,14),(-166.,-144.,4,1.001,17),(-197.,-141,1,.75,18),(-212.,-128,5,.84,12)]]):
  for x,y,i,s,angle in data:
   a=inst('cityPlan'+str(i),x,y,-7.32,180+angle,s,'广场南面 · 远景楼群')
   a.hide_select=True;a.visible_shadow=False;a.visible_diffuse=False
blocks()
