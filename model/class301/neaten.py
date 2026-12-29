# SPDX-License-Identifier: GPL-3.0-or-later
# Retire unused grouping nodes after associating all uniform jackets with
# the chairs. This never removes an object or any collection with contents.
import bpy
for iempty in range(4):
 unfilled=[q for q in bpy.data.collections if not q.children and not q.objects and not q.use_fake_user]
 if not unfilled:break
 print('EMPTY GROUPS',[q.name for q in unfilled],flush=True)
 bpy.data.batch_remove(unfilled)
