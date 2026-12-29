# SPDX-License-Identifier: GPL-3.0-or-later
"""The documented venue is the library's lecture hall. Site within the
library, number of seats, access, and dimensions are an illustrative fit."""
HUB='D/D6   学术报告厅 · 北座示意'
HX=43.462;HY=105.032;HZ=4.781
halfroom=6.588;YBACK=-8.85;YFRONT=8.83;stagew=5.061
ROWONE=1.492;ROWPITCH=.994;RISE=.129;LAST=8*RISE
LEAF=1.996;rearpos=1.926
def auditorium():return frame(HX,HY,HZ,-90)
def locH(x,y,z):return (HX+y,HY-x,HZ+z)
def station(k,caption,at,target,lens,ev=.05,shift=.0):
 return shot_at(k,caption,locH(*at),locH(*target),lens,ev-.753,shift)
def sitegroup(s):zone(HUB+'/'+s)
def local_materials():
 global PAL
 PAL={};definitions(SRC/'materials.py')
 for k,title,base,end,rough,coat,scale in [
  ('frRose','报告厅 · 红褐木饰面','381819','59251F',.431,.061,4.7),
  ('frOak','报告厅 · 桃花芯木','301614','4D221D',.319,.23,7.9),
  ('frOil','报告厅 · 上漆扶手','502214','702F22',.263,.34,2.785),
  ('frPorch','报告厅 · 花岗岩台口','242A24','575F52',.292,.14,36.348),
  ('frBase','报告厅 · 石材立面','948F82','CBC5B1',.456,.07,46.781),
  ('frPeach','报告厅 · 釉面珊瑚红','994F3D','C87C6A',.232,.43,9.44),
  ('frPink','报告厅 · 红色水磨石','B38676','D8B0A3',.535,.075,92.3),
  ('frCarpet','报告厅 · 座席地毯','874539','A15241',.884,.0,219.),
  ('frAzure','报告厅 · 湖蓝帷幔','5996A6','6EA4B3',.781,.0,23.56),
  ('frBk','报告厅 · 布面靠背','E0E5E5','F8F8F4',.869,.0,94.35),
  ('frSide','报告厅 · 护面织物','97898B','BBABAB',.865,.0,136.43),
  ('frSeat','报告厅 · 软座','C5C9D0','E0DFDC',.801,.0,115.1),
  ('frPanel','报告厅 · 织物吸音板','BAA88F','CFBCA6',.834,.0,113.59),
  ('frToffee','报告厅 · 镶嵌榉木','C98E4D','D5A767',.457,.081,10.5),
  ('frPorcelain','报告厅 · 白瓷釉','E9F0F8','FFFEF2',.189,.368,13.86),
  ('frInk','报告厅 · 釉下青花','132765','355693',.201,.251,57.5),
  ('frFlag','报告厅 · 横幅红','AF1A1C','C3231C',.713,.0,11.45)]:
  material(k,title,base,rough,noise=(scale,end),coat=coat,bump=(max(65,scale),.00054,.25))
 for k,title,col,strength in [
  ('frOff','报告厅 · 灯罩','FAF4E9',.44),('frLamp','报告厅 · 筒灯','FFF9ED',6.5),
  ('frWarm','报告厅 · 灯带','FFE9BC',2.14),('frGraph','报告厅 · 投影设色','FEF7EB',1.043),('frPinklit','报告厅 · 暖白课件','FFBBCD',1.573),
  ('frSlate','报告厅 · 深红印色','370921',.113),('frSea','报告厅 · 布景深蓝','153D54',.583),
  ('frWhite','报告厅 · 屏幕白字','FFF7EE',1.034),('frGold','报告厅 · 屏幕金线','F4C77D',.855),
  ('frLionD','题页 · 墨棕','450D09',.30),('frLionS','题页 · 金棕','933915',.58),
  ('frLionM','题页 · 赭黄','D67822',.71),('frLionH','题页 · 金黄','FDA743',.94),
  ('frRed','报告厅 · 屏幕绯红','D2042A',1.02)]:
  is_screen=k.startswith('frLion') or k in ['frGraph','frPinklit','frSlate','frSea','frGold','frRed']
  material(k,title,col,.569,emit=strength,spec=.047 if is_screen else .347)
  if is_screen:
   p=MAT[k].node_tree.nodes.get('Principled BSDF')
   p.inputs['Base Color'].default_value=tuple(t*.19 for t in rgb(col))+(1.,)

