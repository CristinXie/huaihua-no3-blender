# SPDX-License-Identifier: GPL-3.0-or-later
import bpy
from pathlib import Path
W=Path(__file__).parent
exec((W/'lane.py').read_text(encoding='utf8'))
assert Path(D.filepath).name=='storefront.blend'
assert len(D.actions)==646 and len(D.scenes)==8 and bpy.context.scene.name.startswith('08  ') and bpy.context.scene.frame_current==4
assert not D.libraries and not bpy.utils.blend_paths(absolute=True,packed=False)
crest()
assert all('入校路 · 坡顶沥青与侧线接缝' in s.objects for s in D.scenes if s.name[:2] in ('01','06','07','08'))
bpy.context.preferences.filepaths.save_version=0
tmp=Path(D.filepath).parent/'crest-saving.blend'
dest=Path(D.filepath).parent/'junction.blend'
bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
assert tmp.stat().st_size>225000000
tmp.replace(dest)
print('SAVED',dest,dest.stat().st_size,flush=True)
