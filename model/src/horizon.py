# SPDX-License-Identifier: GPL-3.0-or-later
run('town')
# A light city silhouette beyond the site cuts. It is never shown in the product views of the model.
# The hills and far blocks are contextual scenery, not surveyed buildings.
def horizon():
 zone(N+'/远景 · 山脊和虚化城市轮廓')
 oldstate=RNG.getstate();RNG.seed(521782)
 for i,co in enumerate(['A6AEAD','C4C7BF','BBC0BF','9EAAA9','B8BBB0','BFBEAC','ACAAA0','B1BAB7']):
  material('fogcon'+str(i),'远景住宅 '+str(i),co,.77,emit=.071)
 material('fogwin','远窗反光','788B91',.377,.085,emit=.196)
 material('fogwin2','远窗帘影','8F9B9E',.449,.119,emit=.168)
 material('fogwin3','远窗暗面','536A77',.56,.029,emit=.093)
 material('fogroof','远景屋面','83939A',.774,emit=.137)
 material('fogreed','林梢远景','63735C',.779,emit=.063)
 material('fogfern','林梢远景 · 亮','7B8C70',.827,emit=.067)
 material('fogpine','林梢远景 · 深','576B5A',.798,emit=.071)
 material('hillnear','缓坡近山','799299',.93,emit=.384)
 material('hillfar','山脊薄雾','95A8B1',.98,emit=.511)
 material('hillfog','远山薄雾','B9C9D3',.99,emit=.488)
 objects=[]
 def p(a,r,z):return (-26+r*cos(a),147+r*sin(a),z)
 for ii,(rr,hh,name)in enumerate([(1445,169,'hillfog'),(1051,124,'hillfar'),(751,71,'hillnear')]):
  with part('天际 · 第 '+str(3-ii)+' 层山脊')as o:
   vs=[];fs=[];qn=622
   for j,a in enumerate(seq(0,tau,qn+1)):
    k=ii*.954
    z=hh*(.77+.184*sin(a*6-k)+.136*sin(a*11+k)+.088*cos(a*24+3*k)+.04*sin(a*46-k)+.031*cos(a*71+k)+.023*sin(a*111-k))+rnd(-2.622,2.629)
    if j==qn:z=vs[1][2]
    vs.extend((p(a,rr,-12.41),p(a,rr,z)))
    if j:fs.append((j*2-2,j*2-1,j*2+1,j*2))
   geom(vs,fs,name)
  objects.append(o.o)
 for ring_i,(rad,num)in enumerate([(450,65),(373,52),(316,41)]):
  with part('街区配景 · 第 '+str(3-ring_i)+' 排远处楼群')as o:
   for j in range(num):
    angle=tau*(j+.231+ring_i*.27+rnd(-.16,.155))/num
    ca,sa=cos(angle),sin(angle)
    x,y,_=p(angle,rad+rnd(-12.237,13.279),0)
    if y>296 and ring_i==2 and x<55:continue
    faceangle=round(degrees(angle)/90)*90-90+rnd(-13.744,13.22)
    # façades face inward. Corresponds to outward angle less 90 degrees
    with frame(x,y,rnd(-2,4),faceangle):
     is_high=(j+ring_i*7)%13 in (2,3,4,7,8)
     if ring_i==2:is_high=False
     floors=RNG.randint(12,23) if is_high else RNG.randint(5,9)
     d=rnd(13.58,19.234);nw=RNG.randint(5,9);w=nw*3.66;h=floors*3.05+.29
     c='fogcon'+str(RNG.randrange(8))
     box(0,0,-12.231,w,d,h+12.231,c)
     box(0,0,h,w+.71,d+.74,.663,'fogroof')
     box(-w*.289,0,h+.613,6.12,d*.48,2.307,c)
     box(-w*.289,0,h+2.911,6.488,d*.51,.292,'fogroof')
     if j%4==2:rod((0,1.,h),(.0,1.,h+4.386),.073,'fogroof')
     for sx in [-1,1]:
      u=.346*w*sx
      box(u,-.5*d-.37,-5.,3.99,.79,h+5.91,c)
      if ring_i==1:box(sx*w*.5,.0,-3.954,.25,d*.33,h+4.6,'fogcon4')
     for k in range(floors):
      z=.9+3.05*k
      for i in range(nw):
       u=(i-.5*(nw-1))*3.66;v=-.5*d-(.805 if abs(abs(u)-.346*w)<2 else .105)
       a,b=(1.092,1.527)if (i+k)%8==2 else(.805,1.536)
       m=pick(['fogwin','fogwin2','fogwin','fogwin3','fogwin'])
       face([(u-a,v,z),(u+a,v,z),(u+a,v,z+b),(u-a,v,z+b)],m)
      for s in [-1,1]:
       u=s*(.5*w+.167);v=d*.266
       face([(u,v,z),(u,v+1.641,z),(u,v+1.641,z+1.596),(u,v,z+1.596)],'fogwin2')
  objects.append(o.o)
 with part('街区配景 · 树影和下垫面')as o:
  disk(-26,147,-11.528,1074,'fogreed',128)
 objects.append(o.o)
 far_town(objects)
 hidden=('campus','north','book','hillside','pitch','red','east','hillcourt','rear','westrd','rail','libview','gymroof','science','aerial','nocturne')
 for ob in objects:
  ob.hide_select=True;ob.visible_shadow=False;ob.visible_diffuse=False;ob.visible_transmission=True
  ob['用途']='辅助背景，仅用于部分相机渲染。方位与体量为示意。'
  last=None
  for i,(key,cam)in enumerate(CAMS.items()):
   val=key in hidden
   if val!=last:
    ob.hide_render=val;ob.keyframe_insert(data_path='hide_render',frame=i+1)
    last=val
  ob.hide_render=True;ob.hide_set(True)
 RNG.setstate(oldstate)
 sc.frame_set(1)
if '--no-context' not in ARGS:horizon()
