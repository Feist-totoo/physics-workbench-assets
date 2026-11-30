# 光探测器

资产 ID 为 `optical-detector`。商用参考原型为 **Thorlabs S120C**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/optical-detector.glb) · [单件 OpenUSD](../../usd/optical-detector.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将硅探头受光面朝向末级光束并接入功率计的探头端。
2. 拔掉探头应显示断线状态，遮挡探头才是低功率读数。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光的偏振实验](../courses.md#polarization)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.009` | 对准或接入点 | 存在 |
| `ANCHOR-detector-face` | 对准或接入点 | 存在 |
| `ANCHOR-sensor-cable` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光的偏振实验 | `sensorConnected` 探头连接 | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `bodyDiameterMm` | 30.5 |
| `bodyDepthMm` | 12.7 |
| `apertureDiameterMm` | 9.5 |
| `activeAreaSideMm` | 9.7 |
| `wavelengthMinNm` | 400 |
| `wavelengthMaxNm` | 1100 |
| `minPowerNw` | 50 |
| `maxPowerMw` | 50 |
| `totalMassKg` | 0.07 |

已经实现的内容

- 探头孔径与感光面、侧出线与功率计连接
- 断开探头可区分于光路挡住

待补齐或实物校核的内容

- 响应度曲线、线损与绝对功率校准
- 支架细节及实物测量校核

实物校准状态为待校准。质量记录为 0.07 kg。

## 参考资料

- [原厂光电探头规格](https://www.thorlabs.us/catalogpages/Obsolete/2025/PM100D.pdf)
- [Volition · S120C](https://www.govolition.com/product/V40-S120C)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
