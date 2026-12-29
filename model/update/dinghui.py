# SPDX-License-Identifier: GPL-3.0-or-later
"""Four-level red brick wing, staggered return, raised lettering, folding grille and shade frame."""
FX=4.527;DX=1.23;DY=-33.36
def dinghui_core():
 zone(district(6)+'/01   定慧 · 红砖教室与外廊')
 with eframe(FX,0):
  with frame(31.751,-33.413,0,0):
   W=57.882;H=3.666
   for j in range(4):
    with part('定慧楼 · '+str(j+1)+' 层 / 砖墙、侧窗、外廊'):
     with frame(0,0,H*j):
      box(0,.056,-.208,W,13.496,.214,'ashWall')
      box(0,.814,.0,W-.024,10.577,H-.199,'redStudy')
      box(0,6.298,-.18,W,.608,H+.013,'redStudy')
      box(0,2.698,-.025,W,7.723,.026,'redStudy')
      if not j:box(0,6.603,0,W+.028,.142,1.184,'redBase')
      else:box(0,6.624,-.063,W+.074,.047,.153,'oldWhite')
      # Gallery on the opposite side.
      box(0,-4.461,.012,W,.212,3.443,'oldWhite')
      for mid in seq(-24.774,24.774,7):
       for k in [-1,1]:
        window(mid+k*1.377,-4.604,.935,2.396,1.779,'mirror1','sash',3,.276)
        door(mid+k*3.288,-4.589,.022,1.077,2.362,'darkwood','sash')
       box(mid,-5.778,3.369,1.165,.235,.093,'dust')
       box(mid-4.058,-6.375,-.036,.31,.459,3.599,'oldWhite')
      box(0,-6.685,-.217,W,.287,.252,'redStudy')
      if j:
       box(0,-6.711,.022,W,.272,.939,'redStudy')
       box(0,-6.714,.953,W+.081,.349,.089,'oldWhite')
       slimrail((-W/2,-6.723),(W/2,-6.723),1.046,.28)
   with part('定慧 · 迎操场嵌入窗、过梁与腰线'):
    with frame(0,6.773,0,180):
     for j in range(4):
      z=j*H
      # Three windows per classroom, a deeper pier between rooms.
      for q in range(7):
       x=(q-3)*(W/7)
       arr=[x-2.515,x,x+2.515]
       opening_wall(x-W/14,x+W/14,0,z,H,.29,[(b,1.431,1.04,1.92)for b in arr],'redStudy')
       for i,tx in enumerate(arr):
        window(tx,.019,z+1.016,1.438,1.983,'mirror5'if (q*7+j*2+i)%3 else'closedPane','sash',2,.271,.045,sill=False)
        if (q*3+j+i)%7==0:
         box(tx+.321,-.037,z+1.094,.589,.032,1.322,'curtainW')
        box(tx,-.073,z+1.003,1.503,.184,.062,'claret')
        if j==0:iron_grille(tx,-.106,z+1.049,1.443,1.915)
       if q%2==0:drainpipe(x-3.909,-.193,z,H,.058,'polyDrain')
      if j:box(0,-.142,z-.045,W+.017,.034,.139,'oldWhite')
      else:box(0,-.153,.033,W+.079,.027,.987,'redBase')
    for s in [-1,1]:
     with frame(s*(W*.5-.034),0,0,s*90):
      box(0,0,.016,13.879,.173,H*4,'redStudy')
      box(.0,-.013,.017,13.917,.227,1.137,'redBase')
      for j in [1,2,3]:
       box(0,-.091,j*H-.054,13.888,.043,.143,'oldWhite')
      if s==-1:drainpipe(-4.249,-.164,.033,H*4-.063,.063,'polyDrain')
   with part('定慧 · 宽挑檐、落水、屋面检修带'):
    z=H*4
    box(0,0,z-.219,W+1.395,15.46,.263,'ashWall')
    flatroof(0,0,z+.094,W+1.46,15.529,.518,'redStudy','roof',2.146)
    rect(0,0,z-.112,W+1.327,15.399,.187,.729,'redStudy')
    for y in [-7.561,7.561]:
     rod((-W*.506,y,z+.807),(W*.506,y,z+.807),.016,'steelGrey')
     for x in seq(-W*.498,W*.498,19):cyl(x,y,z+.654,.016,.169,'steelGrey',6)
     for x in [-23.684,22.97]:cyl(x,y,z+.533,.027,1.848,'iron',7,.011)
    for x in [-19.45,7.07,18.097]:ac_bank(x,-4.092,z+.099,3)
  with frame(DX,DY,0,-90):
   with part('定慧 · 前凸山墙和两边转折'):
    box(0,1.007,-.021,7.623,2.013,15.871,'redStudy')
    box(0,.989,.013,7.677,2.061,1.184,'redBase')
    box(3.768,1.057,.048,.379,2.434,15.852,'redStudy')
    box(3.747,1.045,.042,.418,2.505,1.163,'redBase')
    box(.16,1.359,15.824,8.199,2.949,.091,'claret')
    box(4.622,1.669,15.267,2.117,3.483,.523,'redStudy')
    box(4.605,1.635,15.181,2.148,3.457,.094,'ashWall')
    for j in range(1,4):
     z=j*H
     box(4.424,1.123,z-.221,1.8,1.511,.23,'ashWall')
     box(4.411,.428,z-.132,1.751,.273,1.013,'redStudy')
     box(4.413,.424,z+.874,1.794,.313,.071,'oldWhite')
     box(5.244,1.129,z-.173,.249,1.589,1.114,'redStudy')
     slimrail((3.821,.448),(5.24,.448),z+.961,.261)
     slimrail((5.241,.448),(5.241,1.891),z+.961,.261)
    for x in [-3.729,3.598]:
     rod((x,.179,15.91),(x,2.918,15.91),.017,'steelGrey')
    rod((-3.731,.181,15.921),(3.611,.181,15.921),.015,'steelGrey')
   campus_badge('定慧',-1.831,-.038,12.463,2.931)
   zone(district(6)+'/02   高考冲刺誓词 · 逐行铜字')
   placard('怀化三中高考冲刺',.024,-.088,11.692,5.894,.564,'castGold','kai',.113,6,.005)
   placard('誓   词',.035,-.089,10.621,1.735,.568,'castGold','kai',.118,5,.005)
   lines=['志气恢宏，心雄万方；','以我青春，热血担当。','朝夕催奋，意气昂扬；','同道相勖，勇毅铿锵。','十载磨砺，不负韶光；','六月纵展，凯歌高唱。','家国梁栋，于斯拔长；','荣光熠熠，桐林永彰！']
   for i,words in enumerate(lines):
    z=9.587-i*.842
    # Each half-line has four full-height characters and suspended punctuation.
    with part('誓词 %02d · '%(i+1)+words,.004)as row:
     for j,c in enumerate(words):
      a,b=divmod(j,5)
      x=-2.735+a*3.227+b*.644
      if b<4:txt(c,x,-.091,z,.561,.552,'castGold','bold',.113,res=4)
      elif c in('，','。'):txt(c,x-.207,-.104,z-.213,.112,.157 if c=='，' else .105,'castGold','bold',.088,res=4)
      elif c=='！':txt(c,x-.109,-.098,z+.012,.091,.53,'castGold','bold',.097,res=4)
      else:txt(c,x-.169,-.098,z-.037,.128,.391,'castGold','bold',.097,res=4)
      if b!=4:
       for q in [-1,1]:rod((x,.017,z+q*.105),(x,-.08,z+q*.105),.018,'brassBell',6)
    row.o['词句']=words
   zone(district(6)+'/03   消火栓、文化墙与伸缩门')
   with part('红色室外消火栓 · 阀帽、链条与地脚',.002):
    x=-1.063;y=-.393
    cyl(x,y,.031,.108,.134,'iron',16)
    cyl(x,y,.074,.076,.338,'silverTrim',18)
    cyl(x,y,.365,.088,.384,'redLacquer',18)
    for z in [.334,.686,.766]:cyl(x,y,z,.12,.037,'redLacquer',18)
    rod((x-.171,y,.663),(x+.162,y,.663),.071,'redLacquer',14)
    rod((x,y,.575),(x,y-.154,.575),.086,'redLacquer',14)
    rod((x,y-.151,.575),(x,y-.178,.575),.064,'claret',10)
    orb(x,y,.774,.108,.112,.059,'redLacquer',2)
    cyl(x,y,.825,.043,.046,'darkrust',8)
    tubepts([(x-.117,y,.656),(x-.131,y-.052,.416),(x-.1,y-.126,.379),(x-.011,y-.156,.551)],.005,'steel',5)
   with part('伸缩门、棕色文化墙与白鸽'):
    stairscreen(5.992,1.898,.038,4.244,2.814)
    box(6.01,1.85,2.855,4.431,.431,.18,'darkalu')
    box(8.793,1.612,.017,1.567,.588,3.146,'redStudy')
    box(10.516,1.29,.02,5.577,.313,4.906,'oldWhite')
    box(10.482,1.34,4.89,5.876,.61,.099,'ashWall')
    extrudeXZ([(7.875,.082),(10.22,.082),(11.035,3.999),(7.921,4.871)],1.077,.143,'darkwood')
    for a,b in [((7.841,4.861),(11.035,4.012)),((11.035,4.012),(10.22,.112))]:
     beam((a[0],.984,a[1]),(b[0],.984,b[1]),.048,.048,'oldWhite')
    for i,t in enumerate(['以育人为根本','以质量为生命','以科研为先导','以教学为中心']):
     txt(t,8.323+i*.463,.981,2.937-i*.224,.208,1.989,'bird','bold',.027,vert=True,res=3)
    for i in range(3):
     with frame(8.837+i*.394,.981,3.931-.178*i):
      extrudeXZ([(-.148,.105),(-.033,.033),(.067,.126),(.122,.153),(.096,.03),(.177,-.003),(.057,-.02),(.014,-.084),(-.091,-.097),(-.059,-.043)],0,.019,'bird')
    poster(12.104,.984,2.477,1.907,3.972,'paper','bbService','校园文化','steelGrey',15)
    for x in [8.46,9.073,9.673]:
     rod((x,.964,.145),(x+.071,.959,.566),.041,'bird',8)
     rod((x+.071,.961,.555),(x+.134,.96,.155),.041,'bird',7)
     zz=1.24 if x==8.46 else .967
     rod((x+.067,.966,.52),(x+.069,.966,zz-.173),.119,'bird',8,.087)
     orb(x+.069,.966,zz-.095,.088,.028,.096,'bird',2)
     for e in [-1,1]:rod((x+.059,.962,zz-.269),(x+e*.253,.962,.547),.043,'bird',7)
 # The smaller recessed red block seen through the gap by the far end of the track.
 zone(district(6)+'/04   知味堂旁 · 同慧山墙')
 with eframe(57.583,-22.547,0,-90):
  with part('同慧 · 退后半跨的短楼'):
   box(0,6.927,0,5.378,12.318,17.138,'redStudy')
   box(0,6.924,.003,5.46,12.427,1.028,'redBase')
   for j in range(4):
    z=4.137*j
    box(0,6.837,z-.168,5.899,12.83,.189,'oldWhite')
    with frame(-2.784,6.759,z,-90):
     for x in [-3.943,-1.319,1.316,3.94]:window(x,0,.941,1.713,2.017,'closedPane','sash',2,.302)
   box(0,.499,.0,5.472,.434,17.108,'redStudy')
   box(0,.418,.0,5.485,.331,1.013,'redBase')
   flatroof(0,6.589,17.213,5.825,13.488,.293,'redStudy','roofd')
  campus_badge('同慧',-.405,.26,12.796,3.966,True)
  # Narrow service alley. Its back gate cuts the strip of visible sky from the track.
  with part('侧巷 · 格栅门、雨水管和跨巷挑板'):
   box(-3.318,12.377,.004,1.391,.211,16.851,'maroonShade')
   for z in [4.052,8.189,12.326,16.463]:
    box(-3.274,8.957,z,1.347,6.772,.148,'oldWhite')
    box(-3.278,5.608,z+.135,1.338,.215,.287,'redStudy')
   for x in [-3.793,-2.902]:drainpipe(x,6.152,.037,16.491,.048,'polyDrain')
   stairscreen(-3.287,4.071,.026,1.278,2.49)
   box(-3.262,4.113,2.507,1.339,.748,.131,'claret')
 zone(district(6)+'/05   泡桐下的花池与遮雨棚')
 with eframe(FX,0):
  with part('沿跑道条形花池和石柱小雨棚'):
   for x in [8.912,25.08,41.475]:
    box(x,-25.066,.014,10.994,2.675,.264,'granite')
    rect(x,-25.066,.273,10.864,2.521,.164,.077,'steps')
    quad(x,-25.066,.286,10.68,2.253,'blackSoil')
    for k in range(10):
     hedge(x-4.757+k*1.056,-24.29,.29,1.326,rnd(.439,.64),.769)
    for k in range(5):
     hedge(x-4.13+k*2.064,-25.669,.29,rnd(1.641,2.13),rnd(.681,.955),1.076)
   for x in [5.113,10.707,15.689,23.133,29.49,36.605,40.746,47.1,52.071]:
    box(x,-23.466,.044,.605,.592,.184,'granite')
    box(x,-23.466,.215,.407,.431,2.84,'concrete')
    box(x,-23.466,3.002,.598,.732,.138,'darkalu')
    beam((x,-23.458,3.163),(x,-22.551,2.962),.065,.071,'steelGrey')
   for x1,x2 in [(4.881,15.937),(22.877,29.771),(36.36,52.36)]:
    ramp(x1,x2,-23.859,-22.34,3.163,2.933,.067,'steelGrey')
    ramp(x1,x2,-23.856,-22.34,3.192,2.962,.029,'frost')
    box((x1+x2)*.5,-22.345,2.909,x2-x1,.059,.113,'silverTrim')
  for a,h,b in [(5.43,6.053,.982),(12.535,7.457,.931),(24.703,7.342,.975),(33.65,6.418,.926),(44.71,7.606,.987)]:
   plant(a,-25.311,.291,h,'桂树',b,True,'定慧楼 · 桂树')
  plant(3.771,-40.511,.145,12.743,'樟树',1.029,True,'文化墙边 · 香樟')
  plant(7.184,-41.641,.095,11.8,'樟树',1.073,True,'文化墙边 · 香樟')
dinghui_core()
