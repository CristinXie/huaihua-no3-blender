# SPDX-License-Identifier: GPL-3.0-or-later
# Every bay has its own edge treatment. Joints and etched labels belong to
# the presentation model. The stair retains the original twenty-two risers.
FW=151.45-Y;CW=154.38-Y;RW=163.08-Y
endA=FW-.169;endB=RW+.195
def fastener(x,y,z,r=.039,m='sGold'):
 cyl(x,y,z,r,.011,m,20);rod((x-r*.525,y-r*.31,z+.012),(x+r*.525,y+r*.31,z+.012),.0022,'sInk',6)
def podium(k):
 w=W[k];a=-6.255;b=6.226
 with mounted(k,'独立底托与收边','bay',.017,3):
  box(0,(a+b)/2,-.616,w-.041,b-a,.12,'sShadow')
  box(0,(a+b)/2,-.517,w-.025,b-a,.247,'sCarbon')
  box(0,(a+b)/2,-.265,w-.03,b-a,.031,'sGold')
  box(0,(a+b)/2,-.232,w-.036,b-a,.036,'sInk')
  # The section for the stair has a short lower slab of its own.
  bb=endB if k!='西梯'else 154.321-Y
  box(0,(endA+bb)/2,-.196,w,bb-endA,.196,'floor')
  for dy in [a+.056,b-.063]:
   for xx in [-w/2+.19,w/2-.19]:
    cyl(xx,dy,-.63,.091,.049,'sShadow',20)
  # Sliced concrete edges are shown as pale bands with an aluminium reveal.
  for side in [-1,1]:
   box((w*.5-.0025)*side,(endA+bb)*.5,-.188,.009,bb-endA-.025,.138,'sConcrete')
   box((w*.5-.0032)*side,(endA+bb)*.5,-.036,.009,bb-endA-.15,.009,'sWarm')
  box(0,FW-.012,-.196,w-.003,.355,.209,'sWarm')
  box(0,FW-.201,-.034,w-.031,.025,.04,'sConcrete')
  box(0,(FW-.45+a)*.5,-.196,w-.045,max(.05,FW-.45-a),.046,'sCarbon')
def tag(k):
 w=W[k];shade=COLORS[k];h=1.117;y=-6.834
 with mounted(k,'分区索引底板','label',.018,3):
  slab(rounded(0,y+.086,w-.024,h+.331,.107,7),-.55,.255,'sCarbon')
  slab(rounded(0,y+.058,w-.059,h+.203,.091,7),-.29,.083,'sGold')
  slab(rounded(0,y+.051,w-.076,h+.175,.087,6),-.206,.031,'sCarbon')
  slab(rounded(0,y,w-.177,h-.073,.058,6),-.174,.067,shade)
  for xx in (-w/2+.21,w/2-.21):fastener(xx,y,-.105,.046)
 with mounted(k,'烫印说明与标距','label'):
  if k!='西梯':
   txt(k,-2.592,y,-.097,1.562,.529,'sIvory','bold',.014,flat=True)
   box(-1.31,y,-.104,.017,.688,.012,'sGold')
   txt(SHORT[k],.336,y,-.098,2.138,.439,'sIvory','bold',.01,flat=True,res=3)
   txt('56 席',2.865,y+.163,-.097,1.046,.246,'sIvory','bold',.012,flat=True,res=3)
   txt('2 F',2.865,y-.17,-.097,.605,.173,'sIvory','bold',.012,flat=True,res=2)
   for side in [-1,1]:
    box(side*3.993,y,-.105,.029,.611,.011,'sGold')
  else:
   txt('西 梯',-.692,y,-.097,1.101,.437,'sIvory','bold',.012,flat=True,res=4)
   box(.003,y,-.102,.018,.646,.015,'sGold')
   txt('2 F / 3 F',.653,y+.171,-.097,.911,.218,'sIvory','bold',.015,flat=True,res=2)
   txt('11 + 11',.653,y-.162,-.097,.909,.195,'sIvory','bold',.015,flat=True,res=2)
