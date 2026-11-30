# 波尔扭摆

资产 ID 为 `pohl-oscillator`。商用参考原型为 **PHYWE 11214-00**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/pohl-oscillator.glb) · [单件 OpenUSD](../../usd/pohl-oscillator.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 检查偏心轮和连杆，释放摆轮后调驱动频率与制动，等待响应稳定。
2. 标记启动瞬态，稳态数据按当前频率、制动条件和相位分组。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [波尔共振与受迫振动](../courses.md#pohl-resonance)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-brake-positive` | 对准或接入点 | 存在 |
| `ANCHOR-brake-return` | 对准或接入点 | 存在 |
| `ANCHOR-eccentric` | 对准或接入点 | 存在 |
| `ANCHOR-motor-positive` | 对准或接入点 | 存在 |
| `ANCHOR-motor-return` | 对准或接入点 | 存在 |
| `ANCHOR-rocker-pin` | 对准或接入点 | 存在 |
| `PIVOT-drive-crank` | 可动控制件 | 存在 |
| `PIVOT-drive-rocker` | 可动控制件 | 存在 |
| `PIVOT-frequency-coarse` | 可动控制件 | 存在 |
| `PIVOT-frequency-fine` | 可动控制件 | 存在 |
| `PIVOT-pohl-wheel` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 波尔共振与受迫振动 | `freq` 驱动频率 | PIVOT-frequency-fine | 0.1–1.3 Hz，步长 0.005Hz |
| 波尔共振与受迫振动 | `motion`  | PIVOT-pohl-wheel | 由该步骤决定 |
| 波尔共振与受迫振动 | `setup`  | ANCHOR-motor-positive | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 430 |
| `depthMm` | 140 |
| `heightMm` | 305 |
| `scaleDiameterMm` | 300 |
| `nominalNaturalFrequencyHz` | 0.55 |
| `driveMinHz` | 0.1 |
| `driveMaxHz` | 1.3 |
| `motorRatedVoltageV` | 24 |
| `motorMaxCurrentMa` | 650 |
| `brakeMaxVoltageV` | 20 |
| `brakeShortTermMaxA` | 2 |
| `massKg` | 3.05 |

已经实现的内容

- 原厂外廓与角度盘直径，铜飞轮、偏心轮、连杆和游丝结构
- 电机频率驱动四杆运动，摆轮独立输出幅值和相位，涡流制动电流改变阻尼

待补齐或实物校核的内容

- 轮辐外观和连杆几何根据原厂图与包络推定
- 阻尼—电流曲线与惯量待测，0.08+0.55 I² s⁻¹ 是教学拟合
- 24 V 电机电源和 0–20 V 制动支路在虚拟台面按已配备两路路径处理

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PHYWE 11214-00 原厂操作手册](https://phywe-itemservice.s3.eu-central-1.amazonaws.com/sites/DMS-Phywe/PROD/de-DE/item/phy_operatingmanuals/11/11214-00/1121400E.PDF)
- [American Scientific · PHYWE 11214-00 询价](https://phyweusa.com/physics/mechanics/vibrations-waves/torsion-pendulum-after-pohl)
