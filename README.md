# Pocket Wheel · 本地音乐随身听

**P2 · 2026-12-30　保留 B 方案，当前可以试握和试装空壳。主板未布线，不能下单生产。**

本地曲库，按需开启 Wi-Fi 从手机或电脑传歌。手指沿圆环滑动，四个方向和中心有实体按压反馈。输出可选 3.5 mm 耳机、USB-C 数字耳机、蓝牙耳机或音箱。首台仍以 500 元为上限目标。[P2 轻薄方案](docs/slim-P2.md)暂按 **465 元** 询价，含 42 元运费和返工预留。

[![P2 试握件、电池占位和两版底视图](docs/layout-P2.svg)](docs/layout-P2.svg)

机身从 15 减至 13.2 mm，宽高仍为 65 × 112 mm。电池按 1,500 mAh 优先询价。壳体、主板等效基材和绝缘片合计预计减轻 5.6 g，整机重量待实测。

## 先验证握持手感

1. 打印 [新旧截面对比条](mechanical/P2/grip-samples-P1-P2.stl)，按 100% 比例切片。端面一个凹点是 P1，两个凹点是 P2。先比较左右握紧时背面是否硌手。
2. 用 [P2 整机试握件](mechanical/P2/grip-P2.stl) 检查拇指够不够得着整个转盘。试握件与按键连成一体，不能通电或插耳机。
3. 需要核对装配时再用 [23 个实体的试装 STEP](mechanical/P2/fit-P2.step)，或分别打印 [前框](mechanical/P2/front-P2.stl)、[后盖](mechanical/P2/rear-P2.stl) 和 [主板量规](mechanical/P2/board-gauge-P2.stl)。参见 [装配与切片说明](mechanical/README.md)。

## 主板与费用

| 项目 | P2 变更 | 还要验证 |
|---|---|---|
| [主板 KiCad 工程](hardware/mainboard/mainboard-P2.kicad_pro) · [板文件](hardware/mainboard/mainboard-P2.kicad_pcb) | 60 × 99 mm，四层 1.6 mm。新增 32 × 18 mm 圆角减重孔及绝缘片，保留四个安装孔 | 原理图、器件封装、引脚、叠层、布线和电气验证 |
| [模拟音频 B](docs/audio-options.md) | 3.5 mm 输出暂用 TAD5242IRGER 内置耳机驱动，靠近左下角插座 | 共用回线、带载输出、静音、底噪、真实库存和价格 |
| [转盘试验板](hardware/wheel/wheel-P0.kicad_pcb) · [测试方法](hardware/wheel/README.md) | 沿用 Ø44 mm 两层 0.8 mm 八区感应板，独立试验 | 排线、触摸参数、四向按压与回弹机构 |
| [嘉立创打样核对表](docs/prototype-P1.md) · [预算](hardware/budget-P2.csv) | 裸板按常规免费打样规格设计。预算保留打板与贴片 130 元 | 公开文件限制、通用券、贴装数量和工艺附加费，尚无实际报价 |

## 设计依据与版本

- [需求与验收](docs/requirements.md) · [决策记录](docs/decisions.md) · [器件与电源](hardware/architecture.md) · [固件计划](firmware/README.md)
- [结构与打印](mechanical/README.md) · [设计源文件和复查步骤](design/README.md) · [资料索引](docs/sources.md)
- [P1 结构记录](mechanical/P1.md) · [P1 预算](hardware/budget.csv) · [P1 图纸](docs/layout-P1.svg)
- [P0 尺寸与转盘分层图](docs/layout.svg) · [旧版板框](hardware/mainboard/envelope-P0.kicad_pcb) · [旧版预算](hardware/budget-P0.csv)

本项目公开维护。后续讨论同步更新需求、选型和设计文件。正式投板文件会单独标记版本，目前没有制造包、采购记录或实体测试结果。
