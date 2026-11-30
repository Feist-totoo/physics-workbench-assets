# 插件板

资产 ID 为 `plug-board`。商用参考原型为 **PASCO EM-8656**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/plug-board.glb) · [单件 OpenUSD](../../usd/plug-board.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 将导线插到具名香蕉插座或弹簧端，核对 A/B 母线。
2. 端口位置不等于电路拓扑，先查连通再采样。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [太阳能电池特性](../courses.md#solar-cell)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-board-jack-A` | 对准或接入点 | 存在 |
| `ANCHOR-board-jack-B` | 对准或接入点 | 存在 |
| `ANCHOR-board-spring-A` | 对准或接入点 | 存在 |
| `ANCHOR-board-spring-B` | 对准或接入点 | 存在 |
| `ANCHOR-clip-1` | 对准或接入点 | 存在 |
| `ANCHOR-clip-10` | 对准或接入点 | 存在 |
| `ANCHOR-clip-11` | 对准或接入点 | 存在 |
| `ANCHOR-clip-12` | 对准或接入点 | 存在 |
| `ANCHOR-clip-13` | 对准或接入点 | 存在 |
| `ANCHOR-clip-14` | 对准或接入点 | 存在 |
| `ANCHOR-clip-15` | 对准或接入点 | 存在 |
| `ANCHOR-clip-16` | 对准或接入点 | 存在 |
| `ANCHOR-clip-17` | 对准或接入点 | 存在 |
| `ANCHOR-clip-18` | 对准或接入点 | 存在 |
| `ANCHOR-clip-19` | 对准或接入点 | 存在 |
| `ANCHOR-clip-2` | 对准或接入点 | 存在 |
| `ANCHOR-clip-20` | 对准或接入点 | 存在 |
| `ANCHOR-clip-21` | 对准或接入点 | 存在 |
| `ANCHOR-clip-22` | 对准或接入点 | 存在 |
| `ANCHOR-clip-23` | 对准或接入点 | 存在 |
| `ANCHOR-clip-24` | 对准或接入点 | 存在 |
| `ANCHOR-clip-25` | 对准或接入点 | 存在 |
| `ANCHOR-clip-26` | 对准或接入点 | 存在 |
| `ANCHOR-clip-27` | 对准或接入点 | 存在 |
| `ANCHOR-clip-28` | 对准或接入点 | 存在 |
| `ANCHOR-clip-29` | 对准或接入点 | 存在 |
| `ANCHOR-clip-3` | 对准或接入点 | 存在 |
| `ANCHOR-clip-30` | 对准或接入点 | 存在 |
| `ANCHOR-clip-31` | 对准或接入点 | 存在 |
| `ANCHOR-clip-32` | 对准或接入点 | 存在 |
| `ANCHOR-clip-33` | 对准或接入点 | 存在 |
| `ANCHOR-clip-34` | 对准或接入点 | 存在 |
| `ANCHOR-clip-35` | 对准或接入点 | 存在 |
| `ANCHOR-clip-36` | 对准或接入点 | 存在 |
| `ANCHOR-clip-4` | 对准或接入点 | 存在 |
| `ANCHOR-clip-5` | 对准或接入点 | 存在 |
| `ANCHOR-clip-6` | 对准或接入点 | 存在 |
| `ANCHOR-clip-7` | 对准或接入点 | 存在 |
| `ANCHOR-clip-8` | 对准或接入点 | 存在 |
| `ANCHOR-clip-9` | 对准或接入点 | 存在 |
| `PIVOT-pasco-potentiometer` | 可动控制件 | 存在 |
| `PIVOT-pasco-pushbutton` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 太阳能电池特性 | `busA` A 香蕉插座 | ANCHOR-board-jack-A | 电气连接 |
| 太阳能电池特性 | `busB` B 香蕉插座 | ANCHOR-board-jack-B | 电气连接 |
| 太阳能电池特性 | `springA` A 接线弹簧 | ANCHOR-board-spring-A | 电气连接 |
| 太阳能电池特性 | `springB` B 接线弹簧 | ANCHOR-board-spring-B | 电气连接 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 250 |
| `depthMm` | 180 |
| `springs` | 36 |
| `bananaJacks` | 2 |
| `powerPotMaxOhm` | 25 |

已经实现的内容

- 台面板的双电池架、线圈、弹簧和 4 mm 端子
- 太阳能电池可经香蕉插座和邻近弹簧转接

待补齐或实物校核的内容

- 未开放原板完整电路的全部开关
- 弹簧位置保留图纸相对布局，待实物测量

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [PASCO · EM-8656 原厂教学板图示与接线](https://cdn.pasco.com/product_document/AC-DC-Electronics-Laboratory-EM-8656-Manual.pdf)
- [PASCO 商城 · EM-8656](https://www.pasco.com/products/lab-apparatus/electricity-and-magnetism/circuits-and-components/em-8656)
