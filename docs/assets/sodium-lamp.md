# Pico 9 钠光灯、灯罩及镇流器

资产 ID 为 `sodium-lamp`。商用参考原型为 **LD DIDACTIC 451 111 + 451 16 + 451 30**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/sodium-lamp.glb) · [单件 OpenUSD](../../usd/sodium-lamp.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 在镇流器上接好 Pico 9 模组，将发光口对准单缝，再开灯并锁紧灯罩。
2. 关灯或直射口被遮住时屏面无有效条纹，预热情形按教学模型处理。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双棱镜干涉](../courses.md#biprism)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-choke-multipin` | 对准或接入点 | 存在 |
| `ANCHOR-optical-output.002` | 对准或接入点 | 存在 |
| `ANCHOR-pico-9` | 对准或接入点 | 存在 |
| `PIVOT-lamp-housing-cover` | 可动控制件 | 存在 |
| `PIVOT-lamp-power` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双棱镜干涉 | `lampPower` 钠灯镇流器 | PIVOT-lamp-power | 关闭、预热、稳定出光 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `housingHeightMm` | 150 |
| `housingDiameterMm` | 70 |
| `rodDiameterMm` | 10 |
| `exitDiameterMm` | 25 |
| `socket` | Pico 9 |
| `operatingCurrentA` | 1 |
| `wavelengthNm` | 588.995、589.5924 |
| `relativeLinePower` | 1、0.5 |

已经实现的内容

- 带真实开口的金属灯罩、九针灯管座、镇流器和连接线
- 镇流器开关改变出光，屏纹由两条钠线的非相干强度叠加产生

待补齐或实物校核的内容

- 校准功率及稳定时间未公布，采用稳态亮度和教学预热工况
- 限机构咨询采购，套件电路未重建

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Leybold 451 111 钠光灯及询价](https://www.leybold-shop.com/physics/physics-experiments/atomic-and-nuclear-physics/atomic-shell/emission-and-absorption-spectra/displaying-the-spectral-lines-of-inert-gases-and-metal-vapors/spectral-lamp-na-451111.html)
- [Leybold 451 16 Pico 9 灯罩](https://www.leybold-shop.com/physics/physics-equipment/optics/light-sources-and-accessories/spectral-lamps-and-tubes/housing-for-spectral-lamps-45116.html)
- [Leybold 451 30 镇流器](https://www.leybold-shop.com/universal-choke-230-v-50-hz-45130.html)
- [NIST Na I 空气波长谱线](https://physics.nist.gov/PhysRefData/Handbook/Tables/sodiumtable2_a.htm)
