# SPDX-License-Identifier: GPL-3.0-or-later
def cutstair(x):
 # The section reconstructs its own sliced walls. The two flights retain all twenty-two treads.
 y=155.64;d=5.03;w=GAP-.22;h=LEVEL;z=AZ
 with part('二层至三层 · 上下行、踏步与梯井',col='S   二层教学空间 · 剖视/S4   西梯与转折平台'):
  box(x,158.816,z-.201,GAP,8.994,.206,'chip')
  box(x,155.198,z+.005,GAP,1.257,.01,'floor')
  return_stair(x,y,z+.014,h,w,6.52,11,True,True)
  box(x,162.563,z+h/2-.202,w,.848,.217,'chip')
  box(x,162.967,z-.008,3.415,.279,2.232,'whitewall')
  box(x,162.971,z+2.214,3.421,.31,.081,'marble')
  for xx in [x-1.491,x+1.491]:box(xx,162.989,z+2.268,.415,.266,1.604,'tile2')
  window(x,162.984,z+2.289,2.616,1.423,'glass','darkalu',4,.26,.054,sill=False)
  box(x,162.99,z+3.731,3.451,.283,.143,'tile')
  box(x,162.989,z+3.856,3.471,.317,.041,'cream')
  for yy in [162.718]:
   railing((x-1.538,yy),(x+1.537,yy),z+h/2+.322,.643,'darkalu',1.026,1,'alum')
  # Lowered cheeks show the structure under the returning flight
  box(x-1.616,158.617,z,.164,8.531,2.977,'whitewall')
  box(x-1.61,158.615,z,.213,8.529,1.137,'porcelain')
  box(x-1.61,158.616,z+1.137,.227,8.533,.062,'marble')
  box(x-1.609,158.615,z+2.968,.204,8.542,.046,'cream')
  box(x+1.601,158.724,z,.183,8.74,.623,'porcelain')
  box(x+1.601,158.726,z+.609,.207,8.748,.071,'boardrim')
  # The upper landing ends at the vertical cut, without a floating lintel
  box(x+.847,155.294,z+h-.204,1.529,.696,.218,'floor')
  box(x+.849,154.932,z+h-.188,1.543,.053,.196,'boardrim')
  box(x+.846,154.904,z+h-.096,.439,.029,.072,'slate')
  for i in range(6):box(x+.813,154.895,z+h-.155+i*.021,.469,.021,.008,'pavegrey')
  for xx in [x-1.464]:
   rod((xx,160.671,z+h*.5+.946),(xx,161.763,z+h*.5+.946),.034,'chrome',9)
  stair_joints(x,z+.014,h,True)
  for xx in [x-1.16,x+1.16]:indoor_plant(xx,162.218,z+h/2+.016,.82,'ivory')
  tubepts([(x+.087*cos(t),160.67+.087*sin(t),z+h*.5+.986+.04*cos(t))for t in seq(pi,0,18)],.038,'board',10)
  box(x,155.217,z+.017,3.24,.037,.003,'yellowline')
  box(x,155.293,z+.017,3.24,.051,.004,'slate')
  for y0 in seq(151.831,154.221,5):box(x,y0,z+.003,GAP,.012,.006,'pavegrey')
  for xx in seq(x-1.631,x+1.638,7):box(xx,153.116,z+.004,.009,2.994,.004,'pavegrey')
def section_cladding(x0,x1):
 with part('剖面 · 廊墙、柱头压顶与外缘'):
  w=x1-x0
  terrace(x0,x1,FW,AZ)
  box((x0+x1)*.5,FW-.009,AZ-.201,w,.358,.211,'tile')
  for xx in [x0,x0+BW,x0+2*BW,x1]:
   u=min(x1-.227,max(x0+.227,xx))
   wd=.795 if (x0+.231)<u<(x1-.231) else .441
   box(u,FW-.031,AZ-.061,wd,.578,1.263,'tile2')
   box(u,FW-.319,AZ-.043,wd-.063,.207,1.243,'tile')
   box(u,FW-.074,AZ+1.192,wd+.026,.751,.042,'cream')
  for xx in [AX-CORE-1.07,AX-CORE+1.07]:
   box(xx,FW-.103,AZ,.689,.41,1.199,'tile2')
   box(xx,FW-.103,AZ+1.189,.704,.428,.036,'cream')
def section_labels(x0,x1):
 with part('剖视索引 · 教室和走廊',col='S   二层教学空间 · 剖视/S8   剖面标牌'):
  for q in [-4,-3]:
   x=AX+bay(q);c='navy'if q==-4 else 'darkwood'
   box(x,FW-.229,AZ+.261,2.911,.077,.511,c)
   box(x,FW-.277,AZ+.261,2.919,.031,.032,'boardrim')
   txt('204   数学' if q==-4 else '203   语文',x,FW-.284,AZ+.532,2.096,.274,'paper','bold',.016)
   for xx in [x-1.165,x+1.162]:rod((xx,FW-.269,AZ+.526),(xx,FW-.3,AZ+.526),.031,'gold',11)
   with frame(x+(.81 if q==-3 else 0.),153.218,AZ+.009):
    slab(rounded(0,0,1.159,.469,.051,6),.002,.003,'pavegrey')
    txt('204' if q==-4 else '203',0,0,.008,.738,.261,'paper','bold',.002,flat=True)
  x=AX-CORE
  box(x,FW-.229,AZ+.243,.969,.136,.542,'teal')
  txt('西梯',x,FW-.318,AZ+.518,.672,.253,'paper','bold',.02)
  with frame(x,153.643,AZ+.009):
   slab(rounded(0,0,1.283,.465,.047,5),.0,.004,'pavegrey')
   txt('西梯',-.112,.0,.0061,.612,.249,'paper','bold',.002,flat=True)
   quad(.381,-.069,.0061,.064,.154,'paper')
   slab([(.258,.0),(.384,.16),(.506,.0)],.0062,.0,'paper')
