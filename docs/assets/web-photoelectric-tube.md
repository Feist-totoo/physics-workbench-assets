# 光电管双转轮模组

资产 ID 为 `virtual:photoelectric:tube`。商用参考原型为 **PASCO SE-6624**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-photoelectric-tube.glb) · [单件 OpenUSD](../../usd/web-photoelectric-tube.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 先选滤光轮波长，再选孔径轮通光孔，稳定后调偏压。
2. 换孔径主要改变光电流大小，拟合截止电势时保留光谱工况。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电效应测普朗克常量](../courses.md#photoelectric)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-anode-a` | 对准或接入点 | 存在 |
| `ANCHOR-cathode-aperture` | 对准或接入点 | 存在 |
| `ANCHOR-cathode-k` | 对准或接入点 | 存在 |
| `ANCHOR-guarded-photocurrent` | 对准或接入点 | 存在 |
| `PIVOT-aperture-wheel` | 可动控制件 | 存在 |
| `PIVOT-filter-wheel` | 可动控制件 | 存在 |
| `PIVOT-photodiode-cap` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光电效应测普朗克常量 | `wave` 光电管滤光轮 | PIVOT-filter-wheel | 365.0 nm、404.7 nm、435.8 nm、546.1 nm、578.0 nm |
| 光电效应测普朗克常量 | `apertureMm` 光孔直径 | PIVOT-aperture-wheel | Ø2 mm、Ø4 mm、Ø8 mm |
| 光电效应测普朗克常量 | `setup`  | PIVOT-photodiode-cap | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `filterNm` | 365、404.7、435.8、546.1、578 |
| `apertureMm` | 2、4、8 |
| `spectralResponseNm` | 300、700 |
| `anode` | nickel ring |
| `effectiveWorkFunctionEv` | 2.05 |

已经实现的内容

- 五个真实滤光轮孔位、三种实际孔径以及挡光保护盖
- 带 A/K 接线及屏蔽电流端，孔径面积改变光电流，滤光片改变截止电压

待补齐或实物校核的内容

- 原厂未单列外壳机械尺寸及实际阴极响应，灯谱功率和等效逸出功采用教学值

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO SE-6624 标称滤光和光孔参数](https://www.pasco.com/products/lab-apparatus/fundamental-constants/se-6624)
- [PASCO SE-6609 套件及电源测量台](https://www.pasco.com/products/lab-apparatus/fundamental-constants/photoelectric-effect-system)
- [PASCO 012-13943B 光电效应仪器原厂手册](https://cdn.pasco.com/product_document/Photoelectric-Effect-Apparatus-Manual.pdf)
- [TecnoEdu · SE-6609 光电效应采购](https://tecnoedu.com/Pasco/SE6609.php)
