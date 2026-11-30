# LED 插座

资产 ID 为 `virtual:led:socket`。商用参考原型为 **Kingbright / BusBoard WP7113ID / WP7113GD / WP7113QBC/D + BB830**。

[器材索引](../README.md) · [接入规范](../integration.md) · [单件 GLB](../../web-glb/web-led-socket.glb) · [单件 OpenUSD](../../usd/web-led-socket.usdc) · [Blender 可编辑总库](../../web-instruments.blend)

## 使用与验收

1. 断开电源，按长短脚和插孔极性插入指定颜色 LED。
2. 同一实验中试反插再纠正，颜色与极性进入采样条件。
3. 记录器材状态、实验步骤、有效读数及单位。换装或改接后更新采样工况。

## 课程位置

- [LED 特性测试](../courses.md#led)

## 机械、光学与电气接口

| 语义接口 | 用途 | GLB 同名节点 |
| --- | --- | --- |
| `ANCHOR-anode` | 对准或接入点 | 存在 |
| `ANCHOR-cathode` | 对准或接入点 | 存在 |
| `PIVOT-led-insertion` | 可动控制件 | 存在 |
| `PIVOT-virtual-color` | 可动控制件 | 存在 |
| `PIVOT-virtual-setup` | 可动控制件 | 存在 |

## 课程绑定

| 课程 | 运行时字段 | 目标或挂点 | 课程内范围 |
| --- | --- | --- | --- |
| LED 特性测试 | `color` LED | 由工作台布置绑定 | 红光、绿光、蓝光 |
| LED 特性测试 | `setup`  | 由工作台布置绑定 | 由该步骤决定 |

## 原型规格与建模范围

| 清单规格键 | 记录值 |
| --- | --- |
| `lensDiameterMm` | 5 |
| `flangeDiameterMm` | 5.9 |
| `leadPitchMm` | 2.54 |
| `redTypicalV` | 1.9 |
| `greenTypicalV` | 2 |
| `blueTypicalV` | 3.3 |
| `redPeakNm` | 627 |
| `greenPeakNm` | 565 |
| `bluePeakNm` | 460 |

已经实现的内容

- 等比例直插灯珠、极性端和载板
- 三种颜色按数据表典型正向压降和峰值波长计算

待补齐或实物校核的内容

- 外壳扩散系数、三种 LED 在全部温度与样本量下的实测曲线
- 载板针脚图样简化

实物校准状态为待校准。质量尚无校核值。

## 参考资料

- [WP7113ID 红光规格](https://www.kingbrightusa.com/images/catalog/spec/wp7113id.pdf)
- [WP7113GD 绿光规格](https://www.kingbrightusa.com/images/catalog/spec/wp7113gd.pdf)
- [WP7113QBC/D 蓝光规格](https://www.kingbrightusa.com/images/catalog/spec/wp7113qbc-d.pdf)
- [DigiKey · WP7113ID](https://www.digikey.com/en/products/detail/kingbright/WP7113ID/1747432)
- [BB830 规格](https://busboard.com/BB830)
