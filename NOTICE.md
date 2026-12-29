# 使用、署名和第三方资料

## 模型和渲染图

CristinXie 将《怀化三中 · Blender 校园模型》中的原创三维模型、材质、动画、相机轨迹、渲染图和原创说明文档以 **Creative Commons 署名-相同方式共享 4.0 国际** 许可提供。[许可摘要](https://creativecommons.org/licenses/by-sa/4.0/deed.zh-hans) · [许可全文](LICENSE)

允许复制、改作和商业使用。公开分享时应合理署名、注明来源、保留许可信息、说明所作修改及已有修改说明。公开分享改编成果时，请使用同一许可或该许可允许的兼容许可。请勿添加妨碍他人行使许可权利的额外限制。完整适用条件以许可正文为准。

可复制下面的署名，按实际修改情况调整最后一句。

> 《[怀化三中 · Blender 校园模型](https://github.com/CristinXie/huaihua-no3-blender)》实景修订版 v1.0.0，CristinXie，[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)。本次改编调整了教室布局和照明。

如未修改，可将最后一句换成「未作修改」。项目为个人创作，校名仅用于说明建模对象。学校、摄影者、资料提供方未因此为任何使用背书。许可仅涵盖发布者有权授权的内容，第三方校徽、标志、题字、商标和其他独立权利由相关权利人保留。

## 构建和检查脚本

本仓库的 Python 脚本按 [GNU 通用公共许可证第 3 版或任何后续版本](LICENSES/GPL-3.0-or-later.txt) 发布，SPDX 标识为 `GPL-3.0-or-later`。这些程序不附带任何担保。再发布修改后的程序时，请保留许可及相关声明，说明变更并按 GPL 要求提供相应源代码。生成的原创模型与预览按上节许可使用。

## 字体

构建时需要以下三个字体文件，仓库随附原有的版权与 SIL Open Font License 1.1 文本。下载发布版工程后无需另装字体。

| 字体 | 本地文件 | 来源和许可 |
| --- | --- | --- |
| Noto Sans CJK SC Bold | `model/assets/sans.otf` | [Noto CJK](https://github.com/notofonts/noto-cjk) · [OFL](model/assets/OFL-noto.txt) |
| Noto Serif CJK SC Bold | `model/assets/serif.otf` | [Noto CJK](https://github.com/notofonts/noto-cjk) · [OFL](model/assets/OFL-noto.txt) |
| Ma Shan Zheng Regular | `model/assets/brush.ttf` | [Ma Shan Zheng](https://github.com/googlefonts/mashanzheng) · [OFL](model/assets/OFL.txt) |

## 资料与地理教具

- 目视参考包括公开校园影像与七张补充实拍。照片和原始影像的权利归各自权利人所有，未随项目分发。详见[资料索引](docs/references.md)。
- 道路和边界参考 [© OpenStreetMap contributors](https://www.openstreetmap.org/copyright)，采用 ODbL。卫星影像参考 [Esri World Imagery 及其数据提供者](https://www.arcgis.com/home/item.html?id=10df2279f9684e4a9f6a7f08febac2a9)。仓库未分发地图瓦片和卫星底图。
- 210 地理教室的地形沙盘使用 [Mapzen Terrain Tiles / Skadi](https://registry.opendata.aws/terrain-tiles/) 高程数据，源自 N27E109 与 N27E110 两个格网。经局部换算、平滑和降采样，详见[随附的全球数据署名](LICENSES/Mapzen-attribution.txt)。原始数据沿用[各数据提供者的署名与许可条件](https://github.com/tilezen/joerd/blob/master/docs/attribution.md)。
- 地球仪使用 [Natural Earth 1:110m Physical Land](https://www.naturalearthdata.com/downloads/110m-physical-vectors/110m-land/)，为公有领域数据。教具的加工数据位于 `model/geography/data/terrain.npz`。[源文件列表和校验值](model/geography/data/sources.json)记录了原始下载项。
