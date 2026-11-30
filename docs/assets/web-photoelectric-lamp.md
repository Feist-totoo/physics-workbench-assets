# 汞灯光源及轨道电源

资产 ID 为 `virtual:photoelectric:lamp`。商用参考原型为 **PASCO SE-6608**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-photoelectric-lamp.glb) · [单件 OpenUSD](../../usd/web-photoelectric-lamp.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 装上汞灯源并让出射口对准滤光轮，按步骤启动后观察光电流。
2. 关闭灯或加遮光盖校零，换滤片保留波长字段。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电效应测普朗克常量](../courses.md#photoelectric)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lamp-power-output` | 对准或接入点 | 存在 |
| `ANCHOR-optical-output` | 对准或接入点 | 存在 |
| `ANCHOR-track-datum` | 对准或接入点 | 存在 |
| `PIVOT-photo-lamp-power` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电效应测普朗克常量 | `photoLamp` 汞灯电源 | PIVOT-photo-lamp-power | 关断、开启 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `trackLengthMm` | 600 |
| `lampType` | SE-6597 mercury bulb |

已经实现的内容

- 600 mm 标尺轨道、汞灯箱和独立电源
- 电源关闭后光电流退回暗场基线

待补齐或实物校核的内容

- 灯壳和外接电源比例由原厂照片估算，未对原灯发射功率单独标定

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO SE-6608 汞灯及供电配件](https://www.pasco.com/products/lab-apparatus/light-and-optics/light-sources-and-lasers/se-6608)
- [PASCO SE-6609 套件及电源测量台](https://www.pasco.com/products/lab-apparatus/fundamental-constants/photoelectric-effect-system)
- [PASCO 012-13943B 光电效应仪器原厂手册](https://cdn.pasco.com/product_document/Photoelectric-Effect-Apparatus-Manual.pdf)
- [TecnoEdu · SE-6609 光电效应采购](https://tecnoedu.com/Pasco/SE6609.php)
