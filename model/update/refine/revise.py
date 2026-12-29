# SPDX-License-Identifier: GPL-3.0-or-later
"""Finalize only the camera-matched east courtyard after close inspection of high-resolution cycles renders."""
import os,sys,bpy
from pathlib import Path
root=Path(__file__).resolve().parent
original=Path(bpy.data.filepath).resolve()
assert original.name=='locked.blend'
assert bpy.context.scene.name.startswith('08  ')
assert bpy.context.scene.frame_current==4 and len(bpy.data.scenes)==8
bpy.context.view_layer.update()
for f in ('paint','letters','details'):exec((root/(f+'.py')).read_text(encoding='utf8'))
mode=3
red_details(mode)
t=bpy.data.texts['00  实景修订 · 阅读我.txt']
msg=t.as_string()
old='本文件所有文字均为轮廓网格。倒计时屏按照片保留 2026 年 8 月 19 日 16:02:42 和 291 天，为静态重现。'
new='题联和标语均为独立网格，无需安装字体。倒计时屏按照片保留 2026 年 8 月 19 日 16:02:42 和 291 天，为静态重现。\n屏上日期和数字按灯珠排列，可在各物体网格的「灯珠亮度」面属性中调整。'
assert old in msg
t.from_string(msg.replace(old,new))
for i in ('07','08'):
 sc=next(s for s in bpy.data.scenes if s.name.startswith(i+' '))
 sc.cycles.samples=40;sc.cycles.adaptive_min_samples=12;sc.cycles.adaptive_threshold=.032
 sc.cycles.denoising_prefilter='ACCURATE';sc.cycles.denoising_quality='HIGH'
 sc['现场细节']='知味堂两侧题联按字形调整。蓝跑道保留深浅不一的补胶块与细颗粒白线。高三部入口对面是静态红字点阵屏。'
assert not bpy.utils.blend_paths(absolute=True,packed=False)
out=original.parent/'refined.blend'
temp=original.parent/'stage-refined.blend'
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(temp),compress=True,relative_remap=False)
assert temp.stat().st_size>202000000
os.replace(temp,out)
print('REFINED',str(out),out.stat().st_size,flush=True)
