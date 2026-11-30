# 200 mm 平凸透镜

资产 ID 为 `lens-190`。商用参考原型为 **Thorlabs LA1708-ML**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/lens-190.glb) · [单件 OpenUSD](../../usd/lens-190.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 作为 200 mm 成像透镜置于频谱面之后，沿轴调观察屏位置找清晰像。
2. 若第二块透镜漏装或像面离焦，图像不作为清晰样本。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双棱镜干涉](../courses.md#biprism)
- [阿贝成像与空间滤波](../courses.md#abbe-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-aperture-plane.001` | 对准或接入点 | 存在 |
| `ANCHOR-base-m6.008` | 对准或接入点 | 存在 |
| `ANCHOR-nominal-back-focus.001` | 对准或接入点 | 存在 |
| `PIVOT-optic-axis.007` | 可动控制件 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `focalLengthMm` | 200 |
| `curvatureRadiusMm` | 103 |
| `diameterMm` | 25.4 |
| `centerThicknessMm` | 2.8 |
| `edgeThicknessMm` | 2 |
| `clearDiameterMm` | 22.86 |
| `nominalBackFocusMm` | 198.2 |
| `materialIndexAt587_6Nm` | 1.517 |

已经实现的内容

- 按原厂曲率半径、外径和中心厚度实现单球面与平面，光轴和焦点锚点
- 可独立装入 4f 光路，标称焦距用于频谱离轴量和横向倍率

待补齐或实物校核的内容

- 采用标称焦距与近轴传播
- 镜片色差、镀层反射、球差和批次误差待校准
- 报告原焦距用可采购的同类商用型号替换，器材 ID 保留以兼容已有课程

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs 25.4 mm N-BK7 平凸透镜规格表](https://www.thorlabs.com/catalogpages/700.pdf)
- [MEETOPTICS · LA1708-ML](https://www.meetoptics.com/lenses/spherical/plano-convex-lens/s/thorlabs/p/LA1708-ML)
