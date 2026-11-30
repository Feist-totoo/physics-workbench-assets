# 干浴加热端与定制接触块

资产 ID 为 `virtual:thermo:thermostat`。商用参考原型为 **Benchmark Scientific BSH1001 + BSH100-CU**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-thermo-thermostat.glb) · [单件 OpenUSD](../../usd/web-thermo-thermostat.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 把热电片贴合加热端接触块，调目标温度并等实际温差稳定。
2. 热端设定与样品有效端温分开，未稳态作为不同工况。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [热电材料与塞贝克效应](../courses.md#thermo)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-tec-thermal-seat` | 对准或接入点 | 存在 |
| `ANCHOR-thermo-temp-display` | 对准或接入点 | 存在 |
| `PIVOT-thermo-heat-key` | 可动控制件 | 存在 |
| `PIVOT-thermo-warm-decrease` | 可动控制件 | 存在 |
| `PIVOT-thermo-warm-set` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 热电材料与塞贝克效应 | `hotC` 干浴设定温度 | PIVOT-thermo-warm-set、PIVOT-thermo-warm-decrease | 25–85 °C，步长 0.5°C |
| 热电材料与塞贝克效应 | `teHeat` 干浴状态 | PIVOT-thermo-heat-key | 开启干浴加热、停止干浴加热 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `envelopeMm` | 200、230、80 |
| `experimentSetpointC` | 25、85 |

已经实现的内容

- 干浴机壳、温控和可装入热电模块的铝块夹座
- 屏幕显示设定后实际温度，开关及接触状态进入热模型

待补齐或实物校核的内容

- 样品接触温降为稳态估计；夹具为适配模块的定制件

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Benchmark BSH1001 温控台及采购](https://www.benchmarkscientific.com/product/bsh1001/)
- [Benchmark BSH1000 Series 原厂面板与操作](https://diagnocine.com/Content/Upload/Product/datasheets/BSH1000%20Series%20Digital%20Dry%20Bath%20Instruction%20Manual%20v2.pdf)
- [Benchmark BSH100-CU 定制铝块](https://www.benchmarkscientific.com/wp-content/uploads/2024/04/2024-Catalog-1.22-LR.pdf)
