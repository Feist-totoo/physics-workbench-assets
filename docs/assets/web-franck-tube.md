# PASCO 氩管及保护管座

资产 ID 为 `virtual:franck:tube`。商用参考原型为 **PASCO SE-9650A · SE-9645A + SE-9660**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-franck-tube.glb) · [单件 OpenUSD](../../usd/web-franck-tube.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 把氩管装入保护座，区分灯丝、两栅极和收集极端子。
2. 加热未到工况或栅极错接时按模型出现弱响应或无效曲线。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [弗兰克–赫兹实验](../courses.md#franck)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-fh-anode` | 对准或接入点 | 存在 |
| `ANCHOR-fh-filament-hi` | 对准或接入点 | 存在 |
| `ANCHOR-fh-filament-lo` | 对准或接入点 | 存在 |
| `ANCHOR-fh-g1` | 对准或接入点 | 存在 |
| `ANCHOR-fh-g2` | 对准或接入点 | 存在 |
| `ANCHOR-fh-k` | 对准或接入点 | 存在 |
| `ANCHOR-tube-key` | 对准或接入点 | 存在 |
| `PIVOT-fh-tube-seat` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 弗兰克–赫兹实验 | `gas` 放电管 | ANCHOR-tube-key | SE-9645A 氩管 |
| 弗兰克–赫兹实验 | `setup`  | PIVOT-fh-tube-seat | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `gas` | Ar |
| `excitationEnergyEv` | 11.54835 |
| `filamentMaxV` | 6.3 |
| `acceleratingMaxV` | 100 |
| `typicalPeakCount` | 6 |

已经实现的内容

- 氩玻璃管、四电极、灯丝和原厂连接端子
- 热发射、离散能损、遏止和极端断电均进入电流模型

待补齐或实物校核的内容

- 参考原厂装置照片重建外壳比例
- 气压和阴极功率未做逐台实测，电流绝对值使用教学近似

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO SE-9639 套件与部件](https://www.pasco.com/products/lab-apparatus/modern-physics/quantum-physics/franck-hertz-system)
- [PASCO SE-9639 原厂结构与接线](https://cdn.pasco.com/product_document/012-14264B.pdf)
- [PASCO SE-9650A 氩管与管座采购](https://www.pasco.com/products/lab-apparatus/fundamental-constants/se-9650)
- [NIST 中性氩能级](https://physics.nist.gov/PhysRefData/Handbook/Tables/argontable5.htm)
