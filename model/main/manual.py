# SPDX-License-Identifier: GPL-3.0-or-later
# Reconcile instructions from independent scenes. All controls remain native.
def replace_doc(name,body):
 t=bpy.data.texts.get(name)or bpy.data.texts.new(name)
 t.use_fake_user=True;t.clear();t.write(body.rstrip()+'\n')
 t.current_line_index=0;t.current_character=0
def update_doc(name,pairs):
 t=bpy.data.texts.get(name);assert t,name
 s=t.as_string()
 for a,b in pairs:s=s.replace(a,b)
 replace_doc(name,s)
update_doc('05 · 二层西段拆解说明',[
 ('独立 Blender 工程','场景 03'),('完整参考链接见 HH3-Studio.blend。','参考链接见「02 · 照片与资料索引」。')])
update_doc('06 · 漫游说明',[
 ('工程仅保留','场景 05 仅保留'),
 ('要看校园全貌、二层剖视和原来的固定机位，请打开 HH3-Campus.blend。','要看校园全貌与固定机位，切换到场景 01。二层剖视在场景 04。'),
 ('本文件使用独立的十台摄影机','场景 05 使用独立的十台摄影机'),
 ('同目录 walk_frames 文件夹下的 PNG 文件序列。','同目录 renders 文件夹，文件名以 HH3_Walk_ 开头。')])
def grouped_index(scene):
 from re import sub
 s=[scene.name,'']
 markers=sorted(scene.timeline_markers,key=lambda a:a.frame)
 for i,m in enumerate(markers):
  if not m.camera:continue
  # Use timeline labels rather than .001 suffixes on duplicated cameras.
  h=sub(r'^[0-9]{2,4}(?:\s+|[.、·-]\s*)','',m.name)
  if scene in [four,walk] and (scene==walk or m.frame==16):
   last=scene.frame_end if i+1>=len(markers)else markers[i+1].frame-1
   s.append(f'{m.frame:04d} – {last:04d}   '+h)
  else:s.append(f'{m.frame:02d}     '+h)
 return '\n'.join(s)+'\n'
total_views=sum(len(x.timeline_markers)for x in (primary,stack,four,cutaway,walk))
replace_doc('01 · 机位目录',f'怀化三中   /   全部 {total_views} 个相机机位\n先切换场景，再在下方时间轴输入帧号。\n\n'+'\n'.join(grouped_index(q)for q in [primary,stack,four,cutaway,walk]))
s=notes.as_string()
begin=s.find('可 操 作 版')
end=s.find('怀 化 市 第 三 中 学',begin)
assert begin>0 and end>begin
lesson=s[begin:end].replace('可 操 作 版','场 景  0 1').replace('剖视场景','场景 04').replace('定机位文件中','场景 01 中')
replace_doc('03 · 课堂与端厅操作',lesson)
about="""操作与编辑
切换到「脚本」工作区，可在文本编辑器顶部的下拉菜单里选择以下文档。
01 · 机位目录             全 135 个相机与帧号
02 · 照片与资料索引       参考来源和推定范围
03 · 课堂与端厅操作       讲台、课件、六扇门和新增机位
04 · 主教学楼分层说明     分层与二层平面
05 · 二层西段拆解说明     四段教学空间和机电层
06 · 漫游说明             导出位置与剪接
07 · 逐镜头目录           10 个镜头的起止帧号

"""
if enhanced:
 about=about.rstrip()+'\n08 · 地理课堂与教具       怀化地貌沙盘、投影和地球仪\n\n'
