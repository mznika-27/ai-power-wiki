---
type: company
title: 台達電（2308）
updated: 2026-11-30
---
# 台達電（2308）

AI 資料中心供電與散熱鏈中產品線最廣的台廠，從機櫃電源、BBU、高壓直流 power rack、SST 到液冷 CDU 都有公開產品。

## 角色
- 機櫃電源從 ORV3 power shelf 延伸到 800 VDC power rack。OCP 簡報列出 HPR 1OU 33kW power shelf 搭 5500W PSU、HPR2 1OU 72kW power shelf 搭 12kW PSU，另有 24kW pulse 的 CBU shelf[^1][^2]。GTC 展出 800 VDC In-Row 660kW Power Rack，每個 shelf 內建 80kW BBU，合計 480kW，AC-DC 效率最高 98%[^3]；同款 660 kW Power Rack 亦在 OCP 展出[^4]。
- 高壓直流產品已排定量產時程。±400 V 及 800 V 產品規劃第三季量產、第四季少量出貨，2027 年出貨擴大，惟仍視客戶導入而定[^5]。台達電另提出 Sidecar、叢集集中式、SST 或 TRU 建築級三種 800 VDC 方案，並朝 2028 年原生直流供電布局[^6][^7]。
- 機櫃空間不足推動 side power rack。OCP 簡報指出 AI server 占去機櫃四分之三，沒有空間再加 power shelf 與 BBU[^8]；台達電的 HVDC 原型含 16kW 的 HVDC CBU，採 EDLC 超級電容[^9]。
- SST 已有 MW 級原型。OCP 簡報的 SST 以 13.8 kV 輸入、30 個模組，50℃ 環境下系統輸出 1200 kW[^10][^30]；1.2 MW 案例較變壓器加整流器重量與面積各少 30%，50% 負載效率高 2%[^11]。GTC 微電網方案亦搭載自行開發的 SST 與 SOFC[^12]。
- 液冷 CDU 已做到 MW 級並出貨。GTC 展出 3,000kW 與 2,400kW 兩款 In-Row CDU[^13]，官網新聞列出 GoCool 3MW CDU 開始出貨[^14]；OCP 另展出 2.5 MW 液冷 CDU，並推進液冷電源供應器[^15]。
- 熱管理與 server 電源為既有業務。電源及零組件部門的事業類別含風扇與熱管理[^16]，基礎設施部門含資通訊基礎設施與電源與能源解決方案[^17]；AI server 電源在泰國生產[^18]。

## 相關數字

### 3Q25（法說簡報，單季）
- 合併營收 NT$150.3 bn，年增 34%、季增 21%[^19][^20]。
- 基礎設施部門營收 NT$52,818 mn，年增 114%，占合併營收 35%[^21][^22]。
- 電源及零組件部門營收 NT$75,507 mn，年增 21%，占合併營收 50%[^23][^24]。

### 2025 年前三季累計（法說簡報）
- 基礎設施部門營收 NT$122,906 mn，年增 76%，營收占比由 23% 升到 31%[^25][^26]。

### 2026 年第三季（法說前媒體報導，單季）
- 營收 1,970.59 億元，季增 7.53%、年增 31.09%[^27]。
- 董事長表示今年全年 AI 相關營收占比將超過 25%，液冷產品營收占比約 12%[^28]。

### 2026 年 5 月（媒體報導）
- 液冷累計裝置量突破 3 GW；CDU 單機規格一年內由 1 MW 級做到 3 MW 級[^29]。

## 相關主題
- [[topics/taiwan-supply-chain]]
- [[topics/hvdc-800v]]
- [[topics/solid-state-transformer]]
- [[topics/rack-power-delivery]]
- [[topics/liquid-cooling]]

## 研究判斷
- 我們認為台達電在電源端的產品線最完整，從 power shelf、BBU、電容緩衝到高壓直流 power rack 與 SST 中壓轉換都有布局，單櫃 content 可隨機櫃供電電壓提升持續擴大。
- 我們認為高壓直流的營收貢獻取決於客戶導入節奏，量產初期以少量出貨為主，放量時點較產品展示晚。
- 我們認為液冷 CDU 與液冷電源已成為台達電資料中心業務的另一支柱，惟法說簡報未拆出資料中心營收，追蹤上需以公司口頭揭露的 AI 與液冷營收占比為主。
- 我們認為 SST 仍處原型與展示階段，屬較長期的題材。

