# SPDX-License-Identifier: GPL-3.0-or-later
"""桐林书屋. Walk uphill along +Y and turn left at the crest. The shop faces its own north courtyard."""
BSX=-103.62;BSY=55.374;BSZ=.269
BOOKSHOP=I+'/I4   桐林书屋  |  上坡左侧'
def shopframe():return frame(BSX,BSY,BSZ,180)
exec('def westgrade'+read('living').split('def westgrade')[1].split('def westroad')[0])
def clear_shop_lot():
 # Earlier massing ran through the shop site. Retain the southern part, with its actual bays and balcony depths.
 for o in list(sc.objects):
  x,y,z=o.location
  if o.name.startswith(('西侧长屋 · 结构','西侧长屋 · 窗')):discard(o);continue
  if not o.name.startswith(('悬铃木','樟树','桂树')):continue
  if (-128<x<-112 and 46<y<73)or(-103<x<-98 and 44<y<54)or(-103.9<x<-100 and 69<y<72):discard(o)
 zone(K+'/'+take('K2 ').name)
 townblock('西侧长屋',-111.484,32.541,-.963,24.788,12.946,87.969,7,5,'old',1,'bluegrey',False,False,-4.666)
 # Side street pole and raised kerb end before the new forecourt.
 road=db.objects['校西路 · 从操场到旧楼的上坡段']
 strip_mesh(road,lambda x,y,z:-99.39<x<-97.065 and 64.023<y<65.386 and z>.27)
 strip_mesh(road,lambda x,y,z:-98.47<x<-98.249 and 59.2<y<76 and .061<z<1.127)
 # remove the upper end of the previous tiled sidewalk without touching the centre of the ramp
 a=db.objects['入校路 · 上坡地面与人行带']
 strip_mesh(a,lambda x,y,z: y>54.526 and x<-96.014 and .086<z<.469 and -99.338<x<-96.12 and y<60.44)
