---
type: source
title: IEA《Energy and AI》
updated: 2026-11-27
url: https://www.iea.org/reports/energy-and-ai
published: 2025-04
ingested: 2026-11-27
---
# IEA《Energy and AI》

國際能源署第一份專門談 AI 與能源的特別報告，全球口徑、有情境分析，是目前引用最廣的資料中心用電基準。授權 CC BY，可以引用[^1]。

## 這份在講什麼
- **基準年：** 全球資料中心 2024 年用電 415 TWh，占全球 1.5%，美、中、歐合計八成五[^2][^3]
- **成長拆解：** 把用電成長拆成 server 數量、單機瓦數、稼動率、閒置功耗、冷卻等因子，主因是數量和瓦數[^4]；8 顆加速器的 server 破 10 kW[^5]
- **預測：** Base Case 2030 年 945 TWh、2035 年 1,200 TWh[^6][^7]，2035 年各情境區間 700–1,700 TWh[^8]
- **電網：** 約兩成規劃中專案有延遲風險，輸電線、變壓器、渦輪機都是瓶頸[^9]

## 可信度與口徑
- 全球口徑，包含 enterprise、colocation、hyperscale 三種資料中心[^10]

## 使用注意
- 情境之間差距大，引用預測值要寫明是哪個情境
- 這是第一版報告，IEA 之後出了更新版，數字以更新版為準

## 對研究的用處
- 全球總量和地區占比的標準出處；「單機瓦數」這個拆解最適合拿來解釋為什麼供電、散熱要換代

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
