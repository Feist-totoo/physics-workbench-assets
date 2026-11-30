# 100 mm 毛玻璃观察屏

资产 ID 为 `optical-screen`。商用参考原型为 **Thorlabs DG100X100-1500**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/optical-screen.glb) · [单件 OpenUSD](../../usd/optical-screen.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将毛面朝向出光侧，沿轨道移动，记录屏面位置和条纹或像面变化。
2. 计量时切换到带刻度读数的观察组件，屏面离焦应保留为不同工况。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双棱镜干涉](../courses.md#biprism)
- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.011` | 对准或接入点 | 存在 |
| `ANCHOR-screen-surface` | 对准或接入点 | 存在 |
| `PIVOT-screen-travel` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双棱镜干涉 | `screen` 狭缝至观测面 D | PIVOT-screen-travel、PIVOT-magnifier-rail | 0.45–1.05 m，步长 0.01m |
| 双棱镜干涉 | `magnifierFocusMm` 目镜焦距偏差 | PIVOT-magnifier-focus | -3–3 mm，步长 0.1mm |
| 双棱镜干涉 | `reticleIntervals` 跨越相邻亮纹间隔数 | ANCHOR-reticle-plane | 1–12，步长 1 |
| 双棱镜干涉 | `setup`  | 由工作台布置绑定 | 由该步骤决定 |
| 双棱镜干涉 | `capture`  | 由工作台布置绑定 | 由该步骤决定 |
| 阿贝成像与空间滤波 | `imagePlaneMm` 成像屏离焦距离 | PIVOT-screen-travel | -50–50 mm，步长 1mm |
| 阿贝成像与空间滤波 | `capture`  | ANCHOR-screen-surface | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 100 |
| `heightMm` | 100 |
| `thicknessMm` | 2 |
| `grit` | 1500 |
| `thicknessToleranceMm` | 0.2 |

已经实现的内容

- 原厂磨砂 N-BK7 玻璃尺寸，独立铝框和光轴接口
- 屏面投射物理模型的图像，移动屏面显示由几何弥散决定的离焦反馈

待补齐或实物校核的内容

- 支架按教学安装设计
- 玻璃角度散射曲线和投影照度尚未实测

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs DG100X100-1500 原厂目录与玻璃厚度](https://www.thorlabs.com/catalogpages/V21/897.pdf)
- [Government Scientific Source · DG100X100-1500](https://www.govsci.com/product-detail/Thorlabs/DG100X100-1500/EA/)
