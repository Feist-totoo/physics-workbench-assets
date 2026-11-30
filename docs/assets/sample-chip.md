# S5971 硅 PIN 结

资产 ID 为 `sample-chip`。商用参考原型为 **Hamamatsu S5971**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/sample-chip.glb) · [单件 OpenUSD](../../usd/sample-chip.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 让硅 PIN 样品受光面朝向物镜，按正负端接源表，装在微调台上。
2. 比较样品边缘与背景，曝光画面不作为电流输出。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [光电流成像](../courses.md#photocurrent-imaging)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-s5971-a` | 对准或接入点 | 存在 |
| `ANCHOR-s5971-active-edge` | 对准或接入点 | 存在 |
| `ANCHOR-s5971-k` | 对准或接入点 | 存在 |
| `ANCHOR-s5971-pin-1` | 对准或接入点 | 存在 |
| `ANCHOR-s5971-pin-2` | 对准或接入点 | 存在 |
| `ANCHOR-s5971-pin-3` | 对准或接入点 | 存在 |
| `PIVOT-s5971-holder` | 可动控制件 | 存在 |

## 课程绑定

在课程中使用整件器材或被动光路、机械或电气关系。挂点连接见上节。

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `activeDiameterMm` | 1.2 |
| `packageDiameterMm` | 5.4 |
| `windowDiameterMm` | 3 |
| `reverseMaxV` | 20 |
| `typicalDarkNaAt10V` | 0.07 |
| `responsivityAwAt633` | 0.44 |
| `pinPitchDiameterMm` | 2.54 |
| `cathodePin` | 1 |
| `casePin` | 2 |
| `anodePin` | 3 |

已经实现的内容

- 带定位凸耳的 TO-18、三针和真实受光有效区
- 高斯光斑横扫受光区边缘，电流由光谱响应和归一化收光计算

待补齐或实物校核的内容

- 扫描台附加转接夹具为定制，激光有效入射功率需实物标定

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [滨松光子 S5971 受光面与封装](https://www.hamamatsu.com.cn/cn/zh-cn/product/optical-sensors/photodiodes/si-photodiodes/S5971.html)
- [Hamamatsu S5971 端子尺寸图](https://www.hamamatsu.com/content/dam/hamamatsu-photonics/sites/documents/99_SALES_LIBRARY/ssd/s5971_etc_kpin1025e.pdf)
