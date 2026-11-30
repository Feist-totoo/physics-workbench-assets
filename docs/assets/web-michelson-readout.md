# 磁吸毫米条纹观察屏

资产 ID 为 `virtual:michelson:readout`。商用参考原型为 **PASCO OS-9255A · Viewing Screen**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-michelson-readout.glb) · [单件 OpenUSD](../../usd/web-michelson-readout.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 把磁吸屏装到观察位，拖动毫米刻线在重合条纹上读数，记录过环。
2. 参考臂遮住后屏面仍可亮，但不存在随动镜位移变化的双束条纹。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [迈克尔逊干涉](../courses.md#michelson)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-screen-back` | 对准或接入点 | 存在 |
| `ANCHOR-screen-center` | 对准或接入点 | 存在 |
| `PIVOT-screen-index` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 迈克尔逊干涉 | `screenIndexMm` 白屏横移 | PIVOT-screen-index | -10–10 mm，步长 1mm |
| 迈克尔逊干涉 | `capture`  | ANCHOR-screen-center | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `scalePitchMm` | 1 |
| `attachment` | magnetic |

已经实现的内容

- 磁吸白屏和毫米刻线
- 可移动刻度观察实时干涉环及记录

待补齐或实物校核的内容

- 随 OS-9255A 供货的组件，原厂未公布单独订货号和外形尺寸

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO 012-07137D 干涉仪原厂手册](https://cdn.pasco.com/product_document/Precision-Interferometer-OS-9255A-Manual.pdf)
- [PASCO OS-9255A 产品及采购](https://www.pasco.com/products/lab-apparatus/light-and-optics/advanced-optics/precision-interferometer)
