# 直流稳压电源

资产 ID 为 `dc-supply`。商用参考原型为 **KORAD KA3005P**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/dc-supply.glb) · [单件 OpenUSD](../../usd/dc-supply.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 确认正负端与负载拓扑，检查设定电压或制动电流后再使能输出。
2. 供电关闭、恒压及限流状态由本课程电路分别显示。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [波尔共振与受迫振动](../courses.md#pohl-resonance)
- [太阳能电池特性](../courses.md#solar-cell)
- [非线性电路的混沌现象](../courses.md#nonlinear-chaos)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-current-center.001` | 对准或接入点 | 存在 |
| `ANCHOR-display-center.004` | 对准或接入点 | 存在 |
| `ANCHOR-earth.002` | 对准或接入点 | 存在 |
| `ANCHOR-positive.001` | 对准或接入点 | 存在 |
| `ANCHOR-return.001` | 对准或接入点 | 存在 |
| `ANCHOR-voltage-center.001` | 对准或接入点 | 存在 |
| `PIVOT-current-set.001` | 可动控制件 | 存在 |
| `PIVOT-key-LOCK.001` | 可动控制件 | 存在 |
| `PIVOT-key-M1.001` | 可动控制件 | 存在 |
| `PIVOT-key-M2.001` | 可动控制件 | 存在 |
| `PIVOT-key-OCP.001` | 可动控制件 | 存在 |
| `PIVOT-key-OVP.001` | 可动控制件 | 存在 |
| `PIVOT-key-V.001` | 可动控制件 | 存在 |
| `PIVOT-mains.001` | 可动控制件 | 存在 |
| `PIVOT-power.003` | 可动控制件 | 存在 |
| `PIVOT-voltage-set.001` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 波尔共振与受迫振动 | `dampingA` 涡流制动电流 | PIVOT-voltage-set | 0–1.2 A，步长 0.01A |
| 太阳能电池特性 | `voltage` 稳压源设定 | PIVOT-voltage-set | 0–2.4 V，步长 0.01V |
| 太阳能电池特性 | `supply+` 稳压源＋ | ANCHOR-positive | 电气连接 |
| 太阳能电池特性 | `supply-` 稳压源－ | ANCHOR-return | 电气连接 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 110 |
| `heightMm` | 156 |
| `depthMm` | 260 |
| `voltageMaxV` | 30 |
| `currentMaxA` | 5 |
| `voltageSetResolutionMv` | 10 |
| `labProtectionA` | 0.16 |

已经实现的内容

- 双数显、三接线柱、调节与输出开关
- 太阳能电池接线实时启停稳压输出并检验实验设定的过流保护

待补齐或实物校核的内容

- 过流阈值是虚拟台面设置
- 端口小信号响应、后板细节与 SCPI 菜单

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [KORAD KA 系列原厂操作手册](https://www.sra-shops.com/pub/media/docs/srasolder/instructions/ka3005ds-series-manual-en.pdf)
- [DigiKey · KA3005P](https://www.digikey.co.uk/en/products/detail/sra-soldering-products/KA3005P/10709868)
