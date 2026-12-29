# 怀化三中 · 可编辑的 Blender 工程

[建模源码和使用指南](https://github.com/CristinXie/huaihua-no3-blender/tree/main) · [发布记录](https://github.com/CristinXie/huaihua-no3-blender/releases) · [预览画廊](https://github.com/CristinXie/huaihua-no3-blender/blob/main/docs/gallery.md)

这个分支通过 Git LFS 保存各版本独立的 `.blend` 工程。只需要单个模型时点击下方下载链接即可。构建脚本和预览保存在 `main` 分支，普通源码克隆不会自动拉取这里的大文件。

| 版本 | 下载 | 大小 | 校验 |
| --- | --- | ---: | --- |
| v1.0.0 | [HH3-Edition-Photos.blend](https://media.githubusercontent.com/media/CristinXie/huaihua-no3-blender/models/v1.0.0/HH3-Edition-Photos.blend) | 241,391,766 字节 | [SHA256SUMS](v1.0.0/SHA256SUMS) |

推荐使用 Blender 4.3.2。顶部「实景预览」工作区可浏览 20 张静帧。场景 01 第 8、9、10 帧依次进入主楼 204 教室、二楼南廊和西楼梯，场景 06 第 1001 帧开始连续步行。

如需通过 Git 获取，请先安装 [Git LFS](https://git-lfs.com/)，再运行

```sh
git lfs install
git clone --depth 1 --single-branch --branch models https://github.com/CristinXie/huaihua-no3-blender.git hh3-models
```

非官方视觉模型，未取得测绘资料，部分室内和比例按建模需要推定。CristinXie 原创模型及渲染采用 [CC BY-SA 4.0](LICENSE)。参阅[完整署名和第三方资料说明](https://github.com/CristinXie/huaihua-no3-blender/blob/main/NOTICE.md)。
