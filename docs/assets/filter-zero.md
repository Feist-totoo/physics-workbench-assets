# 铬圆点零级挡片

资产 ID 为 `filter-zero`。商用参考原型为 **Thorlabs EDU-FOP2/M · EDU-TGC1**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/filter-zero.glb) · [单件 OpenUSD](../../usd/filter-zero.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 把铬圆点移动到零级主峰，比较遮挡前后的像面。
2. 移偏会放回零级背景，用频谱视图核对实际遮挡点。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.013` | 对准或接入点 | 存在 |
| `ANCHOR-dot-0640` | 对准或接入点 | 存在 |
| `PIVOT-mask-lift.001` | 可动控制件 | 存在 |
| `PIVOT-mask-slide.002` | 可动控制件 | 存在 |
| `PIVOT-mask-translation.001` | 可动控制件 | 存在 |
| `PIVOT-optic-axis.013` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 阿贝成像与空间滤波 | `aperture` 光阑开口半径 | PIVOT-filter-drive | 0.4–6 mm，步长 0.05mm |
| 阿贝成像与空间滤波 | `mask` 频谱掩膜 | PIVOT-optic-axis | 圆孔、通过 x 向频率、通过 y 向频率、P50K 微孔、EDU-TGC1 零级挡片 |
| 阿贝成像与空间滤波 | `maskShiftMm` 微孔或挡片横移 | PIVOT-mask-slide | -2–2 mm，步长 0.01mm |
| 阿贝成像与空间滤波 | `setup`  | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `selectedDotDiameterMm` | 0.64 |
| `otherDotMinimumMm` | 0.32 |
| `otherDotMaximumMm` | 1.25 |
| `chromeOpticalDensity` | 6 |
| `holderXTravelMm` | 50 |

已经实现的内容

- 选定 0.64 mm 圆点，基片保留其他尺寸圆点与条带
- 横移使挡片偏离零级，谱域遮挡和像面遮挡分别显示

待补齐或实物校核的内容

- 仅选定一个圆点作课程操作区，其他条纹功能未接入
- 基片总厚度与安装夹微尺寸待实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs EDU-FOP2/M 原厂手册 · 第 31、32 图](https://neurophysics.ucsd.edu/courses/physics_4L/EDU-FOP2-English-Manual.pdf)
- [ONSNAB · Thorlabs EDU-FOP2/M 采购目录](https://onsnab.ru/gotovye-opticeskie-sistemy)
- [Thorlabs XYF1/M 原厂机械图](https://www.oxxius.ru/upload/iblock/d47/erbl0aa4m10l1mnyx43k5tdydw8b85mm/TTN157287_E0W.pdf)
