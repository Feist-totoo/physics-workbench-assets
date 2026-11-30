# 单色 CCD 与 180 mm 成像转接

资产 ID 为 `ccd-camera`。商用参考原型为 **The Imaging Source DMK 23U618 + TTL180-A**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/ccd-camera.glb) · [单件 OpenUSD](../../usd/ccd-camera.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 接入观察支路，检查成像转接焦距后调曝光与焦面。
2. 曝光过度或离焦时使用观察画面引导调整，保留扫描电流独立通道。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.026` | 对准或接入点 | 存在 |
| `ANCHOR-c-mount` | 对准或接入点 | 存在 |
| `ANCHOR-camera-trigger` | 对准或接入点 | 存在 |
| `ANCHOR-camera-usb3` | 对准或接入点 | 存在 |
| `ANCHOR-ccd-image-plane` | 对准或接入点 | 存在 |
| `ANCHOR-tube-lens-pupil` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电流成像 | `exposureMs` 相机曝光 | ANCHOR-camera-trigger | 0.1–30 ms，步长 0.1ms |
| 光电流成像 | `ccdLink` CCD 接口 | ANCHOR-camera-usb3 | USB 3.0 已连接、USB 3.0 已拔出 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `bodyLengthMm` | 43 |
| `widthMm` | 29 |
| `heightMm` | 29 |
| `widthPx` | 640 |
| `heightPx` | 480 |
| `pixelUm` | 5.6 |
| `mount` | C/CS |
| `sensor` | ICX618ALA |
| `tubeEffectiveFocalMm` | 180 |

已经实现的内容

- 有独立 USB 3.0 和触发端，分辨率和像素尺寸来自 CCD 表
- 连接和曝光决定取景有效性，十倍成像映射样品边缘

待补齐或实物校核的内容

- 使用未校准灰阶示例，无真实暗电流、快门和读取噪声曲线

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [The Imaging Source DMK 23U618 CCD 规格](https://s1-dl.theimagingsource.com/api/2.5/packages/documentation/factsheet-single/fsdmk23u618/7578973c-edf9-5236-b479-5230f420a23b/fsdmk23u618.en_US.pdf)
- [Rochester Imaging DMK 23U618](https://ritcam.com/product/dmk-23u618/)
- [Thorlabs TTL180-A 与 Olympus 物镜配合](https://www.thorlabs.com/catalogpages/obsolete/2018/TL200-3P.pdf)
