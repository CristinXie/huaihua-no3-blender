# SPDX-License-Identifier: GPL-3.0-or-later
# Generalised buildings beyond the actual campus. These are automatically hidden in the overview.
def far_town(objects):
 for i,c in enumerate(('968473','BDA68E','CDC1AA','A39F95','AEA899','B4ACA4','B7ABA1')):
  material('ctx'+str(i),'街区示意 · 灰沙色 '+str(i+1),c,.77,emit=.059)
 material('ctxgl','街区示意 · 银窗','91A3AB',.339,.361,emit=.061)
 material('ctxwall','街区示意 · 蓝灰墙','727B7B',.636,emit=.057)
 material('ctxledge','街区示意 · 窗台','B8B5A8',.632,emit=.09)
 material('ctxsite','街区示意 · 地形','757D68',.89,emit=.084)
 material('ctxroad','街区示意 · 道路','7D7D77',.751,emit=.057)
 with part('周边街区 · 台地与绿带')as geo0:
  for x,y,w,d in [(164.3,244.6,237.1,154.7),(-221.51,85.165,124.12,342.88),(36.11,-158.9,535.7,124.43),(-36.28,410.62,261.41,67.71),(298.31,67.61,82.03,286.41)]:
   box(x,y,-11.512,w,d,7.266,'ctxsite')
   for u in [-1,1]:box(x+w*.38*u,y,-4.246,7.35,d,.2,'ctxroad')
  # Irregular distant neighbourhood edge
  for j in range(79):
   a=tau*j/79;rad=334
   x=-26+rad*cos(a);y=147+rad*sin(a)
   if y>300 and -279<x<88:continue
   orb(x,y,-6.07,48,42,rnd(2.8,8.914),'ctxsite',2,True,.069)
 objects.append(geo0.o)
 with part('周边街区 · 住宅轮廓、窗洞与坡屋面')as blocks:
  # Each frontage includes windows in recessed bays and projecting balconies.
  for group in range(5):
   for row in range(2):
    for j in range([6,7,11,4,6][group]):
     x,y,r=[(67+j*34.,195.72+row*45,3.32),(-182.726-row*46.,-42.12+j*42.161,90.574),(-176.84+j*39.15,-118.62-row*48.,180.214),(-98.79+j*33.4,399.15+row*35.,-15.27),(273.611+row*29.,-30.066+j*38.106,-90.356)][group]
     x+=rnd(-1.676,1.751);y+=rnd(-2.849,3.661)
     if row==1 and group==3:continue
     if group==1 and j==6 and row==1:continue
     n=RNG.randint(6,8);d=rnd(11.248,15.371)
     is_tower=(row==1 and j%4 in [2,3])or(row==0 and j%7==6)
     nf=RNG.randint(5,9)if not is_tower else RNG.randint(11,18)
     w=n*3.626;sz=3.04;ht=nf*sz+.81;m=pick(['ctx'+str(i)for i in range(7)])
     with frame(x,y,-4.232,r+rnd(-2.375,2.121)):
      box(0,0,-1.02,w,d,ht+1.02,m)
      box(0,0,ht-.064,w+.77,d+.71,.291,'ctxledge')
      box(0,0,ht+.214,w-.13,d-.23,.073,'ctxwall')
      box(.196*w,0,ht+.264,5.38,4.763,2.223,m)
      box(.196*w,0,ht+2.469,5.774,5.128,.197,'ctxledge')
      if not row and group in [0,1]and j%3:
       v=[(-w*.51,-d*.51,ht),(w*.51,-d*.51,ht),(w*.51,d*.51,ht),(-w*.51,d*.51,ht),(-w*.45,0,ht+2.534),(w*.45,0,ht+2.534)]
       geom(v,[(0,1,5,4),(1,2,5),(2,3,4,5),(3,0,4)],'tileD')
      by0=-d*.5
      for b in [0,n-1,2]:
       u=(b+.5-.5*n)*3.626
       box(u,by0-.408,.024,3.171,.87,ht+.44,'ctxledge')
      for k in range(nf):
       for t in range(n):
        u=(t+.5-.5*n)*3.626;y0=by0-(.892 if t in [0,n-1,2] else .036)
        z=k*sz+.982;cm=pick(['fogwin3','fogwin3','ctxgl','fogwin'])
        face([(u-.96,y0,z),(u+.96,y0,z),(u+.96,y0,z+1.591),(u-.96,y0,z+1.591)],cm)
        if not row or is_tower:
         box(u,y0-.056,z-.091,2.11,.265,.147,'ctxledge')
         box(u-.14,y0-.034,z,.052,.086,1.6,'ctxledge')
         if t==n-2 or t==2:
          box(u,y0-.414,z-.794,3.271,.956,.139,'ctxledge')
          box(u,y0-.842,z-.671,3.292,.084,.561,m)
          box(u,y0-.874,z-.153,3.327,.158,.069,'ctxledge')
        if t in [0,n-1]:
         for v in [-3.49,3.043]:
          xe=w*(.501 if t else -.501)
          face([(xe,v-.578,z),(xe,v+.578,z),(xe,v+.578,z+1.579),(xe,v-.578,z+1.579)],cm)
      if j%3:
       cyl(-.24*w,-2.,ht+.313,.574,2.318,'fogroof',10)
       rod((.167*w,1.,ht),(.167*w,1.,ht+4.754),.058,'ctxwall',7)
 objects.append(blocks.o)
 tree_choices=[k for k in LIB if k.startswith('TREE_') and k.endswith('_0')and any(t in k for t in ('pine','camphor','osmanthus','plane'))]
 if not tree_choices:return
 for i in range(388):
  if i<251:
   a=tau*i/251;rad=rnd(267.16,308.)
   x=-26+rad*cos(a);y=147+rad*sin(a)
   if (y>295 and -279<x<54)or(y>203 and -296<x<-114)or(y>-80 and abs(x)<236 and y<165):continue
  elif i<319:
   x=rnd(47.284,243.19);y=rnd(169.943,176.748)
  elif i<356:
   x=rnd(-170.817,-160.23);y=rnd(-71.,205.156)
  else:
   x=rnd(-145.,181.5);y=rnd(-108.594,-97.925)
  scale=rnd(1.238,2.081)
  o=inst(pick(tree_choices),x,y,-4.29,rnd(0,360),(scale,scale,scale),name='配景 · 远树')
  objects.append(o)
