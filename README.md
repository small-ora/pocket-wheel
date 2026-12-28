# Pocket Wheel · 本地音乐随身听

**P0 / 2026-12-28　需求讨论与尺寸验证**

单手操作的本地音乐播放器。平时离线听歌，需要加歌时开 Wi-Fi，从手机或电脑传入。圆环用来滑动，四个方向和中心都有实体按压反馈。输出可选 3.5 mm 耳机、USB-C 数字耳机、蓝牙耳机或音箱。整机首样尽量控制在 **¥500** 以内。

[![整机正视图、底视图与转盘分层示意图](docs/layout.png)](docs/layout.svg)

## 当前能做什么

| 文件 | 能验证的内容 | 暂时不能验证的内容 |
|---|---|---|
| [握持模型 STL](mechanical/grip-P0.stl) · [STEP](mechanical/grip-P0.step) · [参数源文件](mechanical/grip.py) | 1∶1 打印，核对宽度、厚度与拇指覆盖范围 | 一体实心模型，按键固定，无装配腔体 |
| [转盘试验板](hardware/wheel/wheel-P0.kicad_pcb) · [接线与测试](hardware/wheel/README.md) | 八区电容感应铜箔与背面测试焊盘，KiCad 10 可编辑 | 需要外接主控，未验证手感、灵敏度和实体按压 |
| [主板空间草图](hardware/mainboard/envelope-P0.kicad_pcb) | 板框、显示区、接口、电池和按键占位 | 没有主板原理图、电气封装或布线，不能投板 |
| [初选器件与供电设计](hardware/architecture.md) · [成本分配](hardware/budget.csv) | 选型依据、预算目标及超支风险 | 没有供应商整单报价或生产 BOM |

## 讨论记录

- [3.5 mm 音频方案和首样费用](docs/audio-options.md)比较三档器件、耳机适配和 500 元预算下的余量。
- [需求和验收办法](docs/requirements.md)记录已确认项、设计建议和未定项。
- [决策记录](docs/decisions.md)保留每次改动的日期和原因。
- [结构与打印](mechanical/README.md)记录尺寸基准和试握方法。
- [固件验证顺序](firmware/README.md)记录播放、传歌、转盘和接口测试。
- [资料索引](docs/sources.md)列出原厂手册和驱动版本。

后续每次讨论先更新需求与决策记录，同一项调整同时修改有关图纸、测试和成本。项目公开维护，设计进度以 `main` 分支为准。正式投板文件会单独标记版本。当前没有采购、生产或实测记录。
