# SPDX-License-Identifier: GPL-3.0-or-later
# Detachable, coplanar second-floor diagram built entirely in Blender.
knob('marks','08  平面注记',1,0,1,'仅在第 3 帧显示室号和方向。设为 0 可隐藏，不受时间轴预设开关影响。')
zone(LAYERS+'/二层平面 · 图例')
paint('xB','注记 · 靛青','285B85',.63)
paint('xA','注记 · 赭石','835540',.65)
paint('xR','注记 · 砖红','A74433',.61)
paint('xP','注记 · 紫藤','704E8A',.68)
paint('xF','注记 · 石墨灰','374C55',.68)
paint('xE','注记 · 浅灰','96A299',.79)
paint('xW','注记 · 象牙白','F6F3EB',.7)
def place_index(o):
 o['平面注记']=True;o.hide_select=True
 for p in ['hide_viewport','hide_render']:
  drive(o,p,'frame!=3 or k<0.5 or abs(a-2)>0.5 or abs(b-2)>0.5',[('k',handle,labels['marks']),var_a,var_b])
def dot(x,y,m='xF',r=.128):
 cyl(x,y,-.383,r,.048,m,16)
def rule(x,y,xx,yy,w=.062,m='xF'):
 rod((x,y,-.371),(xx,yy,-.371),w*.5,m,7)
def line_label(text,x,y,box_w,mat='xS',h=1.057):
 w=box_w
 slab(rounded(x,y,w,1.944,.221,4),-.41,.074,mat)
 txt(text,x,y,-.323,min(w-.645,len(text)*1.023),h,'xC','bold',.023,flat=True,res=3)
def name_plate(title,x,y=8.259,color='xS'):
 rule(x,9.439,x,10.821,.079,color)
 dot(x,10.821,color,.107)
 if color=='xS':
  txt(title,x,y,-.379,2.686,1.126,'xS','bold',.039,flat=True,res=3)
  box(x,y+.913,-.413,.971,.073,.043,'xS')
 else:line_label(title,x,y,4.258,color)
with part('平面 · 四间示范教室与七间普通教室'if enhanced else'平面 · 三间示范教室与八间普通教室')as plate:
 for xx,n,k in [(-42.75,204,'xB'),(-33.63,203,'xA'),(-21.06,202,'xG'),(-11.94,201,'xS'),(11.94,205,'xS'),(21.06,206,'xS'),(33.63,207,'xS'),(41.255,208,'xS')]:
  name_plate(str(n),xx,color=k)
 for i in range(3):
  y=151.36-AY-(4.573+i*9.142)
  yy=y if i else 4.346
  geo=i==1 and enhanced
  if geo:line_label('210',37.021,yy,4.258,'xP')
  else:txt(str(209+i),37.021,yy,-.383,2.737,1.126,'xS','bold',.039,flat=True,res=3)
  rule(39.298 if geo else 38.829,yy,40.077,yy)
  rule(40.077,yy,41.994,y);dot(41.994,y,'xF',.112)
 if enhanced:
  line_label('南端梯',36.456,-19.269,5.593,'xR',1.046)
  rule(39.469,-19.269,42.286,-19.269,.085,'xR');dot(42.286,-19.269,'xR',.115)
 # The two inner stairs are distinct from stairs at the ends of the building.
 for side in [-1,1]:
  xx=27.345*side
  rule(xx,6.477,xx,10.817,.089,'xR');dot(xx,10.817,'xR',.122)
  line_label('西梯'if side<0 else'东梯',xx,5.327,4.057,'xR',1.058)
 for xx,yy,name in [(0,3.82,'中央门厅'),(-51.473,2.423,'阅读角')]:
  rule(xx,yy+.807,xx,yy+1.966)
  dot(xx,yy+1.966,'xS',.118)
  txt(name,xx,yy,-.378,len(name)*1.243,1.059,'xS','bold',.039,flat=True,res=3)
place_index(plate.o)
with part('平面 · 比例尺、北向与演示说明')as info:
 # Title block and orientation index retain their true metre spacing.
 box(-40.24,-11.519,-.441,31.746,.072,.061,'xF')
 box(-52.603,-11.535,-.362,7.017,.159,.033,'xG')
 txt('怀 化 三 中',-50.252,-4.356,-.385,10.96,1.621,'xG','bold',.031,flat=True,res=3)
 txt('主教学楼',-38.739,-8.074,-.374,13.313,3.010,'xS','bold',.031,flat=True,res=4)
 box(-51.127,-8.024,-.417,9.338,3.997,.098,'xG')
 txt('2 F',-51.127,-8.047,-.306,5.851,2.635,'xC','bold',.022,flat=True,res=3)
 txt('平 面',-27.865,-8.351,-.367,6.028,2.288,'xF','bold',.027,flat=True,res=3)
 txt('室号、用途和尺度含推定',-42.121,-14.145,-.371,26.68,1.606,'xF','bold',.022,flat=True,res=3)
 tags=[('xB','数学'),('xA','语文'),('xG','英语'),('xR','楼梯')]
 if enhanced:tags.insert(3,('xP','地理'))
 for i,(col,v) in enumerate(tags):
  x=-55.05+i*6.46 if enhanced else -54.726+i*8.291
  box(x,-18.311,-.407,1.538,1.516,.062,col)
  txt(v,x+(3.066 if enhanced else 3.236),-18.287,-.383,3.218 if enhanced else 3.517,1.383,'xS','bold',.027,flat=True,res=3)
 # Compass. True north is about 11.3 degrees east of the diagram's vertical.
 with frame(26.168,-13.294,-.356,-11.3):
  slab([(0,4.959),(0,-.612),(-1.828,-2.653)],-.02,.081,'xG')
  slab([(0,4.959),(1.828,-2.653),(0,-.612)],-.02,.081,'xS')
  tubepts([(3.72*cos(t),3.72*sin(t),.011)for t in seq(0,tau,64)[:-1]],.042,'xF',8,True)
 txt('北',26.168,-19.171,-.373,1.669,1.748,'xS','bold',.022,flat=True,res=3)
 x=-10.743;y=-15.732
 for i in range(4):
  box(x+i*5.+2.5,y,-.423,5.0,.821,.062,'xS'if i%2==0 else'xW')
 for t in [0,5,10,15,20]:box(x+t,y,-.407,.083,1.137,.079,'xS')
 for i in (-1,1):box(x+10,y+i*.41,-.371,20.026,.081,.05,'xS')
 for t in (0,10,20):txt(str(t),x+t,y-1.86,-.383,len(str(t))*.905,1.189,'xS','bold',.03,flat=True,res=3)
 txt('模型尺度   /   米',-.861,-12.547,-.381,13.048,1.463,'xF','bold',.033,flat=True,res=3)
place_index(info.o)
