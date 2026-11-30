# 旋转可变机械狭缝

资产 ID 为 `filter-direction`。商用参考原型为 **Thorlabs EDU-FOP2/M · VA100/M + RSP1D/M**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/filter-direction.glb) · [单件 OpenUSD](../../usd/filter-direction.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 对准频谱中心，旋转狭缝并调两侧挡片改变开口。
2. 方向与谱级不对齐时对应频率分量被抑制，观察像面恢复以确认。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.014` | 对准或接入点 | 存在 |
| `ANCHOR-direction-axis` | 对准或接入点 | 存在 |
| `PIVOT-filter-drive.001` | 可动控制件 | 存在 |
| `PIVOT-optic-axis.014` | 可动控制件 | 存在 |
| `PIVOT-slit-blade-left.001` | 可动控制件 | 存在 |
| `PIVOT-slit-blade-right.001` | 可动控制件 | 存在 |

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
| `maxGapMm` | 6 |
| `micrometerLeadMmPerTurn` | 0.5 |
| `courseRotationDeg` | 90 |

已经实现的内容

- 独立狭缝刀口、SM05 转接件与固定外环，内环可转向
- 可变宽度和 0°／90° 方位决定轴向通过的频谱

待补齐或实物校核的内容

- 整圈转动的其它方位暂无课程控件
- 旋转座小件和测微回差需实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs EDU-FOP2/M 原厂手册 · 第 31、32 图](https://neurophysics.ucsd.edu/courses/physics_4L/EDU-FOP2-English-Manual.pdf)
- [ONSNAB · Thorlabs EDU-FOP2/M 采购目录](https://onsnab.ru/gotovye-opticeskie-sistemy)
