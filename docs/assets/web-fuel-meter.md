# PEM 极化测量电压表

资产 ID 为 `virtual:fuel:meter`。商用参考原型为 **Fluke 87V**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-fuel-meter.glb) · [单件 OpenUSD](../../usd/web-fuel-meter.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 把电压表跨接 PEM 正负端，按正确极性读电压。
2. 换接后核对负载电流及功率符号，断线状态直接可见。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [燃料电池极化特性](../courses.md#fuel)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-10A` | 对准或接入点 | 存在 |
| `ANCHOR-COM` | 对准或接入点 | 存在 |
| `ANCHOR-V-OHM` | 对准或接入点 | 存在 |
| `ANCHOR-display-center` | 对准或接入点 | 存在 |
| `ANCHOR-mA-uA` | 对准或接入点 | 存在 |
| `PIVOT-meter-selector` | 可动控制件 | 存在 |
| `PIVOT-virtual-capture` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 燃料电池极化特性 | `capture`  | PIVOT-virtual-capture | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `inputResistanceOhm` | 10000000 |
| `voltageSockets` | COM、V/Ω |

已经实现的内容

- 包胶外壳、刻度选择器、输入孔及带载实时电压
- 反接只反转表上电压，电流与功率由实际负载求得

待补齐或实物校核的内容

- 高阻测开路用教学近似，电表误差待核验

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Fluke · 原厂规格与图纸](https://www.fluke.com/en/product/electrical-testing/digital-multimeters/fluke-87v)
- [87V · 商家商品页](https://www.cef.co.uk/catalogue/products/1455913-digital-multimeter)
- [Horizon FCSU-023 原厂用户手册](https://static.rapidonline.com/pdf/16-4943m_v1.pdf)
