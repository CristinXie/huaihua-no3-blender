# SPDX-License-Identifier: GPL-3.0-or-later
"""Matched viewpoints. Each marker in scenes 07 and 08 uses the same physical campus."""
# source pixel focal length is quoted for a 1368x1824 image (or 1824x1368)
# units in metres, +x=campus-east
STUDIES=[
 ('蓝跑道 · 知味堂',east_at(-26.62,-19.054,1.631),east_at(55.32,1.17,1.76),1285.,0.,0.,0.),
 ('定慧 · 高考誓词',east_at(-11.309,-20.075,1.724),east_at(14.235,-35.816,6.343),1204.5,-.0201,-2.08,0.),
 ('东院 · 从球架望西楼',east_at(13.88,-18.16,1.789),east_at(-12.68,-4.08,2.391),1137.,.0188,-.94,0.),
 ('东院 · 从直道望西楼',east_at(13.552,-17.21,1.707),east_at(-13.51,-3.52,2.451),752.,.0213,-.813,0.),
 ('高三部入口 · 倒计时', (97.275,78.074,SZ+1.574),(101.074,79.326,SZ+1.736),1916.6,-.02511,-1.072,0.),
 ('广场 · 科教楼与天文台',(-70.796,146.816,22.178),(-62.367,118.025,12.624),713.04,-.05459,-2.51,0.),
 ('上坡左侧 · 桐林书屋',(-96.852,63.125,1.90266),(-122.608,47.742,3.592),804.77,-.05715,-1.375,0.)
]
EXTRAS=[
 ('桐林书屋 · 借阅区',(-114.113,54.32,2.258),(-107.214,50.887,1.928),1034.,0.,0.,0.),
 ('知味堂 · 双塔与题字',east_at(19.275,-2.215,1.666),east_at(56.374,.821,9.28),1284.,.078,0.,0.),
 ('东院 · 四面红楼',east_at(-35.56,-68.687,74.123),east_at(2.12,-.489,4.185),1197.,.017,0.,0.),
 ('从坡顶左转看书屋',(-92.796,75.486,4.336),(-112.596,56.227,5.568),994.,.064,0.,0.),
 ('高三部 · 从入口向内看', (92.677,80.951,SZ+1.643), (106.016,80.978,SZ+1.752),1644.,.021,0.,0.),
 ('科教楼 · 广场方向正立面', (-36.558,130.546,13.981),(-41.323,81.221,14.141),1034.,.019,0.,0.),
 ('桐林书屋 · 窗边与借阅处',(-106.544,53.923,2.331),(-114.311,51.694,2.028),1073.,0.,0.,0.),
 ('定慧 · 山墙题刻',east_at(-14.444,-31.537,7.446),east_at(5.759,-33.403,7.917),1639.,.008,0.,0.)]
def setsky():
 m=db.worlds.new('实景光照 · 薄云与漫射天光');m.use_nodes=True;m.color=rgb('C9DBEA')
 n=m.node_tree;link=n.links.new
 bg=n.nodes.get('Background');dst=n.nodes.get('World Output')
 bg.location=(398,136);dst.location=(649,136)
 v=mk(n,'TexCoord',-1451,65,'天球方向')
 z=mk(n,'SeparateXYZ',-1255,-139,'天顶');link(v.outputs['Normal'],z.inputs[0])
 h=mk(n,'Math',-1059,-187,'仰角');h.operation='ABSOLUTE';link(z.outputs[2],h.inputs[0])
 g=mk(n,'MapRange',-874,5,'地平线过渡');g.inputs[1].default_value=.04;g.inputs[2].default_value=.644;link(h.outputs[0],g.inputs[0])
 cr=mk(n,'MixRGB',-559,-29,'云层底色');cr.inputs[1].default_value=rgba('CAD7E9');cr.inputs[2].default_value=rgba('819CC5');link(g.outputs[0],cr.inputs[0])
 vec=mk(n,'VectorMath',-1137,450,'层云高度');vec.operation='MULTIPLY';vec.inputs[1].default_value=1.1,1.1,2.161;link(v.outputs['Normal'],vec.inputs[0])
 ns=mk(n,'TexNoise',-928,473,'云团');ns.inputs['Scale'].default_value=3.842;ns.inputs['Detail'].default_value=6.74;ns.inputs['Roughness'].default_value=.62;ns.inputs['Distortion'].default_value=.162;link(vec.outputs[0],ns.inputs[0])
 color=mk(n,'ValToRGB',-665,498,'高光密度');link(ns.outputs['Fac'],color.inputs[0])
 rr=color.color_ramp;rr.interpolation='EASE';rr.elements[0].position=.292;rr.elements[0].color=rgba('5E6A7B');rr.elements[1].position=.658;rr.elements[1].color=rgba('F8F7F4')
 rr.elements.new(.413).color=rgba('8F99A9')
 rr.elements.new(.57).color=rgba('D0D7E0')
 clouds=mk(n,'MixRGB',-178,208,'云层');clouds.blend_type='MIX';clouds.inputs[0].default_value=.728;link(cr.outputs[0],clouds.inputs[1]);link(color.outputs[0],clouds.inputs[2]);link(clouds.outputs[0],bg.inputs[0])
 bg.inputs['Strength'].default_value=1.678
 m.cycles.sampling_method='MANUAL';m.cycles.sample_map_resolution=256
 return m
