# 本科物理虚拟实验室 · 99 件可交互数字仪器

面向大学普通物理与近代物理实验。这里提供 99 件按商用器材资料建立的教学模型，每件都附操作顺序、使用规范、接口、参考型号和已知局限。20 个实验工作台复用同一套器材。

**从器材开始** · [逐件说明](docs/README.md) · [实验课程和装配步骤](docs/courses.md) · [工程接入规范](docs/integration.md)

## 获取和接入

~~~sh
git clone --branch v3.0.1 https://github.com/Feist-totoo/physics-workbench-assets.git
cd physics-workbench-assets
python tools/build_docs.py --check
~~~

| 入口 | 内容 | 使用场景 |
| --- | --- | --- |
| [asset-index.json](asset-index.json) | 99 件器材的文件、说明入口、实验归属、GLB SHA-256 | 下载脚本、运行时资源映射 |
| [asset-catalog.json](asset-catalog.json) | 原型、规格、挂点、控制件、来源和校准记录 | 物理模型、规范核对 |
| [docs/courses.json](docs/courses.json) | 20 门课程的步骤、工况和控制映射 | 课程注册表和操作引导 |
| [GLB 器材](glb/) · [网页补充器材](web-glb/) | 73 ＋ 26 件独立文件 | Three.js、游戏引擎 |
| [OpenUSD](usd/) | 99 件 USDC，单位 m，Z-up | 支持 USD 的编辑器和仿真工具 |
| [主 Blender 库](physics-lab.blend) · [补充 Blender 库](web-instruments.blend) | 两个可独立打开的编辑源文件 | 改几何、转轴、材质，重新导出 |
| [组合场景](experiments/) | 12 个已摆放的 GLB 场景 | 校对装配与相对位置 |

从 [检偏器](docs/assets/analyzer.md) 和 [光功率计](docs/assets/optical-power-meter.md) 开始认识光机控制与读数。看 [光伏课程](docs/courses.md#solar-cell) 的装配与接线，或在 [单摆实验](docs/courses.md#simple-pendulum) 里核对光电门计时条件。

## 仿真范围

GLB 提供几何及控制件挂点。应用读取转轴、端口、阶段和接线状态，由物理模型生成屏显数值。OpenUSD 标记提供可追溯的规格与部分器材的运动描述。每件器材的待测内容见其说明。实物计量校准与 NVIDIA SimReady 认证仍待完成。

## 授权

原创模型、组合场景及文档采用 [CC BY 4.0](LICENSE)，原创校验脚本采用 [MIT](licenses/MIT.txt)。复用时标明本项目及版本。厂商资料、商标和参考原型的权利由各权利人保留。见 [署名说明](NOTICE.md)。
