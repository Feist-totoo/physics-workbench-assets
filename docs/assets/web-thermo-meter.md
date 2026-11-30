# 高阻表与匹配负载

资产 ID 为 `virtual:thermo:meter`。商用参考原型为 **Fluke 87V**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-thermo-meter.glb) · [单件 OpenUSD](../../usd/web-thermo-meter.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 开路时用高阻挡，测匹配负载时切换负载条件并记录端电压。
2. 把开路斜率和负载功率分开分析，记录温差与负载。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [热电材料与塞贝克效应](../courses.md#thermo)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-10A` | 对准或接入点 | 存在 |
| `ANCHOR-COM` | 对准或接入点 | 存在 |
| `ANCHOR-V-OHM` | 对准或接入点 | 存在 |
| `ANCHOR-display-center` | 对准或接入点 | 存在 |
| `ANCHOR-mA-uA` | 对准或接入点 | 存在 |
| `ANCHOR-te-load-positive` | 对准或接入点 | 存在 |
| `ANCHOR-te-load-return` | 对准或接入点 | 存在 |
| `PIVOT-meter-selector` | 可动控制件 | 存在 |
| `PIVOT-virtual-capture` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 热电材料与塞贝克效应 | `setup`  | ANCHOR-V-OHM | 由该步骤决定 |
| 热电材料与塞贝克效应 | `capture`  | PIVOT-virtual-capture | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `inputResistanceOhm` | 10000000 |
| `connections` | V/Ω、COM、matched load |

已经实现的内容

- 四端子与选择旋钮、两组表笔连接、外接陶瓷功率电阻
- 高阻开路、匹配负载和反接所得端电压与符号

待补齐或实物校核的内容

- 匹配负载取模型内阻；未仿真万用表漂移和截位

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Fluke · 原厂规格与图纸](https://www.fluke.com/en/product/electrical-testing/digital-multimeters/fluke-87v)
- [87V · 商家商品页](https://www.cef.co.uk/catalogue/products/1455913-digital-multimeter)
- [Ferrotec 发电应用和匹配负载](https://thermal.ferrotec.com/technology/thermoelectric-reference-guide/thermalRef13/)
