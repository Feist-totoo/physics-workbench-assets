# 接线导线

资产 ID 为 `banana-lead`。商用参考原型为 **Pomona Electronics B-12-2**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/banana-lead.glb) · [单件 OpenUSD](../../usd/banana-lead.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 根据电流端、测压端和地线标志逐一插入插座并检查端点连通。
2. 移走仪表后删除它的接线，悬空端不得隐式导通。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)
- [PN 结温度特性](../courses.md#pn-junction)
- [RLC 串联暂态效应](../courses.md#rlc-transient)
- [非线性电路的混沌现象](../courses.md#nonlinear-chaos)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-plug--1` | 对准或接入点 | 存在 |
| `ANCHOR-plug-1` | 对准或接入点 | 存在 |
| `ANCHOR-stack--1` | 对准或接入点 | 存在 |
| `ANCHOR-stack-1` | 对准或接入点 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 304.8 |
| `nominalPinDiameterMm` | 4 |

已经实现的内容

- 红色绝缘线、可堆叠 4 mm 插头与导线端口

待补齐或实物校核的内容

- 绝缘本体详细尺寸、端子接触电阻和弯曲刚度

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Pomona Electronics · 原厂规格与图纸](https://s4staticassets.blob.core.windows.net/catalogs/pomonaoem.pdf)
- [B-12-2 · 商家商品页](https://www.digikey.com/en/products/detail/pomona-electronics/B-12-2/603350)
