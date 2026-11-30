# 光功率计

资产 ID 为 `optical-power-meter`。商用参考原型为 **Thorlabs PM100D2**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/optical-power-meter.glb) · [单件 OpenUSD](../../usd/optical-power-meter.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 确认 S120C 接口已连接，选择相应波长并读 mW；需要时先做暗读数。
2. 区分探头断线、波长工况和实际遮光，拟合保留原始读数。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光的偏振实验](../courses.md#polarization)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-DETECTOR` | 对准或接入点 | 存在 |
| `ANCHOR-display-center.002` | 对准或接入点 | 存在 |
| `ANCHOR-tripod-thread` | 对准或接入点 | 存在 |
| `ANCHOR-usb-c` | 对准或接入点 | 存在 |
| `PIVOT-DELTA` | 可动控制件 | 存在 |
| `PIVOT-DOWN` | 可动控制件 | 存在 |
| `PIVOT-LAMBDA` | 可动控制件 | 存在 |
| `PIVOT-LEFT` | 可动控制件 | 存在 |
| `PIVOT-MENU` | 可动控制件 | 存在 |
| `PIVOT-OK` | 可动控制件 | 存在 |
| `PIVOT-PWR` | 可动控制件 | 存在 |
| `PIVOT-RIGHT` | 可动控制件 | 存在 |
| `PIVOT-UP` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 光的偏振实验 | `capture` 记录当前功率 | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 163 |
| `widthMm` | 98.4 |
| `heightMm` | 35 |
| `screenWidthMm` | 71 |
| `screenHeightMm` | 53.3 |
| `totalMassKg` | 0.355 |

已经实现的内容

- 侧面 DE-9 探头口与触摸屏，屏幕由光路模型实时驱动
- 探头拔插及采集状态

待补齐或实物校核的内容

- 支架背面内部、控制器原生菜单和实物校准
- 支架细节及实物测量校核

实物校准状态为待校准。质量记录为 0.355 kg。

## 参考资料

- [原厂 PM100D2 机械图与面板手册](https://media.thorlabscms.cn/globalassets/items/p/pm/pm1/pm100d2/doc-102793.pdf?v=0116021237)
- [EMIN · PM100D2](https://emin.vn/ko/thorlabspm100d2-bo-dieu-khien-cong-suat-nang-luong-quang-hoc-thorlabs-pm100d2-10809894/pr.html)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
