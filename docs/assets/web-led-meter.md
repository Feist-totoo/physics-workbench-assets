# 电流表

资产 ID 为 `virtual:led:meter`。商用参考原型为 **Fluke 87V**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-led-meter.glb) · [单件 OpenUSD](../../usd/web-led-meter.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 把电流表串入 LED 支路，选择正确量程并读取 mA。
2. 未通流或量程错误时不产生有效 LED 曲线点。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [LED 特性测试](../courses.md#led)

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
| LED 特性测试 | `capture`  | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 98 |
| `lengthMm` | 201 |
| `depthMm` | 52 |
| `currentInputs` | 2 |

已经实现的内容

- 毫安挡与四个输入插孔、LCD 显示读数

待补齐或实物校核的内容

- 原生按钮菜单、输入负担电压与测量误差

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Fluke 原厂产品规格](https://www.fluke.com/en/product/electrical-testing/digital-multimeters/fluke-87v)
- [CEF · Fluke 87V](https://www.cef.co.uk/catalogue/products/1455913-digital-multimeter)
