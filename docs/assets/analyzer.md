# 检偏器

资产 ID 为 `analyzer`。商用参考原型为 **Thorlabs LPVISE100-A + RSP1/M**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/analyzer.glb) · [单件 OpenUSD](../../usd/analyzer.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 装在波片槽之后，拖动检偏器刻度环切换夹角，读功率计后采样。
2. 空槽下夹角接近 90° 时检查消光，记录时使用相对起偏器的角度。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光的偏振实验](../courses.md#polarization)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.003` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.001` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光的偏振实验 | `analyzer` 检偏器角度 | 由工作台布置绑定 | 0–360 ° |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `diameterMm` | 25.4 |
| `thicknessMm` | 3.6 |
| `minWavelengthNm` | 400 |
| `maxWavelengthNm` | 700 |
| `extinctionRatioMinAt633Nm` | 5000 |
| `mountDiameterMm` | 56.4 |
| `mountDepthMm` | 15.5 |
| `tickDegrees` | 2 |

已经实现的内容

- 按马吕斯定律计算功率、可从台面旋转和移出
- 转台有固定刻度与独立转子，网端按真实光轴旋转。

待补齐或实物校核的内容

- 有限消光、透过率、锁紧力与装夹误差实测
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs · LPVISE100-A 数据表](https://www.thorlabs.co.jp/catalogpages/Obsolete/2015/LPIRE100-C.pdf)
- [MEETOPTICS · LPVISE100-A](https://www.meetoptics.com/polarization-optics/linear/polymer-linear-polarizer/s/thorlabs/p/LPVISE100-A)
- [RSP1/M 原厂尺寸及分度](https://www.thorlabs.com/catalogpages/V21/291.pdf)
- [MEETOPTICS · RSP1/M](https://www.meetoptics.com/optomechanics/optical-mounts-and-holders/rotation-optical-mounts/rotation-mount/s/thorlabs/p/RSP1%2FM)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
