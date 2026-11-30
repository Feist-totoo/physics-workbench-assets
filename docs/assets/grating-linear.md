# 一维透射光栅

资产 ID 为 `grating-linear`。商用参考原型为 **Thorlabs GT25-03**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/grating-linear.glb) · [单件 OpenUSD](../../usd/grating-linear.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 固定一维光栅并对准激光，先观察无滤波时的各级衍射，再选择通过的谱级。
2. 换靶后使用新工况记录，谱点相对方向随栅线朝向变化。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.007` | 对准或接入点 | 存在 |
| `ANCHOR-diffraction-plane` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.008` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 阿贝成像与空间滤波 | `object` 透射光栅 | PIVOT-optic-axis | 正交光栅、一维光栅、F12 A/B 字符靶 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 25 |
| `widthMm` | 25 |
| `thicknessMm` | 3 |
| `groovesPerMm` | 300 |
| `blazeDegrees` | 17.5 |

已经实现的内容

- 正方形基片尺寸与衍射方向，频谱面一级谱位置按 300 槽/mm 计算

待补齐或实物校核的内容

- 微米栅槽与衍射效率标定
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [原厂透射型光栅目录](https://www.thorlabs.com/catalogpages/v20/747.pdf)
- [Volition · GT25-03](https://www.govolition.com/product/V40-GT25-03)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
