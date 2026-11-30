---
type: topic
title: 台灣電源與散熱供應鏈
updated: 2026-11-30
---
# 台灣電源與散熱供應鏈

> 台廠在 AI 機櫃的供電與散熱兩端都有公開產品，電源端由台達電、光寶科從 power shelf、BBU 延伸到高壓直流 power rack 與 SST，散熱端的營收重心則由風扇移向水冷板、manifold、CDU 與熱交換器。

## 重點
- 機櫃電源由 shelf 走向獨立的 power rack。光寶科指出 800 VDC 環境下供電架構逐步由 power shelf 轉向 power rack[^1]；台達電 OCP 簡報亦指出 AI server 已占去機櫃四分之三，沒有空間再加 power shelf 與 BBU[^2]。
- 兩大電源廠的高壓直流量產時程相近。台達電 ±400 V 及 800 V 產品規劃第三季量產、第四季少量出貨，2027 年擴大[^3]；光寶科 800 VDC 產品預計 11 月少量出貨，2027 年第一季後放量[^4]。
- BBU 已是電源廠具規模的產品。光寶科 BBU 約占雲端產品營收 20%～25%[^5]；台達電 660kW power rack 每個 shelf 內建 80kW BBU[^6]。
- CDU 規格往 MW 級走，電源廠與散熱廠都在做。台達電展出 3,000kW 與 2,400kW 的 In-Row CDU[^7]，光寶科展出 2.1 MW in-row CDU[^8]；雙鴻 CDU 今年出貨數百台，2027 年目標 2,000 台[^9]。
- 散熱營收由氣冷移向液冷。Vera Rubin 平台將 AI server 推向 100% 液冷與 800 V 直流供電[^10]，功率密度每往上一級，單櫃需要的水冷板、manifold、CDU 與熱交換器都會增加[^11]。

## 機制
- 供電端的換代來自電流與空間限制。提高系統電壓、降低電流可改善配電效率並突破功率密度限制[^12]；SST 以功率半導體取代傳統變壓器的銅與鐵[^13]。
- 散熱端的換代來自晶片與機櫃功率。Computex 2026 展出的晶片 TDP 超過 1,000 W，機櫃朝 MW 級發展[^14]，詳 [[topics/liquid-cooling]]。

## 各環節廠商

### 機櫃電源（PSU、power shelf）與 BBU
- 台達電：ORV3 HPR 33kW 與 HPR2 72kW power shelf，搭配 5500W 與 12kW PSU[^15][^16]；AI server 電源在泰國生產[^17]。
- 光寶科：8.5 kW PSU 與 BBU 已量產，110 kW Power Shelf 已出貨[^5]。

### 高壓直流 power rack 與 SST
- 台達電：800 VDC In-Row 660kW Power Rack[^6]；提出 Sidecar、叢集集中式、SST 或 TRU 建築級三種 800 VDC 方案[^18]；SST 原型以 13.8 kV 輸入、系統輸出 1200 kW[^19][^32]。
- 光寶科：OCP 展出 6 組 220 kW Power Shelf 組成的 1.32 MW Power Rack，5+1 備援，搭配 180 kW BBU、CBU 與 DC PDU[^20]。
- 細節見 [[topics/hvdc-800v]]、[[topics/solid-state-transformer]]、[[topics/rack-power-delivery]]。

### 液冷 CDU
- 台達電：3,000kW 與 2,400kW In-Row CDU[^7]，GoCool 3MW CDU 已出貨[^21]，液冷累計裝置量突破 3 GW[^22]。
- 光寶科：2.1 MW in-row CDU，另有基於 NVIDIA MGX 的液冷系統與機櫃[^8]。
- 雙鴻：CDU 今年出貨數百台，2027 年目標 2,000 台[^9]。

### 水冷板、manifold 與熱交換器
- 雙鴻：成長動能為水冷板、manifold 與 CDU[^23]。
- 高力（Kaori）：生產液冷迴路使用的硬焊板式熱交換器[^24]。

### 均熱片與金屬 lid
- 健策（Jentech）：生產直接覆蓋在 AI 處理器上的金屬 lid 與均熱片[^25]，ASIC 平台放量讓客戶擴及 Nvidia 以外[^26]。
- 雙鴻：泰國均熱片產能年底朝每月百萬片擴充[^9]。

