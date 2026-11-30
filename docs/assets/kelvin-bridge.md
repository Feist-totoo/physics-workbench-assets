# 双臂电桥

资产 ID 为 `kelvin-bridge`。商用参考原型为 **上海双特 QJ36**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../glb/kelvin-bridge.glb) · [单件 OpenUSD](../../usd/kelvin-bridge.usdc) · [Blender 可编辑总库](../../physics-lab.blend)

## 使用与验收

1. 把标准四端电阻和待测试样接入，调整比率臂直到检流计接近零。
2. 确认正反向两次的平衡读数，缺失测压端时禁止宣告平衡。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [双臂电桥测低电阻](../courses.md#kelvin-bridge)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-galvo-minus` | 对准或接入点 | 存在 |
| `ANCHOR-galvo-plus` | 对准或接入点 | 存在 |
| `ANCHOR-sense-p1` | 对准或接入点 | 存在 |
| `ANCHOR-sense-p2` | 对准或接入点 | 存在 |
| `ANCHOR-standard-c1` | 对准或接入点 | 存在 |
| `ANCHOR-standard-c2` | 对准或接入点 | 存在 |
| `ANCHOR-standard-p1` | 对准或接入点 | 存在 |
| `ANCHOR-standard-p2` | 对准或接入点 | 存在 |
| `ANCHOR-supply-minus` | 对准或接入点 | 存在 |
| `ANCHOR-supply-plus` | 对准或接入点 | 存在 |
| `ANCHOR-unknown-common` | 对准或接入点 | 存在 |
| `ANCHOR-unknown-p1` | 对准或接入点 | 存在 |
| `ANCHOR-unknown-p2` | 对准或接入点 | 存在 |
| `PIVOT-arm-1` | 可动控制件 | 存在 |
| `PIVOT-arm-2` | 可动控制件 | 存在 |
| `PIVOT-balance-coarse` | 可动控制件 | 存在 |
| `PIVOT-balance-fine` | 可动控制件 | 存在 |
| `PIVOT-balance-short` | 可动控制件 | 存在 |
| `PIVOT-bridge-decade-0` | 可动控制件 | 存在 |
| `PIVOT-bridge-decade-1` | 可动控制件 | 存在 |
| `PIVOT-bridge-decade-2` | 可动控制件 | 存在 |
| `PIVOT-bridge-decade-3` | 可动控制件 | 存在 |
| `PIVOT-bridge-decade-4` | 可动控制件 | 存在 |
| `PIVOT-bridge-decade-5` | 可动控制件 | 存在 |
| `PIVOT-bridge-power` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 双臂电桥测低电阻 | `ratio` 桥臂比 r | PIVOT-bridge-decade-5 | 0.1–16，步长 0.01 |
| 双臂电桥测低电阻 | `bridgeStage` 电桥检流按钮 | PIVOT-balance-fine | 保护、粗调、细调 |
| 双臂电桥测低电阻 | `setup`  | ANCHOR-unknown-common | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `widthMm` | 407 |
| `depthMm` | 257 |
| `heightMm` | 170 |
| `massKg` | 6.5 |
| `kelvinMinOhm` | 1e-06 |
| `kelvinMaxOhm` | 100 |
| `wheatstoneMinOhm` | 100 |
| `wheatstoneMaxOhm` | 1000000 |
| `bestAccuracyPercent` | 0.02 |
| `modeledDecadeCount` | 6 |

已经实现的内容

- 按原厂尺寸建机箱，按可核对教学面板建六档盘、两只比例臂和成组端子
- 粗调降低检流耦合、细调用于平衡读数、保护位中断有效读数；基础电桥比值改变零位

待补齐或实物校核的内容

- 电桥端柱间距和各物理档实际阻值需现场测量
- 单桥模式、比例臂离散电阻和整套实物误差未建模
- 粗／细耦合比用教学近似，端子外观与角色参照公开面板，尺寸与内部连线待检验

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [上海双特 QJ36 原厂商品与规格](https://www.app17.com/c57132/products/d1251179.html)
- [大西洋仪器网仪表选型目录 · 上海双特 QJ36](https://admin.atltest.com.cn/UploadFile/ResourcesFile/atltest.pdf)
- [西南大学双臂电桥仿真实验教学资料 · QJ36 面板和操作](https://wlxf.swu.edu.cn/__local/7/C0/81/93C3C3A7116FAC498ADDC51B0F3_48311759_16CA84.pdf)
