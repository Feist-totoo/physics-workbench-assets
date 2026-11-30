# 可逆 PEM 教学单电池

资产 ID 为 `virtual:fuel:cell`。商用参考原型为 **Horizon Fuel Cell Technologies FCSU-023**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-fuel-cell.glb) · [单件 OpenUSD](../../usd/web-fuel-cell.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 按气路端口与电极标记布置教学 PEM 电池，再量开路与带载电压。
2. 虚拟气路缺供或接错时改变极化曲线状态，避免采成正常带载样本。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [燃料电池极化特性](../courses.md#fuel)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-H2-in` | 对准或接入点 | 存在 |
| `ANCHOR-H2-out` | 对准或接入点 | 存在 |
| `ANCHOR-H2-reservoir` | 对准或接入点 | 存在 |
| `ANCHOR-O2-in` | 对准或接入点 | 存在 |
| `ANCHOR-O2-out` | 对准或接入点 | 存在 |
| `ANCHOR-O2-reservoir` | 对准或接入点 | 存在 |
| `ANCHOR-pem-negative` | 对准或接入点 | 存在 |
| `ANCHOR-pem-positive` | 对准或接入点 | 存在 |
| `PIVOT-H2-reservoir` | 可动控制件 | 存在 |
| `PIVOT-O2-reservoir` | 可动控制件 | 存在 |
| `PIVOT-pem-gas-valve` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 燃料电池极化特性 | `pemGas` 电池供气状态 | PIVOT-pem-gas-valve | 供气正常、气路缺气、膜干燥 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `bodyMm` | 54、54、17 |
| `massG` | 69.7 |
| `nominalV` | 0.6 |
| `nominalMa` | 360 |
| `nominalMw` | 210 |
| `bananaMm` | 2 |

已经实现的内容

- 蓝色端板、四气口、螺栓、2 mm 输出和独立气瓶
- 气路断接或干燥改变极化曲线和带载电流

待补齐或实物校核的内容

- 电化学由标称工作点约束，稳态模式限燃料电池发电

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Horizon FCSU-023 原厂用户手册](https://static.rapidonline.com/pdf/16-4943m_v1.pdf)
- [Horizon FCSU-023 原厂装配图和外形](https://www.tiendafotovoltaica.es/WebRoot/StoreES/Shops/61359426/MediaGallery/HORIZON/FCSU-023_Assembly_Guide.pdf)
- [STEMfinity Horizon FCSU-023B 教学采购](https://stemfinity.com/products/horizon-pem-reversible-fuel-cell-set-of-5)
