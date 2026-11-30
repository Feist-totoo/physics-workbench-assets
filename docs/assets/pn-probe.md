# PN 结温度传感器

资产 ID 为 `pn-probe`。商用参考原型为 **Vishay 1N4148-TAP**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/pn-probe.glb) · [单件 OpenUSD](../../usd/pn-probe.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 保持二极管正向恒流和样品夹接触，等结温稳定再读正向压降。
2. 反接、接触松脱和未稳态读数分别报告并记录。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [PN 结温度特性](../courses.md#pn-junction)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-anode` | 对准或接入点 | 存在 |
| `ANCHOR-cathode` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| PN 结温度特性 | `temp` 干浴设定温度 | PIVOT-temp-increase、PIVOT-temp-decrease | 30–95 °C，步长 0.1°C |
| PN 结温度特性 | `heatRun` 干浴加热键 | PIVOT-heat-run | 停止加热、启动加热 |
| PN 结温度特性 | `sampleSeating` 试样与铝块接触 | ANCHOR-insert-sample | 压紧试样、试样悬起 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `diameterMm` | 1.75 |
| `lengthMm` | 3.4 |
| `leadDiameterMmMax` | 0.55 |
| `leadLengthMmMin` | 25.4 |
| `maxReverseV` | 75 |

已经实现的内容

- DO-35 玻璃壳体、阴极色环和独立阳极／阴极锚点
- 用于恒流正向压降实验

待补齐或实物校核的内容

- 厂家典型温度曲线拟合及单件实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Vishay · 原厂规格与图纸](https://www.digikey.com/htmldatasheets/production/1227458/0/0/1/1N4148.pdf)
- [1N4148-TAP · 商家商品页](https://www.digikey.com/en/products/detail/vishay-general-semiconductor-diodes-division/1N4148-TAP/3104296)
