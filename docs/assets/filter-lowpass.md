# 旋环式圆孔光阑

资产 ID 为 `filter-lowpass`。商用参考原型为 **Thorlabs SM1D12D**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/filter-lowpass.glb) · [单件 OpenUSD](../../usd/filter-lowpass.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将圆孔光阑放在频谱面并转环改变通光直径。
2. 孔径关闭至只保留低级频谱时，图像细节减少。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.011` | 对准或接入点 | 存在 |
| `ANCHOR-focal-plane` | 对准或接入点 | 存在 |
| `PIVOT-filter-drive` | 可动控制件 | 存在 |
| `PIVOT-iris-opening` | 可动控制件 | 存在 |
| `PIVOT-optic-axis.011` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 阿贝成像与空间滤波 | `aperture` 光阑开口半径 | PIVOT-filter-drive | 0.4–6 mm，步长 0.05mm |
| 阿贝成像与空间滤波 | `mask` 频谱掩膜 | PIVOT-optic-axis | 圆孔、通过 x 向频率、通过 y 向频率、P50K 微孔、EDU-TGC1 零级挡片 |
| 阿贝成像与空间滤波 | `maskShiftMm` 微孔或挡片横移 | PIVOT-mask-slide | -2–2 mm，步长 0.01mm |
| 阿贝成像与空间滤波 | `setup`  | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `outerDiameterMm` | 35.5 |
| `axialLengthMm` | 12 |
| `minDiameterMm` | 0.8 |
| `maxDiameterMm` | 12 |
| `sm1ThreadDiameterIn` | 1.035 |
| `threadsPerInch` | 40 |

已经实现的内容

- SM1 外壳、操作环和开孔可随旋环改变，物理开口半径限制通过的空间频率
- 开口经限位夹紧，像面误装时形成直接遮挡

待补齐或实物校核的内容

- 内部叶片联杆和刻线采用功能近似
- 二维样件的一级谱斑暂以 1 mm 为教学比例

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs SM1D12D 原厂旋环尺寸和开口范围](https://www.thorlabs.com/catalogpages/V21/327.PDF)
- [Thorlabs SM1D12D 原厂外廓图](https://www.thorlabs.com/catalogPages/203.pdf)
- [MEETOPTICS · SM1D12D](https://www.meetoptics.com/optomechanics/irises-and-apertures/threaded-iris/s/thorlabs/p/SM1D12D)
