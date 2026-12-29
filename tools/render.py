# SPDX-License-Identifier: GPL-3.0-or-later
"""Render a single camera view to a new PNG. Run after opening a .blend file."""
import argparse
from pathlib import Path
import sys

import bpy


def main():
    parser = argparse.ArgumentParser(description="按场景和帧号渲染一张 PNG")
    parser.add_argument("--scene", type=int, default=1)
    parser.add_argument("--frame", type=int, default=8)
    parser.add_argument("--width", type=int, default=1024)
    parser.add_argument("--samples", type=int, default=12)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
    scenes = {int(s.name[:2]): s for s in bpy.data.scenes if s.name[:2].isdigit()}
    if args.scene not in scenes:
        parser.error("请先打开校园工程，并选取 01–09 中的一个场景")
    scene = scenes[args.scene]
    if not scene.frame_start <= args.frame <= scene.frame_end:
        parser.error(f"当前场景范围为 {scene.frame_start}–{scene.frame_end} 帧")
    if not (16 <= args.width <= 16384 and 1 <= args.samples <= 4096):
        parser.error("宽度限 16–16384 像素，采样数限 1–4096")
    path = args.out or Path("renders") / f"HH3-{args.scene:02d}-{args.frame:04d}.png"
    path = path.expanduser().resolve()
    if path.exists() or path.suffix.lower() != ".png" or "#" in str(path):
        parser.error("请选择尚不存在、路径不含井号的 PNG 文件")
    path.parent.mkdir(exist_ok=True, parents=True)
    bpy.context.window.scene = scene
    scene.frame_set(args.frame)
    bpy.context.view_layer.update()
    if not scene.camera:
        parser.error("该帧没有活动摄影机")
    settings = scene.render
    settings.resolution_y = round(args.width * settings.resolution_y / settings.resolution_x)
    settings.resolution_x = args.width
    settings.resolution_percentage = 100
    settings.image_settings.file_format = "PNG"
    settings.image_settings.color_mode = "RGB"
    settings.image_settings.color_depth = "8"
    settings.use_file_extension = False
    settings.filepath = str(path)
    settings.use_stamp = False
    settings.use_stamp_filename = False
    if settings.engine == "CYCLES":
        scene.cycles.samples = args.samples
        scene.cycles.adaptive_min_samples = min(scene.cycles.adaptive_min_samples, args.samples)
        # Some Linux distribution builds ship Cycles without OpenImageDenoise.
        import _cycles
        scene.cycles.use_denoising = bool(getattr(_cycles, "with_openimagedenoise", False))
        if not scene.cycles.use_denoising:
            print("OpenImageDenoise unavailable, rendering without denoising", flush=True)
    result = bpy.ops.render.render(write_still=True, scene=scene.name)
    if "FINISHED" not in result or not path.is_file():
        raise RuntimeError("渲染未完成")
    print(f"RENDER {scene.name} / {args.frame} / {scene.camera.name} → {path}")


if __name__ == "__main__":
    main()
