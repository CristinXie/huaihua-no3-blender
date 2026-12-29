# 怀化三中 · Blender 校园模型

湖南省怀化市第三中学迎丰中路校区 ｜ Huaihua No. 3 High School, Hunan, China

**[下载可编辑的 Blender 工程 · 241.4 MB](https://media.githubusercontent.com/media/CristinXie/huaihua-no3-blender/models/v1.0.0/HH3-Edition-Photos.blend)**　·　[在线画廊](docs/gallery.md)　·　[全部机位](docs/cameras.md)　·　[从源码构建](docs/build.md)

[![晚自习时的主教学楼，广场倒映着门厅与走廊的灯光](previews/HH3-a60.png)](previews/HH3-a60.png)

*场景 01 · 第 60 帧。晚自习，主教学楼前的广场。*

在 204 教室的最后一排坐下，走出后门，沿二楼南廊上西楼梯，进入 301。也可以从校门沿斜坡上行，在坡顶左转去桐林书屋。这些路线都能在 Blender 里播放、暂停和改动。

## 第一次打开

1. 点击上方链接下载 **`HH3-Edition-Photos.blend`**。这是 [v1.0.0](https://github.com/CristinXie/huaihua-no3-blender/releases/tag/v1.0.0) 的完整模型，由 [models 分支](https://github.com/CristinXie/huaihua-no3-blender/tree/models) 通过 Git LFS 保存。直接下载不需要 Git。主分支的 `Code → Download ZIP` 包含生成脚本、字体、数据和预览图。
2. 用 [Blender 4.3.2](https://download.blender.org/release/Blender4.3/) 打开。默认是场景 08 第 4 帧，从五道蓝跑道望向西楼。工程已打包预览图，文字已转成网格，无需安装插件、字体或启用脚本自动运行。
3. 切换到顶部 **实景预览** 工作区，从图像下拉列表选图，鼠标移到图片上按 `Home` 适应窗口。回到 **Layout**，在右上角选场景，在时间轴输入帧号。数字小键盘 `0` 切换相机，`F12` 渲染，空格播放或暂停。

## 教室、南廊与西楼梯

| [204 教室](previews/HH3-a8.jpg) | [二层南廊](previews/HH3-a9.jpg) | [楼梯转角](previews/HH3-a10.jpg) |
| :---: | :---: | :---: |
| [![从后排看向讲台](previews/HH3-a8.jpg)](previews/HH3-a8.jpg) | [![南向外廊](previews/HH3-a9.jpg)](previews/HH3-a9.jpg) | [![西楼梯](previews/HH3-a10.jpg)](previews/HH3-a10.jpg) |
| 01 · 第 8 帧 | 01 · 第 9 帧 | 01 · 第 10 帧 |

主楼二至六层共有 **55 间示意教室、3,080 套独立桌椅**。在场景 01 输入房号就能跳到教室，例如 `204`、`210`、`301`。想换个座位、推开绿板或拆开楼层，可以看[编辑与漫游指南](docs/guide.md)。

这部分是还原性比较差的部分，欢迎积极优化！

## 九个场景

| 场景 | 可以看到什么 | 从哪一帧开始 |
| --- | --- | --- |
| 01 | 整座校区、教室、报告厅、雨后与晚自习 | 1 鸟瞰 · 8–10 主楼室内 · 57–65 天气和灯光 |
| 02 | 主楼逐层拆解 | 2 拉开楼层 · 3 看二层平面 |
| 03 | 西段教室、南廊与西梯 | 16 播放掀盖演示 |
| 04 | 203、204 与西梯静态剖视 | 1–5 |
| 05 | 从日间到晚自习的主楼漫游，50 秒 | 1 |
| 06 | 从 204 经西梯走到 301，连续 64 秒 | 1001 |
| 07 | 竖幅实景机位，含知味堂、誓词墙和书屋 | 1、2、5、6、7 |
| 08 | 横幅实景机位、东院及室内补景 | 4 操场 · 8 书屋 · 16 知味堂前厅 |
| 09 | 上坡去书屋、高三部到东院，两段各 40 秒 | 3001、4001 |

[![校园鸟瞰及田径场](previews/HH3-a1.jpg)](previews/HH3-a1.jpg)

| [蓝跑道与西楼](previews/HH3-4.jpg) | [知味堂正面](previews/HH3-h9.jpg) |
| :---: | :---: |
| [![东院操场、西楼与南翼](previews/HH3-4.jpg)](previews/HH3-4.jpg) | [![知味堂玻璃角塔、题联与入口](previews/HH3-h9.jpg)](previews/HH3-h9.jpg) |

[查看 20 张工程内置渲染图与两个补充机位 →](docs/gallery.md)

## 还原范围

本项目是个人制作的非官方校园模型。七张实景照片用于比对东院、科教楼广场和书屋等位置。仓库中的预览均来自模型渲染，实拍原图未收录。

知味堂左联为「生如逆旅　一苇以航」，右联为「心之所向　素履以往」。高三部入口正对倒计时屏，保留照片当时的「291 天」。书屋位于入校斜坡上来后的左侧。未拍到的室内、房号、建筑背面和局部尺度含推定设计，精度仅供视觉展示和创作。详见[取材与判断依据](docs/references.md)。

## 待优化的部分

下图红圈标出的区域还原度很低。由于作者手头的实景照片不足，这些地方还需要大家一起完善。

[![校园鸟瞰图。红圈标出后山、后门体育场地、食堂、初中部楼、居民区和初中部，图书馆和报告厅，高三部大门和花园，乒乓球台，以及校外店铺区。](docs/areas-to-improve.png)](docs/areas-to-improve.png)

*点击图片可放大查看标注。*

**其他已知问题**

- 室内场景的还原度都很低。
- 高三部羽毛球场、篮球场和排球场的位置与实景不符。
- 教学楼楼梯的还原度较差。

如果你熟悉这些地方，欢迎[补充实景照片、指出具体差异或参与建模](CONTRIBUTING.md)。

## 复建与许可

- **模型、渲染图和原创文档**使用 [CC BY-SA 4.0](LICENSE)。可以商用和修改。公开分享时请署名、链接到许可并标明修改，分享改编作品时需遵守相同方式共享条款。
- **Python 脚本**使用 [GPL-3.0-or-later](LICENSES/GPL-3.0-or-later.txt)。[构建说明](docs/build.md)包括离线复建、文件检查和命令行渲染。
- 字体及教学用地理数据各有来源和条款。请参阅[署名示例和第三方说明](NOTICE.md)。欢迎[提交改进](CONTRIBUTING.md)。

An unofficial, editable recreation of the Yingfeng Middle Road campus. [Download the standalone Blender file](https://media.githubusercontent.com/media/CristinXie/huaihua-no3-blender/models/v1.0.0/HH3-Edition-Photos.blend) or [browse the rendered views](docs/gallery.md). The artwork is shared under CC BY-SA 4.0 and the Python scripts under GPL-3.0-or-later.
