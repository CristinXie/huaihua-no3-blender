# SPDX-License-Identifier: GPL-3.0-or-later
def reading_area(f,h):
 with part(tag+' · 采光厅顶灯与窗下散射'):
  for a in [-2.14,2.14]:
   for b in [146.832,149.801]:pendant(a,b,h-.201,0,42 if f<=3 else 0)
  if f in [2,3]:area_light(tag+' · 采光厅天光',(0,145.197,1.923),(0,151.53,1.491),165,6.238,1.497,'E0F2FF')
 # A conventional open reading corner is a proposed use for the window bay.
 if f==2:
  with part(tag+' · 两张临窗阅览桌与十二把木椅',.0021):
   for j in [-1,1]:
    with frame(j*1.692,148.248,.007):
     slab(rounded(0,0,1.277,2.57,.055,4),.726,.049,'honey')
     slab(rounded(0,0,1.281,2.577,.054,4),.718,.013,'darkwood')
     for t in (-1,1):
      for u in (-1,1):
       box(t*.469,u*1.162,0,.068,.071,.722,'darkalu')
       box(t*.469,u*1.162,.014,.076,.078,.068,'brass')
      box(t*.47,0,.628,.039,2.335,.084,'darkalu')
      box(0,t*1.155,.108,.919,.039,.039,'darkalu')
      for y in (-.816,.0,.816):
       chair(t*.91+rnd(-.04,.04),y+rnd(-.019,.019),0,t*90+rnd(-3.4,3.4))
      box(.0,t*1.011,.776,.066,.105,.011,'brass')
      box(0,t*1.011,.788,.032,.047,.317,'darkalu')
     box(0,0,.788,.018,2.122,.268,'linen')
     box(0,0,1.048,.042,2.137,.025,'brass')
     box(0,0,.794,.032,2.145,.022,'honey')
     for yy in (-.933,.933):
      cyl(0,yy,1.066,.019,.199,'darkalu',11)
     box(0,0,1.259,.088,2.121,.042,'teal')
     for u in (-1,1):
      rod((u*.029,-1.045,1.253),(u*.029,1.046,1.253),.0087,'tube',9)
  with part(tag+' · 书页、杯子与便签'):
   for j in [-1,1]:
    for t in [-1,1]:
     for row,yy in enumerate((147.453,148.248,149.04)):
      with frame(j*1.692+t*.354,yy,.784,t*90):
       if (j+t+row)%3:pages(.044,-.074,0,rnd(-4,6))
       else:volume(.044,-.065,0,a=rnd(-8,2))
       if row!=1:
        for i in range(2+(row==0)):volume(-.256,.022,i*.023,a=rnd(-9,6))
       if j*t+row>0:thermos(.263,.102,0,pick(['navy','teal','red','slate']))
       if row==1:
        for i in range(4):box(.226,.136,.0031*i,.096,.093,.0031,'cream')
   for xx in (-1.692,1.692):
    for yy in [146.949,149.547]:
     with frame(xx,yy,0,0 if yy<148 else 180):
      box(0,0,.59,.564,.031,.12,'teal')
      for rr in [-.211,.211]:box(rr,.007,.681,.023,.024,.059,'brass')
      ink('阅 读 桌',0,-.0167,.651,.31,.067,'paper')
  with part(tag+' · 窗下通长矮书架'):
   low_shelf(-1.953,145.344,.012,3.438,2,180)
   low_shelf(1.692,145.344,.012,3.748,2,180)
   for xx in (-3.459,0.,3.392):indoor_plant(xx,145.351,.718,.676,'ivory',29)
   for off in [-2.662,-1.554,.815,2.651]:
    for j in range(3):volume(off,145.361,.722+j*.023,a=rnd(-16,8))
  with part(tag+' · 过刊、自然和人文架'):
   for a in (-1,1):
    with frame(a*2.839,150.728,.0,180):
     low_shelf(0,0,.008,1.721,3)
     indoor_plant(-.645*a,.008,1.028,.81,'ivory',23)
     for i in range(3):volume(.635*a,.003,1.024+i*.023,a=rnd(-8,5))
     for xx in (-.317,.317):cyl(xx,0,1.017,.011,.25,'brass',10)
     framed_board(0,-.014,1.264,.803,.192,'teal' if a<0 else 'navy','alum')
     ink('文学与写作'if a<0 else'自然与科学',0,-.05,1.261,.571,.104,'paper')
   for side in (-1,1):
    indoor_plant(side*3.491,146.061,.01,1.45,'ivory',35)
  with part(tag+' · 阅读角楣牌与格栅'):
   box(0,151.129,h-.513,7.913,.33,.309,'tile2')
   with frame(0,151.316,0,180):
    box(0,.001,h-.592,3.589,.091,.439,'wood2')
    box(0,-.056,h-.537,3.528,.033,.354,'darkwood')
    for x0 in (-1.526,1.526):
     box(x0,-.087,h-.495,.012,.029,.241,'brass')
     for k in [-1,1]:box(x0+k*.063,-.088,h-.452,.008,.031,.157,'brass')
    signrow('阅读角',0,-.083,h-.37,.55,.297,'paper','kai',.017)
  for sx in [-1,1]:area_light(tag+' · 长桌灯',(sx*1.692,148.248,1.24+0.007),(sx*1.692,148.248,.777),8.7,.164,1.91,'FFF0D1')
 elif f in (1,3,4,5,6):
  with part(tag+' · 窗间休息凳'):
   for yy in [146.565,149.586]:
    for sx in (-1,1):
     with frame(sx*3.496,yy,0,sx*90):
      for j in (-1,1):
       box(j*.69,0,.015,.075,.337,.386,'granite')
      for t in [-.191,-.095,0,.095,.191]:box(0,t,.392,1.897,.088,.045,'honey')
      for j in (-1,1):box(j*.678,-.195,.421,.042,.041,.364,'darkalu')
      for zz in (.575,.692):box(0,-.182,zz,1.901,.041,.094,'honey')
   for xx in [-2.811,2.811]:indoor_plant(xx,145.77,.008,1.422,'ivory',22)
