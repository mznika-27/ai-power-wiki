---
type: topic
title: 現行機櫃供電（48–54V）
updated: 2026-11-30
---
# 現行機櫃供電（48–54V）


> 現行 AI 機櫃由 power shelf 把交流轉成低壓直流，經 bus bar 送到各 tray；單櫃功率上升使 shelf 越做越大，AI 負載波動又帶出 BBU、CBU 等儲能需求，機櫃內已放不下，電源開始移到側邊 power rack。

## 重點
- 現行架構為交流直送機櫃、櫃內轉直流。NVIDIA 現行基準為 480 VAC 配電、100A AC power whip、4-to-make-3 冗餘[^1]。交流直接進 compute rack 的 power shelf，在櫃內轉成低壓直流[^2]。
- 櫃內母線電壓統一以 48–54V 級距看待。DGX GB rack 的 power shelf 輸出標稱 50V-51V DC[^3]；NVIDIA 白皮書寫 54 VDC，台達電簡報寫 50V 與 48V[^4][^5][^6]。
- 單櫃功率上升，shelf 功率跟著放大。DGX GB rack 共 8 個 power shelf 做 N+N 冗餘，每個 shelf 用 6 顆氣冷 5.5 kW PSU[^7]。台達電 ORV3 power shelf 輸出由 HPR 的 33 kW 提高到 HPR2 的 72 kW[^8]，NVIDIA 亦為 Vera Rubin 開發 AC 轉 54 VDC 的 110 kW power shelf[^9]。
- 電流變大，連接方式跟著改。HPR2 shelf 輸入由 2x 30A 改為 2x 60A[^10]，輸出端由 bar clip 改為 bolted busbar[^11]。
- AI 負載波動帶出儲能需求。GPU 負載常由 30% 以下跳到 100%，毫秒內峰值可達額定 150%[^12]。台達電以 CBU 儲能削減 AC PSU 輸入端的功率尖峰[^13]，NVIDIA 亦在機櫃內或旁以電解電容做 peak shaving 與 slew rate control[^14]。
- 機櫃空間不足，電源移往側邊。典型 AI rack 四分之三空間被 AI server 占用，沒有空間再加 power shelf 與 BBU[^15]。NVIDIA Option A 把 Power Rack 放在 compute rack 旁[^24]，BBU 為選配[^25]，配置時可支援 80 kW、60 秒[^16]，下一步改高壓直流詳 [[topics/hvdc-800v]]。

## 機制
- 供電路徑為 remote power panel、power whip、power shelf、bus bar。power whip 由 remote power panel 供電給 power shelf，機櫃內以 bus bar 配電到各元件[^17]。
- 低壓需要大電流。低電壓下支撐高密度機櫃需要更大電流，造成損耗、發熱與線材變粗，最終限制機櫃功率密度[^18]。
- BBU 由交流斷電訊號觸發。ORV3 HPR 與 HPR2 皆由 PSU shelf 送出 AC_LOSS 訊號給 BBU shelf 啟動備援[^19]。
- PSU 規格開始納入 AI 脈衝負載。HPR2 的 AI pulse load 規格由 136% 提高到 140%（≤50ms）[^20]。

## 相關數字
- 單櫃功率：[[metrics/rack-power]]
- 母線電壓並列（Wiki 統一寫 48–54V 級距）：DGX 50V-51V DC[^3]、NVIDIA 54 VDC[^4]、台達電 50V／48V[^5][^6]

## 相關公司
- 台達電：ORV3 HPR 33 kW、HPR2 72 kW power shelf 與 CBU shelf 已列為原型或量產品[^21][^22][^23]，詳 [[companies/delta]]
- 光寶：[[companies/liteon]]
- 供應鏈全貌見 [[topics/taiwan-supply-chain]]

## 研究判斷
- 我們認為低壓直流機櫃供電短期仍為出貨主力，power shelf 單機功率提升與 BBU、CBU 等儲能模組增加，將推升每櫃電源 content。
- 我們認為機櫃空間不足使電源與儲能移往側邊 power rack，電源廠出貨型態將由櫃內模組延伸到整櫃供電設備，具系統整合能力者較具優勢。
- AI 負載波動使儲能由備援功能延伸到平滑功率，我們認為電容型儲能的滲透率將隨機櫃功率提升。