### 風扇與氣冷
- 建準（Sunon）：風扇廠，馬達仍負責混合冷卻機櫃的氣流[^27]。
- 台達電：電源及零組件部門的事業類別含風扇與熱管理[^28]。

### 散熱綜合廠
- 奇鋐：散熱族群營收規模最大[^29]，董事長表示下半年成長來自 Vera Rubin 與 ASIC server 出貨[^30]；目前蒐集的公開來源沒有列出奇鋐的液冷產品別。

## 相關數字

### 2026 年 5 月單月營收（媒體報導）
- 奇鋐 NT$15.9 billion，年增 61%[^29]。
- 雙鴻 NT$3.1 billion，年增 94%，為族群當月增幅最大[^31]。
- 健策 NT$2.3 billion，年增 38%[^25]。
- 高力 NT$632 million，年增 40%，因出貨時點較前一月的歷史高點少約三分之一[^24]。
- 建準 NT$1.7 billion，年增 15%[^27]。
- 機櫃功率的口徑與時間序見 [[metrics/rack-power]]。

## 相關公司
- [[companies/delta]]
- [[companies/liteon]]
- [[companies/avc]]
- [[companies/auras]]

## 研究判斷
- 我們認為電源端台廠的 content 已由單顆 PSU 擴大到 power shelf、BBU、電容緩衝與 power rack 整套，惟高壓直流放量仍取決於客戶導入節奏。
- 我們認為散熱端的營收重心已由風扇移往水冷板、manifold、CDU 與熱交換器，液冷 content 隨機櫃功率密度提升而增加；專案型出貨的單月營收波動大，觀察宜看累計。
- 我們認為 CDU 走向 MW 級並與電源 rack 一併規劃後，同時具備電源與液冷產品線的廠商在整櫃方案上較有整合優勢。
- 我們認為晶片端的 lid、均熱片與機櫃端的 CDU 屬不同環節，前者與晶片出貨量連動，後者與機櫃及資料中心建置連動，追蹤指標亦不同。

