# SPDX-License-Identifier: GPL-3.0-or-later
zone('18   楼上 · 教室、回廊与报告厅机位')
def shot_at(key,caption,pos,target,lens,ev=.11,shift=0.):
 n=len(CAMS)+1;assert key not in CAMS
 title=f'{n:03d}  '+caption
 d=bpy.data.cameras.new(title);d.lens=lens;d.sensor_width=36
 d.clip_start=.025;d.clip_end=2900;d.passepartout_alpha=1.;d.display_size=.36;d.shift_y=shift
 o=link(unlinked(d,title));o.location=pos
 o.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
 o['view_id']=key;o['exposure']=float(ev);CAMS[key]=o
 sc.timeline_markers.new(title,frame=n).camera=o
 sc.view_settings.exposure=ev;sc.view_settings.keyframe_insert('exposure',frame=n)
 return o
def roomshot(no,key,title,at,to,*params):
 with frame(*catalog[no][3]):shot_at(key,title,local(at),local(to),*params)
# Raise the window view to clear the outside balustrade.
window_cam=CAMS['geopond']
window_cam.location=(11.252,135.855,8.493)
window_cam.rotation_euler=(Vector((-13.035,120.653,3.36))-window_cam.location).to_track_quat('-Z','Y').to_euler()
window_cam.data.shift_y=-.011;window_cam.data.shift_x=.117;window_cam.data.lens=27.423
for k in ['georeal','geohigh']:
 ca=CAMS[k];ca.data.lens=26.866;ca.data.shift_y=-.022
shot_at('doorline','三楼 · 西段廊道',(-86.411,152.749,11.762),(-70.422,153.587,11.513),22.673,.23,.052)
shot_at('updoor','304 · 从后门进去',(-81.779,152.679,11.786),(-81.361,156.64,11.537),19.867,.207,.019)
roomshot(304,'physics','304 · 匀速运动',(-.122,-3.876,1.658),(-.06,3.628,1.364),21.671,.322,.031)
roomshot(305,'another','305 · 从讲台看南窗',(-1.661,3.843,1.746),(.866,-2.052,1.108),20.046,.328,.032)
ex=AX+7.38+BW*2+GAP/2
shot_at('eastupper','三层 · 走上东梯',(ex-.434,153.619,fz(3)+1.628),(ex-.219,160.712,fz(3)+2.41),19.994,.61,.028)
shot_at('midview','四层到五层 · 转身看走廊',(ex-.631,161.923,fz(4)+3.526),(ex-.224,154.886,fz(4)+2.782),17.684,.67,.018)
shot_at('arches','六层 · 南廊上方的拱券',(7.139,152.874,fz(6)+1.628),(-18.629,152.066,fz(6)+1.297),22.89,.194,.062)
shot_at('highpond','六层东翼 · 向下看半月池',(8.232,130.683,fz(6)+1.899),(-12.609,121.734,4.882),21.384,-.194,-.007)
