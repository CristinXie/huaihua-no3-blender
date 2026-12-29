# SPDX-License-Identifier: GPL-3.0-or-later
def newspaper():
 # A colour masthead, three small graphic columns and printed body text, all modelled.
 def dot(x,z,rx,rz,depth,col,n=22):
  face([(x+rx*co,-depth,z+rz*si)for co,si in wheel(n)],col)
 def segment(x,z,w,h,depth,col,deg=0):
  ss,cc=sin(radians(deg)),cos(radians(deg))
  face([(x+u*cc-v*ss,-depth,z+u*ss+v*cc)for u,v in [(-w*.5,-h*.5),(w*.5,-h*.5),(w*.5,h*.5),(-w*.5,h*.5)]],col)
 def block(a,d,m):
  if area2(a)<0:a=list(reversed(a))
  face([(x,-d,z) for x,z in a],m)
 with part('知味堂 · 校园餐桌专栏 / 绿框、刊头与固定铆钉',.002):
  box(0,-.55,.432,8.089,.027,2.86,'Fcream')
  box(0,-.566,.476,8.012,.013,.082,'Fsea')
  box(0,-.571,3.231,8.046,.012,.028,'Fsea')
  for j in [-1,1]:
   box(j*1.326,-.572,.642,.012,.016,2.127,'Fmint')
   box(j*2.517,-.579,2.988,2.486,.022,.031,'Fsea')
   for k in range(6):box((1.423+k*.408)*j,-.582,2.922,.278,.016,.028,'Fmint')
  for i,(letter,color)in enumerate(zip('文明餐桌',['Fsea','Fblue','Fspice','Fblue'])):
   x=(i-1.5)*.52
   box(x,-.582,2.889,.387,.034,.321,color)
   ink(letter,x,-.607,3.049,.231,.216,'Fcream','kai')
  for j in range(4):
   for s in [-1,1]:rod((-3.989+2.66*j,-.572,1.891+1.328*s),(-3.989+2.66*j,-.602,1.891+1.328*s),.019,'Fmetal',10)
  for j in [-1,1]:
   for x in (1.301,3.952):
    box(j*x,-.435,.077,.131,.109,.261,'Ftrim')
    box(j*x,-.435,.044,.214,.226,.074,'Fmetal')
 for i,(caption,short,rows)in enumerate([
 ('膳食营养','多种搭配  丰富餐盘',['主食粗细搭配，常换花样','每餐都给新鲜蔬菜留个位置','鱼肉蛋奶和豆制品轮换选择','每天吃些水果，记得喝水']),
 ('饮食安全','认真洗手  安心用餐',['饭前用流动水把双手洗净','取餐时请使用专用的公勺','端稳热汤，留意身旁的同学','餐具用完放到回收台']),
 ('光盘行动','按需取餐  珍惜粮食',['先取一小份，不够再添','和同学分享节粮的小办法','用完餐把桌面收拾干净','把吃光一餐当作日常习惯'])]):
  xx=(i-1)*2.65
  with frame(xx,0,0):
   with part('知味堂 · '+caption+' / 图解与文字')as page:
    box(0,-.573,.606,2.504,.016,2.168,'Fcyan')
    box(0,-.583,.635,2.452,.009,2.101,'Fcream')
    segment(0,2.588,2.437,.222,.591,'Fsea')
    ink(caption,0,-.595,2.589,.754,.155,'Fcream')
    ink(short,.344,-.598,2.25,1.324,.135,'Fpt')
    segment(.372,2.083,1.313,.021,.596,['Fpea','Fblue','Fspice'][i])
    for n,t in enumerate(rows):
     zz=1.764-n*.275
     dot(-1.022,zz,.057,.057,.597,['Fsea','Fblue','Fspice'][i])
     ink(str(n+1),-1.022,-.598,zz,.036,.058,'Fcream')
     ink(t,-.895+len(t)*.073,-.599,zz,len(t)*.146,.122,'Fpt','song')
     segment(.082,zz-.138,1.946,.0068,.594,'Fmint')
    dot(-.725,2.197,.347,.263,.593,'Fcyan')
    if i==0:
     dot(-.737,2.211,.24,.187,.594,'Fsea')
     dot(-.737,2.211,.218,.167,.595,'Fcream')
     dot(-.816,2.24,.077,.085,.596,'Fpea')
     dot(-.66,2.276,.077,.063,.596,'Fmaize')
     dot(-.73,2.145,.09,.057,.597,'Fchili')
     for k in range(2):segment(-.44+.04*k,2.19,.018,.278,.599,'Foak',-16)
    elif i==1:
     block([(-.75,2.405),(-.85,2.256),(-.611,2.256)],.595,'Fblue')
     dot(-.73,2.238,.126,.109,.596,'Fblue')
     dot(-.779,2.199,.033,.039,.598,'Fcream')
     for k in range(3):segment(-.727,2.098-k*.037,.39-k*.061,.014,.601,'Fsea')
    else:
     dot(-.723,2.215,.227,.181,.594,'Fspice')
     dot(-.723,2.215,.206,.161,.595,'Fcream')
     dot(-.723,2.215,.156,.129,.596,'Fmaize')
     dot(-.723,2.215,.139,.118,.597,'Fcream')
     segment(-.757,2.196,.111,.021,.599,'Fsea',-28)
     segment(-.668,2.23,.174,.023,.601,'Fsea',43)
    for j in [-1,1]:
     for k in range(2):dot(1.174*j,.695+1.986*k,.014,.014,.603,'Fmetal',10)
   page.o['专栏']=caption+'  '+short+'\n'+'\n'.join(rows)
   page.o['排版说明']='照片只呈现了分栏与大致色彩。版面、插图与文字为模型示意。'
