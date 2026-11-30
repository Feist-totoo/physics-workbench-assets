# Benchmark BSH1001 及 BSH100-CU 定制样品块

资产 ID 为 `temperature-chamber`。商用参考原型为 **Benchmark Scientific BSH1001 + BSH100-CU**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/temperature-chamber.glb) · [单件 OpenUSD](../../usd/temperature-chamber.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 固定样品到匹配的铝块凹座，设干浴目标温度，等待样品结温稳定。
2. 显示块温和计算结温需分开，未接触时仍会有温度差。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [PN 结温度特性](../courses.md#pn-junction)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-block-anode` | 对准或接入点 | 存在 |
| `ANCHOR-block-cathode` | 对准或接入点 | 存在 |
| `ANCHOR-chamber-display-center` | 对准或接入点 | 存在 |
| `ANCHOR-chamber-power` | 对准或接入点 | 存在 |
| `ANCHOR-insert-sample` | 对准或接入点 | 存在 |
| `ANCHOR-rtd-well` | 对准或接入点 | 存在 |
| `PIVOT-block-lifter` | 可动控制件 | 存在 |
| `PIVOT-heat-run` | 可动控制件 | 存在 |
| `PIVOT-temp-decrease` | 可动控制件 | 存在 |
| `PIVOT-temp-increase` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| PN 结温度特性 | `temp` 干浴设定温度 | PIVOT-temp-increase、PIVOT-temp-decrease | 30–95 °C，步长 0.1°C |
| PN 结温度特性 | `heatRun` 干浴加热键 | PIVOT-heat-run | 停止加热、启动加热 |
| PN 结温度特性 | `sampleSeating` 试样与铝块接触 | ANCHOR-insert-sample | 压紧试样、试样悬起 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 200 |
| `depthMm` | 230 |
| `heightMm` | 80 |
| `aboveAmbientMinC` | 5 |
| `maxTemperatureC` | 150 |
| `incrementC` | 0.1 |
| `temperatureUniformityC` | 0.2 |

已经实现的内容

- 单加热井、温度触键、独立显示和温升指示口
- 定制铝块夹位、Pt100 放置位、热接触与未稳定时的温差

待补齐或实物校核的内容

- 铝块按实验二极管与 Pt100 自行设计加工方式，品牌组件为原型
- 设备热容和实际升温时间未标定

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Benchmark BSH1001 温控台及采购](https://www.benchmarkscientific.com/product/bsh1001/)
- [Benchmark BSH1000 Series 原厂面板与操作](https://diagnocine.com/Content/Upload/Product/datasheets/BSH1000%20Series%20Digital%20Dry%20Bath%20Instruction%20Manual%20v2.pdf)
- [Benchmark BSH100-CU 定制铝块](https://www.benchmarkscientific.com/wp-content/uploads/2024/04/2024-Catalog-1.22-LR.pdf)
