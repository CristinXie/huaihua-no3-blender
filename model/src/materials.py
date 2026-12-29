# SPDX-License-Identifier: GPL-3.0-or-later
# Physical colours are entered as sRGB hex. World-space procedural finishes require no file textures.
MAT={};PAL={}
def rgb(s):
 if isinstance(s,(tuple,list)):return tuple(s[:3])
 a=s.lstrip('#');c=[int(a[i:i+2],16)/255 for i in range(0,6,2)]
 return tuple(t/12.92 if t<=.04045 else ((t+.055)/1.055)**2.4 for t in c)
def rgba(s):return (*rgb(s),1.)
def material(k,cn,color,rough=.65,metal=0.,noise=None,bump=None,emit=0,glass=0.,alpha=1.,coat=0.,spec=.36):
 m=bpy.data.materials.new(cn+'  ·  '+k);MAT[k]=m;PAL[k]=color
 m.use_nodes=True;m.diffuse_color=(*rgb(color),alpha);m.roughness=rough;m.metallic=metal
 n=m.node_tree.nodes;l=m.node_tree.links.new;bs=n.get('Principled BSDF');bs.location=(60,250);out=n.get('Material Output');out.location=(440,250)
 def new(typ,x,y):
  a=n.new('ShaderNode'+typ);a.location=(x,y);return a
 bs.inputs['Base Color'].default_value=rgba(color)
 bs.inputs['Metallic'].default_value=metal
 bs.inputs['Roughness'].default_value=rough
 bs.inputs['Specular IOR Level'].default_value=spec
 bs.inputs['Coat Weight'].default_value=coat
 if emit:
  bs.inputs['Emission Color'].default_value=rgba(color);bs.inputs['Emission Strength'].default_value=emit
  if hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'
 if noise or bump:
  geo=new('NewGeometry',-1010,300)
  def tex(scale,y):
   t=new('TexNoise',-755,y);l(geo.outputs['Position'],t.inputs['Vector'])
   t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=2.5
   t.inputs['Roughness'].default_value=.68
   return t.outputs['Fac']
  if noise:
   scale,c2=noise
   v=tex(scale,500)
   r=new('ValToRGB',-470,510);l(v,r.inputs['Fac'])
   cnr=r.color_ramp;cnr.elements[0].position=.22;cnr.elements[1].position=.78
   cnr.elements[0].color=rgba(color);cnr.elements[1].color=rgba(c2)
   l(r.outputs[0],bs.inputs['Base Color'])
  if bump:
   scale,height,strength=bump
   v=tex(scale,120)
   b=new('Bump',-235,40);l(v,b.inputs['Height'])
   b.inputs['Strength'].default_value=strength;b.inputs['Distance'].default_value=height
   l(b.outputs[0],bs.inputs['Normal'])
 if glass:
  # thin glazing with no caustics, ray-transparent shadows
  tr=new('BsdfTransparent',50,-510);tr.inputs[0].default_value=(.90,.952,.974,1)
  mix=new('MixShader',365,0);fr=new('Fresnel',-620,-440);fr.inputs[0].default_value=1.5
  inv=new('Math',-340,-350);inv.operation='SUBTRACT';inv.inputs[0].default_value=1.0;l(fr.outputs[0],inv.inputs[1])
  mul=new('Math',-120,-275);mul.operation='MULTIPLY';l(inv.outputs[0],mul.inputs[0]);mul.inputs[1].default_value=glass
  mix.inputs[0].default_value=glass;l(bs.outputs[0],mix.inputs[1]);l(tr.outputs[0],mix.inputs[2]);l(mix.outputs[0],out.inputs[0])
  out.location=(650,0)
  m.diffuse_color=(*rgb(color),.32)
  if hasattr(m,'surface_render_method'):m.surface_render_method='BLENDED'
 return m
def simple(seq0):
 for line in seq0.strip().splitlines():
  if not line.strip():continue
  a=line.split()
  material(*a[:3],*map(float,a[3:]))
