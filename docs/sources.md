# 原厂资料与验证依据

整理日期为 2026-12-28。以下链接用于查证设计假设，投板前按订购物料的最新版本重新核对。

| 资料 | 使用位置 |
|---|---|
| [乐鑫模组与样品参考价](https://www.espressif.com/zh-hans/products/modules/esp32/1000) | 查询 ESP32-S31-WROOM-1-N16R16V，记录样品参考价 ¥48，未锁价 |
| [ESP32-S31-WROOM-1 和 1U 数据手册](https://documentation.espressif.com/esp32-s31-wroom-1_wroom-1u_datasheet_en.pdf) | 表 1-1 模组尺寸、内存和天线，第 3 章管脚，第 11 章布局。检查时版本 v0.5，封装待复核 |
| [乐鑫原理图核对表](https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32s31/schematic-checklist.html) | OTG 专用引脚、SD 主机、感应通道映射及串联电阻 |
| [经典蓝牙和音频支持对比](https://docs.espressif.com/projects/esp-adf/en/latest/solution-center/bluetooth-audio.html) · [A2DP 发射示例](https://docs.espressif.com/projects/esp-idf/en/release-v6.1/esp32s31/api-reference/bluetooth/esp_a2dp.html) | 主控选型和蓝牙发射验证 |
| [USB 主机音频驱动](https://components.espressif.com/components/espressif/usb_host_uac/versions/1.5.1) · [更新日志](https://components.espressif.com/components/espressif/usb_host_uac/changelog) | UAC 1.0 支持范围，1.4.0 起支持 ESP32-S31 |
| [乐鑫 Korvo-1 开发板](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32s31/esp32-s31-korvo-1/user_guide.html) | 读卡、USB Host 和音频电路参考 |
| [TI TAD5242](https://www.ti.com/product/TAD5242) | I²S 与耳机驱动模式，按数据手册检查输出配置 |
| [TI TUSB320LAI](https://www.ti.com/product/TUSB320LAI) · [TI BQ25896](https://www.ti.com/product/BQ25896) | Type-C 角色检测、单节电池充电与 OTG 升压，系统互锁需自行设计 |
| [EastRising ER-TFT024IPS-3](https://www.buydisplay.com/download/manual/ER-TFT024IPS-3_Datasheet.pdf) | 第 6 页图 3.1 无触摸版面板与发光区偏移。横放排线向右 |
| [Microchip AN2934](https://ww1.microchip.com/downloads/en/AppNotes/Capacitive-Touch-Sensor-Design-Guide-DS00002934-B.pdf) | 环形电极和相邻扇区的几何思路，非本机测量结果 |
| [中国大陆嘉立创免费打样规则与问答](https://www.jlc.com/portal/server_guide_65083.html) | 主板与转盘的尺寸、厚度、表面处理、数量、券种与 Q8 开源文件限制 |
| [嘉立创打样规则评论区](https://www.jlc.com/portal/t7i37578.html) · [SMT 工艺](https://www.jlc.com/portal/q6i21293.html) | 2026-11-09 最小孔径答复、贴装数量和单片出货的复核 |
| [嘉立创制造服务](https://www.jlc.com/) | 板厂打样与贴片费用需按实际工艺、备料和数量核算 |

## 2026-12-30 · P2 补充

- [轻薄版选型与费用依据](slim-P2.md)汇总 414556 / 424358 电池、TT240TFN18A 屏幕、市场价格线索、结构材料与打样费用。市场起价与实际匹配的型号需要分开核实。
- [SOFNG PJ-320A 参考图](https://datasheet.lcsc.com/lcsc/2403121501_SOFNG-PJ-320A_C22355837.pdf)用于估计 3.5 mm 插座的 14.3 × 6 × 5 mm 总包络。主体与前段分界、引脚和轴高仅为装配假设。选定实物后重新画封装并核对分体壳。
