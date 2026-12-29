# SPDX-License-Identifier: GPL-3.0-or-later
# Flat, outlined letterpress with real vector contours. Photographs and fonts are not linked at run time.
@lru_cache(maxsize=320)
def ink_char(s,f='bold'):
 v,p,_=glyph(s,f,2)
 fs=[k for k in p if all(v[j][2]>.49 for j in k)]
 nd=sorted(set(i for face0 in fs for i in face0));rev={i:j for j,i in enumerate(nd)}
 if not fs:return v,p
 return [v[j]for j in nd],[tuple(rev[i]for i in face0)for face0 in fs]
def ink(s,x,y,z,w,h,m='noteink',font='bold',roll=0,flat=False):
 v,p=ink_char(s,font)
 a=cos(radians(roll));b=sin(radians(roll))
 if flat:pts=[(x+u*w*a-t*h*b,y+u*w*b+t*h*a,z)for u,t,l in v]
 else:pts=[(x+u*w*a-t*h*b,y,z+u*w*b+t*h*a)for u,t,l in v]
 geom(pts,p,m)
def pin(x,y,z,c):
 rod((x,y+.004,z),(x,y-.006,z),.0056,'steel',8)
 rod((x,y-.006,z),(x,y-.012,z),.007,c,10)
def table_poster(x,y,z,w,h,title,head):
 # Printed charts use a different arrangement in each of the two classrooms.
 w1=.864*w;h1=.638*h;z0=z-.385*h
 def cell(cx,cz,b,t):box(cx,y-.011,cz,b,.003,t,'notegrid')
 if title=='课程表':
  n=6;r=9;step=w1/n;sh=h1/r
  for i in range(n+1):cell(x-.5*w1+i*step,z0,.0024*w,h1)
  for j in range(r+1):cell(x,z0+sh*j,w1,.00247*w)
  columns=['节次','周一','周二','周三','周四','周五']
  items=['语文 英语 数学 物理 语文','数学 化学 语文 英语 数学','物理 数学 生物 地理 英语','英语 体育 英语 语文 历史','化学 语文 地理 数学 物理','生物 美术 体育 政治 音乐','地理 自习 化学 生物 体育','班会 历史 自习 自习 社团']
  for j in range(r):
   entries=columns if not j else [str(j)]+items[j-1].split()
   for i,txt0 in enumerate(entries):
    x0=x+(i-2.5)*step;t0=z0+(r-j-.5)*sh
    if i==0 or j==0:box(x0,y-.0101,t0-.46*sh,.976*step,.0021,.91*sh,'mint')
    ink(txt0,x0,y-.014,t0,.674*step if (i or not j) else .23*step,min(sh*.49,step*.336),'noteink' if j<5 else 'mathcyan')
 elif title=='值日表':
  types=['讲台','黑板','门窗','桌椅','走廊','绿植']
  for i in range(4):cell(x-.5*w1+i*w1/3,z0,w*.003,h1)
  for j in range(8):cell(x,z0+h1*j/7,w1,w*.003)
  for j,group in enumerate(['区域']+types):
   for i,lab in enumerate([group,'早读' if j==0 else str(2*j-1)+' 组','放学' if j==0 else str(2*j)+' 组']):
    ink(lab,x+w1*(i-1)/3,y-.014,z0+h1*(6.5-j)/7,.158*w,.057*h,'deepred' if not j else 'noteink')
 elif title in ('学习园地','班务','公约'):
  lines={'学习园地':['课前预习  课后复习','数学  正弦函数','画出一个周期的图像','整理定义域和值域','语文  古诗词诵读','王维  山居秋暝','自主探究  小组互评'],
   '公约':['守时守信','尊重同学','爱护公物','勤学善问','知行合一'],
   '班务':['今日值日','课前整理讲台','开窗通风','课后擦拭黑板','整理桌椅','关好门窗']}[title]
  for i,s in enumerate(lines):
   h2=min(w*.693/len(s),.0462*h);zz=z0+h1*(len(lines)-i-.55)/len(lines)
   wd=len(s)*h2*1.055
   ink(s,x-.352*w+wd/2,y-.014,zz,wd,h2,'deepred'if (i==0 or i==4 and title=='学习园地') else'noteink','song')
   cell(x,zz-.031*h,w*.803,.002*h)
 elif title=='奖状':
  ink('先进集体',x,y-.014,z,w*.397,h*.134,'deepred','kai')
  ink('特发此状  以资鼓励',x,y-.014,z-h*.198,w*.503,h*.058,'board','song')
  hoopXZ(x+w*.247,y-.0144,z-h*.288,h*.086,.002,'red',25)
  star(x+w*.247,y-.015,z-h*.288,h*.052,'red')
 for s in [-1,1]:pin(x+s*.422*w,y-.012,z+.447*h,'mathrust' if head=='red' else 'teal')
