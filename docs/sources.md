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
| [EastRising ER-TFT024IPS-3](https://www.buydisplay.com/download/manual/ER-TFT024IPS-3_Datasheet.pdf) | 第 5 页外形尺寸、可视区和接口 |
| [Microchip AN2934](https://ww1.microchip.com/downloads/en/AppNotes/Capacitive-Touch-Sensor-Design-Guide-DS00002934-B.pdf) | 环形电极和相邻扇区的几何思路，非本机测量结果 |
| [嘉立创制造服务](https://www.jlc.com/) | 板厂打样与贴片费用需按实际工艺、备料和数量核算 |
