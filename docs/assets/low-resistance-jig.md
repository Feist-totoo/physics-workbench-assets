# 可滑动四端电阻率测量架

资产 ID 为 `low-resistance-jig`。商用参考原型为 **PASCO EM-8812**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/low-resistance-jig.glb) · [单件 OpenUSD](../../usd/low-resistance-jig.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 固定试样外端后分别移动两个测压夹，直接读夹间距。
2. 夹间距写入电阻率计算，改变间距后单独采样。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-current-hi.001` | 对准或接入点 | 存在 |
| `ANCHOR-current-lo.001` | 对准或接入点 | 存在 |
| `ANCHOR-park-reference` | 对准或接入点 | 存在 |
| `ANCHOR-park-slider` | 对准或接入点 | 存在 |
| `ANCHOR-sense-hi.001` | 对准或接入点 | 存在 |
| `ANCHOR-sense-lo.001` | 对准或接入点 | 存在 |
| `ANCHOR-wire-center` | 对准或接入点 | 存在 |
| `PIVOT-clamp--1` | 可动控制件 | 存在 |
| `PIVOT-clamp-1` | 可动控制件 | 存在 |
| `PIVOT-reference-probe` | 可动控制件 | 存在 |
| `PIVOT-slider-probe` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `metal` 试样 | ANCHOR-wire-center | 铜线、铝线 |
| 双臂电桥测低电阻 | `length` 电压端间距 | PIVOT-slider-probe | 0.04–0.24 m，步长 0.001m |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `travelMm` | 240 |
| `seriesBallastOhms` | 0.5 |
| `fuseA` | 2 |
| `caseLengthPhotoEstimateMm` | 324 |

已经实现的内容

- 0–24 cm 刻尺、两端电流夹、参考探头和活动测压探头
- 测压探头位置关联有效样品长度和电阻，分离电流端与测量端

待补齐或实物校核的内容

- 外廓用原厂图的 24 cm 刻线定标，需实测底座三维尺寸
- 网页按手册额定电流限位，保险丝熔断瞬态待验证

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO EM-8812 原厂手册](https://cdn.pasco.com/product_document/Resistivity-Apparatus-Manual-EM-8812.pdf)
- [PASCO EM-8812 原厂产品规格](https://www.pasco.com/products/lab-apparatus/electricity-and-magnetism/circuits-and-components/em-8812)
- [METROTEH · PASCO EM-8812](https://www.metroteh.ba/proizvodi/electricity-and-magnetism/199/em-8812-16546/)
