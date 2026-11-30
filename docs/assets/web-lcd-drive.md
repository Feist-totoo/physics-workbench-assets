# 液晶 2 kHz 交流驱动器

资产 ID 为 `virtual:lcd:drive`。商用参考原型为 **Thorlabs LCC25**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-lcd-drive.glb) · [单件 OpenUSD](../../usd/web-lcd-drive.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 连接液晶器件，再选择交流驱动输出并调有效值。
2. 输出关闭返回零驱动工况，不把设定电压直接当实到液晶的电压。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [液晶电光效应](../courses.md#lcd)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lcc-ac-out` | 对准或接入点 | 存在 |
| `ANCHOR-lcc-external-in` | 对准或接入点 | 存在 |
| `ANCHOR-lcc-usb` | 对准或接入点 | 存在 |
| `ANCHOR-lcc25-display` | 对准或接入点 | 存在 |
| `PIVOT-function-0` | 可动控制件 | 存在 |
| `PIVOT-function-1` | 可动控制件 | 存在 |
| `PIVOT-function-2` | 可动控制件 | 存在 |
| `PIVOT-function-3` | 可动控制件 | 存在 |
| `PIVOT-lcc-output-enable` | 可动控制件 | 存在 |
| `PIVOT-virtual-voltage` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 液晶电光效应 | `voltage` 驱动有效值 | 由工作台布置绑定 | 0–25 Vrms，步长 0.001Vrms |
| 液晶电光效应 | `lcOutput` 2 kHz 输出 | PIVOT-lcc-output-enable | 开启液晶交流输出、关断液晶交流输出 |
| 液晶电光效应 | `lcCable` BNC 驱动线 | ANCHOR-lcc-ac-out | 插入 BNC 驱动线、拔下 BNC 驱动线 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `chassisMm` | 146.26、65.69、290.2 |
| `frequencyHz` | 2000 |
| `outputVrms` | 0、25 |
| `resolutionV` | 0.001 |
| `dcOffsetMaxMv` | 10 |

已经实现的内容

- 数字显示、输出旋钮、BNC、USB-B
- 输出启停及 BNC 接通影响液晶端有效值

待补齐或实物校核的内容

- 网页模拟恒电压模式；双电压调制、USB 指令未建模

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs LCC25 原厂规格和方波输出](https://www.thorlabs.com/catalogpages/V21/923.PDF)
- [Thorlabs LCC25 原厂说明书 Fig. 4–6](https://www.manualslib.com/manual/1615847/Thorlabs-Lcc25.html)
- [Thorlabs LCC25 型号选购](https://www.thorlabs.com/item/LCC25)