def corridor(k):
 w=W[k]
 with mounted(k,'走廊半高墙 · 瓷砖分格与压顶','structure',.009,2):
  box(0,FW,0,w,.276,1.06,'sWarm')
  box(0,FW+.153,.056,w,.027,.07,'sConcrete')
  box(0,FW,1.061,w,.364,.078,'marble')
  for zz in (.166,.356,.554,.742,.935):box(0,FW-.138,zz,w,.0035,.005,'grout')
  for u in seq(-w*.5+.17,w*.5-.17,round(w/.31)):box(u,FW-.138,.017,.006,.003,1.022,'grout')
  for u in seq(-w*.5+.11,w*.5-.11,round(w/.689)):box(u,FW,1.139,.008,.36,.002,'sConcrete')
  for s in (-1,1):
   if k!='西梯':x=s*(w/2-.18);dw=.349
   else:x=s*1.066;dw=.707
   box(x,FW-.053,-.071,dw,.634,1.235,'sWarm')
   box(x,FW-.338,-.024,dw-.076,.14,1.11,'sConcrete')
   box(x,FW-.059,1.161,dw+.014,.72,.062,'sWarm')
 if k=='西梯':return
 with mounted(k,'框架支柱与水平过梁','window',.006,2):
  for s in (-1,1):
   box(s*4.558,CW,3.207,.009,.349,.378,'sConcrete')
   x=s*(w/2-.181)
   box(x,FW-.053,1.222,.349,.608,2.308,'sWarm')
   box(x,FW-.316,1.22,.273,.145,2.307,'sConcrete')
   box(x,FW+1.399,3.201,.285,2.952,.325,'sWarm')
  box(0,FW,3.24,w-.01,.528,.29,'sWarm')
  box(0,FW-.292,3.312,w-.01,.055,.161,'sConcrete')
 # Half-height corridor wall replaces the clerestory only in presentation views.
 with mounted(k,'可替换剖面 · 窗台与门套','half',.0037,2):
  for f,g in [(-4.538,-4.151),(-3.073,3.073),(4.151,4.538)]:
   x=(f+g)*.5
   box(x,CW,0,g-f,.216,.972,'sWarm')
   box(x,CW,.972,g-f,.260,.049,'sConcrete')
   box(x,CW-.117,.008,g-f,.035,.082,'slate')
   for zz in [.156,.332,.498,.667,.829]:box(x,CW-.109,zz,g-f,.003,.003,'grout')
   for u in seq(f+.062,g-.062,max(2,int((g-f)/.29))):box(u,CW-.109,.097,.003,.002,.866,'grout')
  for side in (-1,1):
   x=3.612*side
   for s in (-1,1):
    box(x+s*.498,CW,0,.08,.229,2.218,'board')
    box(x+s*.498,CW-.122,0,.075,.021,2.231,'darkwood')
    box(x+s*.498,CW+.119,0,.092,.016,2.226,'darkwood')
   box(x,CW,2.142,1.076,.23,.076,'board')
   for s in [-1,1]:box(x,CW+s*.122,2.133,1.097,.021,.097,'darkwood')
   box(x,CW,0,1.07,.217,.014,'steps')
   box(x,CW,2.218,1.109,.26,.034,'board')
   box(x,CW-.14,2.085,.394,.012,.148,'sInk')
   txt(k,x,CW-.149,2.166,.244,.081,'sIvory','bold',.005,res=2)
 with mounted(k,'后墙剖面与压顶','lowback',.004,2):
  # Ends of the school wall terminate at the reveal, not the display tag.
  box(-4.558,5.853,3.22,.01,.383,.356,'sConcrete')
  box(-4.495,1.589,0,.127,8.486,.715,'sWarm')
  box(-4.474,1.589,.711,.163,8.538,.04,'sConcrete')
  box(-4.417,1.589,0,.036,8.51,.098,'slate')
  box(-4.493,1.589,.75,.036,8.42,.003,'sCarbon')
  for yy in seq(-2.51,5.684,15):box(-4.557,yy,.019,.006,.009,.679,'grout')
 # A light slate edge is the section material for the narrow exposed side beam.
 for side in (-1,1):
  with mounted(k,'后排梁切面' if side<0 else '讲台梁切面','back'if side<0 else 'structure'):
   box(side*4.5592,1.584,3.284,.004,8.511,.287,'sConcrete')
   box(side*4.558,5.853,3.22,.01,.383,.356,'sConcrete')
def lining(k):
 # A removable exhibit panel highlights the actual, light-coloured fittings.
 with mounted(k,'衬板 · 灯架分解视图','lining',.0037,2):
  a=FW-.21;b=HINGE_Y-.252
  mid=(a+b)/2
  box(0,mid,3.445,8.827,b-a,.041,'sBlueGrey')
  for i in range(13):box(0,a+.181+i*(b-a-.36)/12,3.443,8.597,.010,.003,'sFlush')
  for x in seq(-4.241,4.241,10):box(x,mid,3.442,.009,b-a-.244,.003,'sFlush')
  for s in [-1,1]:
   box(4.288*s,mid,3.439,.037,b-a-.216,.012,'sGold')
   box(0,mid+s*((b-a)*.5-.128),3.439,8.582,.037,.012,'sGold')
   for yy in (a+.223,-2.593,1.625,b-.224):
    cyl(4.189*s,yy,3.428,.048,.015,'sSteel',16)
   for yy in (-2.79,5.597):box(0,yy,3.418,8.337,.053,.035,'sSteel')
  box(0,-5.271,3.414,8.018,.727,.052,'sCarbon')
  box(-3.017,-5.271,3.402,1.895,.665,.015,COLORS[k])
  box(-1.969,-5.271,3.409,.029,.476,.019,'sGold')
  for i in range(12):
   x=2.414+i*.125
   box(x,-5.269,3.407,.012,.118 if i%3 else .291,.014,'sGold')
 # Letter faces point towards the observer, on the underside of the slab.
 with mounted(k,'衬板 · 线路标示与室号','lining'):
  txt(k,-3.02,-5.285,3.398,1.048,-.337,'sIvory','bold',-.014,flat=True,res=3)
  txt('照明与吊扇',0.046,-5.285,3.408,2.627,-.319,'sIvory','bold',-.015,flat=True,res=3)
