# SPDX-License-Identifier: GPL-3.0-or-later
"""Update the native opening guide, the camera directory and provenance. No Blender text contains Python code."""
def integrate_guides():
 revision=D.texts['00  实景修订 · 阅读我.txt']
 opening=D.texts['00 · 打开前先读我']
 index=D.texts['01 · 机位目录']
 credits=D.texts['02 · 照片与资料索引']
 cams=lambda ids:{q.camera for i in ids for q in S[i].timeline_markers if q.camera}|{S[i].camera for i in ids}
 nbase=len(cams(range(1,7)));ntotal=len(cams(range(1,10)))
 print('CATALOG',nbase,ntotal,flush=True)
 assert (nbase,ntotal)==(239,264)
 def edit(t,change=None,exact=None):
  body=t.as_string()
  for a,b in (exact or []):
   assert a in body,a
   body=body.replace(a,b)
  if change:body=change(body)
  t.from_string(body.strip()+'\n')
  t.cursor_set(0,character=0)
  t.current_line_index=0;t.current_character=0
  t.use_fake_user=True
 # Location numbers are collection identifiers. They differ from the nine top-level scenes.
 edit(revision,exact=[
 ('15    定慧楼誓词和楼牌正面','15    定慧楼誓词和楼牌正面\n 16    知味堂一层前厅，按入口尺寸推定'),
 ('G1 是知味堂，G2 是运动场。','G1 是知味堂。其下的 03 是门和宣传栏，04 至 06 是前厅、取餐窗口和座席。\n在「前厅 · 条形顶灯与回风篦」的自定义属性中，灯光模式 0 随机位切换，1 关灯，2 开灯。\nG2 是运动场。'),
 ('模型编辑','09   实景漫游 · 书屋与东院\n  3001  从入口斜坡上来，左转进入桐林书屋。\n  4001  从高三部入口看倒计时屏，走向蓝跑道、知味堂和定慧楼。\n鼠标移到时间线上，按空格播放或暂停。两段各 40 秒，4001 帧切换场地。导航标记见「13 · 实景漫游」。\n\n模型编辑'),
 ('01、06 和实景对照场景共用校园主体。','01、06 至 09 共用校园主体。'),
 ('07 高三部下的 G1','在大纲视图展开集合。下面的 02、03、07、09 是集合编号。\n「07 高三部」下的 G1'),
 ('天文圆顶和科教楼在 03，广场地面与绿化在 02。','科教楼和天文圆顶在集合 03，广场地面与绿化在集合 02。'),
 ('16 至 18 是主楼教室、走廊与楼梯。','16 至 18 是主楼教室、走廊与楼梯。\n19 是知味堂前厅的推定布置，机位在场景 08 第 16 帧。\n00 的机位在场景 01 第 1 帧。16、17、18 的机位依次在场景 01 第 8、9、10 帧。'),
 ('16:02:42 和 291 天，为静态重现。','16:02:42 和 291 天。数字是照片中的固定读数。'),
 ('书屋室内和展板为示意。','教室陈设、书屋室内、知味堂前厅和展板内容均含推定设计。'),
 ('05 为主楼日景至黄昏漫游，06 是从 204 经楼梯到 301 的课间步行。','05 为主楼日景至黄昏漫游。06 从第 1001 帧开始，沿南廊和西内梯从 204 走到 301。')])
 def rearrange(body):
  body=body[body.index('怀 化 三 中'):]
  return body
 edit(opening,rearrange,[
 ('立刻查看   从右上角场景下拉框切换六个场景。在下方时间轴输入帧号后按回车。','在右上角切换九个场景。在下方时间轴输入帧号后按回车。\n打开时在场景 08 第 4 帧。顶部「实景预览」可切换 20 张渲染图。鼠标移到图上按 Home 可适应窗口。'),
 ('打开后是 01 场景的 204 教室。第 9 帧看南廊，第 10 帧看西梯，第 1 帧看全校。','在场景 01 输入第 1 帧看全校，第 8 帧看 204 教室，第 9 帧看南廊，第 10 帧看西梯。'),
 ('可操作场景','07   实景竖幅       第 1、2、5、6、7 帧对应照片原画幅。\n08   实景横幅       第 3、4 帧对应照片原画幅。第 8 至 16 帧为补充视角。\n                    第 11 帧看上坡左侧的桐林书屋。第 12 帧从高三部入口看倒计时屏。\n                    第 16 帧是知味堂前厅，室内为推定布置。\n09   实景漫游       从 3001 帧上坡进书屋。从 4001 帧看高三部和东院。按空格播放或暂停。\n\n可操作场景'),
 ('12 · 课间连续步行         16 个位置与取景控制','12 · 课间连续步行         16 个位置与取景控制\n13 · 实景漫游             书屋与东院两段路线'),
 ('01 · 机位目录             全 239 台相机与帧号','00  实景修订 · 阅读我.txt    照片顺序、补充视角和模型改动\n01 · 机位目录             全 264 台相机与帧号'),
 ('08 生活区   H3b 宿舍样间','07 高三部   G1 知味堂，G2 蓝跑道，G5 倒计时，G6 定慧楼\n09 校门与入校大道   I5 桐林书屋\n08 生活区   H3b 宿舍样间'),
 ('根据公开照片与航拍建立的比例模型。','根据七张补充实景图、公开照片与航拍建立的比例模型。'),
 ('摄影资料未嵌入文件。','文件内的 20 张预览由模型渲染，未嵌入原始照片。')])
 for a in (7,8):
  S[a]['说明文本']=revision.name
  S[a]['机位目录']=index.name
  S[a]['实景预览']='工作区「实景预览」可直接看成图。实际编辑或更换角度后，回到布局工作区按 F12 更新渲染。'
 S[9]['机位目录']=index.name
 def directory(body):
  s=[body.replace('全部 239 台摄影机','全部 264 台摄影机').rstrip()]
  for a in [7,8]:
   sc=S[a]
   s.append('\n'+sc.name+'\n')
   for m in sorted(sc.timeline_markers,key=lambda q:q.frame):
    fr=m.frame
    label=m.camera.name.split('  ',1)[-1].strip()
    if fr<=7:
     right=8 if fr in (3,4)else 7
     tag='照片原比例' if right==a else '同位置的另一画幅'
    else:tag='补充机位'
    s.append(f'{fr:02d}     {label}     {tag}')
  s.append('\n'+S[9].name+'\n')
  for m in sorted(S[9].timeline_markers,key=lambda x:x.frame):
   tag='     起点' if m.camera else ''
   s.append(f'{m.frame}     {m.name}{tag}')
  s.append('\n预览图与机位\n')
  for i,(key,caption) in enumerate(zip(order,bodies)):
   group=1 if key.startswith('a')else 8 if key.startswith('h')or key in ('3','4')else 7
   f=int(key[1:] if key[:1].isalpha()else key)
   s.append(f'图 {i:02d}      场景 {group:02d}      第 {f:02d} 帧      {caption}')
   marker=next(m for m in S[group].timeline_markers if m.frame==f)
   if group in (7,8):marker.camera['预览位置']='实景预览  /  %02d  %s'%(i,caption)
  return '\n'.join(s)
 edit(index,directory)
 def origin(text):
  return """本次修订所用的实景资料

七张照片按提供顺序编号。图像只用来判断比例、颜色、配件和机位。
01  沿蓝跑道看知味堂的双玻璃角塔、门廊、楼名和左右题联。
02  定慧楼的砖墙、白腰线、金字誓词、雨水管与羽毛球场。
03  篮球架、旗台、球网和西楼的蓝色连窗。
04  从直道看西楼和南翼外廊，补充楼间关系和运动场范围。
05  标语、黑色点阵屏和砖墙。屏幕文字按 2026 年 8 月 19 日的照片记录。
06  科教楼、天文圆顶、中央广场铺地和两侧树阵。
07  桐林书屋、沿街窗、白色转角廊、树池和红色人行道。

补充说明确认了知味堂楼名和题联、书屋在入口上坡后的左侧、倒计时屏正对高三部入口。
建筑细部按可见信息推定。未取得现场测绘图、书屋和知味堂内部照片。书屋、知味堂前厅和宣传栏内容为模型示意。
远处小楼牌暂按“同慧”“机达”辨读，未作实地确认。铜像和远处小字也保留示意。
下列较早的公开资料用于补充照片未覆盖的区域。遇到可见差异时，新照片优先。

"""+text
 edit(credits,origin)
 for screen in D.screens:
  for area in screen.areas:
   if area.type!='TEXT_EDITOR':continue
   q=area.spaces.active;q.text=revision
   q.top=0
   q.show_word_wrap=True
   q.show_line_numbers=False
 print('MANUAL',[(t.name,t.current_line_index,len(t.lines)) for t in (revision,opening,index,credits)],flush=True)
integrate_guides()
