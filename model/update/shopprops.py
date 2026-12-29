# SPDX-License-Identifier: GPL-3.0-or-later
"""Alcove, relief panels and shop furnishing. Local x increases along the storefront, local y into the shop."""
material('agedWall','展墙象牙板','E7E3DA',.54,noise=(3.141,'D7D4C4'),bump=(89,.001,.187))
material('printDeep','墨拓剪影','243F49',.691)
material('printMid','墨拓中调','839997',.71)
material('printWarm','展板标题','5A3C2F',.717)
material('signGlow','书屋红字','E62221',.38,.137,emit=.638)
material('shelfFloor','书屋地板','AC7F54',.403,noise=(1.181,'C59662'),bump=(5.82,.001,.193))
material('chairWood','书屋木饰面','8D5B37',.448,noise=(1.12,'73472A'))
material('sizingBlack','电缆胶皮','292834',.376,.292)
def cameo(x,y,z,w,h,i):
 # Stylised monochrome portrait cameos on the history display (illustrative, no identities inferred).
 with frame(x,y,z):
  box(0,.003,-h*.5,w,.011,h,'agedWall')
  def poly(ps,d,m):face([(a*w,y0,b*h) for a,b in ps for y0 in [-d]],m)
  f=-1 if i%3 else 1
  def diskv(a,b,rx,rz,d,m):poly([(a+rx*c,b+rz*s)for c,s in wheel(14)],d,m)
  poly([(-.404,-.46),(.404,-.46),(.383,-.262),(.237,-.153),(.112,-.109),(-.116,-.109),(-.323,-.214)],.008,'printDeep')
  poly([(-.131,-.107),(.127,-.113),(.029,-.432)],.011,'ashWall')
  diskv(-.021,.138,.243,.274,.014,'printDeep')
  diskv(.029*f,.102,.198,.212,.017,'printMid')
  poly([(a*f,b)for a,b in [(-.191,.163),(-.16,-.023),(-.089,-.089),(-.059,.189),(.166,.234),(.182,.306),(-.088,.307)]],.021,'printDeep')
  if i%2:
   diskv(-.06,.122,.061,.032,.025,'printDeep')
   diskv(.112,.124,.058,.03,.026,'printDeep')
  if not i%5:poly([(-.128,-.033),(.186,-.039),(.117,-.246),(.081,-.301),(-.057,-.217)],.022,'printDeep')
  if not i%4:diskv(-.199*f,.269,.097,.082,.023,'printDeep')
