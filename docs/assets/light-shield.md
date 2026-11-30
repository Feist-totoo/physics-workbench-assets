# 遮光罩

资产 ID 为 `light-shield`。商用参考原型为 **Thorlabs SM2L10 + SM2CP2**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/light-shield.glb) · [单件 OpenUSD](../../usd/light-shield.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 把遮光筒装在光伏照明支路，比较打开、留缝和封闭状态。
2. 以实际装配状态计算光照变化，遮光态单独记录。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [太阳能电池特性](../courses.md#solar-cell)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-shade-center` | 对准或接入点 | 存在 |
| `ANCHOR-sm2-output` | 对准或接入点 | 存在 |
| `PIVOT-end-cap` | 可动控制件 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `tubeLengthMm` | 29.2 |
| `outerDiameterMm` | 55.9 |
| `clearDiameterMm` | 48.3 |
| `internalDepthMm` | 25.4 |
| `labGapMm` | 8 |

已经实现的内容

- 按筒径和轴向长度建模，独立端盖
- 盖住、留缝和移开分别更新三维部件及光伏读数

待补齐或实物校核的内容

- 螺纹牙面与端盖细部
- 缝隙漏光比例是教学模型参数

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs SM2L10 原厂机械图 · 0050](https://oxxius.ru/upload/iblock/885/xe3l9x3vyyy4pgmwqosj8tpy1912tb20/0050_E0W.pdf)
- [Thorlabs 原厂端盖目录](https://www.thorlabs.com/catalogpages/Obsolete/2017/SM1EC2.pdf)
- [Volition · SM2L10](https://www.govolition.com/product/V40-SM2L10)
- [Capovani · SM2CP2](https://www.capovani.com/itm/thorlabs-sm2cp2-c38)
