# HU 2 及 n/p 型 Ge 载板

资产 ID 为 `virtual:hall:holder`。商用参考原型为 **PHYWE 11801-01 + 11802-01 + 11805-01**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-hall-holder.glb) · [单件 OpenUSD](../../usd/web-hall-holder.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 断开电流后换 n/p 型 Ge 载板，核对横向电压端和载流端。
2. 记录板型、温度及正反向电流，载流子类型的符号由模型给出。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [变温霍尔效应](../courses.md#hall)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-hall-ac-1` | 对准或接入点 | 存在 |
| `ANCHOR-hall-ac-2` | 对准或接入点 | 存在 |
| `ANCHOR-hall-current-display` | 对准或接入点 | 存在 |
| `ANCHOR-hall-probe-guide` | 对准或接入点 | 存在 |
| `ANCHOR-hall-temp-display` | 对准或接入点 | 存在 |
| `ANCHOR-hall-u-minus` | 对准或接入点 | 存在 |
| `ANCHOR-hall-u-plus` | 对准或接入点 | 存在 |
| `ANCHOR-hall-x-minus` | 对准或接入点 | 存在 |
| `ANCHOR-hall-x-plus` | 对准或接入点 | 存在 |
| `PIVOT-hall-board-seat` | 可动控制件 | 存在 |
| `PIVOT-hall-heater` | 可动控制件 | 存在 |
| `PIVOT-hall-temp-set` | 可动控制件 | 存在 |
| `PIVOT-hall-zero` | 可动控制件 | 存在 |
| `PIVOT-virtual-current` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 变温霍尔效应 | `type` 样品类型 | PIVOT-hall-board-seat | 更换为 p-Ge、更换为 n-Ge、抽出样品 |
| 变温霍尔效应 | `temp` 样品温度设定 | PIVOT-hall-temp-set | 25–140 °C，步长 1°C |
| 变温霍尔效应 | `hallHeat` HU 2 加热开关 | PIVOT-hall-heater | 允许样品加热、停止样品加热 |
| 变温霍尔效应 | `current` HU 2 样品电流 | 由工作台布置绑定 | -55–55 mA，步长 0.5mA |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `holderMm` | 160、105、25 |
| `carrierMm` | 73、70、3 |
| `geMm` | 20、10、1 |
| `sampleCurrentMa` | -55、55 |
| `holderMaxC` | 140 |

已经实现的内容

- 插换的双载板、晶片、Pt100、激励和温度显示
- 空槽、正负载流子、样品电流、加热和纵横向接线

待补齐或实物校核的内容

- 掺杂和迁移率温度模型未按单台实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PHYWE HU 2 原厂接口、供电和限值](https://www.phywe.com/es/fisica/fisica-moderna/fisica-atomica-y-molecular/unidad-hu-2-efecto-hall-phywe_1917_2848/)
- [PHYWE 11802-01 n-Ge 晶片与载板](https://www.phywe.com/physics/electricity-and-magnetism/simple-circuits-resistors-capacitors/hall-effect-n-ge-carrier-board_1920_2851/)
- [PHYWE 11805-01 p-Ge 晶片与载板](https://www.phywe.com/physics/electricity-magnetism/simple-circuits-resistors-capacitors/hall-effect-p-ge-carrier-board_1984_2915/)
- [PHYWE P2530102 原厂实物装配与采样手册](https://phywe-itemservice.s3.eu-central-1.amazonaws.com/sites/DMS-Phywe/PROD/de-DE/item/phy_itemtestinstruction/P2/P2530102/P2530102_en.pdf)