local_materials()
sitegroup('00  学术报告厅操作')
controller=mk_controller('00   学术报告厅操作台  |  北座示意',locH(3.789,5.676,1.725))
knobs={}
knob('demo','00  机位演示',1,0,1,'设为 0 时，屏幕和折椅均可按手动数值调整。',0)
knob('screen','01  屏幕画面',1,0,2,'0 熄屏，1 讲题比赛题页，2 城区地形剖面。',0)
knob('chairs','02  翻起座面',0,0,100,'在 0 至 100 之间调节固定席的翻折比例。')
knob('dimmer','03  观众席灯光',100,5,140,'调节观众席下照及回光。')
knob('stage','04  舞台灯光',100,5,140,'调节讲台、舞台和两侧照明。')
knob('board','05  移动黑板',1,0,1,'0 收起活动黑板，1 摆在台左。',0)
# Lamps have a predictable separate handle for presentation, no script on playback.
def frlight(name,at,to,energy,w,h,col='FFF8EA',which='dimmer'):
 # Lower the luminance on the seating rake and divert harsh front fill
 # away from the diffuse screen. The glass entrance keeps independent levels.
 energy*={'台口下照':.336,'木饰面洗光':.387,'观众席顶灯':.514,'漫反射':.316,'台口补光':.226,'顶棚回光':.382,'讲台屏幕辉光':.492,'高侧窗':.732}.get(name,1.)
 o=area_light('报告厅 · '+name,at,to,energy,w,h,col,'M/图书馆 · 学术报告厅')
 o.data['参考功率']=energy
 if name=='讲台屏幕辉光':
  o.data['随屏幕']=True
  native(o.data,'energy',f'{energy/100:.10f}*x*(1.0 if v>0.5 or (p>0.5 and frame==114) else 0.)',x=which,v='screen',p='demo')
 else:native(o.data,'energy',f'{energy/100:.10f}*x',x=which)
 return o
def lip(x):return 3.704+.619*(x/stagew)**2
def riser(y):
 return min(8,max(0,floor((ROWONE-y)/ROWPITCH+.5)))*RISE
run(EXT/'shell.py')
run(EXT/'entrance.py')
run(EXT/'theatre.py')
run(EXT/'seats.py')
run(EXT/'rostrum.py')
zone('18   楼上 · 教室、回廊与报告厅机位')
station('forum','图书馆学术报告厅 · 讲题比赛示意',(-.041,-3.893,2.244),(.011,6.627,1.996),21.887,.148,.004)
station('stage','报告厅 · 木饰面舞台与弧形台缘',(-.054,-1.691,1.937),(.0,7.64,2.711),21.072,.123,.035)
station('chairs','报告厅 · 从台下望向蓝窗帘',(4.818,2.884,1.697),(-3.319,.826,1.693),19.293,.175,.054)
station('reversehall','报告厅 · 从讲台看观众席',(2.476,5.406,2.231),(-.249,-4.016,1.984),18.311,.22,.001)
station('judges','报告厅 · 前排书写台',(3.119,1.379,1.509),(-.642,2.201,.839),23.775,.133,.033)
station('frclass','报告厅 · 地理课件与移动黑板',(-.196,1.116,1.598),(-.99,7.185,2.586),20.04,.155,.024)
station('porcelain','报告厅 · 青花与木作',(2.692,5.702,1.763),(4.173,7.902,1.612),23.951,.191,.005)
station('folded','报告厅 · 侧廊与翻折座面',(-3.543,-3.301,2.146),(-1.973,-5.512,1.167),29.556,.263,.011)
shot_at('lobbylib','图书馆 · 新门厅与报告厅入口',(31.284,94.716,6.41),(34.514,97.872,6.064),15.989,-.245,.062)
shot_at('foyerlib','图书馆 · 从短梯上端进入观众席',(32.813,103.161,7.332),(40.017,102.892,6.965),16.98,-.517,.114)
assert len(CAMS)==118