def shop_approach():
 zone(BOOKSHOP+'/01   上坡西侧 · 路面与树池')
 with part('书屋前小院 · 沥青、过街红道与侧石'):
  # Connecting apron and the sloped transition of the road.
  box(-114.648,60.307,-4.656,28.764,28.805,BSZ+4.655,'footGrey')
  box(-110.082,70.52,.092,16.314,10.518,BSZ-.098,'footGrey')
  box(-101.74,58.872,.016,3.952,10.522,BSZ-.013,'footGrey')
  box(-97.826,57.996,-.128,4.67,7.246,.328,'footGrey')
  for a,b in [(54.481,55.763),(55.763,60.42),(60.42,62.43),(62.43,64.62),(64.62,68.827),(68.827,73.085),(73.085,76.599)]:
   def outer(y):
    return -101.985+(max(0,60.422-y)/5.94)*1.551
   def dims(y):
    xx=-99.245+max(0,60.42-y)*.078+max(0,y-68.827)*.12249+max(0,55.763-y)*1.681
    z=westgrade(y)
    return xx,max(.201,z+.004),max(.333,z+.139)
   x0,z0,h0=dims(a);x1,z1,h1=dims(b)
   def runstrip(l,r,L,R,p,q,t,m):
    top=[(l,a,p),(r,a,p),(R,b,q),(L,b,q)]
    geom([(xx,yy,zz-t)for xx,yy,zz in top]+top,BOXF,m)
   runstrip(outer(a),x0,outer(b),x1,h0,h1,.139,'footRed')
   runstrip(x0-.092,x0+.093,x1-.092,x1+.093,h0+.014,h1+.017,.197,'granite')
   # Surface the whole crest in one pass to meet the opposite curb without a lip in the lane.
   def right_edge(y):return -91.065+min(.952,max(0,(60.42-y)*.159))
   runstrip(x0+.083,right_edge(a),x1+.083,right_edge(b),z0+.013,z1+.013,.091,'footGrey')
   runstrip(right_edge(a)-.382,right_edge(a)-.294,right_edge(b)-.382,right_edge(b)-.294,z0+.024,z1+.024,.013,'lineGym')
   for ml,mr in [(56.88,59.029),(61.537,63.647),(66.13,68.25),(70.744,72.884),(75.371,77.49)]:
    p=max(a,ml);q=min(b,mr)
    if q<=p:continue
    def lanepts(y):
     m=-94.645+max(0,60.42-y)*.205
     z=z0+.027+(z1-z0)*(y-a)/(b-a)
     return [(m-.057,y,z),(m+.057,y,z)]
    face(lanepts(p)+lanepts(q)[::-1],'yellowline')
   runstrip(x0+.237,x0+.347,x1+.237,x1+.347,z0+.024,z1+.024,.021,'lineGym')
   runstrip(outer(a)-2.023,outer(a)+.032,outer(b)-2.023,outer(b)+.032,h0-.147,h1-.147,.221,'footGrey')
   for j in range(max(1,int((b-a)/.905))):
    t=(j+.5)/max(1,int((b-a)/.905))
    box(x0*(1.-t)+x1*t,a+t*(b-a),h0*(1-t)+h1*t+.014,.18,.011,.009,'steelGrey')
  # A gentle transverse grade joins the top of the ramp to the flat shop porch.
  for a,b in [(62.43,64.62),(64.62,68.827),(68.827,73.085),(73.085,76.599)]:
   za=max(BSZ+.009,westgrade(a)+.094);zb=max(BSZ+.009,westgrade(b)+.094)
   v=[(-107.77,a,BSZ+.004),(-101.971,a,za),(-101.971,b,zb),(-107.77,b,BSZ+.004)]
   geom(v,[(0,1,2),(0,2,3)],'footGrey')
  def deck(y,sidewalk=True):
   # Match the same linear interpolation as the upper vertices of the sloped road.
   for a,b in [(54.481,55.763),(55.763,60.42),(60.42,62.43),(62.43,64.62),(64.62,68.827),(68.827,73.085),(73.085,76.599)]:
    if a<=y<=b:
     idx=2 if sidewalk else 1
     return dims(a)[idx]+(dims(b)[idx]-dims(a)[idx])*(y-a)/(b-a)
  for x,y in [(-100.067,62.387),(-100.054,66.736)]:
   # Flush covers with an iron rim and inset finger pulls, in the sloping plane.
   for inset,h,mat in [(0.,.003,'claret'),(.013,.0044,'footRed')]:
    l=x-.362+inset;r=x+.362-inset
    ends=[y-.438+inset,y+.438-inset]
    if ends[0]<62.43<ends[1]:ends.insert(1,62.43)
    for a,b in zip(ends,ends[1:]):
     face([(l,a,deck(a)+h),(r,a,deck(a)+h),(r,b,deck(b)+h),(l,b,deck(b)+h)],mat)
   for t in [-.267,.267]:
    box(x+t,y,deck(y)+.0046,.065,.015,.0016,'steelGrey')
    box(x+t,y,deck(y)+.0058,.054,.01,.0013,'inkStone')
   rod((x,y-.418,deck(y-.418)+.0047),(x,y+.418,deck(y+.418)+.0049),.003,'polyDrain',5)
  # Fallen camphor leaves. Reuse the earlier random stream for the trees in the court.
  for i in range(156):
   y=rnd(56.3,67.306)
   x=dims(y)[0]+rnd(.169,.628)
   angle=rnd(0,360);w=rnd(.022,.037)
   m=pick(['osmanthus5','shrub3','shrub6','bark','twig','ginkgo3'])
   if i%7>2:continue
   if i%7==0:
    x-=1.249+sin(27.87*i)*1.211
    z=deck(y)+.002
   else:z=deck(y,False)+(.026 if dims(y)[0]+.217<x<dims(y)[0]+.38 else .0156)
   with frame(x,y,z,angle):
    fallen_leaf(w,m)
def fallen_leaf(w,m):
 s=w*1.592
 v=[]
 for i in range(7):
  t=i/6
  width=.392*s*max(0,sin(pi*t**1.122))**.79+.0003
  for j in [-1,0,1]:
   v.append(((t-.5)*2*s,j*width+.007*sin(pi*t),.142*s*sin(pi*t)+.003*(1-abs(j))+.0027*cos(t*pi*.5)))
 faces=[(i*3+j,i*3+j+3,i*3+j+4,i*3+j+1)for i in range(6)for j in [0,1]]
 geom(v,faces,m,True)
 rod((-s*1.27,-.003,.001),(-s*.638,.003,.006),.00091,'twig',5)