def roof(k):
 w=W[k];a=FW-.405;b=HINGE_Y-.037;l=b-a;mid=(a+b)*.5
 with mounted(k,'可翻楼板 · 面层与边框','cover',.007):
  box(0,mid,3.601,w-.056,l,.099,'sRoof')
  # Shallow dropped tray. Inset on all sides so that it clears each fixed beam.
  box(0,1.622,3.5245,8.611,8.027,.0765,'sWarm')
  box(0,-4.253,3.526,8.162,2.194,.075,'sWarm')
  box(0,mid,3.701,w-.038,l,.025,'sConcrete')
  box(0,mid,3.726,w-.062,l-.031,.018,'sWarm')
  box(0,FW-.338,3.543,w-.044,.178,.155,'sSteel')
  box(0,FW-.441,3.625,w-.082,.028,.039,'sInk')
  for x in seq(-4.19,4.19,8):box(x,mid,3.744,.009,l-.115,.0019,'sConcrete')
  for y in seq(a+.438,b-.438,11):box(0,y,3.744,w-.108,.009,.002,'sConcrete')
  # Attach the service rack at its actual elevation beneath the upper slab.
  for x in (-3.21,3.21):box(x,.178,3.591,.089,10.66,.015,'sSteel')
  for y in (-3.64,-1.64,1.225,4.838):box(0,y,3.59,w-.076,.046,.014,'sSteel')
 with mounted(k,'铜合页 · 轴销与衬套','hinge',.0018):
  for x in (-3.006,3.006):
   box(x,HINGE_Y-.039,3.205,.784,.101,.458,'sGold')
   box(x,HINGE_Y-.091,3.222,.776,.044,.261,'sSteel')
   rod((x-.466,HINGE_Y,HINGE_Z),(x+.466,HINGE_Y,HINGE_Z),.037,'sCarbon',16)
   for u in (-.35,0,.35):
    rod((x+u-.091,HINGE_Y,HINGE_Z),(x+u+.091,HINGE_Y,HINGE_Z),.079,'sGold',20)
    box(x+u,HINGE_Y-.024,3.603,.169,.089,.093,'sGold')
 with mounted(k,'铜合页 · 盖板耳片','cover'):
  for x in (-3.006,3.006):
   for u in (-.175,.175):
    rod((x+u-.062,HINGE_Y,HINGE_Z),(x+u+.062,HINGE_Y,HINGE_Z),.076,'sGold',20)
    box(x+u,HINGE_Y-.157,3.745,.111,.282,.029,'sGold')
    fastener(x+u,HINGE_Y-.24,3.777,.032,'sSteel')
  # Fine etched room code on the upper surface of each assembly.
  box(0,FW+1.375,3.751,2.035,.971,.015,COLORS[k])
  txt(k,0,FW+1.375,3.776,1.209,.464,'sIvory','bold',.013,flat=True)
def stair_mark():
 k='西梯'
 with mounted(k,'踏步高程 · 上端与下端','structure',.002,2):
  # The room names and matching cut marks belong to this presentation model.
  for i,x in enumerate((-.804,.841)):
   z=.016 if i==0 else 3.737
   y=(155.003-Y)if i==0 else(155.316-Y)
   box(x,y,z,.811,.306,.005,'sCinna')
   txt('2 F' if i==0 else'3 F',x,y,z+.007,.461,.17,'sIvory','bold',.003,flat=True,res=3)
  y=155.64-Y
  for j in range(11):
   for n in [0,1]:
    s=-1 if n==0 else 1;idx=j+11*n+1
    x=s*1.283
    yy=y+5.03*(j+.49)/11 if n==0 else y+5.03-5.03*(j+.49)/11
    z=.014+idx*3.72/22
    box(x,yy,z+.0008,.205,.146,.0022,'sInk')
    txt(str(idx).zfill(2),x,yy,z+.005,.133,.078,'sIvory','bold',.003,flat=True,res=2)
for tag0 in BAYS:
 podium(tag0);corridor(tag0);tag(tag0)
 if tag0!='西梯':roof(tag0);lining(tag0)
stair_mark()
