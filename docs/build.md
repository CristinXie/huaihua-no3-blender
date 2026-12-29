# 构建、校验与单帧渲染

[项目首页](../README.md) · [编辑与漫游](guide.md) · [机位目录](cameras.md)

**想直接编辑模型**，请[直接下载 HH3-Edition-Photos.blend](https://media.githubusercontent.com/media/CristinXie/huaihua-no3-blender/models/v1.0.0/HH3-Edition-Photos.blend)。这个独立的工程可以离线打开，大小为 241,391,766 字节。以下命令适用于希望校验、批量处理或修改生成方式的用户。

## 检查发布文件

将 [SHA256SUMS](https://raw.githubusercontent.com/CristinXie/huaihua-no3-blender/models/v1.0.0/SHA256SUMS) 和 `HH3-Edition-Photos.blend` 放到同一文件夹并切换到该目录。在 Linux 上运行 `sha256sum -c SHA256SUMS`，在 macOS 上运行 `shasum -a 256 -c SHA256SUMS`。Windows 用户可以运行 `Get-FileHash .\HH3-Edition-Photos.blend -Algorithm SHA256`，对照下方的值。

```text
2f223c2ffba63d2c8f928614721cae25a58eff24da1ad4280d3f097d98dfacaa
```

也可用 [Git LFS](https://git-lfs.com/) 克隆 [models 分支](https://github.com/CristinXie/huaihua-no3-blender/tree/models)。模型保存在 `v1.0.0/` 子目录。如果得到的文件只有 134 字节，说明下载的是 LFS 指针。在已安装 Git LFS 的克隆目录内运行 `git lfs pull` 或使用上面的直接下载链接。

```sh
git clone --depth 1 --single-branch --branch models https://github.com/CristinXie/huaihua-no3-blender.git hh3-models
```

## 离线生成

推荐 [Blender 4.3.2](https://download.blender.org/release/Blender4.3/)、Python 3.10 或更高版本和 16 GB 内存。常规重建建议留出 2 GB 磁盘空间，保留全部中间工程时建议至少 6 GB。程序会反复读写几百 MB 的 Blender 工程，耗时取决于硬件。

先获取[这个版本的源码](https://github.com/CristinXie/huaihua-no3-blender/archive/refs/tags/v1.0.0.zip)并解压，或运行下面的命令。代码、三套字体、教具数据和 20 张预览都包含在仓库内。从源码构建时无需下载任何旧版工程或安装 Python 包。

```sh
git clone --depth 1 --branch v1.0.0 https://github.com/CristinXie/huaihua-no3-blender.git
cd huaihua-no3-blender
python3 rebuild.py --threads 4
```

macOS 可通过 `--blender /Applications/Blender.app/Contents/MacOS/Blender` 指定程序。Windows PowerShell 示例为

```powershell
py -3 rebuild.py --blender "C:\Program Files\Blender Foundation\Blender 4.3\blender.exe" --threads 4
```

[构建入口](../rebuild.py)依次在独立的 Blender 后台进程执行 22 个步骤。成功后会再次打开工程，执行[读回检查](../tools/verify.py)，并在 `build/` 中生成 `HH3-Edition-Photos.blend`。所有步骤的日志都在 `build/logs/`。常用参数如下。

| 参数 | 用途 |
| --- | --- |
| `--blender PATH` | 指定 Blender 程序，也可使用环境变量 `BLENDER_BIN` |
| `--folder PATH` | 指定一个空目录，避免覆盖手工修改的工程 |
| `--threads 4` | 设置 Blender 使用的线程数 |
| `--keep` | 保留所有中间工程，便于检查生成过程 |
| `--resume` | 在源文件不变、检查点完好的前提下，按上次记录继续构建 |
| `--verify` | 只打开输出目录中的成品并检查 |

例如，构建被中断后可运行 `python3 rebuild.py --resume`。若日志提示有未完成文件，请保留现场，换一个空的输出目录。修改源文件后也建议用新目录。构建会重用仓库中的 20 张静态渲染图，修改几何后需要另外重渲染相应预览。

## 直接检查下载的工程

从仓库根目录运行以下命令。示例假设已将工程放入 `build/` 目录，且 Blender 可以通过命令行调用。`--disable-autoexec` 禁用工程自带代码的自动运行，`-P` 显式执行本仓库的独立脚本。

```sh
blender -b --factory-startup --disable-autoexec -t 4 build/HH3-Edition-Photos.blend --python-exit-code 1 -P tools/verify.py
```

校验范围包括 9 个场景、264 台相机、55 间教室、3,080 套桌椅、漫游帧界、题联、20 张内嵌图片的内容与机位、外部资源依赖等。发布文件的 SHA-256 只适用于 GitHub 上原样提供的二进制文件。Blender 再次保存时会重新写入内部数据，重建件可通过结构和内容检查来比较。

## 命令行渲染

以下命令从 204 教室后排输出 PNG。可以用[机位表](cameras.md)更改 `--scene` 和 `--frame`。脚本保留场景画幅，默认写入 `renders/`，已有输出不会被覆盖。渲染不会保存到原工程。部分 Linux 发行版的 Blender 没有编译 OpenImageDenoise，单帧脚本会自动跳过降噪。若在界面按 F12 遇到相同错误，可在渲染属性中关闭降噪，或改用 Blender 官网发布的版本。

```sh
blender -b --factory-startup --disable-autoexec -t 4 build/HH3-Edition-Photos.blend --python-exit-code 1 -P tools/render.py -- --scene 1 --frame 8 --width 1280 --samples 24 --out renders/classroom.png
```

## 找到要改的模块

| 路径 | 内容 |
| --- | --- |
| [model/src](../model/src) | 校园地形、建筑、道路、植物、门窗、教室与基础材质 |
| [studio](../model/studio)、[floor](../model/floor)、[upgrade](../model/upgrade) | 课堂设备、剖视、楼梯与端厅 |
| [geography](../model/geography)、[interiors](../model/interiors)、[teaching](../model/teaching)、[class301](../model/class301) | 地理教具、报告厅、逐座家具和 301 语文教室 |
| [walk](../model/walk)、[main](../model/main)、[guided](../model/guided) | 50 秒漫游、合并场景与 204 至 301 连续步行 |
| [model/update](../model/update) | 知味堂、东院、桐林书屋、科教楼广场、实景机位与预览打包 |
| [refine](../model/update/refine)、[weather](../model/update/weather)、[window](../model/update/window) | 立面字形、屏幕、铺装、运动设施、雨后材质与书屋橱窗 |
| [journey](../model/update/journey)、[hall](../model/update/hall) | 两段实景漫游、知味堂前厅 |
| [previews](../previews) | 工程内嵌的 20 个 JPEG，另含两张网页展示用 PNG |

各目录下的脚本会共享同一构建阶段的变量和函数，建议通过 `rebuild.py` 运行，避免单独执行某个建模片段。场景细分、节点命名、驱动器和相机操作采用 Blender 4.3 的接口，其他版本可能需要适配。

### 可选的相机轨迹重算

场景 09 直接使用 [curves.json](../model/update/journey/curves.json) 内的两组 1,000 帧采样。只有要修改步伐、视高或镜头控制点时，才需要在系统 Python 中另装 NumPy、SciPy。执行 `python3 model/update/journey/plot.py --out curves-new.json`，检查输出后可替换原轨迹并重新构建。用以下命令可逐帧核对工程相机与采样轨迹的位置和朝向。

```sh
blender -b --factory-startup --disable-autoexec -t 4 build/HH3-Edition-Photos.blend --python-exit-code 1 -P model/update/journey/verify.py -- --all
```
