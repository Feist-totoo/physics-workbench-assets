# 复射式直流检流计

资产 ID 为 `galvanometer`。商用参考原型为 **上海双特 AC15/4**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/galvanometer.glb) · [单件 OpenUSD](../../usd/galvanometer.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 先调零，确认灯和分流档，再在电桥接近平衡时观察光点偏移。
2. 灵敏档过量先退档，调零偏差必须与桥臂失衡区分。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-ac-220V` | 对准或接入点 | 存在 |
| `ANCHOR-ac-6V3` | 对准或接入点 | 存在 |
| `ANCHOR-input-negative` | 对准或接入点 | 存在 |
| `ANCHOR-input-positive` | 对准或接入点 | 存在 |
| `ANCHOR-shield-earth` | 对准或接入点 | 存在 |
| `PIVOT-lamp-switch` | 可动控制件 | 存在 |
| `PIVOT-light-spot` | 可动控制件 | 存在 |
| `PIVOT-sensitivity` | 可动控制件 | 存在 |
| `PIVOT-zero-adjust` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `galvoLamp` 检流计照明 | PIVOT-lamp-switch | 灭、亮 |
| 双臂电桥测低电阻 | `galvoSensitivity` 检流计分流档 | PIVOT-sensitivity | 短路、×0.01、×0.1、×1 |
| 双臂电桥测低电阻 | `galvoZero` 光点机械调零 | PIVOT-zero-adjust | -5–5 格，步长 0.1格 |
| 双臂电桥测低电阻 | `capture`  | ANCHOR-input-positive | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 270 |
| `depthMm` | 175 |
| `heightMm` | 155 |
| `totalMassKg` | 3.25 |
| `scaleDivisions` | 130 |
| `pitchMm` | 1 |
| `inputOhms` | 50 |
| `criticalExternalOhms` | 500 |
| `sensitivityAperDiv` | 5e-09 |
| `criticalDampingSecondsMax` | 4 |

已经实现的内容

- 光点随输入电流与分流档位平移，受刻尺限位；照明关闭时无光点
- 短路保护、低灵敏度到高灵敏度、机械调零、测量与保护接地端

待补齐或实物校核的内容

- 采用原厂性能限值作为仿真标称值
- 机壳除总包络外的局部尺寸由照片确定
- 尚未校准光路与阻尼瞬态

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [上海双特 AC15 系列原厂使用说明书](https://www.manuallib.com/download/pdf12/SHANGHAI-ELECTRICITY-WORK-EQUIPMENT-AC15-DIRECT-CURRENT-COMPLEX-SHOOT-TYPE-CHECK-FLOW-METER-MANUAL.PDF)
- [大西洋仪器网 · 上海双特 AC15/4](https://www.atltest.com.cn/Products/ProductShow.aspx?proId=4190)