## 出處
[^1]: liteon-gtc-2026-pr|p0|"Traditional power-shelf architectures face efficiency and current-handling limitations when supporting megawatt-scale AI clusters. In an  800 VDC environment , power architectures are gradually shifting toward a power rack configuration."
[^2]: delta-ocp-orv3-psu-shelf|p16|"• ¾ of the Rack occupied by AI servers • No room for additional Power Shelves (needed for further power increase) • No room for BBU (needed for Backup)"
[^3]: technews-800vdc-ir-2026|p0|"±400 V 及 800 V 高壓直流電源產品規劃於第三季量產、第四季少量出貨，預期 2027 年出貨規模將進一步擴大，實際進度仍須視客戶導入情況而定。"
[^4]: technews-800vdc-ir-2026|p0|"在 800 VDC 產品進度方面，邱森彬表示，相關產品已於今年 8 月展開送樣驗證，預計 11 月進入少量出貨階段，並於 2027 年第一季後逐步放量。"
[^5]: technews-800vdc-ir-2026|p0|"新一代 8.5 kW 電源供應器（PSU）與電池備援單元（BBU）已進入量產，BBU 約占雲端產品營收 20%～25%，110 kW Power Shelf 也已順利出貨。"
[^6]: delta-gtc-2026-pr|p0|"Key highlights include the 800 VDC In-Row 660kW Power Racks with embedded 80kW Battery Backup Units (BBU) for each shelf (480kW in total) and AC-DC efficiency as high as 98%"
[^7]: delta-gtc-2026-pr|p0|"two In-Row Coolant Distribution Units (CDU) offering 3,000kW and 2,400kW of cooling capacity respectively, the latter supporting 800 VDC with N+1 pump design"
[^8]: liteon-gtc-2026-pr|p0|"Key highlights include the  800 VDC Power Rack ,  110 kW Power Shelf ,  liquid-cooling systems and racks based on    NVIDIA MGX  ,  2.1 MW in-row CDU , and  power bricks ."
[^9]: tvbs-avc-2026|p0|"Auras expects to ship only a few hundred CDUs this year but 2,000 in 2027, and is expanding heat spreader production in Thailand toward a million units a month by year-end."
[^10]: tvbs-avc-2026|p0|"Nvidia's Vera Rubin platform, launching in the second half, pushes AI servers toward 100 percent liquid cooling, 800-volt direct current power, and eventually the one-megawatt Kyber-class rack."
[^11]: tvbs-avc-2026|p0|"Every step up in power density adds thermal content per rack, requiring more cold plates, more manifolds, larger CDUs, and more heat exchangers."
[^12]: liteon-gtc-2026-pr|p0|"By increasing system voltage and reducing current load, this approach fundamentally improves power distribution efficiency and overcomes limitations in power density."
[^13]: delta-ocp-sst|p5|"SST utilizes more power electronics (Si) to replace the traditional Cu and Fe."
[^14]: tvbs-avc-2026|p0|"The results landed a week after Computex 2026, where chips with thermal design power above 1,000 watts and racks headed toward one megawatt made one thing plain"
[^15]: delta-ocp-orv3-psu-shelf|p14|"ORV3 HPR 1OU 33kW Power Shelf ORV3 HPR 5500W PSU"
[^16]: delta-ocp-orv3-psu-shelf|p14|"CBU Shelf  24kW pulse ORV3 HPR2 1OU 72kW Power Shelf ORV3 HPR2 12kW PSU"
[^17]: delta-gtc-2026-pr|p0|"Omniverse-driven AI digital twins have also been instrumental for Delta’s smart manufacturing of AI server power supplies in Thailand."
[^18]: technews-800vdc-ir-2026|p0|"台達電針對不同資料中心需求提出三種 800 VDC 供電方案，包括配置於運算機櫃旁的 Sidecar、針對運算叢集的集中式供電，以及透過 SST 或變壓整流單元（TRU），將中壓交流電直接轉換為 800 VDC 的建築級供電架構。"
[^19]: delta-ocp-sst|p9|"AC Rated Voltage Module Amount per System System Output Power @ 50℃ ambient 13.8 kV 30 1200 kW"
[^20]: technews-800vdc-ir-2026|p0|"光寶科展示 MW 級 Power Rack，整合 6 組 220 kW Power Shelf，總裝置容量達 1.32 MW，採 5+1 備援設計，並搭配 180 kW BBU、電容緩衝單元（CBU）及直流配電設備（DC PDU）"
[^21]: delta-gtc-2026-pr|p0|"GoCool 3MW CDU Now Shipping: Powering the Next Generation of AI Data Centers"
[^22]: tvbs-avc-2026|p0|"Delta Electronics said its installed liquid cooling base passed three gigawatts in May, and showed a CDU line that has grown from one megawatt to three megawatt units in a year."
[^23]: tvbs-avc-2026|p0|"The growth drivers are cold plates, manifolds, and cooling distribution units, or CDUs, the rack-level pumping stations that circulate coolant through liquid-cooled servers."
[^24]: tvbs-avc-2026|p0|"Kaori Heat Treatment, a maker of brazed plate heat exchangers used in liquid cooling loops, posted NT$632 million (US$20 million) for May, up 40 percent year on year, though down a third from a record April on shipment timing."
[^25]: tvbs-avc-2026|p0|"Jentech Precision, which makes the metal lids and heat spreaders that sit directly on top of AI processors, reported May revenue of NT$2.3 billion (US$73 million), up 38 percent year on year, with five-month revenue of NT$9.9 billion (US$310 million), up 20 percent."
[^26]: tvbs-avc-2026|p0|"Rising ASIC platform production is broadening its customer base beyond Nvidia chips."
[^27]: tvbs-avc-2026|p0|"Sunon, the 45-year-old fan maker whose motors still move the air through hybrid-cooled racks, reported NT$1.7 billion (US$53 million), up 15 percent."
[^28]: delta-3q25-ir|p19|"• Components • Power and System • Fans & Thermal Management"
[^29]: tvbs-avc-2026|p0|"Asia Vital Components (AVC), the sector's heavyweight, reported May revenue of NT$15.9 billion (US$500 million), up 61 percent year on year, bringing its first five months to NT$80.5 billion (US$2.5 billion), an increase of 90 percent."
[^30]: tvbs-avc-2026|p0|"Chairman Spencer Shen told shareholders on Computex's opening day that second-half growth will be stronger still on shipments for Nvidia's Vera Rubin architecture and ASIC servers, with visibility extending through 2029."
[^31]: tvbs-avc-2026|p0|"Auras Technology posted the sector's sharpest jump. May revenue reached NT$3.1 billion (US$99 million), a year on year increase of 94% , with five-month revenue of NT$14.5 billion (US$460 million), up 81 percent."
[^32]: delta-ocp-sst|p9|"1200 kW Modular approach for different power level"
