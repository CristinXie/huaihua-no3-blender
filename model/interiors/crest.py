# SPDX-License-Identifier: GPL-3.0-or-later
"""A small original, cut-paper style guardian lion and pennant for the event title."""
def frontispiece():
 # All artwork is part of the presentation mesh in the local x-z plane.
 a='frLionD';b='frLionS';c='frLionM';d='frLionH';e='frGold'
 def shape(layer,pts,ink0):
  extrudeXZ([(2.593+x*1.021,1.211+z*1.04)for x,z in pts],8.316-.0022*layer,.001,ink0)
 def oval(l,x,z,w,h,ink0,n=24,tilt=0):
  shape(l,[(x+w*u-tilt*v,z+h*v)for u,v in wheel(n)],ink0)
 def stripe(l,x,z,w,h,ink0):
  shape(l,[(x-w,z),(x+w,z),(x+w,z+h),(x-w,z+h)],ink0)
 # Plinth and the ball retained by the forepaw.
 stripe(1,.02,.0,.481,.059,a);stripe(2,-.09,.017,.361,.03,c)
 stripe(2,.02,.061,.435,.051,b);stripe(3,.02,.09,.432,.018,e)
 stripe(3,.02,.114,.465,.028,c)
 oval(4,.157,.326,.235,.198,b,26,-.022)
 oval(5,.139,.39,.167,.218,c,28,.065)
 oval(6,.233,.294,.135,.134,b);oval(7,.22,.274,.098,.119,d)
 oval(6,-.303,.231,.094,.091,a);oval(7,-.317,.243,.078,.077,c)
 oval(8,-.341,.264,.04,.046,d)
 for i in range(4):
  angle=tau*i/4
  oval(9,-.307+.051*sin(angle),.236+.054*cos(angle),.012,.013,b)
 # Front legs, collar, curled tail and bell.
 shape(8,[(-.202,.542),(-.231,.412),(-.315,.363),(-.347,.328),(-.31,.27),(-.259,.284),(-.111,.347),(-.036,.463)],b)
 shape(9,[(-.176,.504),(-.231,.36),(-.283,.32),(-.209,.337),(-.099,.446)],d)
 shape(9,[(-.078,.486),(-.096,.261),(-.156,.209),(-.172,.156),(-.011,.17),(.03,.231),(.069,.444)],a)
 shape(10,[(-.068,.454),(-.056,.261),(-.143,.191),(-.02,.194),(.006,.283),(.016,.409)],d)
 for dx in [-.151,-.106,-.061,.165,.211,.251]:
  oval(12,dx,.175,.027,.035,c);oval(13,dx-.004,.189,.02,.013,e)
 for j in range(14):
  t=j*.51
  oval(8+j%2,.337+(.102-.005*j)*cos(t),.46+(.108-.006*j)*sin(t),.029,.034,b if j%3==0 else d)
 oval(11,-.081,.463,.098,.09,a);oval(12,-.088,.465,.083,.077,c)
 oval(13,-.1,.467,.048,.045,b);star(2.489,8.277,1.695,.031,e,9)
 # Scalloped mane with curls around the forehead, then brow and muzzle.
 oval(14,-.061,.676,.251,.236,a,36)
 for j in range(21):
  t=-1.625+j*(4.18/20.)
  x=-.052+.218*cos(t);z=.694+.202*sin(t)
  oval(15,x,z,.064,.057,b);oval(16,x-.012,z+.006,.042,.037,d)
  oval(17,x-.003,z+.002,.025,.022,c);oval(18,x-.011,z+.006,.013,.011,e)
 shape(17,[(-.293,.787),(-.247,.876),(-.113,.882),(-.033,.841),(.061,.833),(.089,.773),(-.001,.697),(-.031,.59),(-.137,.537),(-.269,.597),(-.313,.732)],c)
 for x in [-.254,-.108]:
  oval(18,x,.736,.073,.065,a);oval(19,x-.012,.749,.058,.051,e)
  oval(20,x-.019,.737,.029,.032,a);oval(21,x-.028,.751,.011,.011,'frPinklit')
  oval(22,x-.007,.819,.087,.027,d,16,-.009)
 oval(19,-.225,.64,.142,.086,d)
 oval(20,-.217,.598,.107,.06,a);oval(21,-.21,.564,.085,.019,'frRed')
 for x in [-.294,-.166]:
  shape(22,[(x-.013,.635),(x+.016,.635),(x+.004,.587)],e)
 oval(23,-.265,.669,.103,.038,b);oval(24,-.288,.681,.06,.021,a)
 for x in [-.214,-.19,-.167,-.142]:oval(21,x,.532,.019,.041,d,16,.007)
 # A pair of small flying birds printed opposite the pennant.
 for x,z,w in [(2.328,3.965,.146),(2.784,4.096,.204)]:
  points=[(-1,.285),(-.34,.187),(-.019,-.045),(.568,.517),(1.,.582),(.464,.306),(.045,-.368),(-.366,-.02)]
  extrudeXZ([(x+i*w,z+j*w)for i,j in points],8.324,.004,'frRed')
