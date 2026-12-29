# SPDX-License-Identifier: GPL-3.0-or-later
# Named static viewpoints on the timeline. Each frame has a separate camera.
zone(L+'/日照')
w=bpy.data.worlds.new('初秋晴日 · 散射天光')
sc.world=w;w.use_nodes=True
nodes=w.node_tree.nodes;links=w.node_tree.links
bg=nodes.get('Background')
sky=nodes.new('ShaderNodeTexSky');sky.location=(-440,80);sky.sky_type='NISHITA';sky.sun_disc=False
sky.sun_elevation=radians(38);sky.sun_rotation=radians(218);sky.air_density=1.12;sky.dust_density=1.08;sky.ozone_density=1.0
links.new(sky.outputs['Color'],bg.inputs[0]);bg.inputs[1].default_value=.29
ld=bpy.data.lights.new('午后斜照','SUN');ld.energy=4.15;ld.angle=radians(2.7);ld.color=rgb('FFF1DC')
sun=link(unlinked(ld,'向阳 · 午后'));sun.location=(-85,-130,142)
sun.rotation_euler=Vector((.61,.81,-.99)).to_track_quat('-Z','Y').to_euler()
CAMS={}
def camera(key,cn,pos,aim,lens=36,ortho=None,shift=0,ex=0,col=None):
 name='%02d  %s'%(len(CAMS)+1,cn)
 d=bpy.data.cameras.new(name);d.lens=lens;d.sensor_width=36;d.passepartout_alpha=1;d.display_size=.95
 d.clip_end=3000;d.clip_start=.038 if pos[2]<55 else 1
 if ortho:d.type='ORTHO';d.ortho_scale=ortho
 d.shift_y=shift
 o=link(unlinked(d,name),col or L+'/视角 · 在时间轴逐帧切换')
 o.location=pos;o.rotation_euler=(Vector(aim)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 CAMS[key]=o;o['view_id']=key;o['exposure']=float(ex)
 fr=len(CAMS)
 sc.timeline_markers.new(name,frame=fr).camera=o
 sc.view_settings.exposure=ex;sc.view_settings.keyframe_insert('exposure',frame=fr)
 return o
camera('campus','全校鸟瞰',(-318,-448,546),(-17,110,0),43.91,shift=-.0491,ex=-.12).data.shift_x=-.0283
camera('main','主教学楼 · 公笃诚勇',(-41.61,91.144,4.129),(-35.93,147.83,8.879),24.62,shift=.108,ex=-.203)
camera('gate','迎丰中路 · 正门',(-96.88,-49.24,-2.38),(-95.35,-34.75,-1.133),29.67,shift=.069)
camera('field','运动场与科教楼',(52,-81,51),(-12,44,6),30)
camera('court','教学区 · 半月池',(-100,58,57),(-30,128,8),29)
camera('east','东院 · 高三部',(167,-9,107),(155,105,6),29.14)
camera('north','总平面 · 北向上',(-35.13,134.76,800),(-35.13,134.76,0.),ortho=798).rotation_euler.z=radians(-11.3)
camera('inside','教室 · 课间',(-82.21,159.82,8.15),(-73.79,158.47,7.675),20.1,ex=.12)
camera('corr','南向外廊',(-82,152.86,8),(-63,152.86,7.96),25,ex=.27)
camera('stair','西梯 · 二层至三层',(-63.211,152.51,7.937),(-62.797,159.363,8.324),20.41,shift=.008,ex=.54)
camera('hall','主楼中央门厅',(-36.74,150.526,7.891),(-35.253,157.78,7.867),21.6,ex=.43)
camera('board','讲台回望',(-74.368,156.38,8.21),(-80.99,159.539,7.7),21.2,ex=.24)
camera('landing','转角平台 · 上行',(-63.58,157.38,8.794),(-62.513,162.72,9.97),18,ex=.65)
camera('gym','体育馆 · 场内',gympt(-16.491,-10.677,2.216),gympt(.781,4.889,3.528),21.721,ex=.62)
camera('library','图书馆 · 阅览',(*lpoint(94.75,23.62)[:2],LFL+1.758),(*lpoint(126,24.612)[:2],LFL+1.525),22.7,ex=.58)
camera('cafe','食堂 · 用餐区',cafept(-13.835,-8.294,1.674),cafept(-5.387,1.219,1.495),23.883,ex=.307)
camera('science','科教楼 · 观测圆顶',(-91.2,27.9,39.52),(-42.042,73.36,12.06),29)
camera('sciencegate','科教楼 · 临广场立面',(-38.,129.7,5.3),(-44.16,84.85,11.33),26,shift=.081)
camera('lab','科教楼 · 物理实验室',(-30.357,70.254,8.987),(-42.14,67.16,8.787),21.893,ex=.25)
camera('libgate','图书馆 · 阶梯入口',(10.982,95.294,4.092),(32.44,94.532,7.006),21.04,shift=.049)
camera('libview','图书馆 · 弧形翼楼',(4.613,35.52,54.62),(55.031,90.091,6.079),34)
camera('pitch','八道田径场 · 西南角',(-128.2,-133.7,116.5),(-4.4,8.87,3.1),31.7)
camera('stadium','跑道与主席台',(-43.92,-29.5,2.54),(1.108,52.86,5.81),30,shift=.058)
camera('basket','体育馆 · 场边',gympt(2.88,-10.821,1.677),gympt(.702,12.216,3.784),19.3,ex=.67)
camera('gymroof','体育馆 · 波浪屋面',(60.913,-41.443,31.447),gympt(0,0,4.73),35)
camera('oath','高三部 · 誓师广场',east_at(-52.26,6.292,7.928),east_at(35.81,1.041,4.431),23.124,shift=.033)
camera('red','红楼 · 东院全景',(40.85,-12.121,112.391),(145.429,110.307,7.415),31.107)
camera('lane','校门内 · 入校大道',(-96.521,-30.662,-2.416),(-94.011,24.334,1.613),27.951,shift=.06)
def claspos(x,y,z):return(AX+bay(-4)+y,158.73-x,AZ+z)
defocus=camera('study','靠窗的课桌 · 课堂笔记',claspos(-2.435,-2.014,1.426),claspos(-2.704,-1.374,.849),43.98,ex=.192)
defocus.data.dof.use_dof=True;defocus.data.dof.aperture_fstop=6.881
defocus.data.dof.focus_distance=math.dist(defocus.location,claspos(-2.688,-1.38,.806))
camera('rear','后庭 · 林荫道与教学楼北面',(13.771,199.142,39.785),(-48.034,165.221,9.334),27.838)
camera('hillside','西北生活区与后山',(-227.833,177.085,109.315),(-74.729,230.825,10.296),28.637)
camera('westrd','西路 · 旧楼和中心广场',(-143.977,56.65,55.899),(-68.247,138.938,5.631),31.297)
camera('hillcourt','后山运动场',(-263.985,321.613,104.266),(-207.214,353.552,12.903),30.847)
camera('stone','主楼后庭 · 博雅园',(-70.127,176.047,5.174),(-67.717,185.311,5.176),29.248,shift=.043,ex=1.136)
camera('rail','校园北界 · 沪昆铁路',(-68.635,345.562,26.443),(-162.79,356.207,13.92),37.118)
camera('book','从宿舍上空望向操场',(-165.216,297.385,168.347),(-6.622,83.184,5.578),30.41)
camera('meals','食堂 · 打饭窗口',cafept(-5.713,-.917,1.68),cafept(-1.732,2.698,1.769),22.722,ex=.254)
camera('cafefront','食堂 · 弧形门廊',cafept(-9.346,-15.716,1.341),cafept(-6.929,-9.592,1.832),21.81,shift=.069,ex=.346)
def litpos(x,y,z):return(AX+bay(-3)+y,158.73-x,AZ+z)
camera('literature','木色课桌 · 语文课堂',litpos(2.067,-3.729,1.643),litpos(-.87,3.436,1.216),20.98,ex=.17)
camera('poem','讲台 · 山居秋暝',litpos(-2.719,.619,1.743),litpos(-.383,4.004,1.843),23.455,ex=.11)
camera('door','204 · 门外望向讲台',(-81.925,153.26,7.989),(-79.88,157.86,7.765),21.634,ex=.154)
camera('porch','外廊 · 课间自习',(-72.253,152.494,7.883),(-69.242,153.909,7.59),27.621,ex=.27)
camera('return','西梯 · 平台回望',(-62.302,162.103,9.881),(-62.822,155.728,9.561),18.518,ex=.647)
camera('steps','中心广场 · 主楼石阶',(-45.511,118.491,4.02),(-35.424,149.221,10.218),18.081,shift=.104,ex=.02)
camera('corner','204 · 前门和走廊',claspos(-2.681,.833,1.689),claspos(3.874,3.622,1.547),24.987,ex=.17)
camera('view','从外廊望向中心广场',(-76.693,152.496,8.169),(-51.487,115.481,5.193),25.387,shift=.091,ex=.106)
camera('english','多媒体教室 · 英语演讲课',media_at(2.516,-3.858,1.626),media_at(-.92,3.711,1.306),21.431,ex=.183)
camera('englishboard','英语课 · 交互屏与推拉绿板',media_at(-2.838,.514,1.418),media_at(.22,3.886,1.812),26.487,ex=.063)
camera('englishback','英语教室 · 课后板报',media_at(-2.612,3.451,1.858),media_at(.586,-2.777,1.457),19.77,ex=.218)
camera('auditorium','科教楼 · 五楼会议室',aud_at(.086,-4.789,1.943),aud_at(-.28,7.831,1.629),28.313,ex=.277)
camera('audreverse','五楼会议室 · 从主席台回望',aud_at(-3.349,5.822,1.873),aud_at(.648,-3.014,1.518),22.372,ex=.281)
camera('conference','科教楼 · 二楼会议室',conf_at(3.213,-4.863,1.714),conf_at(-.735,3.217,1.447),21.048,ex=.277)
camera('talk','五楼会议室 · 讲台与幕布',aud_at(3.693,2.816,1.491),aud_at(-.945,7.488,1.599),23.619,ex=.186)
camera('dorm','宿舍样间 · 双层床与南窗',dorm_at(.123,3.902,1.529),dorm_at(-.023,-1.898,1.278),18.956,ex=.329)
camera('locker','宿舍样间 · 衣柜与鞋架',dorm_at(-.303,-2.543,1.429),dorm_at(.271,2.735,1.238),17.212,ex=.451)
camera('bunk','宿舍样间 · 床品与书架',dorm_at(-.524,2.241,1.349),dorm_at(1.219,-.142,1.086),23.274,ex=.503)
sc.frame_start=1;sc.frame_end=len(CAMS)
sc.camera=CAMS['campus'];sc.frame_set(1)
