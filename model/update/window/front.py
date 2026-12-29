# SPDX-License-Identifier: GPL-3.0-or-later
"""Inspect thin glass specifically on the north face of the bookshop.
The shop's independent material leaves the dining hall's entrance unchanged."""
import bpy,sys
from pathlib import Path
W=Path(__file__).resolve().parent
D=bpy.data;C=bpy.context
inp=sys.argv[sys.argv.index('--')+1:]
def storefront(grade):
 o=next(o for o in D.objects if o.name.startswith('桐林书屋 · 白色橱窗框'))
 i=next(i for i,s in enumerate(o.material_slots)if 'shopGlass' in s.material.name)
 if grade==0:return
 m=o.data.materials[i].copy();m.name='书屋临街橱窗 · 镀膜色与树影  ·  shopGlass'
 o.data.materials[i]=m
 tree=m.node_tree;n=tree.nodes;l=tree.links.new
 n.clear()
 def node(key,label,x,y):
  a=n.new('ShaderNode'+key);a.label=label;a.location=(x,y);return a
 def adjust(op,x,y,input,value,label=''):
  a=node('Math',label,x,y);a.operation=op;l(input,a.inputs[0]);a.inputs[1].default_value=value;return a.outputs[0]
 # A thin pane: use outward and inward view angles symmetrically, avoiding total reflection on the room side.
 factor={1:(.687,.425,.86,.72,.083),2:(.507,.31,.759,.84,.064),3:(.375,.236,.67,.89,.051),4:(.555,.381,.782,.94,.034),5:(.574,.308,.683,.381,.049),6:(.502,.283,.534,.347,.059),7:(.637,.377,.714,.518,.053)}[grade]
 clear,slant,tint,gloss,rough=factor
 coords=node('NewGeometry','同一面玻璃的两侧',-1363,306)
 weight=node('LayerWeight','视线与法线夹角',-1369,-58)
 weight.inputs['Blend'].default_value=.5
 ray=node('LightPath','保持室内天光',-1359,-336)
 smooth=adjust('POWER',-1097,-58,weight.outputs['Facing'],2.25,'掠射角反光')
 density=node('MapRange','玻璃透光率',-881,-53);l(smooth,density.inputs[0])
 density.inputs[3].default_value=clear;density.inputs[4].default_value=slant
 shadow=adjust('MULTIPLY',-869,-382,ray.outputs['Is Shadow Ray'],.84,'采光')
 amount=node('Math','橱窗透光',-412,-119);amount.operation='MAXIMUM';l(shadow,amount.inputs[0]);l(density.outputs[0],amount.inputs[1])
 micro=node('TexNoise','玻璃细微起伏',-1070,394)
 micro.inputs['Scale'].default_value=3.4;micro.inputs['Detail'].default_value=1.72;micro.inputs['Roughness'].default_value=.6
 l(coords.outputs[0],micro.inputs[0])
 bump=node('Bump','表面波纹',-824,368);l(micro.outputs[0],bump.inputs['Height'])
 bump.inputs['Strength'].default_value=.148;bump.inputs['Distance'].default_value=.0028
 ref=node('BsdfAnisotropic','树木和门廊的倒影',-400,368)
 ref.inputs['Color'].default_value=(gloss*.911,gloss*.969,gloss,1)
 ref.inputs['Roughness'].default_value=rough;l(bump.outputs[0],ref.inputs['Normal'])
 base=node('BsdfTransparent','略带冷绿的薄玻璃',-399,60)
 base.inputs['Color'].default_value=(tint*.904,tint,tint*.986,1.)
 mix=node('MixShader','反光和透射',-78,178)
 l(amount.outputs[0],mix.inputs[0]);l(ref.outputs[0],mix.inputs[1]);l(base.outputs[0],mix.inputs[2])
 out=node('OutputMaterial','橱窗',195,178);l(mix.outputs[0],out.inputs['Surface'])
 o['橱窗']='三个橱窗和双扇玻璃门单独调色，掠射时可见树影。'
 print('WINDOW',grade,m.name,len(m.node_tree.nodes),sum(p.material_index==i for p in o.data.polygons),flush=True)
def check(g,shot):
 grade=int(g);storefront(grade)
 s=C.scene;r=s.render
 cam=next(o for o in s.objects if o.type=='CAMERA'and o.name.startswith({7:'07 · 07',8:'08 · 08',11:'08 · 11',14:'08 · 14'}[shot]))
 s.camera=cam
 r.resolution_x=1368 if shot==7 else 1824;r.resolution_y=1824 if shot==7 else 1368
 r.resolution_percentage=88 if shot==7 else 42
 r.use_border=True;r.use_crop_to_border=True
 r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y={7:(.302,.722,.431,.589),8:(.0,.353,.18,.82),11:(.18,.61,.147,.556),14:(.647,1.,.22,.791)}[shot]
 s.cycles.samples=6 if shot==7 else 5
 r.filepath=str(W/f'window-{g}-{shot}.png')
 bpy.ops.render.render(write_still=True)
 print('TESTED',g,shot,flush=True)
if '--save'in inp:
 assert Path(D.filepath).name=='season.blend'
 assert not D.libraries and C.scene.name.startswith('08  ')and len(D.actions)==646
 C.view_layer.update()
 storefront(int(inp[0]))
 exec((W/'bark.py').read_text(encoding='utf8'),globals())
 exec((W/'steps.py').read_text(encoding='utf8'),globals())
 repaint()
 step_covers()
 C.view_layer.update()
 assert all(D.objects['书屋门前 · 三阶石材、踏步封边与防滑细槽'].name in scene.objects for scene in D.scenes if scene.name[:2] in ('01','06','07','08'))
 assert not bpy.utils.blend_paths(absolute=True,packed=False)
 C.preferences.filepaths.save_version=0
 tmp=Path(D.filepath).parent/'glass_stage.blend';dest=Path(D.filepath).parent/'storefront.blend'
 bpy.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=False)
 assert tmp.stat().st_size>224000000
 tmp.replace(dest)
 print('COMPLETED',dest,dest.stat().st_size,flush=True)
else:
 for grade in inp[1:]:
  check(grade,int(inp[0]))
