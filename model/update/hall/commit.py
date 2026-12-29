# SPDX-License-Identifier: GPL-3.0-or-later
assert not trial
assert s==C.scene and s.frame_current==4 and len(s.timeline_markers)==15
key=sys.argv[sys.argv.index('--')+1]
title='08 · 16  知味堂一层前厅 · 推定布置'
cam=unlinked(D.cameras.new(title),title)
next(col for col in s.collection.children if '实景机位' in col.name).objects.link(cam)
aim(cam,key)
cam['参考']='本次照片可以辨认知味堂的两个门面，未拍到室内。内部结构与陈设为推定。'
cam['机位编号']=16
cam['对应原比例']=False
s.frame_end=16
mark=s.timeline_markers.new(title,frame=16);mark.camera=cam
s.frame_set(16);C.view_layer.update();assert s.camera==cam
s.frame_set(4);C.view_layer.update();assert s.camera.name.startswith('08 · 04  ')
s['知味堂前厅']='第 16 帧看室内。按照片推定入口与前厅。只建了前区的就餐与取餐空间。'
assert not D.libraries and not D.fonts and not bpy.utils.blend_paths(absolute=True,packed=False)
assert len(D.scenes)==9 and len(D.actions)==648
assert all(ob.name in s.objects for ob in created)
for xx in [1,6,7,8,9]:
 ss=next(v for v in D.scenes if v.name.startswith('%02d  '%xx))
 assert all(ob.name in ss.objects for ob in created)
 note(ss.name,len(ss.objects),len(ss.timeline_markers))
assert not any(t.use_module for t in D.texts)
C.preferences.filepaths.save_version=0
dest=Path(D.filepath).parent/'welcome.blend'
temp=Path(D.filepath).parent/'welcome-stage.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(temp),compress=True,relative_remap=False)
assert temp.stat().st_size>226000000
temp.replace(dest)
note('SAVED',dest,dest.stat().st_size,'view',key)
