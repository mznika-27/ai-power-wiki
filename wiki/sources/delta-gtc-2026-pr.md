---
type: source
title: 台達電 GTC 2026 新聞稿（800 VDC 電源、液冷與微電網）
updated: 2026-11-30
url: https://www.deltapowersolutions.com/en/mcis/news-2026-delta-exhibits-energy-saving-solutions-for-800-vdc-at-nvidia-gtc-2026.php
published: 2026-03-20
ingested: 2026-11-30
---
# 台達電 GTC 2026 新聞稿（800 VDC 電源、液冷與微電網）

台達電 Delta Power Solutions 官網發布的 GTC 2026 展出新聞稿[^1]，列出為 800 VDC 架構開發的電源、液冷與微電網產品規格[^2][^3]。

## 這份在講什麼
- 台達電以 800 VDC 為下一代 AI factory 的供電方向，展出整套電源、液冷與微電網方案[^2][^3]。
- 800 VDC In-Row 660kW Power Rack，每個 shelf 內建 80kW BBU，合計 480kW，AC-DC 效率最高 98%[^4]。
- 兩款 In-Row CDU 冷卻能力分別為 3,000kW 與 2,400kW，後者支援 800 VDC、採 N+1 泵浦設計[^5]；官網新聞列表另有 GoCool 3MW CDU 開始出貨的消息[^6]。
- 微電網方案搭載台達電自行開發的 SST 與 SOFC，並整合儲能系統[^7]。
- 台達電在泰國生產 AI server 電源，以 Omniverse digital twin 縮短產線建置時間[^8]。

## 可信度與口徑
- 廠商新聞稿，規格為展出產品的公司宣稱值，沒有量產時程與客戶資訊[^4]。

## 使用注意
- power rack 的供電能力與 BBU 合計容量是兩個口徑，不要相加。
- CDU 規格是單機冷卻能力，與台達電液冷累計裝置量是不同口徑。
- 新聞稿沒有寫 SST 的電壓等級與功率，SST 規格看台達電 OCP 簡報。

## 對研究的用處
- 台達電高壓直流 power rack、BBU、CDU 的公開規格出處，可對照光寶科同場展出的規格，見 [[sources/liteon-gtc-2026-pr]]。

## 被哪些頁引用
- [[companies/delta]]
- [[topics/taiwan-supply-chain]]

## 出處
[^1]: delta-gtc-2026-pr|p0|"2026.03.20 Delta Exhibits Energy-saving Solutions for 800 VDC in Next-Gen AI Factories and Digital Twin Applications Built on Omniverse at NVIDIA GTC 2026"
[^2]: delta-gtc-2026-pr|p0|"is showcasing at NVIDIA GTC 2026 its latest spectrum of energy-saving power, liquid cooling, and microgrid solutions engineered specifically for the"
[^3]: delta-gtc-2026-pr|p0|"Next-generation AI factories will require higher DC voltage power systems, such as 800 VDC, to enable superior performance with next-generation high compute density racks while guaranteeing energy efficiency and resilience."
[^4]: delta-gtc-2026-pr|p0|"Key highlights include the 800 VDC In-Row 660kW Power Racks with embedded 80kW Battery Backup Units (BBU) for each shelf (480kW in total) and AC-DC efficiency as high as 98%"
[^5]: delta-gtc-2026-pr|p0|"two In-Row Coolant Distribution Units (CDU) offering 3,000kW and 2,400kW of cooling capacity respectively, the latter supporting 800 VDC with N+1 pump design"
[^6]: delta-gtc-2026-pr|p0|"GoCool 3MW CDU Now Shipping: Powering the Next Generation of AI Data Centers"
[^7]: delta-gtc-2026-pr|p0|"as well as a revolutionary Microgrid Solution, which boasts Delta’s newly developed Solid State Transformer (SST) and Solid Oxide Fuel Cell (SOFC) technologies, as well as all-in-one energy storage systems."
[^8]: delta-gtc-2026-pr|p0|"Omniverse-driven AI digital twins have also been instrumental for Delta’s smart manufacturing of AI server power supplies in Thailand."