simple("""
milk 象牙白 DDDDD7 .63
porcelain 护墙釉砖 F2EEE3 .36
warm 奶油白 E9E4D8 .6
chalk 粉白 EDF1EA .84
rebate 窗洞深衬 252F32 .77
linen 灰米色 BDBAAF .75
cream 淡橡白 D9CBB1 .62
ivory 米黄细瓷 E3D2AA .37
titanium 钛板 81919B .36 .58
frost 雾银 C4CCCD .37 .56
alum 白色铝合金 D3DADB .32 .48
darkalu 深色氟碳铝 344550 .32 .56
steel 蓝灰钢 54606B .49 .53
iron 黑铁 242A32 .48 .46
chrome 不锈钢 C4CCD6 .19 .90
black 黑色涂层 151C23 .43 .17
rubber 橡胶 20222B .76
gold 鎏金 D5A442 .27 .68
brass 黄铜 AA7D46 .38 .58
bronze 青铜 70533D .40 .51
jade 铜绿 527E7D .54 .28
storm 排水槽 5E6567 .58 .22
ironred 暗红铁艺 8C4131 .48 .22
red 中国红 C62229 .57
redlight 旗帜绯红 E63532 .55
deepred 绛色 8D1E24 .52
textgold 金字 F2C963 .32 .46
yellow 暖黄 F9BE3E .5
teal 湖绿金属 3C9DA5 .34 .33
navy 藏蓝 163F62 .37 .26
sky 宝蓝 1668A0 .42 .18
azur 校徽蓝 0C79B2 .46
green 校徽绿 1A935B .4
blueflat 青蓝玻璃瓦 4D92B1 .42 .2
clearp 面板蓝灰 A8CBD0 .29 .36
bluegrey 屋面灰蓝 7F97A8 .53 .2
jadeRoof 雨篷绿 518388 .4 .23
tileD 黛瓦 49535B .63
terra 赭瓦 AE593D .69
brickEdge 砖红压边 A95B4D .68
paper 书页 F2EADC .83
silk 薄纱 D8CEB6 .84
darkwood 栗色木作 563B30 .52
wood 榉木 AF7A4C .56
honey 白蜡木 D8AB72 .52
worktop 灰石台面 53565D .32
seatblue 校蓝桌椅 1554BA .31
dblue 桌板亮蓝 2467D5 .35
dOrange 座椅橙 D97834 .44
seatcyan 蓝绿桌椅 3AACA8 .38
pipe 铝灰管架 ADB2B3 .44 .4
mint 护墙绿 A9D4CC .52
board 框边木棕 89542C .46
boardrim 香槟色框 C7A875 .3 .56
gymline 场地漆 F6F4DE .61
courtkey 罚球区 E4A448 .55
hoop 篮圈 EE6122 .44
floorblue 看台青蓝 2673A3 .56
courtred 球场红 A84F43 .76
courtgr 球场青 478475 .75
passblue 运动场蓝 558BB1 .71
stripe 标线白 EDEDE3 .53
yellowline 交通黄 E3B646 .61
graymark 边线灰 9A9F99 .77
brown 土棕 694D38 .92
grass3 草边 536B39 .81
grass4 细草 8DA252 .89
petal 桃红 E88194 .70
petal2 蔷薇 CB456C .71
flower 金桂 F2B743 .70
""")
for k,cn,c1,c2,s in [
 ('tile','外墙小面砖','D2D0C9','EBE6DC',13),('tile2','浅灰面砖','B8BBB7','D6D4CD',11),('tgray','塔身灰砖','998F88','B1ACA4',9),
 ('whitewall','室内乳胶漆','E4E3DC','F4F1E9',8),('old','旧楼沙色','BBAD92','EADCC8',.63),('oldpeach','赭色外墙','B88870','E2BDA7',.86),
 ('rust','页岩红砖','8C4237','B6614D',9),('darkrust','红砖背阴','713C35','A45949',11),
 ('warmwall','灰砂外墙','CAB89C','EBDAC1',4),('terracotta','砖红陶土','964A3B','B34634',8),('lightgrey','浅色灰泥','C8C9BC','DCD9CF',2),
 ('redrock','校门花岗岩','502226','804036',28),('reddark','校门暗红石','421F24','613530',28),('goldstone','门牌石','E4CE97','F6E0AC',44),
 ('plinth','展台覆板','303E48','364752',2),('ground','沙灰背景','C9C6BA','DBD5C6',.008),('stone','毛石墙','81776B','ADA597',1.8),
 ('marble','白石','C2C2BA','DFE0D7',2.8),('granite','台阶花岗岩','797F7E','A4ABAC',42),('steps','灰麻压顶','989F9F','C7CAC2',54),
 ('concrete','浇筑水泥','949894','B7BBB3',4),('parapet','水泥压顶','B2B5AF','D6D8CD',6),
 ('roof','防水卷材','515659','636863',2.1),('roofd','深灰防水层','484B48','585C5D',2.1),('slate','玄武岩','434C4C','56585A',23),
 ('walk','人行道','B0A99B','C7C2B9',7),('pave','广场浅黄地砖','D3BEA2','E5D7B8',10),('pave2','浅灰花岗岩','BCB8AF','E0DDCE',9),
 ('pave3','砂岩地砖','BDAC98','D4BFA5',12),('pave4','浅米砖','D1C8B6','ECE0CA',12),('pavered','花岗岩拼花','89463A','A66652',9),
 ('pavegrey','深麻镶边','6F7776','9C9E96',18),('floor','水磨石地坪','A5A6A2','C7C8BF',38),('chip','黑白水磨石','6B7172','BEBFB8',90),
 ('tarmac','沥青','515356','60605F',52),('tarmac2','红色车道','934D3C','BA7668',42),
 ('lawn','草地','647D43','95A65A',.63),('moss','林地','495C31','718348',.81),('sand','跳远沙','B0956B','DED0A2',7),
 ('track','塑胶跑道','AB463B','BC5544',26),('trackD','红色缓冲区','A84436','B1513C',27),
 ('field1','绿茵深条带','397147','4A8052',4),('field2','绿茵浅条带','609347','77A952',4),('fieldedge','运动场绿底','3D6451','507761',13),
 ('bark','树皮','503B2B','80674F',9),('pebble','卵石','786E5B','A48565',6),('soil','园土','4D4339','6F5741',4),
 ('leaflow','地被','38592B','6E933C',4),('hedge','冬青','204E32','49803C',5),('lorop','红花檵木','532739','963A54',3),
 ('blackboard','墨绿黑板','194038','2D534A',4),('wood2','柚木','865039','B5794A',13),('maple','枫木地板','C38C56','D9AE75',15),
 ('curtain','米色棉布','C8B996','EDD9B2',65)]:
 reflective=k in ('redrock','goldstone','reddark','marble','maple','pavered')
 material(k,cn,c1,.29 if reflective else (.61 if k.startswith('tile')or k=='floor' else .76),0,(s,c2),None if k not in ['track','granite','redrock','blackboard','chip','tarmac','lawn','bark','hedge','moss','water','rust','stone'] else (max(s,12),.005 if k!='hedge' else .14,.22),coat=.17 if reflective else 0.)
