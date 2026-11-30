# LEEI-26 加热与收集测量面板

资产 ID 为 `virtual:workfunction:meter`。商用参考原型为 **Lambda Scientific LEEI-26 · Measurement Panel**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-workfunction-meter.glb) · [单件 OpenUSD](../../usd/web-workfunction-meter.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 分别选择灯丝和阳极通道，逐点调收集电压，记录加热状态。
2. 区分空间电荷限制和饱和区，拟合保留温度与电流单位。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [金属电子逸出功](../courses.md#workfunction)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-anode-display` | 对准或接入点 | 存在 |
| `ANCHOR-console-capture` | 对准或接入点 | 存在 |
| `ANCHOR-current-display` | 对准或接入点 | 存在 |
| `ANCHOR-filament-display` | 对准或接入点 | 存在 |
| `ANCHOR-magnet-display` | 对准或接入点 | 存在 |
| `PIVOT-idle-coil-bias` | 可动控制件 | 存在 |
| `PIVOT-leei26-mode` | 可动控制件 | 存在 |
| `PIVOT-leei26-power` | 可动控制件 | 存在 |
| `PIVOT-virtual-anodeV` | 可动控制件 | 存在 |
| `PIVOT-virtual-filamentMa` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 金属电子逸出功 | `filamentMa` 灯丝电流 | PIVOT-virtual-filamentMa | 650–800 mA，步长 5mA |
| 金属电子逸出功 | `anodeV` 阳极收集电压 | PIVOT-virtual-anodeV | 0–120 V，步长 0.1V |
| 金属电子逸出功 | `thermionicPower` 工作电源 | PIVOT-leei26-power | 关断、开启 |
| 金属电子逸出功 | `capture`  | ANCHOR-console-capture | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `anodeBiasRangeV` | 0、120 |
| `anodeAccuracyV` | 0.1 |

已经实现的内容

- 显示实测仿真阳极电压和收集电流，独立灯丝与阳极调节
- 采样使用实际仿真电流及 Schottky 场修正，进入未饱和区则无有效数据

待补齐或实物校核的内容

- 无机壳工程尺寸，原厂照片用于比例重建
- 灯丝表面、阴极有效直径及空间电荷逐台实测待校准

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Lambda Scientific LEEI-26 与原厂询价](https://lambdasys.com/products/detail/31)
- [LEEI-26 测量理论与阴极温度表](https://lambdasys.com/uploads/info/LEEI-26-Theory.pdf)
- [LEEI-26 装置原厂目录](https://lambdasys.com/uploads/LEEI-26.pdf)
