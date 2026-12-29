# SPDX-License-Identifier: GPL-3.0-or-later
# A short section of the double-track Hu-Kun railway, lower than the garden.
def railway():
 zone(K+'/K5   沪昆铁路 · 轨道与石砌挡土墙')
 material('ballast','道砟','756E65',.98,noise=(21,'BAA48A'),bump=(26,.049,.851))
 material('railmetal','钢轨','91604A',.483,.624,noise=(13.73,'654C43'))
 for i in range(5):
  with asset('ret'+str(i),'护坡 · 毛石 '+str(i+1)):
   for row in range(9):
    n=pick([6,7,8,9,10]);xs=[0]+[j*4.5/n+rnd(-.075,.079)for j in range(1,n)]+[4.5]
    for a,b in zip(xs,xs[1:]):
     dx=(b-a)*.5;xx=(a+b)*.5;z=.459*row+.207
     pts=[(xx+dx*u*rnd(.914,1.003),z+.22*v*rnd(.908,1.048))for u,v in [(-.961,-.316),(-.697,-.969),(.435,-.932),(.962,-.456),(.857,.643),(.511,.938),(-.632,.972),(-.971,.587)]]
     extrudeXZ(pts,.089-.039*row,.136,pick(['stone','stone','granite','steps','pebble','old']))
 with asset('sleeper','枕木与扣件'):
  box(0,0,-.113,.234,2.558,.174,'concrete')
  for y in [-.751,.751]:
   box(0,y,.053,.203,.329,.047,'railmetal')
   for u in [-.115,.115]:cyl(0,y+u,.075,.034,.081,'iron',6)
 x0=-253.311;x1=36.257;y0=rearline(x0);y1=rearline(x1)
 d=hypot(y1-y0,x1-x0);z=8.396;ang=degrees(atan2(y1-y0,x1-x0))
 with frame(x0,y0,z,ang):
  with part('双线铁路 · 路基、排水沟与轨排'):
   box(d/2,1.878,-13.049,d,13.68,12.81,'stone')
   box(d/2,2.872,-.37,d,11.62,.379,'ballast')
   for y in [-1.795,7.468]:
    box(d*.5,y,.009,d,.573,.112,'granite')
    box(d*.5,y,.115,d,.371,.022,'slate')
   for y in [.732,4.932]:
    for xx in seq(.204,d-.219,round(d/.612)):
     inst('sleeper',xx,y,.025)
    for s in [-1,1]:
     yp=y+.751*s
     box(.5*d,yp,.121,d,.149,.027,'railmetal')
     box(.5*d,yp,.148,d,.026,.105,'railmetal')
     box(.5*d,yp,.247,d,.072,.041,'railmetal')
     box(.5*d,yp,.285,d,.065,.012,'titanium')
   for y in [-3.624,8.289]:
    box(d*.5,y,-.236,d,.332,.512,'steps')
   # sloped stone retention on the south side
   for i in range(floor(d/4.5)):
    inst('ret'+str(i%5),4.5*i,-2.811,.016)
   beam((.014,-3.537,1.953),(d,-3.537,1.953),1.409,4.24,'slate',5)
   box(.5*d,-3.691,4.126,d,1.371,.212,'steps')
   railing((.03,-3.428),(d-.086,-3.428),4.313,1.466,'pipe',2.212,1,'chrome')
   for j in seq(1,d-1,round(d/4.44)):
    box(j,-3.439,4.322,.121,.171,1.774,'alum')
   # Connect the higher side to the rolling lawn using the exact same height function
   for u,v in zip(seq(0,d,117),seq(0,d,117)[1:]):
    def pt(x,t):
     wx,wy,q=local((x,t,0))
     return shill(wx,wy)-z+.031
    variable_patch([(u,-7.213,pt(u,-7.213)),(v,-7.213,pt(v,-7.213)),(v,-3.86,4.242),(u,-3.86,4.242)],'moss',-5.793)
  with part('接触网 · 预应力杆和绝缘子'):
   xs=seq(5.44,d-4.18,8)
   for h,cent in [(-1,-1.321),(1,7.183)]:
    for i,x in enumerate(xs):
     with frame(x,cent,.0,0 if h==1 else 180):
      box(0,0,.003,.612,.842,.491,'steps')
      for side in [-1,1]:box(0,.145*side,.421,.227,.125,8.243,'concrete')
      for ht in seq(.484,8.62,18):box(0,0,ht,.232,.29,.173,'concrete')
      for ht in [5.17,7.143]:
       box(0,-.063,ht,.317,.418,.172,'steel')
       rod((0,-.179,ht+.077),(0,-.755,ht+.099),.034,'alum',7)
       for k in range(7):rod((0,-.316-k*.05,ht+.091),(0,-.334-k*.05,ht+.097),.071,'jade',9)
      rod((0,-.685,5.281),(0,-2.437,7.115),.043,'steel',9)
      rod((0,-.734,7.232),(0,-2.437,7.115),.04,'steel',9)
      rod((0,-1.096,5.746),(0,-2.276,5.811),.03,'steel',8)
      rod((0,-2.219,5.807),(0,-2.151,5.627),.024,'iron',8)
      box(0,.022,8.611,.293,.549,.111,'titanium')
    y=cent-h*2.15
    for x0p,x1p in zip([.102]+xs,xs+[d-.139]):
     pts=[]
     for i in range(13):
      f=i/12;xx=x0p+(x1p-x0p)*f;ht=7.111-2.349*f*(1-f)
      pts.append((xx,y,ht))
      if i%2==1:rod((xx,y,5.622),(xx,y,ht),.009,'iron',5)
     tubepts(pts,.016,'iron',6);rod((x0p,y,5.623),(x1p,y,5.623),.018,'railmetal',6)
railway()
