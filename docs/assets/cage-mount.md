# 笼式光学调整架

资产 ID 为 `cage-mount`。商用参考原型为 **Thorlabs CP02/M + ER2**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/cage-mount.glb) · [单件 OpenUSD](../../usd/cage-mount.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将笼架固定在光学台上，保持四杆平行并夹持所需器件。
2. 核对光轴穿过中心，笼杆遮光不作为样品信号。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-base-m6.010` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod.001` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod.002` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod.003` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod.004` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod.005` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod.006` | 对准或接入点 | 存在 |
| `ANCHOR-cage-rod.007` | 对准或接入点 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `cagePitchMm` | 30 |
| `rodDiameterMm` | 6 |
| `rodLengthMm` | 50.8 |
| `plateDepthMm` | 8.89 |

已经实现的内容

- 四杆孔阵、同轴安装和 SM1 固定圈

待补齐或实物校核的内容

- 安装板外廓和杆载荷待校验
- 支架细节及实物测量校核

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs 30 mm 笼架目录](https://www.thorlabs.com/catalogPages/229.pdf)
- [Thorlabs 商城 · CP02/M](https://www.thorlabs.com/item/CP02_M)
- [BA1/M 与公制支架资料](https://www.thorlabs.com/images/Catalog/V21/V21_1_Optomechanics.pdf)
