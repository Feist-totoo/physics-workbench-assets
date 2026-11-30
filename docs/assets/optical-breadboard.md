# M6 铝制光学面包板

资产 ID 为 `optical-breadboard`。商用参考原型为 **Thorlabs MB3090/M**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/optical-breadboard.glb) · [单件 OpenUSD](../../usd/optical-breadboard.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 先锁定台板并沿 M6 网格安装底座，将光轴抬到统一中心高。
2. 偏离网格时保持未安装状态，移动器件后重新校光。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光的偏振实验](../courses.md#polarization)
- [双棱镜干涉](../courses.md#biprism)
- [阿贝成像与空间滤波](../courses.md#abbe-imaging)
- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-m6-origin` | 对准或接入点 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 900 |
| `widthMm` | 300 |
| `nominalThicknessMm` | 12.7 |
| `holePitchMm` | 25 |
| `holeThreadMm` | 6 |
| `holeThreadPitchMm` | 1 |
| `gridColumns` | 36 |
| `gridRows` | 12 |
| `clearanceCounterbores` | 4 |

已经实现的内容

- 黑色阳极氧化台板外形、25 mm 网格和贯通孔
- 装配台站位与台面厚度一致

待补齐或实物校核的内容

- 四个偏置沉孔的完整尺寸与位置
- 螺纹牙面、螺栓装夹受力和板面平整度

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs 原厂铝制面包板系列目录](https://www.thorlabs.com/catalogpages/223.pdf)
- [Volition · MB3090/M](https://www.govolition.com/product/V40-MB3090%2FM)
