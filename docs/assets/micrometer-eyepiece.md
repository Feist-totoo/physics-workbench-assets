# 十倍干涉条纹刻度放大镜

资产 ID 为 `micrometer-eyepiece`。商用参考原型为 **PHYWE 09831-00**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/micrometer-eyepiece.glb) · [单件 OpenUSD](../../usd/micrometer-eyepiece.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 先调刻线清晰度，再对焦条纹；跨多条亮纹读取位置差。
2. 以条纹间隔数而非亮纹条数作除数，对比单间隔读数的量化影响。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双棱镜干涉](../courses.md#biprism)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.024` | 对准或接入点 | 存在 |
| `ANCHOR-ocular-field` | 对准或接入点 | 存在 |
| `ANCHOR-reticle-plane` | 对准或接入点 | 存在 |
| `PIVOT-magnifier-focus` | 可动控制件 | 存在 |
| `PIVOT-magnifier-rail` | 可动控制件 | 存在 |
| `PIVOT-reticle-axis` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双棱镜干涉 | `screen` 狭缝至观测面 D | PIVOT-screen-travel、PIVOT-magnifier-rail | 0.45–1.05 m，步长 0.01m |
| 双棱镜干涉 | `magnifierFocusMm` 目镜焦距偏差 | PIVOT-magnifier-focus | -3–3 mm，步长 0.1mm |
| 双棱镜干涉 | `reticleIntervals` 跨越相邻亮纹间隔数 | ANCHOR-reticle-plane | 1–12，步长 1 |
| 双棱镜干涉 | `setup`  | 由工作台布置绑定 | 由该步骤决定 |
| 双棱镜干涉 | `capture`  | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `magnification` | 10 |
| `scaleLengthMm` | 10 |
| `scaleDivisionMm` | 0.1 |

已经实现的内容

- 按实物制作 100 个 0.1 mm 间隔，目镜独立调焦
- 屏与目镜切换，选择跨越若干条纹的刻度，按 0.1 mm 刻度读出间距

待补齐或实物校核的内容

- 外壳未发布工程尺寸，按照片和安装比例重建
- 调焦行程按教学范围

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PHYWE 09831-00 10 倍刻度放大镜](https://www.phywe.de/geraete-zubehoer/optische-komponenten-systeme/messlupe_1781_2712/)
- [PHYWE 菲涅耳双棱镜教学套装](https://www.phywe.ch/versuche-sets/schuelerversuche/fresnelscher-biprismaversuch_9397_10328/)
