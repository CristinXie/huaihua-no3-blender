# SPDX-License-Identifier: GPL-3.0-or-later
"""Use the original doorway positions. Separate all 102 ordinary leaves without
affecting hinges on the four specialist rooms. Coordinates for these openings
are in the long wall's own frame. +x always points towards the front board."""
zone('R/51 间普通教室 · 联动操作')
controller=mk_controller('00   普通教室操作台  |  51 间与 102 扇门',(-42.811,154.035,11.58))
knobs={}
knob('link','00  联动',0,0,1,'设为 0，逐门使用门扇自己的开角。设为 1，按楼层或房间统一调节。',0)
knob('floor','01  指定楼层',0,0,6,'0 为全楼，2 至 6 选择一层。指定单个房间时优先按房间调节。',0)
knob('id','02  指定房间',0,0,611,'0 按楼层选择。可输入普通教室的示意室号，例如 304。202、203、204、210 有单独操作台。',0)
knob('front','03  普通前门',90,0,90,'所选普通教室前门向外的开角。')
knob('rear','04  普通后门',90,0,90,'所选普通教室后门向外的开角。')
knob('demo','05  机位演示',1,0,1,'联动打开时以手动值为准，逐门模式下第 101 至 108 帧打开入镜的几间普通教室。',0)
standard=controller;standard_knobs=knobs
catalog={}
seals=[]
for f in range(2,7):
 for seqn in range(1,12):
  no=f*100+seqn
  if no in (202,203,204,210):continue
  east=seqn>=9
  if east:
   p=151.36-(4.573+9.142*(seqn-9));cx=10.67;cy=p;deg=-90.
   origin=(15.037,p,fz(f),180.)
   shell=unique('东翼 · 教室与外廊',floors[f].all_objects)
  else:
   q=-seqn if seqn<5 else seqn-4
   cx=AX+bay(q);cy=CW;deg=0.
   origin=(cx,158.73,fz(f),-90.)
   shell=unique(('西'if q<0 else'东')+'段 · 前后门、墙、采光窗',floors[f].all_objects)
  catalog[no]=(f,east,(cx,cy,fz(f),deg),origin,shell,3.627 if east else 3.612)
assert len(catalog)==51
def pieces_of(bm):
 seen=set()
 for v in bm.verts:
  if v in seen:continue
  grp={v};search=[v]
  while search:
   a=search.pop()
   for e in a.link_edges:
    b=e.other_vert(a)
    if b not in grp:grp.add(b);search.append(b)
  seen.update(grp);yield grp
def carve(do_overlap=False):
 # Each original leaf including ironmongery is 156 vertices. Do not remove
 # fanlights, the structural window sill or the jamb's adjacent wall lining.
 tot=0
 for ob in dict.fromkeys(v[4]for v in catalog.values()):
  assert ob.data.users==1,(ob.name,ob.data.users)
  bm=bmesh.new();bm.from_mesh(ob.data);mat=ob.matrix_world.copy()
  bm.transform(mat)
  used=set()
  for no,(f,east,at,c,block,d) in catalog.items():
   if block!=ob:continue
   cx,cy,z,deg=at
   for sign in (-1,1):
    anchor=(cx,cy-sign*d)if east else(cx+sign*d,cy)
    length=.4631 if east else .4583
    x,y=anchor;u,v=(.111,length)if east else(length,.111)
    sel={p for p in bm.verts if abs(p.co.x-x)<u and abs(p.co.y-y)<v and z+.011<p.co.z<z+2.139}
    remove={p for p in sel if all(e.other_vert(p) in sel for e in p.link_edges)}
    assert len(remove)==156 and not used&remove,(no,sign,len(remove),ob.name)
    used.update(remove);tot+=1
  bmesh.ops.delete(bm,geom=list(used),context='VERTS')
  bm.transform(mat.inverted());bm.to_mesh(ob.data);bm.free();ob.data.update()
 assert tot==102
 log('CARVED',tot)
carve()
def driver(ob,sign,num,f,deg):
 ch=ob.driver_add('rotation_euler',2)
 d=ch.driver;d.type='SCRIPTED'
 for var,key in [('l','link'),('f','floor'),('n','id'),('v','front'if sign>0 else'rear'),('m','demo'),('w',None)]:
  p=d.variables.new();p.name=var;p.type='SINGLE_PROP';tg=p.targets[0]
  tg.id_type='OBJECT';tg.id=controller if key else ob
  tg.data_path='["'+(knobs[key]if key else '01  本门开角')+'"]'
 cond=f'(l>0.5 and (abs(n-{num})<0.5 or (n<0.5 and (f<0.5 or abs(f-{f})<0.5))))'
 preset='90.0 if l<0.5 and m>0.5 and 101<=frame<=108 else w' if num in (304,305,610) else'w'
 d.expression=f'{radians(deg):.13f}+({radians(sign):.13f})*(v if {cond} else {preset})'
 assert d.is_simple_expression
for no,(f,east,at,center,shell,d)in catalog.items():
 zone(f'{f}/普通教室 · 前后门与门框/{no}   前后门')
 with frame(*at):
  for sign in [-1,1]:
   role='前门'if sign>0 else'后门'
   key=str(no)+' · '+role
   src=unique('203 · 活动门扇 · '+role)
   leaf=link(unlinked(src.data,key+' · 可开启'))
   leaf.location=local((sign*(d+.458),-.131,.018))
   leaf.lock_location=leaf.lock_scale=(True,)*3;leaf.lock_rotation=(True,True,False)
   mod=leaf.modifiers.new('门板压边','BEVEL');mod.width=.0018;mod.segments=2;mod.limit_method='ANGLE'
   leaf['普通教室']=no;leaf['门位']=role
   raw=90. if (no in [304,306,311,406,501,510,607] and sign>0) or no in [304,311,510] else 0.
   manual(leaf,'01  本门开角',raw,0,90,'普通教室操作台关闭联动时生效。普通教室在第 101 至 108 帧只展开部分门扇，可关闭机位演示。')
   driver(leaf,sign,no,f,at[-1])
   seals.append(leaf)
   with frame(sign*d,0,0):
    with part(key+' · 门套、合页和插座',.0017):
     for s in (-1,1):
      for y in [-.12,.119]:
       box(s*.501,y,.019,.078,.022,2.191,'darkwood')
       box(s*.502,y*1.129,.034,.021,.014,2.159,'board')
      box(s*.465,.037,.031,.014,.082,2.095,'board')
     for y in (-.122,.122):
      box(0,y,2.137,1.083,.018,.077,'darkwood')
      box(0,y*1.134,2.181,1.019,.017,.012,'wood2')
     for z in [.142,1.012,1.911]:
      box(sign*.488,-.131,z-.051,.059,.011,.102,'titanium')
      cyl(sign*.458,-.134,z-.069,.009,.138,'titanium',11)
     box(-sign*.467,.023,.904,.016,.112,.144,'titanium')
     box(-sign*.455,.045,.97,.013,.056,.038,'iron')
     box(-sign*.726,.125,1.23,.119,.032,.091,'milk')
     for dx in [-.032,0,.032]:box(-sign*.726+dx,.146,1.245,.026,.012,.062,'linen')
assert len(seals)==102
if '--doors-only'in argv:
 sc.frame_end=100
