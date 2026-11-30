# PT1/M 单轴微调平台

资产 ID 为 `translation-stage`。商用参考原型为 **Thorlabs PT1/M**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/translation-stage.glb) · [单件 OpenUSD](../../usd/translation-stage.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 拧单轴微调旋钮推动样品，确认运动方向后观察图像焦面或边缘变化。
2. 比较移动前后样品位置，将位移写入图像元数据。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-stage-base-m6--0.04` | 对准或接入点 | 存在 |
| `ANCHOR-stage-base-m6-0.04` | 对准或接入点 | 存在 |
| `ANCHOR-stage-index` | 对准或接入点 | 存在 |
| `ANCHOR-stage-table-center` | 对准或接入点 | 存在 |
| `PIVOT-stage-carriage` | 可动控制件 | 存在 |
| `PIVOT-stage-micrometer` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电流成像 | `position` PT1/M 横向位移 | PIVOT-stage-micrometer | -60–60 μm，步长 10μm |
| 光电流成像 | `setup`  | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `travelMm` | 25 |
| `micrometerPitchMm` | 0.5 |
| `scaleDivisionMm` | 0.01 |
| `bottomWidthMm` | 76.2 |
| `bottomLengthMm` | 101.6 |
| `tableHeightMm` | 20.3 |

已经实现的内容

- 滚道、16 个 M6 台面孔和 10 µm 刻度
- 鼓轮一圈 0.5 mm，台面和样品同步平移

待补齐或实物校核的内容

- 轴承内滚珠未拆件，实验仅在行程中部做微米级扫描

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs PT1/M 丝杠和平台规格](https://www.thorlabs.com/catalogpages/V21/494.PDF)
- [Thorlabs PT1/M 工程图 Rev K](https://spegroup.ru/upload/wikifiles/chertezh_PT1_M.pdf)
- [Volition PT1/M](https://www.govolition.com/product/V40-PT1%2FM)