about=about.replace('全 135 个',f'全 {total_views} 个')
basic=s[end:]
basic=basic[basic.index('观  察'):].replace('每帧是一张静态构图，时间轴不代表连续动画。','在场景 01、02、04 里，每帧是一张静态构图。')
basic=basic.replace('二层剖视仍可选中门扇','场景 04 仍可选中门扇')
basic=basic.replace('全校场景的六扇活动门','场景 01 的六扇活动门')
short=s[:s.index('文档\n')]
if enhanced:
 basic=basic.replace('场景 01 的六扇活动门','场景 01 西段的六扇活动门')
 short=short.replace('87 个机位。第 8 至 13、39、47、66 至 87 帧聚焦主楼。','100 个机位。第 8 至 13、39、47、66 至 87 帧看教室和梯厅。\n                    第 88 至 98 帧看 210 地理教室，第 99、100 帧看东翼南端。')
 short=short.replace('02   选择「00   主楼分层操作台」','     东翼 210 另选「00   东翼地理课操作台」。第 89 帧看全室，91 至 95 帧看教具。\n02   选择「00   主楼分层操作台」')
 primary['重点帧号']+='   89 地理课堂   92 地形沙盘   99 东翼楼梯'
if full_rooms:
 about=about.rstrip()+'\n09 · 普通教室与报告厅     联动门扇、楼上课堂、舞台和座椅\n\n'
 short=short.replace('100 个机位。','118 个机位。').replace('第 99、100 帧看东翼南端。','第 99、100 帧看东翼南端。\n                    第 101 至 108 帧看楼上教室与东梯，第 109 至 118 帧看图书馆报告厅。')
 short=short.replace('02   选择「00   主楼分层操作台」','     「00   普通教室操作台」控制其余 51 间教室的门扇，可单独调，也可整层联动。\n     「00   学术报告厅操作台」控制屏幕、移动黑板、座椅翻折与分区照明。\n02   选择「00   主楼分层操作台」')
 primary['重点帧号']+='   103 物理课   106 东梯平台   109 报告厅'
if len(primary.timeline_markers)>=188:
 short=short.replace('118 个机位。',f'{len(primary.timeline_markers)} 个机位。').replace('第 1 帧看全校。','第 1 帧看全校。\n可直接输入房号。试试 202 英语、203 语文、204 数学、210 地理或 301 语文。')
 short=short.replace('02   主楼分层       第 2 帧','                    120 至 124 帧随席观察，125 至 134 帧看 301 语文课堂与走廊自习桌。\n                    直接输入房号   201–211、301–311、401–411、501–511、601–611。\n02   主楼分层       第 2 帧')
 short=short.replace('02   选择「00   主楼分层操作台」','     「00   入座视角」切换楼层、房号、席号。第 120 帧看黑板，121 看课桌。\n     「00   301 语文课堂」控制两侧窗帘和补光，301 的门仍由普通教室操作台控制。\n02   选择「00   主楼分层操作台」')
 about=about.rstrip()+'\n10 · 入座与逐席编辑       55 间教室与 3,080 套桌椅\n11 · 301 与走廊自习桌     参考照片与 10 个机位\n\n'
 basic=basic.replace('202、203、204 各有 56 套独立的桌椅。','场景 01 主楼二至六层的 55 间教室各有 56 套独立桌椅。')
 primary['重点帧号']+='   120 入座   125 窗帘   129 书页   130 南廊自习位'
 if len(primary.timeline_markers)==190:
  short=short.replace('125 至 134','125 至 136').replace('控制两侧窗帘和补光','控制窗帘、补光、推板、风扇和挂钟')
  about=about.replace('参考照片与 10 个机位','参考照片与 12 个机位')
  primary['重点帧号']+='   135 教学屏   136 挂钟'
 primary['逐席编辑']='输入房号后可直接切换教室。在大纲按房号和席号搜索，如 301 课桌 05。'
replace_doc('00 · 打开前先读我',short+about+basic)
primary['说明文本']='00 · 打开前先读我'
knob=unique('00   主楼分层',stack.objects)
for key in knob.keys():
 if isinstance(knob[key],float):knob.id_properties_ui(key).update(default=float(knob[key]))
body=unique('00   二层课堂',primary.objects)
body.id_properties_ui('00  机位预设').update(description='第 66 至 87 帧使用机位预设。设为 0 可在全部机位手动调节。')
for scene in (primary,stack,four,cutaway,walk):
 scene['机位速查']='请参阅文本「01 · 机位目录」'
 scene['计量单位']='模型采用米制，推定尺度，供建模和展示。'
