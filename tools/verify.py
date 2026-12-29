# SPDX-License-Identifier: GPL-3.0-or-later
"""Read-only checks for the nine-scene Blender 4.3.2 edition. Run with -P."""
import hashlib
from pathlib import Path

import bpy

ROOT = Path(__file__).resolve().parents[1]
KEYS = ("a1", "1", "2", "3", "4", "5", "6", "7", "h8", "h9", "h10", "h11",
        "h12", "h13", "h14", "h15", "a8", "a9", "a10", "h16")


def digest(data):
    # The original packed previews include Blender's temporary file name.
    # Ignore just that JPEG comment. All compressed pixels must match.
    at = data.find(b"Blender:File:")
    if at >= 4 and data[at-4:at-2] == b"\xff\xfe":
        length = int.from_bytes(data[at-2:at], "big")
        data = data[:at-4] + data[at-2+length:]
    return hashlib.sha256(data).digest()


def check_images(data):
    """Compare the packed bytes and their target cameras with the release."""
    assert len(data.images) == len(KEYS)
    images = {int(image.name[:2]): image for image in data.images}
    for index, key in enumerate(KEYS):
        image = images[index]
        assert image.packed_file and image.use_fake_user, image.name
        content = image.packed_file.data
        assert content[:2] == b"\xff\xd8" and min(image.size) >= 798, image.name
        original = ROOT / "previews" / f"HH3-{key}.jpg"
        assert digest(content) == digest(original.read_bytes()), image.name
        scene = data.scenes[image["来自场景"]]
        marker = next(m for m in scene.timeline_markers if m.frame == image["帧号"])
        assert marker.camera and marker.camera.name == image["机位"], marker.name
    for mat in data.materials:
        if mat.use_nodes:
            assert not any(n.type == "TEX_IMAGE" and n.image for n in mat.node_tree.nodes), mat.name
    print("PASS  20 rendered JPEGs match both their source files and cameras")


def check_seats(scene):
    rooms = {100 * floor + room for floor in range(2, 7) for room in range(1, 12)}
    cameras = {m.frame: m.camera for m in scene.timeline_markers if m.camera}
    assert len(cameras) == 190
    assert all(cameras[n]["房号"] == n for n in rooms)
    expected = {(room, index) for room in rooms for index in range(1, 57)}
    desks, chairs = {}, {}
    for obj in scene.objects:
        kind = obj.get("座位部件")
        if kind not in ("课桌", "座椅"):
            continue
        pair = obj["教室"], obj["席号"]
        group = desks if kind == "课桌" else chairs
        assert pair not in group, obj.name
        group[pair] = obj
    assert set(desks) == set(chairs) == expected
    assert all(chairs[k].parent == desks[k] for k in expected)
    print("PASS  55 classroom cameras and 3080 individual desk/chair pairs")


def check_model():
    data, context = bpy.data, bpy.context
    scenes = {int(s.name[:2]): s for s in data.scenes}
    assert len(data.scenes) == 9 and set(scenes) == set(range(1, 10))
    assert context.scene == scenes[8] and context.scene.frame_current == 4
    assert "实景预览" in data.workspaces and len(data.texts) == 15
    assert not any(text.use_module or text.filepath for text in data.texts)
    assert not bpy.utils.blend_paths(absolute=True, packed=False)
    assert not data.libraries and not data.fonts and not data.movieclips and not data.sounds
    assert not bpy.app.autoexec_fail
    print("PASS  9 scenes, 15 embedded guides, no external files or automatic scripts")
    cameras = {s.camera for s in scenes.values()}
    for scene in scenes.values():
        cameras.update(m.camera for m in scene.timeline_markers if m.camera)
    assert None not in cameras and len(cameras) == len(data.cameras) == 264
    for i in (1, 6, 7, 8, 9):
        scene = scenes[i]
        for name in ("知味堂", "桐林书屋", "倒计时 · 291", "左翼 · 科教楼立字",
                     "知味堂 · 左联 · 生如逆旅 一苇以航", "知味堂 · 右联 · 心之所向 素履以往"):
            assert name in scene.objects, (scene.name, name)
    assert any(c.name.startswith("02   高三部入口") and c.all_objects
               for c in scenes[1].collection.children_recursive)
    assert not any(obj.type == "MESH" and not obj.data.polygons for obj in scenes[1].objects)
    print("PASS  264 cameras, courtyard signs, reading room, clock and campus meshes")
    check_images(data)
    check_seats(scenes[1])
    for i, start, end, fps in ((5, 1, 1200, 24), (6, 1001, 2536, 24), (9, 3001, 5000, 25)):
        scene = scenes[i]
        assert (scene.frame_start, scene.frame_end, scene.render.fps) == (start, end, fps)
        assert scene.render.fps_base == 1
    for i, frames in ((1, (1, 8, 9, 10, 125, 204, 301)), (7, range(1, 8)),
                      (8, range(1, 17)), (9, (3001, 3980, 4000, 4001, 4100, 5000))):
        scene = scenes[i]
        context.window.scene = scene
        markers = {m.frame: m.camera for m in scene.timeline_markers if m.camera}
        for frame in frames:
            scene.frame_set(frame)
            expected = frame if i != 9 else (3001 if frame < 4001 else 4001)
            assert scene.camera and scene.camera == markers[expected], (scene.name, frame)
    print("PASS  Timed camera changes and 50 / 64 / 80 second tours")
    print(f"MODEL {len(data.objects)} objects, {len(data.meshes)} meshes, "
          f"{len(data.materials)} materials, {len(data.actions)} actions")


if __name__ == "__main__":
    check_model()
