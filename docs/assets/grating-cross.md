# F4 正交铬格栅

资产 ID 为 `grating-cross`。商用参考原型为 **Thorlabs EDU-FOP2/M · EDU-TGB1 F4**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/grating-cross.glb) · [单件 OpenUSD](../../usd/grating-cross.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将 F4 放在物面，观察两条正交方向的谱级，再旋转方向滤波器。
2. 只通一组谱线时，从像面观察对应方向的条纹保留。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-F4-center` | 对准或接入点 | 存在 |
| `ANCHOR-base-m6.010` | 对准或接入点 | 存在 |
| `PIVOT-mask-lift` | 可动控制件 | 存在 |
| `PIVOT-mask-slide` | 可动控制件 | 存在 |
| `PIVOT-mask-translation` | 可动控制件 | 存在 |
| `PIVOT-optic-axis.009` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 阿贝成像与空间滤波 | `object` 透射光栅 | PIVOT-optic-axis | 正交光栅、一维光栅、F12 A/B 字符靶 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `pitchMicrometers` | 50 |
| `chromeLineMicrometers` | 20 |
| `chromeOpticalDensity` | 3 |
| `holderXTravelMm` | 50 |
| `holderZTravelMm` | 30 |

已经实现的内容

- F4 的 50 μm 周期与 20 μm 线宽真实建模，配 XYF1/M 滑移夹座
- 交叉铬线生成各方向衍射系数，谱斑位置由节距和 250 mm 透镜决定

待补齐或实物校核的内容

- 其余 13 个原厂标靶分区只作为外观参照
- 基片总尺寸与膜厚采用安装估计，光学有效区采用原厂标称

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs EDU-FOP2/M 原厂手册 · 第 31、32 图](https://neurophysics.ucsd.edu/courses/physics_4L/EDU-FOP2-English-Manual.pdf)
- [ONSNAB · Thorlabs EDU-FOP2/M 采购目录](https://onsnab.ru/gotovye-opticeskie-sistemy)
- [Thorlabs XYF1/M 原厂机械图](https://www.oxxius.ru/upload/iblock/d47/erbl0aa4m10l1mnyx43k5tdydw8b85mm/TTN157287_E0W.pdf)
