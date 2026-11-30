# 微电流放大器与偏压源

资产 ID 为 `virtual:photoelectric:meter`。商用参考原型为 **PASCO SE-6621 + SE-6615**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-photoelectric-meter.glb) · [单件 OpenUSD](../../usd/web-photoelectric-meter.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 遮光校零，选择微电流量程，再调偏压逼近截止并读取电势。
2. 过量程和反接需显示实际状态，各波长分别采样。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电效应测普朗克常量](../courses.md#photoelectric)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-bias-display-center` | 对准或接入点 | 存在 |
| `ANCHOR-bias-positive` | 对准或接入点 | 存在 |
| `ANCHOR-current-display-center` | 对准或接入点 | 存在 |
| `ANCHOR-current-input` | 对准或接入点 | 存在 |
| `ANCHOR-data-interface-current` | 对准或接入点 | 存在 |
| `ANCHOR-data-interface-voltage` | 对准或接入点 | 存在 |
| `ANCHOR-retarding-negative` | 对准或接入点 | 存在 |
| `PIVOT-photo-bias` | 可动控制件 | 存在 |
| `PIVOT-photo-bias-mode` | 可动控制件 | 存在 |
| `PIVOT-photo-range` | 可动控制件 | 存在 |
| `PIVOT-photo-zero` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电效应测普朗克常量 | `biasV` 光电管端偏压 | PIVOT-photo-bias | -4.5–30 V，步长 0.001V |
| 光电效应测普朗克常量 | `photoRange` 电流量程 | PIVOT-photo-range | 10⁻⁸ A、10⁻⁹ A、10⁻¹⁰ A、10⁻¹¹ A、10⁻¹² A、10⁻¹³ A |
| 光电效应测普朗克常量 | `photoZero` 电流调零 | PIVOT-photo-zero | 保留零偏、已校零 |
| 光电效应测普朗克常量 | `biasMode` 偏置输出模式 | PIVOT-photo-bias-mode | −4.5 至 0 V、−4.5 至 +30 V |
| 光电效应测普朗克常量 | `capture`  | ANCHOR-bias-display-center | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `biasNarrowV` | -4.5、0 |
| `biasWideV` | -4.5、30 |
| `minimumFullScaleA` | 1e-13 |
| `maximumFullScaleA` | 1e-08 |
| `rangeCount` | 6 |

已经实现的内容

- 双显示的实验偏压电源及微电流放大器，六档量程、暗场调零、反接工况和数字读数
- 可用实测仿真截止电压拟合普朗克常量

待补齐或实物校核的内容

- 外壳未标尺寸，按原厂照片估计，无实机调零噪声与增益校准

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO SE-6609 套件及电源测量台](https://www.pasco.com/products/lab-apparatus/fundamental-constants/photoelectric-effect-system)
- [PASCO 012-13943B 光电效应仪器原厂手册](https://cdn.pasco.com/product_document/Photoelectric-Effect-Apparatus-Manual.pdf)
- [TecnoEdu · SE-6609 光电效应采购](https://tecnoedu.com/Pasco/SE6609.php)