for k,cn,c,alpha in [
 ('glass','清透窗玻璃','87B7C5',.88),('gg','浅蓝窗玻璃','618CA1',.68),('clear','展柜玻璃','CDDCDD',.95),
 ('sea','天蓝幕墙','207895',0),('seab','青釉幕墙','2883A0',0),('sead','深蓝幕墙','185776',0),('seas','蓝灰幕墙','236D87',0),
 ('win1','反光窗 1','375564',0),('win2','反光窗 2','426274',0),('win3','反光窗 3','2F4754',0),('win4','反光窗 4','607986',0),
 ('wine','室内暮色','7B725C',0),('wine2','淡蓝窗帘','8FA6AA',0)]:
 material(k,cn,c,.17 if alpha else .195,.22 if alpha else .38,glass=alpha,coat=.42,spec=.53)
material('water','池水 · 细纹','355F55',.15,.34,noise=(.31,'224746'),bump=(4.8,.032,.34),coat=.54)
material('led','朱红灯字','FF4B21',.36,.28,emit=2.2)
material('led2','暖色点阵','FF9A49',.36,.18,emit=2.3)
material('lamp','乳白灯罩','FFF3DD',.39,.08,emit=1.2)
material('tube','日光灯','FFF9E9',.33,.14,emit=5.2)
material('sign','亮金字','E1A83E',.28,.65,emit=.065,coat=.27)
material('screen','黑色显屏','111F2B',.22,.18,coat=.38)
material('radome','球顶银板','D5DAD9',.33,.78,coat=.16)
material('radome2','球顶暗面','B6C4C7',.38,.68)
for i,h in enumerate(['E1D9C2','5D9991','A54435','F5EEDB','E4AC46','284866','557EAF','B5CEC3','824434','87A5AA','E9C4B0','BD8565','6C8972']):
 material('bk'+str(i),'书封 %02d'%(i+1),h,.57)
WIN=('win1','win2','win3','win1','win3','win4')
SEA=('sea','seab','sea','seas','sead')
BOOK=['bk'+str(i)for i in range(13)]
material('badge','校徽珐琅 · 深蓝','31598B',.265,.361,coat=.35)
material('ribbon','校徽漆 · 苗绿','237553',.259,.25,coat=.227)
for i in range(14):
 t=max(0,min(1,(i-1)/11))
 col=tuple(a+(b-a)*t for a,b in zip(rgb('F0E6CB'),rgb('AE2D33')))
 material('crest'+str(i),'珐琅渐层 %02d'%i,col,.297,.287,coat=.3)
material('ledmesh','户外灯屏 · 黑色防眩网','151B22',.79,.027,spec=.076)
