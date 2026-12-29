# SPDX-License-Identifier: GPL-3.0-or-later
"""Four physical panels. The two centre leaves run past the fixed outer
leaves; strokes, trim, grips and wheel housings travel together."""
push301=[]
def poetry_board():
 zone('301/301 · 四扇绿板与板书')
 with part('301 · 金属包边、推拉槽与粉笔沟',.00126):
  for xx in [-2.194,-1.049,0,1.049,2.194]:
   box(xx,4.4595,1.012,.087,.056,1.437,'wood2')
  box(0,4.403,.955,4.75,.073,1.579,'clMetal')
  for side in (-1,1):
   x=side*1.7385
   for zrail in [1.091,2.386]:box(x,4.364,zrail,1.025,.020,.019,'iron')
   box(side*1.159,4.329,.992,.031,.04,1.489,'clMetal')
   box(side*1.156,4.307,1.014,.006,.005,1.44,'clShine')
   x=side*2.336
   box(x,4.304,.962,.057,.122,1.565,'clMetal')
   box(x-.018*side,4.24,.984,.006,.006,1.527,'clShine')
   for z in [1.033,2.407]:rod((x,4.241,z),(x,4.234,z),.0042,'steel',8)
  for z,h in [(.948,.059),(2.469,.063)]:
   box(0,4.328,z,4.763,.17,h,'clMetal')
   box(0,4.242,z+.0096,4.738,.007,.0098,'clShine')
   box(0,4.285,1.006 if z<1 else 2.464,4.592,.011,.006,'iron')
  box(0,4.253,.925,4.75,.173,.027,'clMetal')
  box(0,4.175,.942,4.749,.015,.021,'clShine')
  for p in [-1.781,-.581,.582,1.778]:
   box(p,4.258,2.48,.743,.023,.013,'steel')
  for j in range(3):
   x=-1.69+j*.646
   for a in range(5):
    y=4.207+a*.019
    rod((x+rnd(-.041,.016),y,.96055),(x+rnd(.068,.084),y,.96055),.0085,pick(['chalk','clPowder','clPale','clSalmon']),8)
  for x in (-.717,1.19):
   box(x,4.209,.952,.173,.069,.026,'rubber')
   box(x,4.209,.977,.17,.072,.029,'clCord')
   box(x,4.21,1.006,.137,.047,.0032,'clMetal')
 traces=[[(rnd(-.249,.249),rnd(1.104,2.376),rnd(0.,1.),rnd(.023,.236),rnd(.00052,.0019)) for k in range(40)]for _ in range(4)]
 with part('301 · 粉笔沟的粉末'):
  for j in range(280):
   x=rnd(-2.299,2.292);y=rnd(4.184,4.255)
   disk(x,y,.9522,rnd(.00061,.00292),'clPowder',5)
 script=[
 [('人生',-1.817,1.998,.51,.203),('几何',-1.793,1.643,.514,.204)],
 [('譬如',-.637,2.006,.485,.189),('朝露',-.497,1.637,.473,.181)],
 [('短歌行',.54,2.011,.721,.173),('曹操',.664,1.675,.403,.154)],
 [('何以解忧',1.636,2.109,.681,.13),('唯有杜康',1.687,1.871,.69,.122),
  ('青青子衿',1.639,1.589,.727,.127),('悠悠我心',1.688,1.365,.681,.122)]]
 jitter=[[[ (rnd(-.014,.014),rnd(.795,.896),rnd(.895,1.05),rnd(-6.54,5.86))for ch in line[0]] for line in block]for block in script]
 for j,title in enumerate(('左侧定板','左推板','右推板','右侧定板')):
  mobile=j in(1,2);xc=-1.7385+1.159*j
  y=4.252 if mobile else 4.314
  side=1 if j>=2 else -1
  with part('301 · '+title+'与板书')as leaf:
   box(xc,y+.021,1.021,1.111,.042,1.431,'clEvergreen')
   for zz in [1.015,2.443]:
    box(xc,y+.015,zz,1.108,.055,.017,'clMetal')
    box(xc,y-.013,zz+.007,1.106,.002,.0024,'clShine')
   for v in (-1,1):
    x=xc+.5645*v
    box(x,y+.014,1.015,.022,.056,1.445,'clMetal')
    box(x-v*.006,y-.015,1.026,.0037,.002,1.419,'clShine')
    for z in [1.037,2.429]:
     rod((x,y-.014,z),(x,y-.016,z),.00372,'steel',8)
    if mobile:
     x=xc+v*.463
     for z in (1.0195,2.453):
      rod((x,4.252,z),(x,4.279,z),.012,'steel',12)
      rod((x,4.244,z),(x,4.254,z),.004,'iron',9)
   if mobile:
    x=xc-.55*side
    for z in (1.516,1.71):
     box(x,y-.026,z,.032,.042,.019,'clMetal')
    rod((x,y-.046,1.522),(x,y-.046,1.723),.011,'clShine',12)
    rod((x,y-.046,1.547),(x,y-.046,1.697),.012,'clGlass',12)
   for dx,z,p,w,m in traces[j]:
    vs=[]
    for i in range(9):
     tt=i/4-1.;zz=z+.043*sin(p*5.+tt*1.6)
     vs.append((xc+dx+w*tt,y-.0006,zz));vs.append((xc+dx+w*tt,y-.0006,zz+m*(1.-.92*abs(tt))))
    geom(vs,[(2*i,2*i+2,2*i+3,2*i+1)for i in range(8)],'clTrace')
   for row,randoms in zip(script[j],jitter[j]):
    s,x,z,w,h=row;n=len(s)
    for i,(ch,(dj,a,b,t)) in enumerate(zip(s,randoms)):
     ink(ch,x+(i-(n-1)*.5)*w/n,y-.003,z+dj,w/n*a,h*b,'clPowder','kai',t)
   if j in(0,2):
    a,b,z=(-2.083,-1.486,1.462)if not j else(.217,.842,1.865)
    polyline([(a+(b-a)*u,y-.005,z+.007*cos(5*u)+rnd(-.003,.003))for u in seq(0,1,13)],.0036,'clPale',5)
   if j==3:
    for x in [2.079,2.247]:rod((x,4.308,1.053),(x,4.308,2.412),.0031,'chalk',5)
    for z in [2.212,2.397]:rod((2.079,4.308,z),(2.247,4.308,z),.0033,'chalk',5)
    ink('值日',2.164,4.305,2.305,.138,.073,'clPowder','kai')
    for i,t in enumerate('第六组'):
     ink(t,2.161,4.305,2.102-i*.184,.088,.121,'chalk','kai',rnd(-6.,4.))
    for i in range(3):ink(str(i+1),2.157,4.307,1.519-i*.154,.041,.072,'chalk','song')
  if mobile:
   ob=leaf.o;ob['教室']=301;ob['动作']='平移';ob['部件']=title
   push301.append((ob,side))
 zone('301/301 · 板后课件与插图')
 moonlight()
