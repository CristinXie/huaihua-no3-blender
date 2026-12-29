# SPDX-License-Identifier: GPL-3.0-or-later
# Third second-floor classroom. Surface treatments informed by public photos.
# Courseware is independent vector geometry, not a bitmap or a linked photograph.
def multimedia():
 oldstate=RNG.getstate();RNG.seed(1958202)
 material('sunfold','遮光帘 · 姜黄','C38C44',.82,noise=(4.5,'E7BD63'),bump=(184.,.002,.16))
 material('foldlight','透光帘 · 琥珀','E0AD54',.85,noise=(6.4,'FBE4A1'),bump=(191.,.002,.15),emit=.161)
 material('media','教学一体机 · 白光','DFEAF9',.409,.04,emit=1.387,spec=.136)
 material('mediahead','课件 · 海蓝','13436D',.458,emit=.431,spec=.103)
 material('mediasky','课件 · 湖色','2173A6',.476,emit=.799,spec=.128)
 material('medialine','课件 · 薄荷','9FCBCC',.471,emit=1.04,spec=.095)
 material('mediaorange','课件 · 柿红','E5572E',.461,emit=.838,spec=.089)
 material('medialime','课件 · 水青','2BA68C',.514,emit=.818,spec=.103)
 material('seagreen','墙裙 · 淡瓷绿','81C6B5',.406,noise=(2.3,'BDE0CC'),coat=.162)
 material('stagecloth','讲台布 · 浅米','C6B190',.827,noise=(56.,'E8D7B8'),bump=(128.,.001,.09))
 zone(colA(2,'202  多媒体英语课 /屏幕与讲台'))
 with frame(AX+bay(-2),158.73,AZ,-90):
  # Integrated screen with sliding acoustic green boards
  with part('202 · 推拉式双翼绿板与触控屏'):
   box(0,4.388,.009,8.471,.046,1.132,'seagreen')
   for z in [.322,.622,.922,1.126]:
    box(0,4.362,z,8.411,.004,.004,'frost')
   for x in seq(-4.2,4.2,15):box(x,4.36,.023,.004,.004,1.114,'frost')
   box(0,4.354,1.142,8.44,.044,.031,'mint')
   box(0,4.292,1.072,5.197,.096,1.553,'board')
   box(0,4.225,1.094,5.086,.047,1.487,'black')
   for x in [-2.593,2.593]:
    box(x,4.233,1.056,.061,.187,1.586,'bronze')
    box(x,4.134,1.057,.017,.017,1.565,'boardrim')
   for z in [1.036,2.575]:
    box(0,4.213,z,5.231,.158,.065,'bronze')
    for i in [-1,1]:box(0,4.137,z+.027+i*.023,5.231,.031,.011,'boardrim')
   box(0,4.097,1.008,5.239,.174,.047,'brass')
   box(0,4.015,1.046,5.232,.023,.023,'boardrim')
   box(0,4.189,1.112,2.478,.045,1.427,'rubber')
   box(0,4.157,1.176,2.337,.024,1.312,'media')
   for i in range(8):
    u=-.852+i*.044
    box(u,4.157,1.131,.028,.016,.018,'steel')
   rod((1.094,4.168,1.141),(1.094,4.149,1.141),.007,'lamp',10)
   for i in range(2):
    x=.721+.173*i
    rod((x,4.088,1.064),(x+.143,4.088,1.064),.008,'iron'if i else'cream',9)
    rod((x,4.088,1.064),(x+.012,4.088,1.064),.009,'red',9)
   for sg in [-1,1]:
    x=sg*1.896
    box(x,4.201,1.105,1.304,.089,1.467,'boardrim')
    box(x,4.147,1.141,1.233,.037,1.395,'blackboard')
    for dx in [-.534,.534]:box(x+dx,4.102,1.674,.041,.064,.207,'bronze')
    for i in range(5):
     xx=sg*1.583+i*.109-.205
     rod((xx,4.084,1.067),(xx+.09,4.092,1.065),.0085,pick(['chalk','paper','mint','ivory']),8)
    if sg<0:box(-2.243,4.091,1.062,.184,.092,.047,'darkalu')
   for x,ls in [(-1.886,['演讲技巧','开场问候','介绍主题','邀请提问']),(1.89,['Welcome','to our','school!'])]:
    for i,t in enumerate(ls):
     txt(t,x,4.121,2.29-i*(.298 if x<0 else .343),.828 if i==0 else (.736 if x<0 else [.822,.638,.714][i]),.142 if x<0 else .181,'ivory' if not i else'paper','kai',.004)
    box(x,4.115,2.138,.852,.008,.008,'ivory')
   flagboard(0,4.392,3.029,.818)
   signrow('壮志在心中',-1.582,4.391,2.898,.364,.246,'deepred','kai',.019)
   signrow('谁与我争锋',1.58,4.391,2.898,.364,.246,'deepred','kai',.019)
   for s in [-1,1]:
    wallfan(s*3.553,4.342,2.766)
    box(s*2.946,4.261,2.48,.277,.237,.471,'iron')
    for h0,r0 in [(2.642,.096),(2.835,.047)]:
     rod((s*2.946,4.133,h0),(s*2.946,4.106,h0),r0,'black',24,.954*r0)
     rod((s*2.946,4.116,h0),(s*2.946,4.091,h0),.61*r0,'steel',24,.227*r0)
   wallclock(3.231,4.351,2.232,.194)
   box(0.,4.105,2.647,2.629,.146,.043,'pipe')
   box(0.,4.104,2.637,2.591,.096,.014,'tube')
   for x in [-1.,1.]:rod((x,4.107,2.669),(x,4.413,2.669),.0147,'steel')
  # A separately replaceable bilingual oral English presentation.
  with part('202 · 课件  /  Welcome to our school'):
   def shape(x,z,w,h,c):box(x,4.14,z-h*.5,w,.003,h,c)
   shape(-1.135,1.832,.044,1.309,'mediasky')
   shape(-.855,2.326,.365,.091,'mediahead')
   ink('SPEAKING   01',-.855,4.135,2.326,.298,.044,'media')
   shape(-.791,1.47,.472,.01,'medialine')
   ink('Welcome to',-.53,4.136,2.098,1.033,.142,'mediahead','bold')
   ink('our school!',-.557,4.136,1.875,.976,.152,'mediasky','bold')
   ink('英语演讲  /  介绍我们的校园',-.573,4.136,1.659,.898,.061,'mediahead')
   ink('A short tour of Huaihua No. 3 Middle School',-.396,4.135,1.339,1.262,.048,'mediahead')
   # Draw the twin-towered teaching building at a very small scale.
   x=.553;z=1.601
   rod((.795,4.133,2.143),(.795,4.129,2.143),.166,'mediaorange',42)
   for k in range(5):
    u=.078+k*.209;h0=[.174,.309,.421,.372,.239][k]
    box(u,4.127,z,.168,.005,h0,'medialine')
   for k in range(2):
    xx=x+(-1 if k==0 else 1)*.259
    box(xx,4.119,z,.331,.003,.343,'mediasky')
    for j in range(4):
     box(xx,4.115,z+.042+j*.078,.324,.003,.027,'media')
     for dx in [-.091,0,.091]:box(xx+dx,4.112,z+.036+j*.078,.011,.003,.039,'mediasky')
    box(xx,4.11,z+.334,.348,.003,.035,'mediahead')
   box(x,4.111,z,.224,.003,.413,'medialime')
   for sg in [-1,1]:
    box(x+sg*.08,4.108,z,.069,.003,.469,'mediahead')
    for k in range(4):
     box(x+sg*.08,4.105,z+.141+.062*k,.027,.003,.032,'media')
    box(x+sg*.08,4.105,z+.404,.025,.003,.046,'mediasky')
    for dx in [.14,.267,.403]:
     rod((x+sg*dx,4.101,z+.102),(x+sg*dx,4.097,z+.102),.079,'medialime',20)
     box(x+sg*dx,4.094,z,.011,.003,.102,'mediahead')
   box(x,4.107,z,.103,.003,.107,'mediahead')
   for k in range(3):box(x,4.104,z+.011*k,.238-.029*k,.004,.008,'medialine')
   box(x,4.091,z-.019,1.018,.004,.021,'mediahead')
   ink('HUAIHUA    /    HUNAN',x,4.132,2.342,.731,.04,'mediasky')
  with part('202 · 讲台、课本与实物展台',.0035):
   # oak stage, low lectern and presentation controller
   box(0,3.608,.003,5.561,1.434,.145,'board')
   box(0,3.61,.144,5.595,1.45,.017,'honey')
   for x in seq(-2.647,2.647,19):quad(x,3.612,.162,.004,1.435,'wood')
   box(-.346,3.405,.16,1.716,.678,.122,'darkwood')
   for x in [-1.107,.423]:box(x,3.404,.261,.074,.623,.746,'honey')
   box(-.351,3.19,.266,1.542,.071,.675,'wood')
   box(-.349,3.375,.946,1.852,.727,.073,'wood2')
   box(-.347,3.375,1.019,1.859,.741,.006,'stagecloth')
   # Pleated cotton front on the lectern
   v=[];f=[]
   for j in range(6):
    k=j/5
    for i in range(81):
     t=i/80
     v.append((-1.279+1.861*t,3.009-(.001+.01*k)*cos(16*t*tau)-.011*k,1.025-.338*k+.013*k*cos(t*5*tau)))
   for j in range(5):
    for i in range(80):
     a=j*81+i;f.append((a,a+81,a+82,a+1))
   geom(v,f,'stagecloth',True)
   for j in range(7):
    hardcover(-.967,3.342,1.025+j*.022,.224,.287,.022,rnd(-5,5)+181,3+(j%3),False)
   # Notes, microphone, trackpad and laptop, open with the rear facing the class
   open_notes(-.564,3.304,1.026,175)
   gelpen(-.613,3.252,1.039,179,'red')
   flask(.406,3.179,1.026,'seatcyan',.224,2)
   with frame(.005,3.368,1.026,7.754):
    box(0,0,0,.362,.233,.017,'darkalu')
    box(0,.006,.0169,.329,.121,.002,'iron')
    for i in range(14):
     for j in range(5):box(-.151+.0227*i,.052-.0228*j,.018,.019,.019,.003,'steel')
    box(0,.089,.017,.094,.041,.001,'frost')
    box(.167,.084,.017,.011,.006,.001,'lamp')
    for u,w,h,m in [(.0,.362,.229,'iron'),(.008,.338,.202,'mediasky')]:
     ramp_w=w*.5
     # Hinge and screen faces
     a=-.115+u;b=a-.077
     vs=[(-ramp_w,a,.013),(ramp_w,a,.013),(ramp_w,b,h+.017),(-ramp_w,b,h+.017)]
     geom(vs+[(x,y-.009,z) for x,y,z in vs],BOXF,m)
    box(.0,-.165,.134,.063,.008,.018,'alum')
   box(.276,3.534,1.025,.094,.15,.024,'rubber')
   tubepts([(.271,3.536,1.045),(.28,3.544,1.083),(.305,3.561,1.298),(.28,3.633,1.357),(.254,3.683,1.389)],.0065,'black',10)
   rod((.254,3.683,1.389),(.23,3.742,1.431),.018,'iron',12)
   # Cabinet unit and vertical air conditioner set apart from the rear drapes
   with frame(-3.516,3.934,0):
    box(0,0,0,.567,.437,.098,'steel')
    box(0,0,.078,.561,.437,1.86,'milk')
    box(0,-.223,1.467,.491,.027,.375,'charcoal'if 'charcoal'in MAT else 'darkalu')
    for z in seq(1.515,1.793,8):box(0,-.257,z,.486,.051,.018,'alum')
    box(0,-.221,.982,.096,.032,.312,'iron')
    ink('26',0,-.242,1.188,.063,.041,'lamp')
    box(.152,-.226,1.185,.087,.012,.121,'sky')
    for z in seq(.129,.439,10):box(0,-.224,z,.457,.011,.01,'pipe')
    tubepts([(-.16,.116,.273),(-.33,.251,.231),(-.52,.253,.198),(-.735,.223,.181)],.025,'whitewall',10)
   with frame(3.109,4.079,0):
    box(0,.128,.005,.774,.04,1.572,'board')
    for x in [-.378,.378]:box(x,0,.004,.028,.374,1.589,'wood')
    for j in range(5):box(0,0,.046+.377*j,.778,.399,.032,'honey')
    for row in range(4):
     for i in range(11-row):
      z=.078+.377*row
      w=rnd(.039,.048);x=-.318+.051*i;h=rnd(.22,.329)
      box(x,-.042,z,w,.243,h,pick(BOOK))
      box(x,-.166,z+.634*h,w*.849,.006,.078,'paper')
      box(x,-.167,z+.736*h,w*.741,.01,.009,'red')
     for i in range(3):textbook(.278,-.003,.078+.377*row+.026*i,.135,.236,.026,rnd(-5,3),pick(BOOK),False)
    indoor_plant(-.188,.064,1.598,.492,'porcelain',23)
  with part('202 · 姜黄遮光帘与金属挂环'):
   with frame(-4.047,0,0,90):
    rod((-4.171,0,3.116),(4.171,0,3.116),.021,'chrome',16)
    for j,x0 in enumerate([-4.126,-2.055,.058,2.147]):
     width=[2.011,1.833,1.985,2.028][j];n=13
     vi=[];fs=[];mf=[];cols=n*8+1
     # hung cloth drawn nearly closed, shallow waves and a slightly uneven bottom hem
     for row in range(21):
      u=row/20
      for k in range(cols):
       t=k/(cols-1);a=tau*n*t+u*.158*cos(t*5.32+j)
       gy=-.019-(.052+.009*u)*sin(a)-.031*u*cos(12*t+j*.493)
       gx=x0+t*width+u*.027*sin(4.56*t+j)
       gz=3.147-u*2.94+.011*cos(a*.5)*(u+.569)
       vi.append((gx,gy,gz))
       if k>0 and row>0:
        m=cols*row+k;fs.append((m-1,m,m-cols,m-cols-1));mf.append('sunfold'if row in (1,20) or j==0 else 'foldlight')
     geom(vi,fs,mf,True)
     for i in range(2*n+1):
      u=x0+i*width/(2*n)
      with frame(u,-.012,3.112,90):hoopXZ(0,0,0,.036,.004,'boardrim',14)
     tubepts(vi[-cols:],.003,'boardrim',6)
    for x in [-4.043,-2.104,0,2.114,4.035]:rod((x,0,3.117),(x,.187,3.117),.013,'steel',8)
  with part('202 · 荣誉墙、公告与班级图书角'):
   with frame(0,-4.307,0,180):
    box(0,0,.03,8.341,.034,1.129,'seagreen')
    box(0,-.084,1.039,5.838,.136,1.355,'boardrim')
    box(0,-.167,1.064,5.763,.027,1.287,'blackboard')
    ink('English Corner',-.271,-.187,2.139,2.431,.247,'ivory','kai')
    for x in [-2.336,-1.841,1.781,2.277]:poster(x,-.195,1.723,.42,.62,'paper',None,None,'iron',9)
    ink('Speak with confidence.',-.137,-.19,1.704,2.739,.177,'chalk','kai')
    ink('Listen with care.',-.204,-.19,1.329,2.258,.182,'chalk','kai')
    for k in range(10):
     x=-2.537+.564*k
     box(x,-.023,2.428,.503,.034,.338,'deepred')
     box(x,-.046,2.446,.471,.024,.309,'yellow')
     ink('奖 状',x,-.061,2.647,.221,.08,'red','kai')
     for i in range(3):box(x,-.063,2.498+.029*i,.327-i*.037,.005,.007,'board')
     hoopXZ(x+.121,-.066,2.509,.036,.003,'red',16)
    box(0,-.037,2.842,6.72,.047,.381,'red')
    ink('志存高远    脚踏实地    勤学善思    笃行致远',0,-.068,3.029,5.739,.231,'textgold','kai')
    shared_cabinet(1.063,-.312,0,4)
   for xx in seq(-4.196,4.196,15):line(xx,-4.408,xx,4.415,.001,.0053,'pavegrey')
   for yy in seq(-4.24,4.24,15):line(-4.195,yy,4.195,yy,.0015,.0053,'pavegrey')
   for s in [-1,1]:box(0,4.287*s,.008,8.414,.053,.087,'slate')
  with part('202 · 照明、吊扇与线槽'):
   box(0,0,3.51,8.431,8.782,.018,'whitewall')
   for x in [-2.727,0,2.727]:
    box(x,0,3.477,.053,8.471,.035,'porcelain')
    for y in [-2.747,.022,2.734]:
     fluoro(x,y,3.477,1.271,.083)
     area_light('202 · 灯管',(x,y,3.175),(x,y,.998),24.6,1.239,.281,'FFF9F2',M+'/主楼')
   for xx in [-1.39,1.39]:
    for y in [-1.438,1.516]:
     rod((xx,y,3.514),(xx,y,3.274),.014,'steel',8)
     with frame(xx,y,3.293,rnd(-135,164)):fan(.551,'cream')
   area_light('202 · 反射光',(.0,-.12,2.615),(0,0,3.487),87.31,5.81,4.542,'FFFAED',M+'/主楼')
   area_light('202 · 布帘柔光',(-3.804,0,1.989),(-.464,0,1.278),172.28,1.994,5.994,'FFECCA',M+'/主楼')
   area_light('202 · 屏幕余光',(0,4.039,1.831),(0,.556,.837),17.314,2.247,1.237,'DEEAFF',M+'/主楼')
  zone(colA(2,'202  多媒体英语课 /课桌与学生椅'))
  for j,y in enumerate(seq(-3.009,2.036,7)):
   for i,x in enumerate([-3.338,-2.671,-1.366,-.686,.562,1.231,2.52,3.191]):
    k=j*8+i+1
    with frame(x+rnd(-.007,.009),y,.001,rnd(-1.,1.)):
     inst('desk0',0,0,0,name=f'202 课桌 {k:02d}')
     s=rnd(-3.132,2.863);dx=rnd(-.016,.012);dy=rnd(-.332,-.321)
     inst('chair0',dx,dy,0,s,name=f'202 座位 {k:02d}')
     if k in [1,4,7,15,24]:inst('uniform0',dx,dy,0,s,name=f'202 校服 {k:02d}')
     if k%9!=0:inst(('notes'+str(1+(k*7+i*17)%23)) if (k+i+j)%3 else 'litnotes'+str((k*7)%10),0,0,0,name=f'202 课本与笔记 {k:02d}',col=colA(2,'202  多媒体英语课 /书本与文具'))
     if k in [3,6,10,12,22,24,32,36,46,49,51]:
      inst('bag'+str(k%4),-.536 if i%2==0 else .534,-.097,.003,rnd(-14,16),name=f'202 书包 {k:02d}',col=colA(2,'202  多媒体英语课 /书本与文具'))
 RNG.setstate(oldstate)
def media_at(x,y,z):return(AX+bay(-2)+y,158.73-x,AZ+z)
multimedia()
