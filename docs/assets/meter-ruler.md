# 不锈钢双刻度米尺

资产 ID 为 `meter-ruler`。商用参考原型为 **Shinwa 13048**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/meter-ruler.glb) · [单件 OpenUSD](../../usd/meter-ruler.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将零线与摆的悬点对齐，沿垂线读到摆锤质心，避免视差。
2. 用摆长而非线段末端读数进模型，改长后重新计时。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [单摆的运动特性](../courses.md#simple-pendulum)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-scale-end` | 对准或接入点 | 存在 |
| `ANCHOR-scale-zero` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 单摆的运动特性 | `length` 悬点到重心的长度 | ANCHOR-scale-zero | 0.2–1 m，步长 0.0005m |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 1050 |
| `widthMm` | 35 |
| `thicknessMm` | 1.5 |
| `capacityMm` | 1000 |
| `upperDivisionMm` | 1 |
| `lowerDivisionMm` | 0.5 |
| `toleranceMm` | 0.2 |
| `totalMassKg` | 0.425 |

已经实现的内容

- 1 m 量程，1 mm 与 0.5 mm 两条刻线
- 单摆单段量距限制在 1 m 内

待补齐或实物校核的内容

- 尺背换算表与实物刻线校准

实物校准状态为待校准。质量记录为 0.425 kg。

## 参考资料

- [Shinwa 13048 原厂产品规格](https://www.shinwasokutei.co.jp/products/13048/)
- [MonotaRO · Shinwa 13048](https://www.monotaro.com/p/0245/0393/)
