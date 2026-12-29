# SPDX-License-Identifier: GPL-3.0-or-later
if trial:s=C.scene
else:s=D.scenes.get('08  实景对照 · 横幅')
assert s
def point(x,y,z):return Vector(location)+Matrix.Rotation(ang,3,'Z')@Vector((x,y,z+.064))
views={
 'L':((-7.778,3.139,1.514),(-.72,6.146,1.409),19.882),
 'M':((-4.127,3.36,1.551),(.528,6.386,1.402),17.48),
 'N':((6.142,3.67,1.488),(.586,6.479,1.369),18.5),
 'A':((-8.726,3.359,1.583),(-1.171,5.956,1.298),21.3),
 'B':((-4.108,3.39,1.613),(.355,6.228,1.632),18.5),
 'C':((-.14,3.471,1.675),(1.131,6.931,1.53),13.62),
 'D':((-8.613,7.833,1.453),(-2.423,4.865,1.4),21.4),
 'E':((-5.025,-10.251,1.62),(-1.112,.026,2.199),23.7),
 'F':((0,-7.512,1.876),(0,-.52,1.828),28.1),
 'G':((-6.929,-2.732,1.572),(-5.361,5.019,1.445),21.3),
 'H':((5.409,7.68,1.51),(7.117,3.12,1.324),21.3),
 'J':((-3.954,3.56,1.508),(3.314,5.86,1.452),17.47),
 'K':((7.078,3.17,1.478),(-1.995,6.159,1.562),20.54)}
def aim(camera,key):
 st,tar,lens=views[key]
 camera.location=point(*st)
 camera.rotation_mode='QUATERNION'
 camera.rotation_quaternion=(point(*tar)-camera.location).to_track_quat('-Z','Y')
 camera.data.lens=lens;camera.data.clip_start=.069;camera.data.clip_end=1800.
 camera.data.sensor_width=36;camera.data.sensor_fit='HORIZONTAL';camera.data.display_size=.218
 camera.data.show_passepartout=True;camera.data.passepartout_alpha=1.
if trial:
 cam=D.objects.new('前厅试拍',D.cameras.new('前厅试拍'))
 s.collection.objects.link(cam);s.camera=cam
 s.cycles.samples=5;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.diffuse_bounces=3
 s.render.resolution_percentage=100;s.render.resolution_x=536;s.render.resolution_y=402
 s.render.use_persistent_data=True
 for key in sys.argv[sys.argv.index('--')+1:]:
  if key in views:aim(cam,key);s.camera=cam
  elif key=='Z':s.camera=next(ob for ob in s.objects if ob.name.startswith('08 · 09  '))
  else:continue
  s.frame_set(16 if key in ['A','B','C','D','J','K','H'] else 9)
  s.render.filepath=str(PTH/('mood-'+key+'.png'))
  bpy.ops.render.render(write_still=True)
  note('FRAME',key,flush=True)if False else note('FRAME',key)
else:
 exec(compile((PTH/'commit.py').read_text(encoding='utf8'),str(PTH/'commit.py'),'exec'),globals())
