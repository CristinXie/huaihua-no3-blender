# SPDX-License-Identifier: GPL-3.0-or-later
"""A furnished, speculative interior inside the bookshop, visible from the court."""
def newbook(x,y,z,w,h,cover,word,rot=0):
 with frame(x,y,z,rot):
  box(0,0,.0,w,.042,h,cover)
  box(.004,-.001,h-.014,w-.026,.037,.011,'paper')
  box(-w/2+.02,-.022,0,.008,.007,h,'boardGold')
  box(0,-.023,.054,w,.008,.021,'oldWhite')
  if word:
   ink(word,.002,-.029,h*.731,w*.784,.043,'oldWhite'if cover not in ('paper','oldWhite','bk2')else 'nightDoor','song')
   ink('桐 林',.0,-.03,.065,w*.609,.012,'printDeep','bold')
def reading_place():
 zone(BOOKSHOP+'/06   桐林书屋室内 · 书架和阅览桌')
 z=.427
 with part('书屋内 · 木地板、木墙裙、吊顶和门垫'):
  box(6.144,3.854,z-.039,12.187,7.743,.039,'chairWood')
  for j in range(41):
   y=.084+j*.188
   for k in range(8):
    x0=max(.15,k*1.962-.653*(j%3));x1=min(12.168,(k+1)*1.962-.653*(j%3))
    if x1<=x0:continue
    quad((x0+x1)*.5,y,z+.001,x1-x0-.006,.185,'shelfFloor'if j%5!=0 or k%2 else'honey')
  box(6.138,7.716,z,12.172,.052,.118,'chairWood')
  box(4.859,.171,z,9.603,.052,.118,'chairWood')
  box(11.872,.171,z,.458,.052,.118,'chairWood')
  for x in [.197,12.152]:
   box(x,3.922,.441,.121,7.613,3.237,'agedWall')
   box(x,3.921,.441,.137,7.616,.944,'chairWood')
   box(x,3.919,1.374,.189,7.616,.049,'honey')
  box(6.158,7.65,.435,11.966,.107,3.221,'agedWall')
  box(6.132,3.927,3.654,12.094,7.861,.095,'ashWall')
  for y in [.311,7.461]:
   box(6.127,y,3.385,12.078,.447,.273,'whitewall')
   box(6.127,y,3.376,11.913,.177,.027,'ledWarm')
  for x in [1.71,4.656,7.78,10.693]:
   for y in [1.485,5.821]:
    rod((x,y,3.724),(x,y,3.503),.012,'bronzePost',8)
    cyl(x,y,3.415,.144,.142,'darkGreen',18,.066)
    cyl(x,y,3.398,.131,.025,'shelfLight',15)
  for x in [3.622,8.149]:
   box(x,3.762,3.602,.576,.576,.068,'oldWhite')
   for t in [-1,1]:
    for i in range(5):box(x+t*(.156+.018*i),3.762,3.593,.012,.42,.015,'steelGrey')
  box(10.583,.591,z+.004,1.882,.831,.018,'darkGreen')
  ink('桐 林 书 屋',10.594,.593,z+.025,1.287,.213,'ivory','kai',flat=True)
 for i,x in enumerate([1.348,3.303,5.251,7.208,9.161,11.082]):
  room_mesh('图书馆 · 开架藏书 %02d'%i,x,7.212,z+.003,0,.956,'后排藏书 · '+['文学','历史','自然科学','地理','哲学','艺术'][i])
 for i,y in enumerate([2.477,4.427,6.321]):
  room_mesh('图书馆 · 开架藏书 %02d'%((i+2)%6),.685,y,z+.003,90,.923,'侧墙 · 开架藏书')
 for i,x in enumerate([3.486,7.177]):
  room_mesh('阅览室 · 六席长桌与长条灯 '+str(i+1),x,3.972,z+.011,0,.992,'临窗阅览 · '+('东桌'if i==0 else'西桌'))
 with part('店内展示台 · 推荐书目与读者留言',.002):
  for i,(xx,ww)in enumerate([(1.842,2.653),(5.288,2.488),(8.115,1.993)]):
   with frame(xx,.551,z):
    box(0,0,.037,ww-.209,.549,.592,'chairWood')
    box(0,0,.605,ww,.645,.064,'maple')
    for s in [-1,1]:
     box(s*(ww/2-.13),0,.104,.044,.62,.609,'honey')
     box(0,.282*s,.13,ww-.26,.02,.359,'darkGreen')
    for j in range(6):
     x=ww*(-.392+j*.156)
     if j==4-i:continue
     newbook(x,-.093,.672,rnd(.177,.222),rnd(.263,.331),pick(['blueLab','deepred','darkGreen','navy','redLacquer','teal']),['唐诗选','论语','史记','诗经','楚辞','文心雕龙'][j],rnd(-5.91,4.7))
     if j%2:
      for k in range(3):box(x,.134,.672+k*.024,.187,.165,.022,pick(['bk2','bk5','bk8','bk11']))
    with frame(0,.031,.0,180):
     box(0,-.281,.132,ww*.669,.031,.366,'honey')
     ink(['经 典 阅 读','推 荐 书 目','新 书 到 店'][i],0,-.303,.328,ww*.441,.12,'printWarm','song')
    indoor_plant(ww*(-.392+(4-i)*.156),.123,.671,.487,'porcelain',16)
  for i,x in enumerate([3.396,7.202]):
   for s in [-1,1]:
    rod((x+1.101*s,3.935,3.164),(x+1.101*s,3.935,3.662),.008,'bronzePost',6)
   box(x,3.934,3.086,2.639,.184,.093,'bronzePost')
   box(x,3.934,3.064,2.516,.137,.026,'shelfLight')
  box(5.893,7.147,3.253,10.646,.043,.064,'boardGold')
 with part('借阅柜台 · 木格栅、终端和归还书册',.003):
  with frame(10.827,3.927,z,-90):
   box(0,0,.046,3.136,.831,.917,'darkGreen')
   box(0,0,.948,3.255,.936,.073,'maple')
   for x in seq(-1.488,1.488,28):
    box(x,-.427,.082,.058,.061,.739,'chairWood')
   for x in [-1.527,1.527]:
    box(x,-.164,.019,.074,.606,.924,'honey')
   box(0,-.427,.739,3.027,.085,.194,'darkGreen')
   txt('借 阅 处',0,-.478,.838,.788,.123,'boardGold','song',.013,res=3)
   box(0,.098,1.021,.327,.211,.018,'sash')
   box(.0,.091,1.031,.056,.06,.209,'steelGrey')
   box(0,.067,1.229,.556,.053,.334,'sash')
   box(0,.096,1.236,.524,.016,.306,'blueRoom')
   box(0,.328,1.021,.427,.151,.021,'sash')
   for i in range(6):
    rb(.952,-.067,1.021+i*.044,.251,.304,.043,rnd(-9.,8.),'bk'+str(i))
    box(.951,-.199,1.027+i*.044,.207,.039,.031,'ivory')
   indoor_plant(-1.259,-.081,1.024,.637,'porcelain',26)
   box(-.71,-.086,1.026,.498,.144,.052,'board')
   box(-.71,-.089,1.078,.465,.048,.278,'oldWhite')
   ink('读者留言',-.71,-.122,1.263,.401,.076,'printDeep','bold')
   ink('桐林书屋',-.71,-.126,1.157,.281,.047,'printMid','kai')
  with frame(11.993,3.956,0,-90):
   box(0,.0,1.912,3.192,.135,1.19,'honey')
   box(0,-.087,1.988,3.027,.067,1.043,'darkGreen')
   txt('桐林书屋',0,-.159,2.582,2.438,.479,'boardGold','kai',.041,res=4)
   txt('怀 化 三 中',.0,-.159,2.169,1.132,.154,'ivory','song',.031,res=3)
  indoor_plant(1.482,6.354,z,1.349,'porcelain',33)
  indoor_plant(9.637,6.427,z,1.366,'porcelain',37)
 zone(BOOKSHOP+'/07   书屋照明')
 for i,(x,y,w,d,e)in enumerate([(3.183,3.71,4.892,5.427,181),(8.791,3.877,4.779,5.614,193.),(4.664,.859,8.019,1.156,83.),(10.623,.831,1.465,2.097,44.)]):
  area_light('书屋 · 暖光 '+str(i+1),(x,y,3.367),(x,y-.323,.467),e,w,d,'FFEDCF',here)
 # narrow bounce under the canopy
 area_light('书屋 · 入口反光',(6.029,-2.303,2.773),(6.296,-.231,1.351),37.7,6.653,.936,'FFE9CD',here)
 for obj in list(db.objects):
  if obj.name=='桐林书屋' and obj.type=='MESH':
   obj.data.materials[0]=MAT['signGlow']
reading_place()
