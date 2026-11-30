# 十进电阻箱

资产 ID 为 `virtual:fuel:load`。商用参考原型为 **Extech 380400**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-fuel-load.glb) · [单件 OpenUSD](../../usd/web-fuel-load.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 由较高电阻开始，逐步调低十进电阻箱以改变负载。
2. 每次稳定后记录端电压与电流，低阻工况与开路分开。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [燃料电池极化特性](../courses.md#fuel)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-load-earth` | 对准或接入点 | 存在 |
| `ANCHOR-load-negative` | 对准或接入点 | 存在 |
| `ANCHOR-load-positive` | 对准或接入点 | 存在 |
| `PIVOT-decade-0-switch-0` | 可动控制件 | 存在 |
| `PIVOT-decade-0-switch-1` | 可动控制件 | 存在 |
| `PIVOT-decade-0-switch-2` | 可动控制件 | 存在 |
| `PIVOT-decade-0-switch-3` | 可动控制件 | 存在 |
| `PIVOT-decade-1-switch-0` | 可动控制件 | 存在 |
| `PIVOT-decade-1-switch-1` | 可动控制件 | 存在 |
| `PIVOT-decade-1-switch-2` | 可动控制件 | 存在 |
| `PIVOT-decade-1-switch-3` | 可动控制件 | 存在 |
| `PIVOT-decade-2-switch-0` | 可动控制件 | 存在 |
| `PIVOT-decade-2-switch-1` | 可动控制件 | 存在 |
| `PIVOT-decade-2-switch-2` | 可动控制件 | 存在 |
| `PIVOT-decade-2-switch-3` | 可动控制件 | 存在 |
| `PIVOT-decade-3-switch-0` | 可动控制件 | 存在 |
| `PIVOT-decade-3-switch-1` | 可动控制件 | 存在 |
| `PIVOT-decade-3-switch-2` | 可动控制件 | 存在 |
| `PIVOT-decade-3-switch-3` | 可动控制件 | 存在 |
| `PIVOT-decade-4-switch-0` | 可动控制件 | 存在 |
| `PIVOT-decade-4-switch-1` | 可动控制件 | 存在 |
| `PIVOT-decade-4-switch-2` | 可动控制件 | 存在 |
| `PIVOT-decade-4-switch-3` | 可动控制件 | 存在 |
| `PIVOT-decade-5-switch-0` | 可动控制件 | 存在 |
| `PIVOT-decade-5-switch-1` | 可动控制件 | 存在 |
| `PIVOT-decade-5-switch-2` | 可动控制件 | 存在 |
| `PIVOT-decade-5-switch-3` | 可动控制件 | 存在 |
| `PIVOT-decade-6-switch-0` | 可动控制件 | 存在 |
| `PIVOT-decade-6-switch-1` | 可动控制件 | 存在 |
| `PIVOT-decade-6-switch-2` | 可动控制件 | 存在 |
| `PIVOT-decade-6-switch-3` | 可动控制件 | 存在 |
| `PIVOT-load-connect` | 可动控制件 | 存在 |
| `PIVOT-pem-load-set` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 燃料电池极化特性 | `load` 负载电阻 | PIVOT-pem-load-set | 1–150 Ω，步长 1Ω |
| 燃料电池极化特性 | `setup`  | PIVOT-load-connect | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `decades` | 7 |
| `switchCount` | 28 |
| `minimumOhm` | 1 |
| `fullRangeOhm` | 11111110 |

已经实现的内容

- 28 个滑块、两测量端和机壳公共地
- 滑块位置按选定电阻联动，接入后联立求电池曲线与负载线工作点

待补齐或实物校核的内容

- 教学选取 1–150 Ω 负载区间

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Extech 原厂规格及手册下载](https://www.extech.com/products/380400/?model=380400)
- [Extech 面板图与参数表](https://res.cloudinary.com/iwh/image/upload/q_auto%2Cg_center/assets/1/26/Documents/Extech/380400/380400_doc_1.pdf)
- [JJS Technical Services · 380400](https://www.jjstech.com/ext-380400.html)
- [Horizon FCSU-023 原厂用户手册](https://static.rapidonline.com/pdf/16-4943m_v1.pdf)
