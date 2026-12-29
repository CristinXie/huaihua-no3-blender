#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-or-later
"""Build the nine-scene edition in a clean output directory. No network access."""
from argparse import ArgumentParser
from pathlib import Path
import hashlib
import os
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parent
FINAL = "HH3-Edition-Photos"
BASE = "HH3-Edition"
# Each process opens a native Blender file produced by the preceding named step.
# The first scene also feeds the animated tour and the classroom cutaway.
PLAN = [
    ("site", None, "src/build", "--native"),
    ("studio", "site", "studio/create"),
    ("walk", "site", "walk/build_walk"),
    ("section", "studio", "floor/select"),
    ("floor", "section", "floor/assemble"),
    ("wings", "studio", "upgrade/core"),
    ("geography", "wings", "geography/build"),
    ("inside", "geography", "interiors/build"),
    ("seating", "inside", "teaching/build", "--campus"),
    ("classrooms", "seating", "class301/build"),
    ("combined", "classrooms", "main/integrate"),
    (BASE, "combined", "guided/make"),
    ("locked", BASE, "update/real", "--master", "--preflight"),
    ("refined", "locked", "update/refine/revise"),
    ("campus", "refined", "update/refine/foreground", "1", "--publish"),
    ("courtview", "campus", "update/refine/courtfinish", "1", "--save"),
    ("season", "courtview", "update/weather/rejoin"),
    ("storefront", "season", "update/window/front", "6", "--save"),
    ("junction", "storefront", "update/window/place"),
    ("arrival", "junction", "update/journey/attach"),
    ("welcome", "arrival", "update/hall/fitout", "N"),
    (FINAL, "welcome", "update/album", "--jpg", ROOT/"previews", "--tag", "HH3"),
]


def blender_path():
    options = [os.environ.get("BLENDER_BIN"), shutil.which("blender"),
               "/Applications/Blender.app/Contents/MacOS/Blender"]
    if os.name == "nt":
        parent = Path(os.environ.get("ProgramFiles", "C:/Program Files")) / "Blender Foundation"
        options += sorted(parent.glob("Blender 4.3*/blender.exe"), reverse=True)
    return next((str(p) for p in options if p and Path(p).is_file()), "blender")


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(part)
    return digest.hexdigest()


def main():
    p = ArgumentParser(description="从源码离线生成怀化三中实景版，推荐 Blender 4.3.2。")
    p.add_argument("--blender", default=blender_path(), help="Blender 可执行文件路径")
    p.add_argument("--folder", type=Path, default=ROOT/"build", help="新建输出目录，默认为 build")
    p.add_argument("--threads", type=int, default=4, help="CPU 线程数")
    p.add_argument("--resume", action="store_true", help="从未修改的上次构建断点恢复")
    p.add_argument("--keep", action="store_true", help="保留所有中间 .blend 文件")
    p.add_argument("--verify", action="store_true", help="只检查输出目录里的成品")
    args = p.parse_args()
    exe = shutil.which(args.blender)
    if not exe:
        p.error("请用 --blender 指定可执行文件")
    if args.threads < 1:
        p.error("请使用正整数线程数")
    if args.resume and args.verify:
        p.error("--verify 与 --resume 不可同时使用")
    folder = args.folder.expanduser().resolve()
    logs = folder/"logs"
    if args.verify:
        if not (folder/(FINAL+".blend")).is_file():
            p.error("找不到 " + str(folder/(FINAL+".blend")))
    elif not args.resume and folder.exists() and any(folder.iterdir()):
        p.error("目录已包含文件。请指定新的 --folder 或用 --resume 继续未完成的构建")
    elif args.resume and not (logs/"progress.txt").is_file():
        p.error("找不到可恢复的进度记录")
    logs.mkdir(exist_ok=True, parents=True)
    paths = {step[0]: folder/(step[0]+".blend") for step in PLAN}
    env = dict(os.environ, PYTHONUTF8="1", OPENBLAS_NUM_THREADS="1",
               OMP_NUM_THREADS=str(args.threads), PYTHONDONTWRITEBYTECODE="1")

    def run(label, source, script, *flags):
        output = logs/(label+".log")
        cmd = [str(Path(exe).resolve()), "-b", "--factory-startup", "--disable-autoexec",
               "-t", str(args.threads)]
        if source:
            cmd.append(str(paths[source]))
        cmd.extend(["--python-exit-code", "1", "-P", str(script), "--"])
        print(time.strftime("%H:%M:%S"), label, "→", output.name, flush=True)
        with output.open("wb") as log:
            status = subprocess.run(cmd + list(map(str, flags)), cwd=folder,
                                    env=env, stdout=log, stderr=subprocess.STDOUT)
        if status.returncode:
            print("\n".join(output.read_text(encoding="utf-8", errors="replace").splitlines()[-20:]),
                  file=sys.stderr)
            raise SystemExit(f"Blender 退出码 {status.returncode}，详细日志见 {output}")

    progress = logs/"progress.txt"
    # Retain a checkpoint until every consumer has finished using it.
    order = {stage[0]: i for i, stage in enumerate(PLAN)}
    last_use = {stage[1]: i for i, stage in enumerate(PLAN) if stage[1]}
    last_use.update(walk=order["combined"], floor=order["combined"])
    last_use[BASE] = order["season"]  # Restore rain and sunset material actions.
    if not args.verify:
        saved = progress.read_text(encoding="ascii").splitlines() if args.resume else []
        if len(saved) > len(PLAN):
            p.error("进度记录与构建步骤不符")
        for i, (name, source, module, *extra) in enumerate(PLAN):
            output = paths[name]
            if i < len(saved):
                if saved[i].split()[0] != name:
                    p.error("进度不匹配，请使用新的输出目录")
                if name == FINAL or last_use.get(name, -1) >= len(saved) or output.exists():
                    if not output.is_file() or sha(output) != saved[i].split()[1]:
                        p.error("文件与进度记录不符，请保留现场并另用新目录 " + str(output))
                continue
            if output.exists():
                p.error("不会覆盖现有文件 " + str(output))
            if name == "combined":
                extra.extend(["--walk", paths["walk"], "--floor", paths["floor"]])
            if not module.startswith("update/"):
                extra.extend(["--save", output])
            run(f"{i+1:02d}-{name}", source, ROOT/"model"/(module+".py"), *extra)
            if not output.is_file() or output.stat().st_size < 320000:
                raise SystemExit("未正确生成 " + str(output))
            with progress.open("a", encoding="ascii") as stream:
                stream.write(name+" "+sha(output)+"\n")
            if not args.keep:
                for used, last in last_use.items():
                    if last == i:
                        paths[used].unlink()
    run("verify", FINAL, ROOT/"tools"/"verify.py")
    print("已通过 Blender 读回检查", paths[FINAL])


if __name__ == "__main__":
    main()
