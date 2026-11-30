# 卤素光源

资产 ID 为 `halogen-lamp`。商用参考原型为 **Thorlabs SLS201L/M**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/halogen-lamp.glb) · [单件 OpenUSD](../../usd/halogen-lamp.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 沿光轴拖动灯架改变灯距，在光伏模块法线方向基准上调整入射角。
2. 开关关闭或遮光罩完全闭合时光伏照度接近背景值。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [太阳能电池特性](../courses.md#solar-cell)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-bottom-m6` | 对准或接入点 | 存在 |
| `ANCHOR-bottom-m6.001` | 对准或接入点 | 存在 |
| `ANCHOR-fiber-sma` | 对准或接入点 | 存在 |
| `ANCHOR-optical-output.001` | 对准或接入点 | 存在 |
| `ANCHOR-power-input` | 对准或接入点 | 存在 |
| `PIVOT-power` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 太阳能电池特性 | `light` 相对光源强度 | ANCHOR-optical-output | 0–100 %，步长 1% |
| 太阳能电池特性 | `distance` 灯距 | 由工作台布置绑定 | 0.18–0.65 m，步长 0.01m |
| 太阳能电池特性 | `angle` 入射角 | 由工作台布置绑定 | 0–70 °，步长 1° |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `bodyLengthMm` | 187.4 |
| `lengthWithCouplerMm` | 216.4 |
| `widthMm` | 55 |
| `heightMm` | 57.5 |
| `totalMassKg` | 1 |
| `freeSpacePowerW` | 0.5 |
| `halfAngleDeg` | 8.2 |
| `apertureMm` | 25.4 |
| `colorTemperatureK` | 2796 |
| `bulbPowerW` | 9 |

已经实现的内容

- 外壳、风口、可拆 SMA 耦合器和自由空间出光基准
- 灯距及入射方向驱动台面姿态和辐照度

待补齐或实物校核的内容

- 谱分布与电池光谱响应实测
- 额定光功率随预热和光源老化的漂移

实物校准状态为待校准。质量记录为 1 kg。

## 参考资料

- [Thorlabs 原厂机械图 · CTN002683](https://www.oxxius.ru/upload/iblock/753/y7dw03b4qhmz7and5anoh2imgc7ap36h/CTN002683_E0W.pdf)
- [Thorlabs 原厂操作与光学规格](https://www.oxxius.ru/upload/iblock/f35/lfl263boaxi3eld0wiysybkudhabcqci/CTN002682_D02.pdf)
- [Volition · SLS201L/M](https://www.govolition.com/product/V40-SLS201L%2FM)
