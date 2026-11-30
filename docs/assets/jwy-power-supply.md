# 双臂电桥稳压稳流源

资产 ID 为 `jwy-power-supply`。商用参考原型为 **KORAD KA3005P**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/jwy-power-supply.glb) · [单件 OpenUSD](../../usd/jwy-power-supply.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 确认电桥电流回路并在低设定上限接通电源，检查 CC/CV 状态。
2. 换样时关闭输出，超限或开路应显示独立的仪表状态。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-current-center` | 对准或接入点 | 存在 |
| `ANCHOR-display-center.001` | 对准或接入点 | 存在 |
| `ANCHOR-earth.001` | 对准或接入点 | 存在 |
| `ANCHOR-positive` | 对准或接入点 | 存在 |
| `ANCHOR-return` | 对准或接入点 | 存在 |
| `ANCHOR-voltage-center` | 对准或接入点 | 存在 |
| `PIVOT-current-set` | 可动控制件 | 存在 |
| `PIVOT-key-LOCK` | 可动控制件 | 存在 |
| `PIVOT-key-M1` | 可动控制件 | 存在 |
| `PIVOT-key-M2` | 可动控制件 | 存在 |
| `PIVOT-key-OCP` | 可动控制件 | 存在 |
| `PIVOT-key-OVP` | 可动控制件 | 存在 |
| `PIVOT-key-V` | 可动控制件 | 存在 |
| `PIVOT-mains` | 可动控制件 | 存在 |
| `PIVOT-power.001` | 可动控制件 | 存在 |
| `PIVOT-voltage-set` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `current` 测试电流 | PIVOT-voltage-set | 0.1–2 A，步长 0.1A |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 110 |
| `heightMm` | 156 |
| `depthMm` | 260 |
| `voltageMaxV` | 30 |
| `currentMaxA` | 5 |
| `voltageSetResolutionMv` | 10 |
| `labProtectionA` | 0.16 |
| `fixtureCurrentLimitA` | 2 |

已经实现的内容

- KA3005P 外形、输出插孔、显示区和前面板调节器
- 按测量架的 2 A 保险丝额定值限制测试电流

待补齐或实物校核的内容

- 现阶段电桥台验证恒流输出，电源菜单、故障保护、过渡响应待验证

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [KORAD KA 系列原厂操作手册](https://www.sra-shops.com/pub/media/docs/srasolder/instructions/ka3005ds-series-manual-en.pdf)
- [DigiKey · KA3005P](https://www.digikey.co.uk/en/products/detail/sra-soldering-products/KA3005P/10709868)
