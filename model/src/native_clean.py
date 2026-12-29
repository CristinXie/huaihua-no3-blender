# SPDX-License-Identifier: GPL-3.0-or-later
# Any typeface used during construction has already been converted to polygon contours.
# A library append during draft builds reset temporary vector font counts, while a fresh
# all-native build may keep unused fonts alive until a read/write cycle.
import bpy
def remove_glyph_helpers():
 live=[o.name for o in bpy.data.objects if o.type=='FONT']
 if live:raise RuntimeError('Unconverted lettering: '+repr(live[:12]))
 for f in list(bpy.data.fonts):
  print('Removing unused letterpress helper',f.name,f.users,flush=True)
  bpy.data.fonts.remove(f,do_unlink=True)
 assert len(bpy.data.fonts)==0
remove_glyph_helpers()
if globals().get('__file__','').endswith('native_clean.py'):
 import sys
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=sys.argv[-1],compress=True)
