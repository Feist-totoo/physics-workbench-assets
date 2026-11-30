# 采集显示器

资产 ID 为 `acquisition-monitor`。商用参考原型为 **Dell P2422H / 210-BBCC**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/acquisition-monitor.glb) · [单件 OpenUSD](../../usd/acquisition-monitor.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 连接正确输入再打开显示器，按通道查看采样输出。
2. 断电或输入缺失显示相应状态，波形来自采集端。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [波尔共振与受迫振动](../courses.md#pohl-resonance)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-DISPLAYPORT` | 对准或接入点 | 存在 |
| `ANCHOR-HDMI` | 对准或接入点 | 存在 |
| `ANCHOR-IEC` | 对准或接入点 | 存在 |
| `ANCHOR-USB-DOWNLINK` | 对准或接入点 | 存在 |
| `ANCHOR-USB-UPLINK` | 对准或接入点 | 存在 |
| `ANCHOR-VGA` | 对准或接入点 | 存在 |
| `ANCHOR-display-center` | 对准或接入点 | 存在 |
| `ANCHOR-vesa` | 对准或接入点 | 存在 |
| `ANCHOR-vesa.001` | 对准或接入点 | 存在 |
| `ANCHOR-vesa.002` | 对准或接入点 | 存在 |
| `ANCHOR-vesa.003` | 对准或接入点 | 存在 |
| `PIVOT-monitor-input` | 可动控制件 | 存在 |
| `PIVOT-monitor-power` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 波尔共振与受迫振动 | `monitorPower` 显示器电源 | PIVOT-monitor-power | 关机、开机 |
| 波尔共振与受迫振动 | `displayInput` 显示器输入 | PIVOT-monitor-input | DisplayPort · 采集电脑、HDMI · 未连接、VGA · 未连接 |
| 波尔共振与受迫振动 | `capture`  | ANCHOR-display-center | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 537.8 |
| `screenWidthMm` | 527.04 |
| `screenHeightMm` | 296.46 |
| `bodyHeightMm` | 318.5 |
| `bodyDepthMm` | 52.15 |
| `lowestWithStandHeightMm` | 364 |
| `standDepthMm` | 179.57 |
| `mountPitchMm` | 100 |
| `pixelWidth` | 1920 |
| `pixelHeight` | 1080 |
| `refreshHz` | 60 |

已经实现的内容

- 按原厂尺度制作 23.8 英寸屏幕、底座、后部电源和视频接口
- 屏幕显示采集画面，关机和未接输入会阻止采集并显示相应状态

待补齐或实物校核的内容

- 支架按最低高度固定，旋转和升降未联动
- 屏幕显示用网页矢量采集界面，实际刷新延迟未验证

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Dell P2422H 原厂机械尺寸图](https://dl.dell.com/manuals/all-products/esuprt_electronics_accessories/esuprt_electronics_accessories_monitor/dell-p2422h-monitor_Reference-Guide_en-us.pdf)
- [Dell P2422H 原厂接口与规格](https://www.dell.com/en-us/shop/dell-24-inch-fhd-computer-monitor-p2422h/apd/210-bbcc/monitors-monitor-accessories)
- [Newegg · Dell P2422H](https://www.newegg.com/dell-24/p/0JC-0004-00SN5)