def wall_albums():
 zone(BOOKSHOP+'/05   临路展墙、檐下管线与布告')
 with part('临路 · 米色瓷墙、连廊端板与展板底框'):
  box(-1.193,3.938,.008,2.394,8.126,18.274,'creamBrick')
  box(-2.294,1.194,0,.227,7.979,18.379,'creamBrick')
  box(-2.301,1.194,.011,.241,7.988,1.092,'whiteTile')
  box(-2.294,-2.792,.009,.251,.147,18.38,'creamBrick')
  box(-2.263,-2.799,.004,.319,.181,1.079,'whiteTile')
  box(-1.168,-1.443,-.034,2.218,2.921,.453,'tileStone')
  for i in range(3):
   box(-1.188,-3.353+i*.322,-.037,2.277,.363,.175+i*.134,'tileStone')
   box(-1.185,-3.506+i*.322,.126+i*.134,2.278,.042,.034,'marble')
  for i in range(1,5):
   z=.417+i*3.555
   box(-1.09,-.588,z-.312,2.41,1.414,.323,'oldWhite')
   box(-1.247,-1.266,z-.04,2.237,.163,.89,'whiteTile')
   slimrail((-2.311,-1.273),(-.112,-1.273),z+.861,.312,'silverTrim')
   box(-1.084,-.043,z+.047,2.051,.234,3.454,'whiteTile')
  box(-1.032,2.672,17.854,2.893,10.994,.23,'creamBrick')
  flatroof(-1.13,2.716,18.113,2.711,10.945,.556,'whiteTile','roof')
  with frame(-2.444,.79,0,-90):
   box(.114,.003,1.089,6.802,.067,1.608,'boardTrim')
   box(.117,-.048,1.147,6.714,.048,1.486,'agedWall')
   plate(.114,-.074,1.121,6.764,1.539,.035,.034,'silverTrim')
   for sep in [-3.23,-2.51,-.969,1.131,2.849,3.476]:box(sep,-.087,1.162,.019,.031,1.412,'boardTrim')
   box(.106,-.069,2.641,6.932,.296,.051,'granite')
   for u,s in [(-2.861,'桐林'),(3.192,'书香校园')]:
    txt(s,u,-.11,1.913,.227,1.089,'printDeep','kai',.005,res=3,vert=True,space=.593)
   for i in range(6):
    for k in range(3):cameo(1.297+.267*i,-.105,2.372-.447*k,.206,.303,i+3*k)
   for i in range(3):
    for j in range(3):
     with frame(-.608+i*.656,-.114,2.348-j*.439):
      box(0,.014,-.167,.599,.022,.334,'printMid')
      box(0,-.001,-.152,.596,.012,.244,'darkGreen')
      box(0,-.022,-.103,.383,.014,.205,'oldWhite')
      box(0,-.031,.093,.415,.015,.022,'printDeep')
      for k in range(6):
       for r in range(3):box(-.158+k*.062,-.032,-.069+r*.054,.044,.011,.033,'printDeep')
      for w in [-1,1]:
       box(w*.232,-.044,-.129,.012,.027,.144,'printWarm')
       orb(w*.238,-.067,.039,.06,.012,.089,'bbService',1,False,.09)
   for x0 in [-2.077,-1.415]:
    poster(x0,-.135,1.902,.591,1.246,'paper','printDeep','桐林','printMid',15)
   for i in range(13):box(-.006+i*.224,-.162,1.183,.146,.009,.018,'printMid')
   aged_drips(.129,-.013,2.73,6.94,.595,86,'fadeWall')
  # anchors and equipment at the rounded end
  hoodcam(-1.937,-2.812,3.459,1.106,54)
  hoodcam(-.049,-2.481,4.956,1.108,1)
  cyl(-1.934,-2.764,3.451,.036,.275,'oldWhite',10)
  tubepts([(-2.386,-2.801,3.651),(-1.955,-2.891,3.636),(-1.921,-2.932,3.433)],.013,'oldWhite')
 with part('架空弱电线 · 垂弧、电缆束与抱箍'):
  # follows the west road parallel to the curb and turns at the shop corner
  for y in [-20.934,11.633]:
   cyl(-2.8,y,-.067,.102,6.921,'steelGrey',14,.079)
   box(-2.775,y,5.773,.687,.124,.082,'oldWhite')
   for s in [-1,1]:cyl(-2.8+s*.264,y,5.783,.049,.153,'inkStone',10)
  def stay(t,i):
   return (-2.889+.019*i-.117*sin(pi*t),11.662-t*32.551,6.322-.037*i+.031*t-(2.654+.039*i)*sin(pi*t)+.062*sin(9.31*t+i))
  for i in range(6):tubepts([stay(t,i)for t in seq(0,1,77)],.021 if i<4 else .012,'sizingBlack' if i!=4 else 'silverTrim',6)
  for t in seq(.047,.958,16):rod(stay(t,0),stay(t,5),.029,'steelGrey',7)
  rod((-2.916,-2.331,4.693),(-2.329,-2.291,4.695),.033,'steelGrey',8)
  tubepts([(-2.846,-2.363,4.632),(-2.771,-2.351,4.469),(-2.543,-2.45,4.372),(-2.486,-2.694,4.424)],.022,'silverTrim',8)
 for index in [1,2,3]:
  with frame(19.444,-1.71-index*4.288,4.016,-90):
   if index==1:
    with part('侧廊 · 安全提示栏'):
     poster(0,-.245,1.429,.627,.914,'sky','navy','安全提示','steelGrey',10)
wall_albums()
if (U/'reading.py').exists():rev('reading')
