# 双轴伺服扫描振镜

资产 ID 为 `galvo-scanner`。商用参考原型为 **Thorlabs GVS002**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/galvo-scanner.glb) · [单件 OpenUSD](../../usd/galvo-scanner.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 固定振镜并对准入射激光，让扫描两轴对应样品面坐标。
2. 扫描偏出样品边缘会改变采样图像，不能填补成固定图案。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.027` | 对准或接入点 | 存在 |
| `ANCHOR-galvo-command-x` | 对准或接入点 | 存在 |
| `ANCHOR-galvo-command-y` | 对准或接入点 | 存在 |
| `ANCHOR-galvo-light-in` | 对准或接入点 | 存在 |
| `ANCHOR-galvo-light-out` | 对准或接入点 | 存在 |
| `ANCHOR-galvo-mirror-x` | 对准或接入点 | 存在 |
| `ANCHOR-galvo-mirror-y` | 对准或接入点 | 存在 |
| `PIVOT-galvo-x` | 可动控制件 | 存在 |
| `PIVOT-galvo-y` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电流成像 | `galvoX` 振镜 X 模拟输入 | ANCHOR-galvo-command-x | -0.2–0.2 V，步长 0.005V |
| 光电流成像 | `galvoY` 振镜 Y 模拟输入 | ANCHOR-galvo-command-y | -0.2–0.2 V，步长 0.005V |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `beamOffsetMm` | 10 |
| `maxInputBeamDiameterMm` | 5 |
| `maxMechanicalAngleDeg` | 12.5 |
| `commandVoltsPerDeg` | 0.8 |
| `motorDiameterMm` | 22 |

已经实现的内容

- 相距 10 mm 的两镜及对应轴
- X/Y 电压经反射角与物镜焦距换算扫描位置

待补齐或实物校核的内容

- 伺服电子板频响和马达瞬态用教学近轴稳态，支撑装夹用原厂图近似

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs GVS002 原厂标称](https://www.thorlabs.com/catalogpages/obsolete/2016/GCM002_M.pdf)
- [Thorlabs GVS002 工程图 Rev A](https://www.oxxius.ru/upload/iblock/2d0/mg9hfdfdgif482loxqg0n71w1mvkckrg/18728_E0W.pdf)
- [InstrumentHive GVS002](https://www.instrumenthive.com/products/thorlabs-gvs002-axis-galvanometer-scanning-system)
