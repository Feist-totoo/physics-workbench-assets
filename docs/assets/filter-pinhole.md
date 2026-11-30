# 50 μm 圆孔

资产 ID 为 `filter-pinhole`。商用参考原型为 **Thorlabs P50K**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/filter-pinhole.glb) · [单件 OpenUSD](../../usd/filter-pinhole.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将微孔对准零级谱点，再横向移动至指定谱级。
2. 微孔偏离任何谱点时屏面亮度下降，先对中再采集。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.012` | 对准或接入点 | 存在 |
| `ANCHOR-pinhole-center` | 对准或接入点 | 存在 |
| `PIVOT-mask-slide.001` | 可动控制件 | 存在 |
| `PIVOT-optic-axis.012` | 可动控制件 | 存在 |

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
| `outerDiameterMm` | 25.4 |
| `housingThicknessMm` | 2.5 |
| `foilThicknessMicrometers` | 50 |
| `holeDiameterMicrometers` | 50 |
| `holeToleranceMicrometers` | 3 |

已经实现的内容

- 25.4 mm 安装外廓，50 μm 不锈钢片和真实通孔
- 对准时通过零级，偏离后相应减小透射；可与像面错误装配对照

待补齐或实物校核的内容

- 滑移架是教学安装
- 小孔衍射的强度分布和光斑有限宽度未校准

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs P50K 原厂针孔规格与尺寸表](https://www.thorlabs.com/catalogpages/Obsolete/2021/P2H.pdf)
- [MEETOPTICS · Thorlabs P50K](https://www.meetoptics.com/optomechanics/irises-and-apertures/precision-pinhole/s/thorlabs/p/P50K)
