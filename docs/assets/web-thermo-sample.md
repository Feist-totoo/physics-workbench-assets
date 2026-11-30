# 127 对热电模块与冷热端夹具

资产 ID 为 `virtual:thermo:sample`。商用参考原型为 **Ferrotec 9500/127/060 B**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-thermo-sample.glb) · [单件 OpenUSD](../../usd/web-thermo-sample.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 确认热端、冷端装向和夹紧，比较开路与不同负载下的电压。
2. 换热端方向会改变电压符号，热接触失效会降低有效温差。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [热电材料与塞贝克效应](../courses.md#thermo)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-tec-lower` | 对准或接入点 | 存在 |
| `ANCHOR-tec-negative` | 对准或接入点 | 存在 |
| `ANCHOR-tec-positive` | 对准或接入点 | 存在 |
| `ANCHOR-tec-upper` | 对准或接入点 | 存在 |
| `PIVOT-tec-cold-plate` | 可动控制件 | 存在 |
| `PIVOT-tec-seat` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 热电材料与塞贝克效应 | `teOrientation` 热面方向 | PIVOT-tec-seat | 下陶瓷面贴干浴、翻面后贴干浴 |
| 热电材料与塞贝克效应 | `teContact` 模块夹持 | PIVOT-tec-cold-plate | 压紧模块、松开夹具 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `sizeMm` | 39.7、39.7、4.16 |
| `couples` | 127 |
| `maxCurrentA` | 6 |
| `maxDeltaKAt50C` | 72 |

已经实现的内容

- 双陶瓷板、254 个热电臂、双引线、散热夹具
- 翻面与松夹影响模块温差、开路电势、内阻和匹配功率

待补齐或实物校核的内容

- 内部臂间排布和夹具由教学结构重建；原厂材料模型需实机核验

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Ferrotec 9500/127/060 B 原厂规格及询价](https://thermal.ferrotec.com/products/peltier-thermoelectric-cooler-modules/9500_127_060-b/)
- [Ferrotec 温度相关系数和换算](https://thermal.ferrotec.com/technology/thermoelectric-reference-guide/thermalref11/)
- [Ferrotec 发电应用和匹配负载](https://thermal.ferrotec.com/technology/thermoelectric-reference-guide/thermalRef13/)
