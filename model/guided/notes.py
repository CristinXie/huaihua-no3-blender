# SPDX-License-Identifier: GPL-3.0-or-later
"""In-file directions and shot list in Chinese."""
def doc(n,v):
 q=d.texts.get(n)or d.texts.new(n);q.clear();q.write(v.strip()+'\n');q.current_line_index=0;q.current_character=0
 q.use_fake_user=True;return q
labels='\n'.join(f'{p.at(sec)}      {label}' for sec,label in p.stops)
introduction="""
从 204 到 301   /   课间的 64 秒
在布局工作区按空格播放。再按空格可以停在任何位置。Shift 加左箭头回到开头。
从第 1001 帧至 2536 帧，24 帧每秒。整段只用一台摄影机，经过二层南廊和西内梯。
以三维物件和原生关键帧实现，朝向、焦距和步高可调。没有传入照片或外部视频。
默认使用实体显示，按 F12 可查看当前帧的实际材质、玻璃、光线和阴影。
如果播放不流畅，直接在下方时间轴中输入要观察的帧号。

选择「00   课间步行」物件，在物体属性中调整自定义属性。
01   视高偏移    原视高上下微调，单位为米。建议先试 0.06。
02   左右转头    正数向右看，负数向左看，范围 180 度。
03   抬头角度    正数看向上方。临近课本时可减小，低头看桌面。
04   焦距倍率    小于 1 的视野更宽，大于 1 会拉近。
05   脚步起伏    设为 0 时取消脚步带来的轻微上下运动。
这些属性保持用户设定。五项依次改回 0、0、0、1、1 可恢复设计机位。
要恢复默认值，也可在属性上按鼠标右键选「重置为默认值」。

位置索引
"""+labels+"""

按「渲染动画」可在工程旁的 renders 目录导出 PNG 图像序列。
本镜头以日光为主，后排两扇门按镜头进度向外打开。为保留演示，门扇的旋转单独制作。
拍摄结束前的低头动作会让相机越过椅背，以便阅读书页。
走动路线为展示用途。布局、房间与陈设含推定，相关来源见「02 · 照片与资料索引」。
"""
if alone:
 for a in list(d.texts):
  if not a.name.startswith('02 · '):d.texts.remove(a)
 guide=doc('00 · 课间连续步行',introduction)
else:
 guide=doc('12 · 课间连续步行',introduction+"""
场景 06 与场景 01 共用建筑和桌椅。若移动沿路物件，请重新查看路径。
两扇外开的后门在场景 06 单独驱动，场景 01 的门角控制不会改变它们的动画。
帧号从 1001 开始，以免触发场景 01 的固定机位演示。""")
 title='00 · 打开前先读我'
 count=len(src.timeline_markers)+48
 num301=len(src.timeline_markers)-178
 instr=d.texts[title].as_string().replace('切换五个场景','切换六个场景').replace(f'全 {count} 个相机与帧号',f'全 {count+1} 台相机与帧号')
 instr=instr.replace('可操作场景\n','06   课间步行       第 1001 帧起按空格，64 秒不切镜头。从 204 出门，沿南廊上西内梯到 301。\n                    见「12 · 课间连续步行」。选「00   课间步行」可在途中转头、抬头与调视高。\n\n可操作场景\n')
 instr=instr.replace(f'参考照片与 {num301} 个机位',f'参考照片与 {num301} 个机位\n12 · 课间连续步行         16 个位置与取景控制')
 doc(title,instr)
 title='01 · 机位目录'
 idx=d.texts[title].as_string().replace(f'全部 {count} 个相机机位',f'全部 {count+1} 台摄影机').rstrip()
 idx+='\n\n'+s.name+'    /    一台连续摄影机与 16 个位置\n\n'+labels
 doc(title,idx)
 if '五个场景'in src:del src['五个场景']
 src['六个场景']='校区、主楼分层、西段拆解、静态剖视、十镜头漫游与课间步行。'
s['说明文本']=guide.name
