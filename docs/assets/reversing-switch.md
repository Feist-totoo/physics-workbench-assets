# 双刀双掷换向开关

资产 ID 为 `reversing-switch`。商用参考原型为 **NKK Switches M2022SS1W01**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/reversing-switch.glb) · [单件 OpenUSD](../../usd/reversing-switch.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 断续切到预期触点档确认电流方向，采集正反向读数。
2. 先确认两组触点不会误接，未接通的实验状态保持开路。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lug-1` | 对准或接入点 | 存在 |
| `ANCHOR-lug-2` | 对准或接入点 | 存在 |
| `ANCHOR-lug-3` | 对准或接入点 | 存在 |
| `ANCHOR-lug-4` | 对准或接入点 | 存在 |
| `ANCHOR-lug-5` | 对准或接入点 | 存在 |
| `ANCHOR-lug-6` | 对准或接入点 | 存在 |
| `ANCHOR-switch-1` | 对准或接入点 | 存在 |
| `ANCHOR-switch-2` | 对准或接入点 | 存在 |
| `ANCHOR-switch-3` | 对准或接入点 | 存在 |
| `ANCHOR-switch-4` | 对准或接入点 | 存在 |
| `ANCHOR-switch-5` | 对准或接入点 | 存在 |
| `ANCHOR-switch-6` | 对准或接入点 | 存在 |
| `PIVOT-reverse-lever` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `direction` 电流方向 | PIVOT-reverse-lever | 正向、反向 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `bodyWidthMm` | 13 |
| `bodyDepthMm` | 12.7 |
| `bodyThicknessMm` | 8.9 |
| `leverLengthMm` | 10.5 |
| `leverDiameterMm` | 2.8 |
| `throwAngleDeg` | 25 |
| `currentDcA` | 4 |
| `voltageDcV` | 30 |
| `panelCutoutMm` | 6.5 |

已经实现的内容

- 六焊片、1/4-40 螺套安装和 ±25° 保持拨杆
- 教学接线座引出端子，换向时反转测试电流，热电偏置保持同号

待补齐或实物校核的内容

- 香蕉柱面板为教学夹具
- 触点弹跳和接触电阻待实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [NKK Series M 原厂开关尺寸图](https://www.nkkswitches.com/wp-content/uploads/2022/06/NKK-Switches-Toggles-Catalog.pdf)
- [DigiKey · M2022SS1W01](https://www.digikey.com/en/products/detail/nkk-switches/M2022SS1W01/1006922)
