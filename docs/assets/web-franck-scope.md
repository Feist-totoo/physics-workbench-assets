# PASCO 微电流放大器

资产 ID 为 `virtual:franck:scope`。商用参考原型为 **PASCO SE-6621**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-franck-scope.glb) · [单件 OpenUSD](../../usd/web-franck-scope.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 接通微电流放大器并选择合适量程，记录峰谷和峰间距。
2. 超量程保持截顶状态，标注读数来源再拟合峰间距。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [弗兰克–赫兹实验](../courses.md#franck)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-fh-current-display` | 对准或接入点 | 存在 |
| `ANCHOR-fh-current-input` | 对准或接入点 | 存在 |
| `ANCHOR-fh-data-output` | 对准或接入点 | 存在 |
| `PIVOT-fh-capture` | 可动控制件 | 存在 |
| `PIVOT-fh-range` | 可动控制件 | 存在 |
| `PIVOT-fh-zero` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 弗兰克–赫兹实验 | `fhRange` 接收电流量程 | PIVOT-fh-range | 10⁻⁸ A、10⁻⁹ A、10⁻¹⁰ A、10⁻¹¹ A、10⁻¹² A、10⁻¹³ A |
| 弗兰克–赫兹实验 | `capture`  | PIVOT-fh-capture | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `minimumFullScaleA` | 1e-13 |
| `maximumFullScaleA` | 1e-08 |
| `rangeCount` | 6 |

已经实现的内容

- 接收电流及数据接口，六档量程和过量程反馈
- 可逐点记录并绘制多阶氩激发峰谷读数

待补齐或实物校核的内容

- 参考原厂装置照片重建外壳比例
- 气压和阴极功率未做逐台实测，电流绝对值使用教学近似

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO SE-9639 套件与部件](https://www.pasco.com/products/lab-apparatus/modern-physics/quantum-physics/franck-hertz-system)
- [PASCO SE-9639 原厂结构与接线](https://cdn.pasco.com/product_document/012-14264B.pdf)
- [PASCO SE-6609 套件及电源测量台](https://www.pasco.com/products/lab-apparatus/fundamental-constants/photoelectric-effect-system)