def shop_trees():
 with part('桐林书屋 · 圆形树池、透水绿盖与落叶'):
  tx=-99.788;ty=59.628
  box(tx,ty,.333,.951,1.12,.021,'treeLawn')
  for x in seq(-.423,.426,12):
   for y in seq(-.518,.518,15):
    box(tx+x,ty+y,.352,.046,.043,.005,'darkGreen')
  for x,y,r in [(-106.912,61.789,1.367),(-110.877,62.406,1.227),(-115.613,62.795,1.072)]:
   z=BSZ+.008
   cyl(x,y,z,r,.314,'redBase',56)
   ring(x,y,z+.298,r-.024,.163,'treeRing',n=56,h=.066)
   disk(x,y,z+.333,r-.108,'treeLawn',48)
   for i in range(4):
    rr=.455+i*.212
    if rr>=r-.133:continue
    for a,b in wheel(ceil(rr/.027)):
     with frame(x+rr*a,y+rr*b,z+.334,degrees(atan2(b,a))):
      quad(0,0,.001,.085,.048,'darkGreen')
   for ax in range(8):
    with frame(x,y,z+.338,45*ax):
     box(.5*(r+.06),0,0,r-.31,.022,.011,'bbService')
  for i in range(144):
   x=rnd(-121.863,-102.188);y=rnd(59.041,69.61)
   with frame(x,y,BSZ+.011,rnd(0,360)):
    fallen_leaf(rnd(.017,.03),pick(['osmanthus5','shrub3','shrub6','bark','twig','ginkgo3']))
 plant(-106.912,61.789,BSZ+.335,11.609,'樟树',1.082,True,'书屋树池 · 香樟 01')
 plant(-110.877,62.406,BSZ+.336,10.927,'樟树',1.131,True,'书屋树池 · 香樟 02')
 plant(-115.613,62.795,BSZ+.336,11.358,'樟树',1.016,True,'书屋树池 · 香樟 03')
 if (U/'shade.py').exists():rev('shade')
 else:plant(-98.805,60.832,.352,10.473,'樟树',.855,True,'上坡路边 · 香樟')
def rounded_rail(x,y,z,r,start,end):
 for h in [.141,.328]:
  tubepts([(x+r*cos(t),y+r*sin(t),z+h)for t in seq(radians(start),radians(end),33)],.026 if h>.2 else .017,'silverTrim',8)
 for t in seq(radians(start),radians(end),6):
  cyl(x+r*cos(t),y+r*sin(t),z-.018,.023,.363,'silverTrim',9)
