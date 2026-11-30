# 千分尺

资产 ID 为 `micrometer`。商用参考原型为 **Mitutoyo 103-137**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/micrometer.glb) · [单件 OpenUSD](../../usd/micrometer.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 合拢核对零位，旋转鼓轮让测砧接触试样两侧，读取套筒与鼓轮。
2. 进给按 0.5 mm/转，课内记录的是外径，测试端点限位。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-anvil` | 对准或接入点 | 存在 |
| `ANCHOR-spindle-face` | 对准或接入点 | 存在 |
| `PIVOT-thimble` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `diameter` 千分尺读数 | PIVOT-thimble | 0.95–1.1 mm，步长 0.01mm |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `capacityMm` | 25 |
| `resolutionMm` | 0.01 |
| `leadMmPerTurn` | 0.5 |
| `maxErrorMm` | 0.002 |
| `totalMassKg` | 0.175 |
| `forceN` | 5、10 |
| `divisions` | 50 |

已经实现的内容

- 0–25 mm 外测行程
- 0.5 mm 每转进给
- 50 格鼓轮
- 测砧与主轴端面为开度基准

待补齐或实物校核的内容

- 同型号实物的计量校核
- 完整机械尺寸与分部件惯量
- 实际测力和棘轮脱开行为
- 未按标定证书注入仪表示值误差

实物校准状态为待校准。质量记录为 0.175 kg。

## 参考资料

- [Mitutoyo 103 系列外径千分尺产品规格](https://www.mitutoyo.com/products/small-tool-instruments-and-data-management/micrometers/mechanical-micrometers/outside-micrometers/)
- [Mitutoyo 量具目录 B 章](https://www.mitutoyo.com/webfoo/wp-content/uploads/B_section.pdf)
- [Motion · Mitutoyo 103-137](https://www.motion.com/products/sku/01574097)