## 出處
[^1]: delta-ocp-orv3-psu-shelf|p14|"ORV3 HPR 1OU 33kW Power Shelf ORV3 HPR 5500W PSU"
[^2]: delta-ocp-orv3-psu-shelf|p14|"CBU Shelf  24kW pulse ORV3 HPR2 1OU 72kW Power Shelf ORV3 HPR2 12kW PSU"
[^3]: delta-gtc-2026-pr|p0|"Key highlights include the 800 VDC In-Row 660kW Power Racks with embedded 80kW Battery Backup Units (BBU) for each shelf (480kW in total) and AC-DC efficiency as high as 98%"
[^4]: technews-800vdc-ir-2026|p0|"台達電今年 10 月於開放運算計畫（OCP）全球高峰會展示 660 kW Power Rack"
[^5]: technews-800vdc-ir-2026|p0|"±400 V 及 800 V 高壓直流電源產品規劃於第三季量產、第四季少量出貨，預期 2027 年出貨規模將進一步擴大，實際進度仍須視客戶導入情況而定。"
[^6]: technews-800vdc-ir-2026|p0|"台達電針對不同資料中心需求提出三種 800 VDC 供電方案，包括配置於運算機櫃旁的 Sidecar、針對運算叢集的集中式供電，以及透過 SST 或變壓整流單元（TRU），將中壓交流電直接轉換為 800 VDC 的建築級供電架構。"
[^7]: technews-800vdc-ir-2026|p0|"隨相關技術持續演進，台達電也朝 2028 年支援原生直流供電架構的方向布局。"
[^8]: delta-ocp-orv3-psu-shelf|p16|"• ¾ of the Rack occupied by AI servers • No room for additional Power Shelves (needed for further power increase) • No room for BBU (needed for Backup)"
[^9]: delta-ocp-orv3-psu-shelf|p18|"Delta Prototype on HVDC RACK & POWER HVDC CBU EDLC 16kW"
[^10]: delta-ocp-sst|p9|"AC Rated Voltage Module Amount per System System Output Power @ 50℃ ambient 13.8 kV 30 1200 kW"
[^11]: delta-ocp-sst|p14|"Weight ↓30% Installation Area ↓30% Efficiency @50% load ↑2% Example: 1.2 MW SST-based Solution"
[^12]: delta-gtc-2026-pr|p0|"as well as a revolutionary Microgrid Solution, which boasts Delta’s newly developed Solid State Transformer (SST) and Solid Oxide Fuel Cell (SOFC) technologies, as well as all-in-one energy storage systems."
[^13]: delta-gtc-2026-pr|p0|"two In-Row Coolant Distribution Units (CDU) offering 3,000kW and 2,400kW of cooling capacity respectively, the latter supporting 800 VDC with N+1 pump design"
[^14]: delta-gtc-2026-pr|p0|"GoCool 3MW CDU Now Shipping: Powering the Next Generation of AI Data Centers"
[^15]: technews-800vdc-ir-2026|p0|"台達電也推進液冷電源供應器，並展示散熱能力達 2.5 MW 的液冷 CDU"
[^16]: delta-3q25-ir|p19|"• Components • Power and System • Fans & Thermal Management"
[^17]: delta-3q25-ir|p19|"• Information & Communication Technology Infrastructure • Power & Energy Solutions Infrastructure"
[^18]: delta-gtc-2026-pr|p0|"Omniverse-driven AI digital twins have also been instrumental for Delta’s smart manufacturing of AI server power supplies in Thailand."
[^19]: delta-3q25-ir|p4|"150.3 Sales 營收"
[^20]: delta-3q25-ir|p4|"營收 +34% +21%"
[^21]: delta-3q25-ir|p6|"基礎設施 52,818 +114% +49% 8,754 +365% +74%"
[^22]: delta-3q25-ir|p6|"22% 28% 35% 3Q24 2Q25 3Q25"
[^23]: delta-3q25-ir|p6|"75,507 +21% +18% 16,190 +17% +20%"
[^24]: delta-3q25-ir|p6|"55% 52% 50% 11% 9% 6% 12% 11% 9% 22% 28% 35% 3Q24 2Q25 3Q25"
[^25]: delta-3q25-ir|p14|"基礎設施 122,906 +76% 17,420 +546%"
[^26]: delta-3q25-ir|p14|"53% 51% 11% 8% 13% 10% 23% 31% YT3Q24 YT3Q25"
[^27]: technews-800vdc-ir-2026|p0|"台達電第三季營收 1,970.59 億元，季增 7.53％、年增 31.09％。"
[^28]: technews-800vdc-ir-2026|p0|"台達電董事長鄭平表示，今年 AI 相關營收占比將超過 25%，液冷產品營收占比也可望達約 12%。"
[^29]: tvbs-avc-2026|p0|"Delta Electronics said its installed liquid cooling base passed three gigawatts in May, and showed a CDU line that has grown from one megawatt to three megawatt units in a year."
[^30]: delta-ocp-sst|p9|"1200 kW Modular approach for different power level"
