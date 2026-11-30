# 铝线试样

资产 ID 为 `aluminum-rod`。商用参考原型为 **PASCO EM-8813 · 铝线**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/aluminum-rod.glb) · [单件 OpenUSD](../../usd/aluminum-rod.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 断开测量电源后换装铝线，重测外径和两测压端间距后重新调平衡。
2. 铜线数据另存，材料类型必须进入本次采样工况。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-end--1.001` | 对准或接入点 | 存在 |
| `ANCHOR-end-1.001` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `metal` 试样 | ANCHOR-wire-center | 铜线、铝线 |
| 双臂电桥测低电阻 | `length` 电压端间距 | PIVOT-slider-probe | 0.04–0.24 m，步长 0.001m |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `diameterMm` | 1.016 |
| `lengthMm` | 300 |
| `resistivityOhmMeter` | 4.9e-08 |
| `resistivityTypicalUncertaintyOhmMeter` | 1e-09 |
| `maximumContinuousCurrentA` | 2 |

已经实现的内容

- 300 mm 两端可挂夹线材，采用原厂手册 0.040 in 名义直径
- 原厂典型电阻率参与计算，千分尺录入仅影响由平衡点推算的结果

待补齐或实物校核的内容

- 样品的合金批次和温度系数、截面公差待测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO EM-8812 原厂手册](https://cdn.pasco.com/product_document/Resistivity-Apparatus-Manual-EM-8812.pdf)
- [PASCO EM-8812 原厂产品规格](https://www.pasco.com/products/lab-apparatus/electricity-and-magnetism/circuits-and-components/em-8812)
- [VITTA Education · PASCO EM-8813](https://vittaeducation.com/product/replacement-wires-resistivity-apparatus-each/)
