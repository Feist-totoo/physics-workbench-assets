# 限流直流电源

资产 ID 为 `virtual:led:source`。商用参考原型为 **KORAD KA3005P**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-led-source.glb) · [单件 OpenUSD](../../usd/web-led-source.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 把限流设在教学范围，连接正确支路后缓慢升压。
2. 反接、开路或达 20 mA 限流时保持相应电流状态。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [LED 特性测试](../courses.md#led)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-display-center` | 对准或接入点 | 存在 |
| `ANCHOR-earth` | 对准或接入点 | 存在 |
| `ANCHOR-positive` | 对准或接入点 | 存在 |
| `ANCHOR-return` | 对准或接入点 | 存在 |
| `PIVOT-virtual-voltage` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| LED 特性测试 | `voltage` 端电压 | PIVOT-virtual-voltage | 0–3.8 V，步长 0.01V |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 110 |
| `heightMm` | 156 |
| `depthMm` | 260 |
| `maxOutputVoltageV` | 30 |
| `maxOutputCurrentA` | 5 |
| `labLimitMa` | 20 |

已经实现的内容

- 实体外壳、三接线柱、设定旋钮和数字读数
- LED 课程采用 20 mA 课堂限流

待补齐或实物校核的内容

- 后板内部、限流过冲和按钮菜单

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [KORAD KA 系列面板与说明书](https://www.sra-shops.com/pub/media/docs/srasolder/instructions/ka3005ds-series-manual-en.pdf)
- [DigiKey · KA3005P](https://www.digikey.com/en/products/result?keywords=KA3005P)
