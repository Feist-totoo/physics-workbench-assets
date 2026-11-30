# F12 A/B 字符透射靶

资产 ID 为 `grating-character`。商用参考原型为 **Thorlabs EDU-FOP2/M · EDU-TGB1 F12**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/grating-character.glb) · [单件 OpenUSD](../../usd/grating-character.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 切换到 F12 字符靶后，先获取无滤波参考像，再逐步改变频谱掩膜。
2. 低频截断会模糊字符，教学模型以字符低频为主。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-F12-center` | 对准或接入点 | 存在 |
| `ANCHOR-base-m6.011` | 对准或接入点 | 存在 |
| `PIVOT-mask-lift.001` | 可动控制件 | 存在 |
| `PIVOT-mask-slide.001` | 可动控制件 | 存在 |
| `PIVOT-mask-translation.001` | 可动控制件 | 存在 |
| `PIVOT-optic-axis.010` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 阿贝成像与空间滤波 | `object` 透射光栅 | PIVOT-optic-axis | 正交光栅、一维光栅、F12 A/B 字符靶 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `pitchMicrometers` | 10 |
| `clearLineMicrometers` | 4 |
| `fieldWidthMicrometers` | 480 |
| `fieldHeightMicrometers` | 670 |
| `bWidthMicrometers` | 300 |
| `repeatCount` | 9 |
| `repeatPitchMicrometers` | 950 |
| `chromeOpticalDensity` | 3 |
| `outlinesMicrometers` | a = -240、-335、-76、335、76、335、240、-335、124、-335、76、-149、-85、-149、-127、-335，aHole = -63、-61、-3、172、55、-61，b = -140、-335、-140、335、42、335、104、317、146、257、160、193、147、115、112、64、147、26、160、-44、157、-220、136、-284、99、-323、46、-335，bHoles = -63、121、-63、256、37、256、76、230、86、188、69、146、35、121、-63、-246、-63、35、30、35、74、13、86、-34、86、-199、67、-230、32、-246 |

已经实现的内容

- 铬膜透光线宽和周期按原厂标称绘制，A 与 B 采用相互垂直的透光线
- 近轴相干模型按透镜和光阑截断空间频率

待补齐或实物校核的内容

- 字母轮廓和组间重复距离依据图 31 描摹近似
- 铬膜工艺和基片厚度采用制作与装夹估计

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs EDU-FOP2/M 原厂手册 · 第 31、32 图](https://neurophysics.ucsd.edu/courses/physics_4L/EDU-FOP2-English-Manual.pdf)
- [ONSNAB · Thorlabs EDU-FOP2/M 采购目录](https://onsnab.ru/gotovye-opticeskie-sistemy)
- [Thorlabs XYF1/M 原厂机械图](https://www.oxxius.ru/upload/iblock/d47/erbl0aa4m10l1mnyx43k5tdydw8b85mm/TTN157287_E0W.pdf)
