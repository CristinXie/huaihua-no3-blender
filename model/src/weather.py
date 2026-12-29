# SPDX-License-Identifier: GPL-3.0-or-later
# Three designed lighting states on the camera timeline. Intact daytime views are followed by
# two soft post-rain views and a blue hour series. The states are ordinary editable keys.
def weather():
 day_end=len(CAMS)
 camera('rain','雨后广场 · 仰看教学楼',(-41.774,98.542,3.551),(-35.991,147.284,9.577),21.49,shift=.113,ex=-.236)
 camera('rainporch','雨后 · 从石阶望向科教楼',(-31.142,146.25,8.141),(-41.161,93.181,5.254),22.919,shift=.074,ex=-.097)
 day_wet=len(CAMS)
 camera('nightgate','傍晚 · 迎丰中路正门',(-97.132,-49.968,-2.961),(-95.764,-34.99,-1.559),28.045,shift=.067,ex=1.529)
 camera('nightmain','晚自习 · 主楼和广场',(-45.871,91.382,4.024),(-36.171,145.364,10.281),23.832,shift=.097,ex=1.637)
 camera('nightstudy','晚自习 · 数学教室',claspos(.123,-3.834,1.611),claspos(-.621,2.345,1.328),21.388,ex=.382)
 camera('nightwalk','晚自习 · 廊灯',(-80.918,152.591,8.036),(-67.927,152.913,7.779),26.288,ex=1.167)
 camera('nightpoem','晚自习 · 语文教室',litpos(.163,-3.617,1.628),litpos(-.482,3.139,1.355),21.355,ex=.281)
 camera('nightfield','夜场 · 跑道和看台',(34.617,-37.907,1.892),(-22.552,25.034,6.357),24.217,shift=.079,ex=2.108)
 camera('nocturne','暮色 · 校园鸟瞰',(-318,-448,546),(-17,110,0),43.91,shift=-.0491,ex=2.236).data.shift_x=-.0283
 sc.frame_end=len(CAMS)
 def states(inp,day,wet,night,prop='default_value'):
  for fr,val in [(1,day),(day_end,day),(day_end+1,wet),(day_wet,wet),(day_wet+1,night)]:
   setattr(inp,prop,val);inp.keyframe_insert(data_path=prop,frame=fr)
  setattr(inp,prop,day)
 def wnode(t,x,y,name):
  nd=nodes.new('ShaderNode'+t);nd.location=(x,y);nd.label=name;return nd
 # Soft cloud texture and atmospheric gradient, independent from direct illumination.
 sky.location=(-460,266)
 co=wnode('TexCoord',-1575,-161,'天球坐标')
 sep=wnode('SeparateXYZ',-1357,-64,'方位角');links.new(co.outputs['Normal'],sep.inputs[0])
 alt=wnode('Math',-1142,-54,'仰角');alt.operation='ABSOLUTE';links.new(sep.outputs[2],alt.inputs[0])
 grad=wnode('MapRange',-945,-73,'渐变范围');grad.inputs[2].default_value=.681;links.new(alt.outputs[0],grad.inputs[0])
 tint=wnode('MixRGB',-663,-45,'山际与天顶');links.new(grad.outputs[0],tint.inputs[0])
 states(tint.inputs[1],rgba('CFD8E5'),rgba('C1C8D9'),rgba('92ACD1'))
 states(tint.inputs[2],rgba('91A8BC'),rgba('9CABC2'),rgba('243D68'))
 tex=wnode('TexNoise',-1136,-288,'高空云层');tex.inputs['Scale'].default_value=3.74;tex.inputs['Roughness'].default_value=.626;tex.inputs['Detail'].default_value=5.65;tex.inputs['Distortion'].default_value=.347
 links.new(co.outputs['Normal'],tex.inputs[0])
 cloud=wnode('ValToRGB',-869,-328,'散射云光')
 links.new(tex.outputs[0],cloud.inputs[0])
 for el,v,col in [(0,.246,'52606C'),(1,.673,'FFFCF5')]:
  it=cloud.color_ramp.elements[el];it.position=v;it.color=rgba(col)
 shade=wnode('MixRGB',-436,-53,'层云');shade.blend_type='MULTIPLY';shade.inputs[0].default_value=.696
 links.new(tint.outputs[0],shade.inputs[1]);links.new(cloud.outputs[0],shade.inputs[2])
 combined=wnode('MixRGB',-188,106,'晴 / 雨后 / 暮色')
 links.new(sky.outputs[0],combined.inputs[1]);links.new(shade.outputs[0],combined.inputs[2]);links.new(combined.outputs[0],bg.inputs[0])
 states(combined.inputs[0],0.,1.,1.)
 states(bg.inputs[1],.29,2.154,.229)
 bg.location=(51,155);nodes.get('World Output').location=(335,155)
 states(ld,4.15,.247,.059,'energy')
 states(ld,radians(2.7),radians(14.),radians(9.3),'angle')
 states(ld,rgb('FFF1DC'),rgb('FAF7F1'),rgb('BCD8FF'),'color')
 # Wet-paving topcoat and darkening. The high-frequency surface break-up keeps
 # puddles from reading like a flat mirror. The dry pavement values stay unchanged.
 for key in ['pave','pave2','pave3','pave4','pavered','pavegrey','walk','tarmac','redrock','reddark','granite','steps']:
  m=MAT[key];nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
  def nnew(t,x,y):
   nd=nt.nodes.new('ShaderNode'+t);nd.location=(x,y);return nd
  x0=bs.location.x;y0=bs.location.y
  co0=nnew('NewGeometry',-1370,-1040);co0.label='石面位置'
  tex0=nnew('TexNoise',-1120,-1000);tex0.inputs['Scale'].default_value=.941;tex0.inputs['Detail'].default_value=5.1;tex0.inputs['Roughness'].default_value=.661
  nt.links.new(co0.outputs[0],tex0.inputs['Vector'])
  gloss=nnew('MapRange',-892,-991)
  gloss.inputs[1].default_value=.256;gloss.inputs[2].default_value=.732;gloss.inputs[3].default_value=.043;gloss.inputs[4].default_value=.337
  nt.links.new(tex0.outputs[0],gloss.inputs[0])
  road=key in ['tarmac','walk','granite','steps']
  for prop,dst in [('Coat Roughness',gloss.outputs[0]),('Roughness',gloss.outputs[0]),('Base Color',tex0.outputs[0])]:
   k=bs.inputs[prop];old=k.links[0].from_socket if k.is_linked else None
   if prop=='Base Color':
    nc=nnew('MixRGB',-128,-678);nc.blend_type='MULTIPLY';nc.inputs[2].default_value=(.411,.426,.451,1.)
    if old:nt.links.new(old,nc.inputs[1])
    else:nc.inputs[1].default_value=k.default_value[:]
    states(nc.inputs[0],0.,.783 if not road else .589,.647)
    nt.links.new(nc.outputs[0],k)
   else:
    mx=nnew('Mix',-496 if prop=='Roughness' else -222,-1133)
    mx.data_type='FLOAT';mx.label='干燥与湿润'
    if old:nt.links.new(old,mx.inputs[2])
    else:mx.inputs[2].default_value=k.default_value
    nt.links.new(dst,mx.inputs[3])
    states(mx.inputs[0],0.,.897 if not road else .699,.687)
    nt.links.new(mx.outputs[0],k)
  k=bs.inputs['Coat Weight']
  states(k,k.default_value,.914 if not road else .592,.704 if not road else .45)
 # Cold and warm light pools for the blue-hour views.
 for key,c,e in [('sign','FFD370',.494),('textgold','FFD58A',.216),('lamp','FFF1D8',4.19),('tube','FFF8E8',5.52),('led','FF5723',3.249),('led2','FF8C44',2.967),('steeltop','FFDAB3',.098),
  ('win1','FFDAAC',.043),('win2','B9DBF1',.056),('win3','FFC682',.175),('win4','A9CAD9',.027),('wine','FFD78E',.184),('sea','3880AC',.158),('seab','5396AC',.257),('sead','397095',.116),('seas','296694',.073)]:
  if key not in MAT:continue
  node=MAT[key].node_tree.nodes.get('Principled BSDF')
  k=node.inputs['Emission Strength'];k2=node.inputs['Emission Color']
  dayc=k2.default_value[:]
  states(k,k.default_value,k.default_value,e)
  states(k2,dayc,dayc,rgba(c))
  if hasattr(MAT[key].cycles,'emission_sampling'):MAT[key].cycles.emission_sampling='NONE'
 zone(M+'/暮色 · 门灯与泛光')
 active=[]
 def wash(name,pos,aim,power,w0,h0,cl='FFE0A5',spread=116):
  obj=area_light(name,pos,aim,power,w0,h0,cl,here)
  obj.data.spread=radians(spread);active.append(obj)
  return obj
 for s in [-1,1]:
  x=AX+s*5.38
  wash('双塔 · 金字洗墙',(x,143.241,11.681),(x,147.15,22.516),111.,2.944,.787,'FFE3A5',82).visible_glossy=False
  wash('侧墙 · 地灯',(AX+10.71*s,141.729,2.816),(AX+11.31*s,146.978,6.8),89.,1.18,.233,'F5D7A3',74)
  x=AX+13.56*s
  wash('广场 · 格构灯柱',(x,135.537,14.41),(x,128.776,2.32),1162.,1.332,1.242,'FFE4BF',137)
  wash('楼前绿化 · 庭院光',(AX+s*17.41,139.14,2.946),(AX+s*18.067,137.068,8.024),118.,.572,.183,'FCE7B1',79)
  wash('门廊 · 格栅灯',(AX+s*3.013,145.97,10.646),(AX+s*3.256,144.315,5.891),163.,3.416,.338,'FFF0D3')
  wash('阶梯 · 侧光',(AX+s*7.01,143.65,6.942),(AX+s*4.119,139.336,3.968),76.,1.851,.274,'FFCA87',94)
  for f in range(2,7):
   for j in range(1,5):
    x=AX+bay(j*s);z=fz(f)
    if (j+f+(2 if s>0 else 0))%5!=0:
     wash('外廊 · 灯下',(x,152.85,z+3.238),(x,152.835,z+.096),37.8,1.362,.203,'FFF5E1',156)
    if (s,j,f) not in [(-1,2,2),(-1,3,2),(-1,4,2)] and (2*j+f+(1 if s>0 else 0))%4!=0:
     wash('教室 · 晚自习',(x,158.857,z+3.104),(x,158.74,z+1.128),136.,3.478,2.981,'FFEDCC' if j%2 else 'F0FBFF',145)
 for x in [AX+bay(-4)+2.76,AX+bay(-3)+2.856,AX-CORE]:
  wash('二层 · 南廊顶部',(x,152.86,AZ+3.132),(x,153.416,AZ+.41),32.1,1.32,.216,'FFF2DD',158)
 wash('主楼 · 显示屏溢光',(AX,145.223,9.687),(AX,141.211,5.742),16.,6.12,.357,'FF5A37')
 wash('科教楼 · 外墙泛光',(-41.28,98.221,3.008),(-42.1,88.171,11.61),932.,10.79,1.362,'D5F3FF',63)
 wash('广场 · 东侧林带',(3.467,113.054,9.486),(-4.827,112.237,2.149),649.,1.493,.66,'FFE2A7')
 with frame(IX,IY,GZ+.025,IR):
  for x in [-1.706,.848]:
   wash('校门 · 吸顶灯',(x,.584,3.702),(x,.315,.034),42.36,.421,.493,'FFE8AE',153)
  wash('门卫 · 窗内灯',(5.598,.591,2.011),(5.599,-1.316,.461),9.76,1.12,.513,'FFF5B4',142)
  wash('校门 · 暖色门牌',(-5.947,-3.982,4.067),(-4.124,-.339,2.428),46.8,1.781,.834,'FFEBBD',76).visible_glossy=False
  wash('校门 · 电子屏',(.188,-.197,4.752),(.339,-2.613,3.649),13.1,6.68,.404,'FF4726',163)
  wash('路灯 · 迎丰中路',(-4.432,-7.644,6.712),(.133,-1.914,.361),236.,1.843,1.217,'FFDEAB',138).visible_glossy=False
  wash('街边店铺',(10.182,-3.41,4.447),(5.328,.0,2.198),127.,1.515,1.169,'E0F2FF',125)
  for y in [7.25,20.981,35.91,55.691]:
   zz=grade(y+IY)-GZ
   wash('入校道 · 路灯',(2.358,y,zz+5.43),(-.08,y-1.308,zz+.096),137.,.94,.428,'FFEDBF',141)
 for x,y in [(-79.9,42.694),(-79.575,-38.99),(80.538,-39.915),(83.878,35.491)]:
  a=1 if x>0 else -1;b=1 if y>0 else -1
  wash('运动场 · 四角投光',(x-a*.657,y-b*.582,15.873),(a*28,b*7.87,.329),4120.,3.143,2.317,'E9F3FF',107).visible_glossy=False
 for x in [-39.,-12.,15.,43.,68.]:
  wash('风雨跑道 · 廊下',(x,50.586,2.363),(x,48.72,.104),173.,5.231,.643,'FFEBC6',147)
 for x,y,z,a in [(134.121,-10.891,7.291,.0),(-120.223,245.688,7.386,.0)]:
  wash('校园 · 檐下',(x,y,z),(x,y-4.,z-4.),371.,6.515,1.019,'FFDA99',142)
 # Pools of warmer light follow the manually positioned street lamps
 for x in seq(-143.81,142.14,12):
  if abs(x+96.6)>11:
   y=bend(x)
   wash('迎丰中路 · 街灯',(x,y-7.466,GZ+6.793),(x,y-11.751,GZ+.188),243.31,1.129,.873,'FFD195',133)
 for xx in [-80.296,-68.112,-46.576,-22.593,-3.182,10.936]:
  wash('后庭 · 步道灯',(xx+1.34,167.226,PZ+5.826),(xx,169.016,HZ-.111),137.,.551,.320,'FFDCAD',156)
 for i in [0,1,2,4,5,6]:
  x=-86.392+i*17.36
  wash('生活区 · 路灯',(x+1.326,195.46,HZ+5.563),(x,195.462,HZ+.073),164.,.847,.443,'FFE1B1',153)
 for y in [185.635,204.673,216.614,233.192]:
  wash('小路 · 宿舍区',(-90.122,y,HZ+5.26),(-92.37,y,HZ+.016),133.,.621,.486,'FFDBA9',137)
 for x,y in [(-35.336,246.465),(-41.6,260.662),(-38.143,276.763),(-50.184,293.338),(-65.123,300.736),(-85.981,305.723),(-106.442,312.238),(-122.153,309.994),(-150.981,312.161),(-162.803,322.51)]:
  z=shill(x,y)
  wash('小路 · 后山',(x+1.31,y,z+4.914),(x,y,z+.104),103.,.492,.296,'FFDEBE',144)
 for y in [-22.536,22.399]:
  for x in [-28.645,1.126,37.713]:
   wash('东院 · 球场边灯',east_at(x,y+(1.31 if y>0 else -1.31),8.602),east_at(x,y*.604,.088),504.,.849,.813,'FFF2DA',122)
 for o in active:
  for frame0,state in [(1,True),(day_wet,True),(day_wet+1,False)]:
   o.hide_render=state;o.keyframe_insert(data_path='hide_render',frame=frame0)
  o.hide_render=True;o.hide_set(True)
 sc.frame_set(1);sc.camera=CAMS['campus']
if '--dayonly' not in ARGS:weather()
