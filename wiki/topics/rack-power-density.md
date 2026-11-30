---
type: topic
title: 單櫃功率密度
updated: 2026-11-30
---
# 單櫃功率密度


> 單櫃功率一路往上的源頭在 NVLink：銅線傳輸距離有限，GPU 只能往同一櫃塞，旗艦機櫃由百 kW 級往 MW 級走，壓力往下傳到機櫃供電電壓與散熱方式。

## 重點
- NVLink domain 擴大推升單櫃功率。模型參數與 expert 增加，同一 NVLink domain 內的 GPU 越多，每 token 的成本與耗能越低[^1]。NVLink 走銅線、距離有限，GPU 只能集中在同一櫃，局部功率需求隨之上升[^2]。
- 現行旗艦機櫃耗電已達百 kW 級。DGX GB rack 每櫃 18 個 compute tray，每個 tray 含 2 顆 Grace CPU 與 4 顆 Blackwell GPU[^3]。機櫃實際耗電約 120 kW[^4]。
- 供電能力路線逐代放大。NVIDIA Gen 1 power rack 供電能力最高 145 kW[^5]，Vera Rubin NVL72 的 Gen 2 提高到每櫃 330 kW[^6]。Gen 3 改用 100% 液冷 power shelf，單一 rack position 最高可支援 570 kW[^7]。
- 長期目標為 MW 級機櫃。NVIDIA 稱機櫃密度將由數百 kW 走向 MW 級[^8]，未來 native 800 VDC compute rack 供電能力接近 1 MW[^9]。台達電簡報標示 Rubin Ultra 機櫃 600 kW，惟未說明口徑[^10]。
- colo 市場平均密度落後旗艦平台。Vertiv 預估 AI pod 平均 multi-node 密度將由 40–100 kW 提高到 100–250 kW[^11]。其 AI 參考設計涵蓋每櫃 10 kW 到 140 kW 以上[^12]。
- 功率密度上升把壓力推給供電與散熱。低電壓需要大電流，損耗、發熱與線材變粗，最終限制機櫃功率密度[^13]，詳 [[topics/rack-power-delivery]]、[[topics/hvdc-800v]]。氣冷亦已到實務物理極限[^14]，詳 [[topics/liquid-cooling]]。

## 機制
- 密度提升換來每瓦效能改善。GPU 塞進同一櫃雖推高局部功率密度，整體每瓦效能與電力利用率反而改善[^15]，故密度上升為架構選擇的結果。
- 機櫃空間被 AI server 吃掉。典型 AI rack 四分之三空間由 AI server 占用，沒有空間再加 power shelf 與 BBU[^16]，電源設備開始移到機櫃旁的 power rack。
- 冷卻與功率互相推升。功率密度越高越需要冷卻，冷卻又耗電、再產生熱，形成惡性循環[^17]。

## 相關數字
- 單櫃功率（實際耗電與供電能力路線分表）：[[metrics/rack-power]]
- 全球資料中心用電：[[metrics/global-dc-electricity]]

## 相關公司
- 台達電：在 OCP 展示 ORV3 power shelf、side power rack 與 HVDC 原型[^18][^19]，詳 [[companies/delta]]
- 光寶：[[companies/liteon]]
- 奇鋐：[[companies/avc]]
- 供應鏈全貌見 [[topics/taiwan-supply-chain]]；用電總量見 [[topics/dc-electricity-demand]]

## 研究判斷
- 我們認為單櫃功率上升由 NVLink domain 擴大驅動，屬架構性趨勢，電源與散熱 content 隨機櫃瓦數放大，與機櫃出貨數量的連動相對較低。
- 我們認為旗艦平台與 colo 市場平均的密度落差將持續，低壓交流與高壓直流架構會並存一段時間，電源廠須同時供應兩種產品線。
- 機櫃空間成為瓶頸後，電源與儲能模組往機櫃外移動，我們認為整櫃供電設備的單價與複雜度將高於櫃內模組。

## 出處
[^1]: nvidia-800vdc-wp|p3|"As LLMs expand with more parameters and experts, increasing the number of GPUs within an NVLink domain is fundamental to reducing the cost and energy per token."
[^2]: nvidia-800vdc-wp|p6|"The limit of this copper reach requires that more GPUs are put into a small area to maximize performance. This increases local power demands as more GPUs are pushed into the compute rack."
[^3]: nvidia-dgx-gb200-hw|p0|"18x 1RU compute trays, each with 2 Grace CPUs and 4 Blackwell GPUs."
[^4]: nvidia-dgx-gb200-hw|p0|"The rack power consumption is approximately 120kW."
[^5]: nvidia-800vdc-wp|p7|"The Gen 1 power racks support up to 145 kW utilizing 60A power whips in an 8 to make 6 configuration."
[^6]: nvidia-800vdc-wp|p7|"The Gen 2 newly released power architecture with Vera Rubin NVL72 increases the rack power capability to 330 kW per rack with both AC input and DC input options."
[^7]: nvidia-800vdc-wp|p7|"Gen 3 introduces 100% liquid-cooled power shelves which can support up to 570kW in a single rack position."
[^8]: nvidia-800vdc-wp|p3|"This increases the rack density required to maximize AI factory performance from hundreds of kilowatts toward megawatt-class rack deployments."
[^9]: nvidia-800vdc-wp|p20|"This architecture can efficiently support current NVL72 deployments while maintaining readiness for future native 800 VDC compute racks approaching 1 MW."
[^10]: delta-ocp-sst|p3|"Rubin Ultra Rack: 600kW"
[^11]: vertiv-colo-ai-wp|p3|"Based on these trends, Vertiv projects the average multi-node density of an AI pod to grow from 40-to-100 kW to 100-to-250 kW in the coming years (Figure 1)."
[^12]: vertiv-colo-ai-wp|p6|"They currently encompass densities from 10 kW to over 140 kW per rack, with integration options for battery energy storage and unified control systems."
[^13]: vertiv-colo-ai-wp|p4|"At lower voltages, higher currents are required to support high-density racks, resulting in greater electrical losses, increased heat generation, and thicker cabling that raises installation complexity and labor costs. Ultimately, these considerations can create a cap on rack power density, limiting an operator’s ability to meet customer requirements."
[^14]: vertiv-colo-ai-wp|p5|"Air-cooling infrastructure has also reached its practical physical limits."
[^15]: nvidia-800vdc-wp|p6|"Even though local power density increases, this gives an overall performance improvement for every watt used for compute giving improved overall performance and power utilization."
[^16]: delta-ocp-orv3-psu-shelf|p16|"• ¾ of the Rack occupied by AI servers • No room for additional Power Shelves (needed for further power increase) • No room for BBU (needed for Backup)"
[^17]: vertiv-colo-ai-wp|p5|"This creates a vicious cycle: higher power density requires more cooling, which in turn requires more power, which generates more heat."
[^18]: delta-ocp-orv3-psu-shelf|p18|"Delta Prototype on HVDC RACK & POWER HVDC CBU EDLC 16kW"
[^19]: delta-ocp-orv3-psu-shelf|p14|"Available Delta Prototype & MP Units"
