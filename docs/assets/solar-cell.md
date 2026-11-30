# 太阳能电池

资产 ID 为 `solar-cell`。商用参考原型为 **ANYSOLAR KXOB25-05X3F**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/solar-cell.glb) · [单件 OpenUSD](../../usd/solar-cell.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 光敏面朝灯，区分电池正负端，先量开路电压再接负载采集 I–V。
2. 遮光、换量程和重接导线会改变工况，记录灯距与入射角。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [太阳能电池特性](../courses.md#solar-cell)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-active-surface` | 对准或接入点 | 存在 |
| `ANCHOR-cell--1` | 对准或接入点 | 存在 |
| `ANCHOR-cell-1` | 对准或接入点 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 太阳能电池特性 | `temp` 样品温度 | ANCHOR-cell-1 | 10–70 °C，步长 1°C |
| 太阳能电池特性 | `cell+` 电池＋ | ANCHOR-cell-1 | 电气连接 |
| 太阳能电池特性 | `cell-` 电池－ | ANCHOR-cell--1 | 电气连接 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lengthMm` | 23 |
| `widthMm` | 8 |
| `heightMm` | 1.8 |
| `seriesCells` | 3 |
| `stcVocV` | 2.07 |
| `stcIscMa` | 19.5 |
| `stcVmpV` | 1.67 |
| `stcImpMa` | 18.4 |
| `stcTempC` | 25 |
| `stcIrradianceWPerM2` | 1000 |
| `vocTempCoeffMvPerK` | -5.22 |
| `iscTempCoeffUaPerK` | 8.84 |
| `totalMassKg` | 0.0006 |

已经实现的内容

- 三片串联, 原厂封装外廓，独立正负焊盘与教学夹具端子
- 用数据表中的开路、短路及最大功率点校准 I–V 曲线

待补齐或实物校核的内容

- 样品批次分布、硅片与焊盘的制造层细节
- 教学夹具几何按实验需要设计

实物校准状态为待校准。质量记录为 0.0006 kg。

## 参考资料

- [ANYSOLAR · KXOB25-05X3F 原厂规格和尺寸图](https://waf-e.dubudisk.com/anysolar.dubuplus.com/techsupport%40anysolar.biz/O18Ae07/DubuDisk/www/Gen3/KXOB25-05X3F%20DATA%20SHEET%20202007.pdf)
- [DigiKey · KXOB25-05X3F-TR](https://www.digikey.com/en/products/detail/anysolar-ltd/KXOB25-05X3F-TR/9990478)