def lens_cam(c,title,view,wide,i):
 caption,eye,target,fpx,shift,roll,side=view
 a=db.cameras.new(title)
 a.sensor_fit='HORIZONTAL'
 a.lens=36*fpx/(1824. if i in (3,4) or i>=8 else 1368.)
 factor=1
 if i in (3,4) and not wide:factor=1.06
 elif i not in (3,4) and i<=7 and wide:factor=.616
 a.lens*=factor;a.shift_y=shift*factor;a.shift_x=side*factor
 a.clip_start=.081;a.clip_end=2640.;a.passepartout_alpha=1.;a.display_size=.625
 o=db.objects.new(title,a);c.objects.link(o);o.location=eye
 o.rotation_mode='QUATERNION'
 o.rotation_quaternion=(Vector(target)-Vector(eye)).to_track_quat('-Z','Y')@Quaternion((0,0,1),radians(roll))
 o['实景照片编号']=i;o['对应原比例']=(i in (3,4))==wide
 return o
def photo_scenes():
 env=db.collections.new('实景校对  |  漫射天光与远景')
 env.color_tag='COLOR_05'
 # backdrop uses the original shared geometry, without the presentation hide tracks
 if N in COLS:
  for q in list(COLS[N].all_objects):
   if q.type=='MESH':
    f=q.copy();f.animation_data_clear();f.hide_render=False;f.hide_viewport=False;f.hide_select=True
    env.objects.link(f)
 sunlight=db.lights.new('云隙 · 柔光','SUN');su=db.objects.new('云隙 · 柔光',sunlight);env.objects.link(su)
 sunlight.energy=1.487;sunlight.color=rgb('FFF8F0');sunlight.angle=radians(19.46)
 su.location=(-78,47,129);su.rotation_euler=Vector((.419,-.135,-.731)).to_track_quat('-Z','Y').to_euler()
 COLS[env.name]=env
 zone(env.name)
 if (U/'backdrop.py').exists():rev('backdrop')
 area_light('入口墙 · 过街反光',(101.6,82.112,SZ+5.62),(105.861,80.951,SZ+1.812),434.,5.652,6.455,'F3F8FF',env.name)
 western=area_light('西楼廊下 · 场地反照',(114.327,108.896,SZ+10.617),(96.625,106.743,SZ+5.368),670.,45.284,13.095,'FAFCFF',env.name)
 northern=area_light('北翼廊下 · 场地反照',(117.384,119.113,SZ+7.019),(114.394,131.837,SZ+7.188),544.,26.818,11.713,'FAFCFF',env.name)
 skyshop=area_light('书屋 · 庭院漫射光',(-109.949,68.317,12.118),(-109.591,55.954,1.153),2488.,9.671,10.692,'F5FAFF',env.name)
 lightroad=area_light('书屋 · 路面反照',(-92.616,61.271,7.316),(-103.417,56.652,3.931),922.,8.672,6.804,'FFF9F1',env.name)
 shopeave=area_light('书屋 · 檐下散射',(-101.511,61.541,4.328),(-105.821,57.147,6.458),256.,5.271,3.187,'FCF8EA',env.name)
 for ob in (western,northern,skyshop,lightroad,shopeave):
  ob.visible_glossy=False
  ob.data.specular_factor=0.
 sky=setsky()
 seen=[]
 for wide in [False,True]:
  head='08' if wide else '07'
  name=head+'  实景对照 · '+('横幅'if wide else '竖幅')
  s=db.scenes.new(name)
  s.world=sky;s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS'
  for col in list(sc.collection.children):
   code=col.name[:2]
   if not code.isnumeric() or int(code)>11:continue
   if not production and '--east-only'in ARGS and code not in ('00','07','10','11'):continue
   s.collection.children.link(col)
  s.collection.children.link(env)
  c=db.collections.new(head+'   实景机位  |  与照片顺序一致');s.collection.children.link(c);c.color_tag='COLOR_03'
  for i,record in enumerate(STUDIES+(EXTRAS if wide else []),1):
   title=head+' · %02d  '%i+record[0]
   o=lens_cam(c,title,record,wide,i)
   m=s.timeline_markers.new(title,frame=i);m.camera=o
   if i==1:s.camera=o
  s.frame_start=1;s.frame_end=len(STUDIES)+(len(EXTRAS)if wide else 0)
  s['实景对照']='照片与帧号一致。竖幅为第 1、2、5、6、7 张原比例，横幅为第 3、4 张原比例。'
  rd=s.render;rd.engine='CYCLES';rd.use_persistent_data=False
  rd.resolution_x,rd.resolution_y=(1824,1368) if wide else (1368,1824)
  rd.resolution_percentage=100;rd.film_transparent=False
  rd.image_settings.file_format='PNG';rd.image_settings.color_mode='RGB';rd.image_settings.color_depth='8'
  rd.filepath='//renders/HH3_'+head+'_';rd.fps=24
  cy=s.cycles;cy.samples=36;cy.max_bounces=5;cy.diffuse_bounces=3;cy.transmission_bounces=3;cy.transparent_max_bounces=10
  cy.glossy_bounces=3;cy.sample_clamp_indirect=4.713;cy.use_light_tree=True
  cy.use_denoising=True;cy.denoising_input_passes='RGB_ALBEDO_NORMAL';cy.use_adaptive_sampling=True;cy.adaptive_threshold=.039
  cy.preview_samples=12;cy.use_preview_denoising=True;cy.use_auto_tile=False
  s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=.158
  s.frame_set(4 if wide else 1)
  seen.append(s)
 return seen
stills=photo_scenes()
