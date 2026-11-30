# 可调狭缝

资产 ID 为 `slit`。商用参考原型为 **Thorlabs VA100C/M**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/slit.glb) · [单件 OpenUSD](../../usd/slit.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 交替调节双刀口的开口与位置，使单缝中心落在光轴上。
2. 对比开口改变前后的亮度和条纹可见性，过宽时缩小缝宽。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双棱镜干涉](../courses.md#biprism)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.006` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.005` | 可动控制件 | 存在 |
| `PIVOT-slit-blade-left` | 可动控制件 | 存在 |
| `PIVOT-slit-blade-right` | 可动控制件 | 存在 |
| `PIVOT-slit-drive` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双棱镜干涉 | `lampPower` 钠灯镇流器 | PIVOT-lamp-power | 关闭、预热、稳定出光 |
| 双棱镜干涉 | `slitWidth` 狭缝机械开度 | PIVOT-slit-drive | 0–6 mm，步长 0.001mm |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `slitMinMm` | 0 |
| `slitMaxMm` | 6 |
| `micrometerPitchMm` | 0.5 |
| `cageSpacingMm` | 30 |
| `rodDiameterMm` | 6 |

已经实现的内容

- 双刀口等量对称运动，微分头按每转 0.5 mm 联动
- 双棱镜实验可验证闭合与宽缝对干涉可见度的影响

待补齐或实物校核的内容

- 外壳精确轮廓及刀口回差
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs VA100C/M 工程图](https://www.oxxius.ru/upload/iblock/008/kkpai6vfochr181f4z5idmn8itnrgvct/TTN043765_E0W.pdf)
- [OptoMechs · VA100 系列](https://optomechs.com/products/thor-labs/optomechanics/VA100)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
