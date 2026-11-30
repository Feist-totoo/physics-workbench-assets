# M530L4 绿光观察照明

资产 ID 为 `illumination-lamp`。商用参考原型为 **Thorlabs M530L4**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/illumination-lamp.glb) · [单件 OpenUSD](../../usd/illumination-lamp.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将绿光照明对准样品侧，先开灯取景，扫描前按步骤切换背景状态。
2. 曝光结果与扫描激光产生的光电流分开记录。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.025` | 对准或接入点 | 存在 |
| `ANCHOR-illumination-sm1` | 对准或接入点 | 存在 |
| `ANCHOR-led-driver` | 对准或接入点 | 存在 |
| `PIVOT-illumination-axis` | 可动控制件 | 存在 |
| `PIVOT-illumination-current` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电流成像 | `guideLampMa` 观察灯电流 | PIVOT-illumination-current | 0–1000 mA，步长 10mA |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `nominalWaveNm` | 530 |
| `maxCurrentMa` | 1000 |
| `minimumRatedPowerMw` | 370 |
| `housingDiameterMm` | 30.5 |
| `thread` | SM1 1.035-40 |

已经实现的内容

- 真实尺寸的散热壳和 1 mm 发光芯片
- 对准时提供 CCD 观察照明，误开会抬高光电流暗场

待补齐或实物校核的内容

- 照到样品的照度与入射角为教学近似

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs M530L4 标称光谱和额定电流](https://www.thorlabs.com/catalogpages/Obsolete/2022/M340L4.pdf)
- [MEETOPTICS M530L4](https://www.meetoptics.com/light-sources/incoherent-sources-and-single-emitters/incoherent-light-systems/Visible-LED/s/thorlabs/p/M530L4)