def bookstore_deck():
 zone(BOOKSHOP+'/02   书屋、台阶和沿街展墙')
 with part('书屋 · 防滑台阶和米黄石材门廊'):
  box(9.639,3.874,-.17,19.567,8.142,.569,'granite')
  box(9.51,-1.274,-.142,19.268,2.933,.56,'tileStone')
  for i in range(3):
   z=i*.134
   box(9.473,-3.353+i*.322,-.04,19.257,.359,z+.178,'tileStone')
   for tx in seq(.097,18.996,18):box(tx,-3.353+i*.322,z+.138,.008,.349,.003,'granite')
   box(9.485,-3.506+i*.322,z+.126,19.24,.053,.024,'marble')
  for u in seq(.0,18.998,22):box(u,-1.278,.418,.008,2.832,.002,'granite')
  for v in seq(-2.656,-.202,5):box(9.55,v,.418,19.227,.009,.002,'granite')
  for x in [1.029,9.267,14.615,18.86]:
   cyl(x,-2.111,.409,.169,3.254,'silverTrim'if x<4 else'oldWhite',24)
   cyl(x,-2.111,.415,.202,.071,'granite',24)
   cyl(x,-2.111,3.57,.184,.139,'dust',24)
  box(0,3.936,.016,.326,8.134,18.377,'creamBrick')
  box(-.019,3.928,0,.364,8.147,1.074,'whiteTile')
  box(9.693,7.848,.408,19.446,.238,3.336,'creamBrick')
  box(19.284,3.816,.4,.253,8.267,3.258,'whiteTile')
  box(12.283,3.914,.412,.198,8.176,3.254,'ashWall')
  box(7.869,3.891,3.724,16.01,8.167,.247,'whiteTile')
  box(14.129,5.733,.408,3.461,4.128,3.31,'oldWhite')
  box(14.127,.089,.426,3.619,.199,3.217,'whiteTile')
  door(14.411,-.113,.426,1.521,2.207,'board','sash',0,1,True)
  blind(13.02,-.191,.511,.736,2.164,'darkalu',25)
  # Recessed service stair, behind a partially open accordion grille.
  stairscreen(18.019,-.254,.416,1.976,2.649)
  box(16.572,.104,3.063,4.407,.212,.649,'whiteTile')
  box(15.874,3.701,.416,.194,7.637,3.31,'creamBrick')
  box(16.291,.055,2.904,.093,.057,.134,'redLacquer')
 with part('桐林书屋 · 白色橱窗框、玻璃和双扇玻璃门'):
  for i,(a,b)in enumerate([(.322,3.428),(3.822,6.719),(7.046,9.291)]):
   mid=(a+b)*.5
   box(mid,0,.4,b-a,.264,.391,'whiteTile')
   box(mid,-.081,.762,b-a+.152,.354,.074,'oldWhite')
   pane(mid,-.071,.843,b-a,1.891,'shopGlass','oldWhite',.082)
   plate(mid,.005,.824,b-a+.082,1.986,.053,.189,'silverTrim')
   box(mid,.039,2.808,b-a,.241,.924,'whiteTile')
  for x,w in [(.138,.356),(3.625,.419),(6.888,.34),(9.481,.386),(11.92,.633)]:
   box(x,.022,.414,w,.341,3.317,'oldWhite')
  with frame(10.635,-.117,.428):
   plate(0,0,.0,2.028,2.477,.078,.154,'bronzePost')
   pane(-.471,.019,.026,.916,2.346,'shopGlass','bronzePost',.046)
   with frame(.903,-.045,0,83.7):
    pane(-.444,-.01,.021,.928,2.341,'shopGlass','bronzePost',.044)
    cyl(-.771,-.096,.779,.017,.836,'brassBell',12)
   cyl(-.171,-.092,.758,.017,.838,'brassBell',12)
   box(0,.0,2.436,2.034,.229,.79,'bookBlack')
   box(0,.0,0,2.061,.268,.021,'tileStone')
  # Thin mullion seals along the base.
  box(4.771,-.137,.431,9.491,.099,.082,'tileStone')
 with part('桐林书屋 · 黑色店招与灯带'):
  box(5.878,-.197,2.766,11.747,.499,.676,'bookBlack')
  box(5.878,-.469,2.755,11.806,.11,.034,'glassFrame')
  box(5.878,-.486,3.421,11.806,.107,.077,'sash')
  box(6.157,-.507,2.785,3.887,.079,.548,'nightDoor')
  box(10.113,-.379,2.729,1.939,.03,.029,'ledWarm')
  box(13.405,-.137,2.709,2.978,.41,.507,'darkwood')
  txt('静心阅读',13.449,-.363,2.984,1.727,.233,'ledWarm','kai',.023,res=4)
  for xx in [.195,3.471,6.838,9.475,11.78]:
   box(xx,-.267,3.461,.053,.448,.143,'steelGrey')
  for xx in [1.101,3.923,6.743,9.344,12.625,16.422]:
   soffit_light(xx,-1.283,3.633,.118)
 placard('桐林书屋',6.237,-.587,3.073,2.383,.413,'red','bold',.041,5,.0025)
