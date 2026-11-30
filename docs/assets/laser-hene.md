# 氦氖激光器及支架

资产 ID 为 `laser-hene`。商用参考原型为 **Thorlabs HNL020LB**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/laser-hene.glb) · [单件 OpenUSD](../../usd/laser-hene.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将激光器装在支架上，关闭输出时校正中心高和指向，再开启观察屏。
2. 移开下游器材之前关光，断电与挡光分别记录。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光的偏振实验](../courses.md#polarization)
- [迈克尔逊干涉](../courses.md#michelson)
- [阿贝成像与空间滤波](../courses.md#abbe-imaging)
- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6` | 对准或接入点 | 存在 |
| `ANCHOR-base-m6.001` | 对准或接入点 | 存在 |
| `ANCHOR-laser-supply` | 对准或接入点 | 存在 |
| `ANCHOR-optical-output` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光的偏振实验 | `laser` 激光输出 | 由工作台布置绑定 | 由该步骤决定 |
| 迈克尔逊干涉 | `wave` 激光波长 | ANCHOR-optical-output | 632.8 nm · 氦氖 |
| 光电流成像 | `light` 扫描光源 | ANCHOR-optical-output | 开启、关闭 |
| 光电流成像 | `power` 入射光透射比例 | ANCHOR-optical-output | 0.1–1，步长 0.01 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `wavelengthNm` | 632.8 |
| `powerMw` | 2 |
| `lengthMm` | 271.78 |
| `diameterMm` | 44.2 |
| `beamDiameterMm` | 0.63 |
| `divergenceMrad` | 1.3 |
| `extinctionRatioMin` | 500 |

已经实现的内容

- 激光头、发射端、安装孔位置与独立电缆口
- 偏振台采用 2 mW 标称线偏振源

待补齐或实物校核的内容

- 外置电源外壳、实际预热漂移、关断遮光片完整结构
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [原厂系列外形与机械接口](https://www.thorlabs.com/catalogpages/V21/1279.pdf)
- [Volition · HNL020LB](https://www.govolition.com/product/V40-HNL020LB)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
