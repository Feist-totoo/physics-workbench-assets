# LEEI-26 原装同轴理想二极管

资产 ID 为 `virtual:workfunction:electrode`。商用参考原型为 **Lambda Scientific LEEI-26 · Ideal Diode**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-workfunction-electrode.glb) · [单件 OpenUSD](../../usd/web-workfunction-electrode.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 以正确方向安装同轴二极管，分别连接灯丝和阳极回路。
2. 缺管、冷阴极和阳极反向的读数分别判断。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [金属电子逸出功](../courses.md#workfunction)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-anode` | 对准或接入点 | 存在 |
| `ANCHOR-anode-positive` | 对准或接入点 | 存在 |
| `ANCHOR-cathode` | 对准或接入点 | 存在 |
| `ANCHOR-collector-return` | 对准或接入点 | 存在 |
| `ANCHOR-heater-positive` | 对准或接入点 | 存在 |
| `ANCHOR-heater-return` | 对准或接入点 | 存在 |
| `PIVOT-ideal-diode-seat` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 金属电子逸出功 | `setup`  | PIVOT-ideal-diode-seat | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `anodeRadiusMm` | 4 |
| `coilInnerRadiusMm` | 24 |
| `coilOuterRadiusMm` | 36 |
| `coilLengthMm` | 18 |
| `coilTurns` | 800 |
| `referenceWorkEv` | 4.55 |
| `heaterCalibrationMa` | 650、675、700、725、750、775、800 |
| `heaterCalibrationK` | 1960、2000、2040、2080、2120、2160、2200 |

已经实现的内容

- 真空管、钨丝、圆柱阳极与两端守护电极、独立插装管座
- 灯丝供电和阳极电压决定热发射、电场修正及空间电荷限制

待补齐或实物校核的内容

- 无机壳工程尺寸，原厂照片用于比例重建
- 灯丝表面、阴极有效直径及空间电荷逐台实测待校准

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Lambda Scientific LEEI-26 与原厂询价](https://lambdasys.com/products/detail/31)
- [LEEI-26 测量理论与阴极温度表](https://lambdasys.com/uploads/info/LEEI-26-Theory.pdf)
- [LEEI-26 装置原厂目录](https://lambdasys.com/uploads/LEEI-26.pdf)