def book_stairwell():
 zone(BOOKSHOP+'/03   圆弧外廊与空中连廊/内侧折返楼梯')
 # Each flight is supported by a stepped slab. The 1.42 m front landing leads to the gallery.
 for j in range(5):
  with frame(0,0,.417+3.555*j):
   with part('书屋楼梯 · '+str(j+1)+' 层 / 平台与折返梯段'):
    if not j:box(17.549,3.879,-.091,3.362,7.662,.093,'tileStone')
    else:
     box(17.56,.756,-.222,3.302,1.685,.231,'chip')
     box(15.893,3.942,-.222,.18,7.938,3.624,'ashWall')
     box(19.284,3.935,-.211,.253,7.991,3.812,'whiteTile')
     box(17.57,7.801,-.217,3.271,.241,3.662,'aged')
     box(17.554,6.763,-.212,3.301,1.981,.215,'chip')
     railing((16.027,5.869),(19.116,5.869),.004,1.018,'steel',1.114,1,'darkwood')
     box(17.544,.139,2.633,3.274,.239,.851,'whiteTile')
     for t in [-1,1]:
      box(17.55+t*1.424,.111,.009,.405,.256,2.646,'whiteTile')
      box(17.55+t*1.218,.049,.013,.079,.283,2.646,'silverTrim')
     box(17.544,.091,2.603,2.463,.221,.093,'silverTrim')
     box(17.542,-.067,2.712,.678,.095,.207,'darkGreen')
     txt('安全出口',17.549,-.131,2.815,.492,.109,'oldWhite','bold',.017,res=2)
    if j<4:
     half=3.555/2
     box(17.553,5.146,half-.17,3.209,1.328,.179,'chip')
     railing((16.058,5.761),(19.072,5.761),half+.009,1.004,'steel',1.068,1,'darkwood')
     for k in [0,1]:
      with frame(16.751 if not k else 18.334,1.596 if not k else 4.492,half*k,180*k):
       stair(0,0,.009,1.481,2.896,half,11,'oldWhite','tileStone',False)
       for t in [-1,1]:
        railing((t*.694,.019),(t*.694,2.879),.128,.866,'steel',1.061,1,'darkwood',half+.019)
       for u in range(11):box(0,u*2.896/11+.012,(u+1)*half/11+.009,1.373,.016,.0016,'granite')
     for t in [-1,1]:
      railing((17.545+t*1.49,4.491),(17.545+t*1.49,5.765),half+.009,1.005,'steel',1.086,1,'darkwood')
     soffit_light(17.583,5.106,1.601,.114)
    else:
     railing((16.017,1.555),(17.634,1.555),.007,1.056,'steel',1.139,1,'darkwood')
     rod((17.634,1.555,1.063),(17.64,1.611,.885),.034,'darkwood',9)
    soffit_light(17.525,.699,3.325 if j<4 else 3.217,.139)
    box(16.002,.694,1.364,.074,.446,.403,'darkGreen')
    txt(str(j+1)+'F',16.047,.699,1.574,.341,.214,'oldWhite','bold',.011,deg=90,res=3)
def shop_gallery():
 zone(BOOKSHOP+'/03   圆弧外廊与空中连廊')
 for j in range(1,5):
  z=.417+3.555*j
  with part('书屋楼上 · '+str(j+1)+' 层 / 外廊、圆弧挑台与窗户'):
   with frame(0,0,z):
    box(7.948,4.008,-.206,15.966,7.832,3.598,'aged')
    box(7.959,.123,.0,15.961,.288,3.509,'whiteTile')
    # Swept floor plate and curved parapet merge tangentially into the long balcony.
    pts=[(-.127,.173),(-.127,-1.21)]+arc(1.35,-1.21,1.477,180,270,21)[1:]+[(19.694,-2.687),(19.694,.173)]
    slab(pts,-.29,.298,'oldWhite','whiteTile')
    box(10.312,-2.611,-.059,17.967,.155,.889,'whiteTile')
    box(10.32,-2.618,.813,17.983,.219,.083,'oldWhite')
    box(-.044,-.534,-.058,.165,1.379,.945,'whiteTile')
    ring(1.35,-1.21,-.059,1.398,.168,'whiteTile',180,270,27,.931)
    ring(1.35,-1.21,.831,1.398,.214,'oldWhite',180,270,27,.067)
    rounded_rail(1.35,-1.21,.891,1.413,180,270)
    slimrail((-.069,.082),(-.069,-1.205),.887,.311,'silverTrim',1.141)
    slimrail((1.334,-2.612),(19.37,-2.612),.89,.325,'silverTrim',1.52)
    for x in [1.037,5.797,9.267,14.615,18.86]:
     box(x,-1.245,-.417,.236,2.568,.206,'oldWhite')
     cyl(x,-2.111,.0,.116,3.436,'silverTrim'if x<3 else'oldWhite',18)
     soffit_light(x+.667,-1.316,-.303,.141)
     if x>1.3:box(x,-2.599,.004,.202,.194,3.576,'oldWhite')
    for x in [1.926,5.641,9.438,13.287]:
     door(x-1.227,-.039,.016,.878,2.31,'oldWhite','silverTrim')
     window(x+.448,-.048,.974,1.962,1.497,'closedPane','silverTrim',2,.277,.056)
     box(x+.215,-.082,.081,3.019,.074,.121,'grayStep' if 'grayStep'in MAT else 'granite')
    for s in [-1,1]:
     with frame(9.67,7.997,0,180):
      for x in [1.861,5.411,8.706]:window(s*x,0,.916,2.018,1.833,'closedPane','silverTrim',3)
      if j%2==1:louvered_ac(s*6.92,-.089,.082,.812,.594)
    aged_drips(10.222,-2.691,.821,17.724,.904,314,'fadeWall')
    aged_drips(10.322,-2.695,-.063,17.468,.184,195,'fadeWall')
 with part('书屋 · 平顶、女儿墙与侧墙落水管'):
  box(9.633,2.582,17.859,19.808,10.837,.214,'whiteTile')
  flatroof(9.633,2.576,18.09,19.832,10.911,.55,'whiteTile','roofd',2.05)
  for k in [2.719,11.642,14.661]:ac_bank(k,4.618,18.111,2)
  with frame(-.218,4.063,0,-90):
   for x in [-3.677,3.727]:drainpipe(x,-.076,.012,18.316,.066,'dust')
   aged_drips(0,-.04,17.966,7.679,1.759,119,'fadeWall')
