---
type: metric
title: 單櫃功率
updated: 2026-11-30
key_value: 120 kW
---
# 單櫃功率

## 最新值
- 約 120 kW：DGX GB rack 單櫃實際耗電；手冊同時涵蓋 GB200 與 GB300，供電段落未區分兩者[^1][^14]

## 時間序
實際耗電口徑（含 pod 平均密度）。

| 年份 | 數值 | 口徑 | 出處 |
|---|---|---|---|
| 現行（DGX GB rack，頁面未標日期） | 約 120 kW | 單櫃實際耗電 | [^1] |
| 現行（Vertiv 白皮書） | 40–100 kW | AI pod 平均 multi-node 密度 | [^2] |
| 未來幾年 | 100–250 kW | AI pod 平均 multi-node 密度，Vertiv 預估 | [^2] |

## 供電能力路線
power rack／power shelf 能支援的上限，含冗餘與成長空間，不等於實際耗電。

| 世代 | 數值 | 口徑 | 出處 |
|---|---|---|---|
| NVIDIA Gen 1 power rack | 最高 145 kW | power rack 供電能力 | [^3] |
| NVIDIA Gen 2（Vera Rubin NVL72） | 每櫃 330 kW | 機櫃供電能力，AC 或 DC 輸入 | [^4] |
| NVIDIA Gen 3（100% 液冷 power shelf） | 最高 570 kW | 單一 rack position 的 power shelf 供電能力 | [^5] |
| 未來 native 800 VDC compute rack | 接近 1 MW | 供電能力展望，未給時程 | [^6] |
| Rubin Ultra Rack（台達電簡報標註） | 600 kW | 口徑不明，未說明是 TDP、額定或供電能力 | [^7] |

## 口徑說明
- 實際耗電與供電能力分兩張表（決定見 interview.md 最後一段），不互相比較或相減；引用時每個數字都要標口徑。
- Gen 1 對應哪一代 GPU 白皮書未寫明，Gen 2 明寫 Vera Rubin NVL72[^3][^4]。
- DGX GB rack 每個 power shelf 輸入 33 kW，8 個 shelf 為 N+N 冗餘，不能以 shelf 數乘 33 kW 推算單櫃功率[^8]。
- Option A 的 Power Rack 初期每座約 660 kW，可依 2:1 供兩櫃 compute rack，屬 power rack 容量，不列入兩表[^9][^10]。
- Vertiv AI 參考設計涵蓋每櫃 10 kW 到 140 kW 以上，屬 colo 設計範圍，不列入兩表[^11]。
- Vertiv 個案中，Colovore 以 RDHx 支援到 50 kW、Polar 機房支援到 110 kW，皆為設施設計容量[^12][^13]。

## 出處
[^1]: nvidia-dgx-gb200-hw|p0|"The rack power consumption is approximately 120kW."
[^2]: vertiv-colo-ai-wp|p3|"Based on these trends, Vertiv projects the average multi-node density of an AI pod to grow from 40-to-100 kW to 100-to-250 kW in the coming years (Figure 1)."
[^3]: nvidia-800vdc-wp|p7|"The Gen 1 power racks support up to 145 kW utilizing 60A power whips in an 8 to make 6 configuration."
[^4]: nvidia-800vdc-wp|p7|"The Gen 2 newly released power architecture with Vera Rubin NVL72 increases the rack power capability to 330 kW per rack with both AC input and DC input options."
[^5]: nvidia-800vdc-wp|p7|"Gen 3 introduces 100% liquid-cooled power shelves which can support up to 570kW in a single rack position."
[^6]: nvidia-800vdc-wp|p20|"This architecture can efficiently support current NVL72 deployments while maintaining readiness for future native 800 VDC compute racks approaching 1 MW."
[^7]: delta-ocp-sst|p3|"Rubin Ultra Rack: 600kW"
[^8]: nvidia-dgx-gb200-hw|p0|"The power shelf uses six air-cooled 5.5kW PSUs in eight power shelves that provide N+N redundancy and the required input power of 33kW per power shelf."
[^9]: nvidia-800vdc-wp|p10|"Initially, the architecture supports approximately 660 kW per Power Rack and enables early adoption of 800 VDC while maintaining compatibility with existing AC facility infrastructure."
[^10]: nvidia-800vdc-wp|p13|"it is also possible to power racks in a 2:1 compute to power rack ratio"
[^11]: vertiv-colo-ai-wp|p6|"They currently encompass densities from 10 kW to over 140 kW per rack, with integration options for battery energy storage and unified control systems."
[^12]: vertiv-colo-ai-wp|p6|"Colovore, a colocation provider focused on high-density applications, turned to Vertiv’s rear door heat exchanger to enable customer deployments of fully packed racks up to 50 kW."
[^13]: vertiv-colo-ai-wp|p6|"dual-busbar redundant power distribution, and N+1 electrical topology supporting high-density racks up to 110 kW."
[^14]: nvidia-dgx-gb200-hw|p0|"DGX GB300 Rack Configuration - Front view of four 72-GPU racks"
