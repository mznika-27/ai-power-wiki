---
type: source
title: IEA《Energy and AI》
updated: 2026-11-27
url: https://www.iea.org/reports/energy-and-ai
published: 2025-04
ingested: 2026-11-27
---
# IEA《Energy and AI》

國際能源署首份以 AI 與能源為主題的特別報告，採全球口徑並附情境分析，為目前最常被引用的資料中心用電基準，授權為 CC BY[^1]。

## 這份在講什麼
- 全球資料中心 2024 年用電 415 TWh，占全球 1.5%，美、中、歐分占 45%、25%、15%[^2][^3]。
- 將用電成長拆解為 server 數量、單機瓦數、稼動率、閒置功耗、冷卻等因子，主因為數量與瓦數[^4]；搭載 8 顆加速器的 server 額定功率可達 10 kW 以上[^5]。
- Base Case 預估 2030 年 945 TWh、2035 年 1,200 TWh[^6][^7]，2035 年各情境區間為 700–1,700 TWh[^8]。
- 約 20% 規劃中專案有延遲風險，輸電線、變壓器、渦輪機交期為主要瓶頸[^9]。

## 可信度與口徑
- 全球口徑，包含 enterprise、colocation、hyperscale 三種資料中心[^10]

## 使用注意
- 情境之間差距大，引用預測值要寫明是哪個情境
- 這是第一版報告，IEA 之後出了更新版，數字以更新版為準

## 對研究的用處
- 全球總量與地區占比的標準出處；單機瓦數的拆解可用來說明供電、散熱換代的原因。

## 被哪些頁引用
- [[metrics/global-dc-electricity]]
- [[topics/dc-electricity-demand]]
- [[topics/grid-bottleneck]]

## 出處
[^1]: iea-energy-ai-2025|p14|"IEA. CC BY 4.0"
[^2]: iea-energy-ai-2025|p14|"Data centres accounted for around 1.5% of the world’s electricity consumption in 2024, or 415 terawatt-hours (TWh)."
[^3]: iea-energy-ai-2025|p14|"The United States accounted for the largest share of global data centre electricity consumption in 2024 ( 45%), followed by China (25%) and Europe ( 15%)."
[^4]: iea-energy-ai-2025|p63|"The main drivers of growth in electricity consumption from data centres are the increases in the stock and wattage of servers"
[^5]: iea-energy-ai-2025|p62|"with servers containing eight accelerators representing a significant share of the stock of accelerated servers by the end of the decade. The rated power of such servers can cross the 10 kilowatt ( kW) mark"
[^6]: iea-energy-ai-2025|p14|"Data centre electricity consumption is set to more than double to around 945 TWh by 2030."
[^7]: iea-energy-ai-2025|p14|"our Base Case sees global data centre electricity consumption rising to around 1 200 TWh by 2035."
[^8]: iea-energy-ai-2025|p15|"By 2035, the range of data centre electricity demand across our cases spans from 700 to 1 700 TWh."
[^9]: iea-energy-ai-2025|p15|"we estimate that unless these risks are addressed, around 20% of planned data centre projects could be at risk of delays."
[^10]: iea-energy-ai-2025|p64|"All three types of data centres – enterprise, colocation and server provider, and hyperscale – contribute to the growth in electricity consumption."