def courtyard_return():
 zone(BOOKSHOP+'/04   小院西翼与卷帘门')
 with frame(19.459,-8.984,.0,-90):
  with part('西侧连廊 · 入口门廊与蓝色卷帘门'):
   box(0,2.863,.012,17.795,5.754,14.661,'whiteTile')
   box(0,-.697,.017,17.985,1.951,.166,'tileStone')
   box(0,-1.837,.0,17.995,.327,.116,'granite')
   for x in [-6.958,-4.052,2.84,6.074]:
    window(x,-.104,.878,2.087,1.813,'closedPane','silverTrim',3)
    iron_grille(x,-.15,.873,2.078,1.807)
   for x in [-.356,7.932]:
    width=3.734 if x<0 else 1.682
    box(x,-.088,.189,width,.094,2.627,'bootBlue')
    for k in range(33):box(x,-.14,.24+k*.079,width,.019,.011,'blueLab')
    for s in [-1,1]:box(x+s*width/2,-.193,.139,.089,.172,2.709,'steelGrey')
    box(x,-.176,2.783,width+.224,.266,.264,'blueLab')
    box(x,-.181,.196,width,.121,.028,'steel')
    box(x,-.168,.994,.25,.079,.046,'silverTrim')
   for x in [-7.343,-3.099,1.938,6.477]:
    cyl(x,-1.379,.151,.147,3.687,'oldWhite',16)
  for j in range(1,4):
   with frame(0,0,.417+j*3.555):
    with part('西翼 · '+str(j+1)+' 层走廊与晾台'):
     box(0,-.944,-.226,17.923,2.043,.23,'oldWhite')
     box(0,-1.903,-.229,17.968,.199,1.111,'whiteTile')
     slimrail((-8.943,-1.895),(8.944,-1.895),.886,.359)
     aged_drips(0,-2.012,.836,17.77,.909,276,'fadeWall')
     for x in [-7.343,-3.099,1.938,6.477]:
      box(x,-1.772,.014,.175,.196,3.419,'oldWhite')
      box(x,-.862,3.172,.242,2.021,.209,'ashWall')
      door(x+.626,-.145,.031,1.011,2.331,'oldWhite','greenFrame')
      window(x-1.039,-.148,.93,1.736,1.739,'greenLab','dust',3)
      if j==2:poster(x+.636,-.242,1.762,.596,.551,'paper','red','通知','steelGrey',6)
    with part('西翼 · 背街窗带'):
     with frame(0,5.809,0,180):
      for x in seq(-7.096,7.096,6):
       window(x,0,.899,2.131,1.932,'closedPane','sash',2)
       if j%2:ac(x+.27,-.037,.13,.91,.892)
  with part('西翼 · 屋顶和水管'):
   box(0,1.917,14.477,18.054,8.003,.161,'whiteTile')
   flatroof(0,1.935,14.681,18.044,8.047,.412,'whiteTile','roof',1.873)
   for x in [-8.621,4.413,8.633]:drainpipe(x,-.154,.189,14.302,.067,'dust')
clear_shop_lot()
shop_approach()
shop_trees()
with shopframe():
 bookstore_deck()
 shop_gallery()
 book_stairwell()
 courtyard_return()
 if (U/'shopprops.py').exists():rev('shopprops')
