# 补偿液晶延迟片及偏振光路

资产 ID 为 `virtual:lcd:optics`。商用参考原型为 **Thorlabs LCC1421-A + RSP2**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-lcd-optics.glb) · [单件 OpenUSD](../../usd/web-lcd-optics.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 使液晶延迟片与两偏振器共轴，再调整快轴或检偏器观察透射。
2. 对比加电前后强度，漏装或遮光时关闭有效采样。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [液晶电光效应](../courses.md#lcd)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-lcd-laser-axis` | 对准或接入点 | 存在 |
| `ANCHOR-lcv-driver-in` | 对准或接入点 | 存在 |
| `ANCHOR-lcv-optic-center` | 对准或接入点 | 存在 |
| `PIVOT-analyzer-axis` | 可动控制件 | 存在 |
| `PIVOT-lcv-retarder` | 可动控制件 | 存在 |
| `PIVOT-polarizer-axis` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| 液晶电光效应 | `angle` 液晶轴与起偏轴夹角 φ | PIVOT-lcv-retarder | 0–90 °，步长 1° |
| 液晶电光效应 | `setup`  | PIVOT-analyzer-axis | 由该步骤决定 |
| 液晶电光效应 | `lcLaser` 氦氖光源 | ANCHOR-lcd-laser-axis | 开启激光、关闭激光 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `clearApertureMm` | 20 |
| `thread` | SM2 |
| `bandNm` | 350、700 |
| `compensationVWindow` | 5、20 |
| `heliumNeonNm` | 632.8 |

已经实现的内容

- SM2 环、真实通光孔、标轴与接头
- 快慢轴角度、偏压延迟、正交与平行检偏

待补齐或实物校核的内容

- 稳态延迟曲线为教学拟合；转接底座和部分外廓取自商品图比例

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [Thorlabs LCC1421-A 原厂规格、SM2 和采购表](https://www.thorlabs.com/catalogpages/Obsolete/2023/LCC1111-A.pdf)
- [Thorlabs LCC1421-A 型号选购](https://www.thorlabs.com/item/LCC1421-A)
- [Thorlabs LCC25 原厂规格和方波输出](https://www.thorlabs.com/catalogpages/V21/923.PDF)