## 出處
[^1]: nvidia-800vdc-wp|p9|"Current  high-density  compute  racks  are  powered  through:  ●  480  VAC  power  distribution  ●  100A  AC  power  whips  ●  4-to-make-3  power  feed  architecture  for  rack-level  redundancy  and  availability"
[^2]: nvidia-800vdc-wp|p9|"AC power is directly delivered to compute rack power shelves, where conversion to low-voltage DC occurs within the rack."
[^3]: nvidia-dgx-gb200-hw|p0|"The power shelves convert AC power into nominal 50V-51V DC output and distribute it through the bus bar to the rack components."
[^4]: nvidia-800vdc-wp|p6|"near-term generations will continue leveraging the proven 54 VDC distribution plane"
[^5]: delta-ocp-orv3-psu-shelf|p4|"HPR, HPR2 12V/50V distributed serverDistributed PSU"
[^6]: delta-ocp-sst|p6|"48V → 12V; 12V→0.8V"
[^7]: nvidia-dgx-gb200-hw|p0|"The power shelf uses six air-cooled 5.5kW PSUs in eight power shelves that provide N+N redundancy and the required input power of 33kW per power shelf."
[^8]: delta-ocp-orv3-psu-shelf|p5|"Input Voltage range 180 ~ 305Vac 180 ~ 305Vac Output Power 33kW 72kW"
[^9]: nvidia-800vdc-wp|p13|"allows leveraging the existing AC to 54 VDC 110kW power shelf solution developed for Vera Rubin."
[^10]: delta-ocp-orv3-psu-shelf|p8|"HPR Shelf HPR V2 Shelf 2x 30A 2x 60A"
[^11]: delta-ocp-orv3-psu-shelf|p7|"O/P Connector Bar Clip + NTC Bolted Busbar"
[^12]: vertiv-colo-ai-wp|p4|"These systems deliver stable output voltage and current even when faced with abrupt step changes in GPU power demand, usually ranging from less than 30% to 100%, with peaks up to 150% of rated capacity within milliseconds."
[^13]: delta-ocp-orv3-psu-shelf|p11|"Energy storage systems help to reduce input side power peaks of the AC PSU and improve system reliability"
[^14]: nvidia-800vdc-wp|p4|"The design approach prioritizes localized peak shaving, power smoothing, and slew rate control using minimal energy storage (e.g., electrolytic capacitors) deployed within or near the compute racks."
[^15]: delta-ocp-orv3-psu-shelf|p16|"• ¾ of the Rack occupied by AI servers • No room for additional Power Shelves (needed for further power increase) • No room for BBU (needed for Backup)"
[^16]: nvidia-800vdc-wp|p12|"The BBUs support 80 kW for 60 seconds with 4x20kW BBUs."
[^17]: nvidia-dgx-gb200-hw|p0|"The DGX GB rack system uses a bus bar structure to distribute power in the rack. Power whips energize power shelves from a remote power panel."
[^18]: vertiv-colo-ai-wp|p4|"At lower voltages, higher currents are required to support high-density racks, resulting in greater electrical losses, increased heat generation, and thicker cabling that raises installation complexity and labor costs. Ultimately, these considerations can create a cap on rack power density, limiting an operator’s ability to meet customer requirements."
[^19]: delta-ocp-orv3-psu-shelf|p7|"BBU Activation Method AC_LOSS signal from PSU Shelf to BBU Shelf Same"
[^20]: delta-ocp-orv3-psu-shelf|p7|"Updated AI pulse load ≤136% ≤50ms, ≤160% ≤400us, ≤100% ≥1s ≤140% ≤50ms, ≤160% ≤400us,"
[^21]: delta-ocp-orv3-psu-shelf|p14|"Available Delta Prototype & MP Units"
[^22]: delta-ocp-orv3-psu-shelf|p14|"ORV3 HPR 1OU 33kW Power Shelf ORV3 HPR 5500W PSU"
[^23]: delta-ocp-orv3-psu-shelf|p14|"CBU Shelf  24kW pulse ORV3 HPR2 1OU 72kW Power Shelf"
[^24]: nvidia-800vdc-wp|p10|"Option A introduces 800 VDC in the whitespace through localized conversion using dedicated Power Racks positioned adjacent to compute racks."
[^25]: nvidia-800vdc-wp|p12|"there is also an option without BBUs and only a 3 RU power shelf height."
