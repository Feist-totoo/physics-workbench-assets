# LEEI-26 加热电源主机

资产 ID 为 `virtual:workfunction:heater`。商用参考原型为 **Lambda Scientific LEEI-26 · Main Unit**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-workfunction-heater.glb) · [单件 OpenUSD](../../usd/web-workfunction-heater.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 装上理想二极管并检查灯丝回路，缓调加热，等温度稳定。
2. 灯丝未通电时没有有效热电子流，稳定后再测阳极曲线。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [金属电子逸出功](../courses.md#workfunction)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-leei26-harness-0` | 对准或接入点 | 存在 |
| `ANCHOR-leei26-harness-1` | 对准或接入点 | 存在 |
| `ANCHOR-leei26-harness-2` | 对准或接入点 | 存在 |
| `ANCHOR-leei26-harness-3` | 对准或接入点 | 存在 |
| `ANCHOR-main-panel-mount` | 对准或接入点 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `filamentRangeA` | 0.4、0.8 |
| `filamentAccuracyA` | 0.01 |

已经实现的内容

- 加热机箱、安装面和四个原厂功能端子
- 电源开关决定灯丝温度和可测电流

待补齐或实物校核的内容

- 无机壳工程尺寸，原厂照片用于比例重建
- 灯丝表面、阴极有效直径及空间电荷逐台实测待校准

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Lambda Scientific LEEI-26 与原厂询价](https://lambdasys.com/products/detail/31)
- [LEEI-26 测量理论与阴极温度表](https://lambdasys.com/uploads/info/LEEI-26-Theory.pdf)
- [LEEI-26 装置原厂目录](https://lambdasys.com/uploads/LEEI-26.pdf)
