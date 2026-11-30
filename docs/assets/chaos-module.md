# Lambda Scientific LEEI-55 非线性电路实验仪

资产 ID 为 `chaos-module`。商用参考原型为 **Lambda Scientific LEEI-55**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/chaos-module.glb) · [单件 OpenUSD](../../usd/chaos-module.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 装好 Chua 板，确认板载电源和公共地后分别接 C₁、C₂ 探头。
2. 探头掉线或误接同一点时显示由接线决定的无效读数或退化轨迹。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [非线性电路的混沌现象](../courses.md#nonlinear-chaos)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-chaos--1` | 对准或接入点 | 存在 |
| `ANCHOR-chaos-1` | 对准或接入点 | 存在 |
| `ANCHOR-chaos-display` | 对准或接入点 | 存在 |
| `ANCHOR-ground` | 对准或接入点 | 存在 |
| `ANCHOR-minus15` | 对准或接入点 | 存在 |
| `ANCHOR-patch-10` | 对准或接入点 | 存在 |
| `ANCHOR-patch-2` | 对准或接入点 | 存在 |
| `ANCHOR-patch-3` | 对准或接入点 | 存在 |
| `ANCHOR-patch-C1` | 对准或接入点 | 存在 |
| `ANCHOR-patch-C2` | 对准或接入点 | 存在 |
| `ANCHOR-patch-L` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-1` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-2` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-3` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-4` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-5` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-6` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-7` | 对准或接入点 | 存在 |
| `ANCHOR-patch-opamp-8` | 对准或接入点 | 存在 |
| `ANCHOR-plus15` | 对准或接入点 | 存在 |
| `ANCHOR-vm-negative` | 对准或接入点 | 存在 |
| `ANCHOR-vm-positive` | 对准或接入点 | 存在 |
| `PIVOT-chaos-W1` | 可动控制件 | 存在 |
| `PIVOT-chaos-W2` | 可动控制件 | 存在 |
| `PIVOT-chaos-power` | 可动控制件 | 存在 |
| `PIVOT-chaos-start` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 非线性电路的混沌现象 | `circuitPower`  | PIVOT-chaos-power | 由该步骤决定 |
| 非线性电路的混沌现象 | `alpha` 控制参数 α | PIVOT-chaos-W1 | 8–17，步长 0.1 |
| 非线性电路的混沌现象 | `start` 初始坐标 x₀ | PIVOT-chaos-start | 0.02–0.4，步长 0.01 |
| 非线性电路的混沌现象 | `portC1`  | ANCHOR-chaos--1 | 由该步骤决定 |
| 非线性电路的混沌现象 | `portC2`  | ANCHOR-chaos-1 | 由该步骤决定 |
| 非线性电路的混沌现象 | `portGround`  | ANCHOR-ground | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `opAmp` | LF353 |
| `supplyRailsV` | -15、15 |
| `meterRangeV` | 20 |
| `meterResolutionMv` | 1 |

已经实现的内容

- 航空箱、面板三段电路、LF353 八引脚、W1/W2 旋钮和测试插孔
- 板载电源启停、RC 反馈调节、双通道接线、零线和悬空故障

待补齐或实物校核的内容

- 机箱尺寸由原厂正视图比例估算
- 非线性支路采用归一化 Chua 方程，缺少逐台标定

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Lambda Scientific LEEI-55 采购与技术规格](https://lambdasys.com/products/detail/39)
- [LEEI-55 原厂面板图和 LF353 电路](https://lambdasys.com/uploads/LEEI-55.pdf)
- [LEEI-55 原厂电路理论与负阻特性](https://lambdasys.com/uploads/info/LEEI-55-Theory.pdf)
