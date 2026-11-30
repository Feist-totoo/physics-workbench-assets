# 数字万用表

资产 ID 为 `multimeter`。商用参考原型为 **Fluke 87V**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/multimeter.glb) · [单件 OpenUSD](../../usd/multimeter.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 确认 COM 与 VΩ 或 mA 端插接，按跨接电压或串接电流选择挡位。
2. 模式和插孔错配时报告对应错误，关闭输出后调整接线。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [太阳能电池特性](../courses.md#solar-cell)
- [非线性电路的混沌现象](../courses.md#nonlinear-chaos)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-10A` | 对准或接入点 | 存在 |
| `ANCHOR-COM` | 对准或接入点 | 存在 |
| `ANCHOR-V-OHM` | 对准或接入点 | 存在 |
| `ANCHOR-display-center.006` | 对准或接入点 | 存在 |
| `ANCHOR-mA-uA` | 对准或接入点 | 存在 |
| `PIVOT-selector` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 太阳能电池特性 | `capture`  | PIVOT-selector | 由该步骤决定 |
| 太阳能电池特性 | `meterA` mA 电流端 | ANCHOR-mA-uA | 电气连接 |
| 太阳能电池特性 | `meterV` V 电压端 | ANCHOR-V-OHM | 电气连接 |
| 太阳能电池特性 | `meterCOM` COM 公共端 | ANCHOR-COM | 电气连接 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 98 |
| `lengthMm` | 201 |
| `depthMm` | 52 |
| `currentInputs` | 2 |

已经实现的内容

- 前面板、LCD、四个端子和旋钮
- 太阳能电池电路把毫安支路接入独立 mA/µA 端，旋钮随档位变化

待补齐或实物校核的内容

- 原生菜单、输入阻抗模式和测量误差曲线

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Fluke · 原厂规格与图纸](https://www.fluke.com/en/product/electrical-testing/digital-multimeters/fluke-87v)
- [87V · 商家商品页](https://www.cef.co.uk/catalogue/products/1455913-digital-multimeter)
