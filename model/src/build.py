# SPDX-License-Identifier: GPL-3.0-or-later
"""Huaihua No. 3 middle school, scale in metres. Geometry generated directly in Blender."""
import os,sys,time,json,random,math,bpy,bmesh,numpy as np
from math import sin,cos,tan,radians,degrees,sqrt,pi,tau,atan2,floor,ceil,hypot
from mathutils import Vector, Matrix, Euler, Quaternion,geometry
from pathlib import Path
from contextlib import contextmanager
from functools import lru_cache
T0=time.monotonic()
ROOT=Path(__file__).resolve().parents[1]
SRC=ROOT/'src'
ASSETS=ROOT/'assets'
OUT=ROOT.parent/'Huaihua3'
TEST=ROOT/'test'
ARGS=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
def arg(name,default=None):
 if name in ARGS: return ARGS[ARGS.index(name)+1]
 return default
def log(*a):print('HH3 | %6.2fs |'%(time.monotonic()-T0),*a,flush=True)
def run(part):
 p=SRC/(part+'.py');log('构建',part)
 exec(compile(p.read_text(encoding='utf8'),str(p),'exec'),globals())
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='怀化三中 · 迎丰中路校区'
sc.unit_settings.system='METRIC';sc.unit_settings.length_unit='METERS'
sc.render.engine='CYCLES'
sc.render.film_transparent=False
sc.render.image_settings.file_format='PNG'
sc.render.image_settings.color_mode='RGB'
sc.render.image_settings.color_depth='8'
sc.render.resolution_x=2560;sc.render.resolution_y=1600
sc.render.resolution_percentage=100
sc.cycles.use_denoising=True
sc.cycles.samples=48
sc.cycles.max_bounces=6
sc.cycles.transparent_max_bounces=10
sc.cycles.diffuse_bounces=3
sc.cycles.glossy_bounces=3
sc.cycles.transmission_bounces=3
sc.cycles.sample_clamp_indirect=4.0
sc.cycles.adaptive_threshold=.027
sc.cycles.use_adaptive_sampling=True
sc.cycles.use_light_tree=True
sc.cycles.preview_samples=16
sc.cycles.use_preview_denoising=True
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=0
sc.render.filepath='//renders/HH3_'
random.seed(1958)
RNG=random.Random(1958)
def pick(seq):return RNG.choice(seq)
def rnd(a,b):return RNG.uniform(a,b)
def seq(a,b,n):return [a+(b-a)*i/max(n-1,1) for i in range(n)]
def getcol(s):
 if not s:return sc.collection
 if s in COLS:return COLS[s]
 parent,_,name=s.rpartition('/')
 c=bpy.data.collections.new(name)
 getcol(parent).children.link(c);COLS[s]=c
 if not parent:c.color_tag='COLOR_%02d'%((sum(map(ord,name[:2]))%8)+1)
 elif parent in COLS:c.color_tag=COLS[parent].color_tag
 return c
COLS={}
TOP='00   场地与基座'
A='01   教学楼  |  双塔主楼'
B='02   中心广场与半月池'
C='03   科教楼  |  天文圆顶'
D='04   图书馆  |  弧形翼楼'
E='05   体育场与风雨跑道'
F='06   多功能体育馆'
G='07   高三部  |  红楼组团'
H='08   生活区与后山'
I='09   校门与入校大道'
J='10   树木与花园'
K='11   周边街道与铁路'
L='12   日照与相机'
M='13   室内照明'
N='14   展示环境'
for i,nm in enumerate([TOP,A,B,C,D,E,F,G,H,I,J,K,L,M,N]):
 getcol(nm).color_tag='COLOR_%02d'%([8,4,5,4,4,2,2,1,7,3,5,8,6,6,8][i])
here=TOP
def zone(name):
 global here
 here=name
 getcol(name)
def link(o,col=None):
 getcol(col or here).objects.link(o)
 return o
def unlinked(data,name):return bpy.data.objects.new(name,data)
def empty(name,xyz=(0,0,0),col=None):
 o=link(unlinked(None,name),col);o.empty_display_type='PLAIN_AXES';o.empty_display_size=.45;o.location=xyz
 return o
def selectgroup():
 return here.split('/')[0]
for m in ('materials','finishes','geom','components','letter','site','school','classroom','literature','multimedia','interior','court','science','auditorium','library','track','sports','senior','gate','street','terrain','living','dorm_example','hill','garden','canteen','rail','vehicles','crown','green','cameras','weather','horizon','section','finish'):
 if (SRC/(m+'.py')).exists():run(m)
 if arg('--until','')==m:break
log('完成',len(sc.objects),'objects',len(bpy.data.meshes),'meshes',len(bpy.data.materials),'materials')
