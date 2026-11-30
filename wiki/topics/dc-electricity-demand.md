---
type: topic
title: 資料中心用電需求
updated: 2026-11-27
---
# 資料中心用電需求


> 資料中心用電占比不高，但未來幾年翻倍，驅動力是 AI server 的單機功率；需求集中在少數地區，壓力先出現在局部電網。

## 重點
- 用電占比低，但成長快。2024 年資料中心用電約 415 TWh，只占全球 1.5%[^1]。2024–2030 年年增約 15%，是其他部門的四倍以上，2030 年約 945 TWh[^2][^11]。
- 成長主要來自單機功率。8 顆加速器的 AI server 可破 10 kW，2 顆的不到 2 kW[^3][^12]。全球資料中心裝置容量將從約 100 GW 增至 2030 年約 225 GW；accelerated server 容量成長近五倍，conventional server 只有 1.8 倍[^13]。
- AI server 是用電增量的主力。accelerated server 用電年增 30%，conventional 為 9%[^4]，前者貢獻全球用電增量近半[^5]。
- 效率在進步，總量照樣翻倍。全球平均 PUE 預估從 1.41 降到 1.29[^6]，每單位 IT 用電的冷卻需求少約三成[^7]。效率提升的作用在於同一份電網容量能放進更多算力。
- 需求集中在少數地區。美、中、歐 2024 年分占 45%、25%、15%[^8]，美國近半容量集中在五個區域聚落[^9]，局部電網的壓力比全球平均更大，詳 [[topics/grid-bottleneck]]。
- 長期預測區間很寬。2035 年各情境用電介於 700–1,700 TWh[^10]，引用時要寫明情境。

## 相關數字
- 全球用電量最新值與時間序：[[metrics/global-dc-electricity]]

## 研究判斷
- 我們認為用電成長的主要驅動為 AI server 單機功率提升，並將往下傳導至機櫃功率密度、機櫃內供電電壓與散熱方式，電源與散熱 content 的成長與 server 瓦數連動，高於與出貨台數的連動。
- 電網受限下，PUE 下降、液冷導入等效率提升決定同一電網接點可部署的 GPU 數量，我們認為相關設備需求將隨之增加。

## 出處
[^1]: iea-energy-ai-2025|p14|"Data centres accounted for around 1.5% of the world’s electricity consumption in 2024, or 415 terawatt-hours (TWh)."
[^2]: iea-energy-ai-2025|p63|"From 2024 to 2030, data centre electricity consumption grows by around 1 5% per year, more than fou r times faster than the growth of total electricity consumption from all other sectors."
[^3]: iea-energy-ai-2025|p62|"The rated power of such servers can cross the 10 kilowatt ( kW) mark; in comparison, the rated power of servers with two accelerators is below 2 kW."
[^4]: iea-energy-ai-2025|p63|"is projected to grow by 30% annually in the Base Case, while conventional server electricity consumption growth is slower at 9% per year."
[^5]: iea-energy-ai-2025|p64|"for almost half of the net increase in global data centre electricity consumption"
[^6]: iea-energy-ai-2025|p62|"The global weighted average PUE is projected to improve, decreasing from 1.4 1 to 1.29 on average"
[^7]: iea-energy-ai-2025|p63|"This represents around a 30% reduction in cooling requirements per unit of IT electricity used."
[^8]: iea-energy-ai-2025|p14|"The United States accounted for the largest share of global data centre electricity consumption in 2024 ( 45%), followed by China (25%) and Europe ( 15%)."
[^9]: iea-energy-ai-2025|p14|"Nearly half of data centre capacity in the United States is in five regional clusters."
[^10]: iea-energy-ai-2025|p15|"By 2035, the range of data centre electricity demand across our cases spans from 700 to 1 700 TWh."
[^11]: iea-energy-ai-2025|p14|"Data centre electricity consumption is set to more than double to around 945 TWh by 2030."
[^12]: iea-energy-ai-2025|p62|"with servers containing eight accelerators representing a significant share of the stock of accelerated servers by the end of the decade."
[^13]: iea-energy-ai-2025|p62|"the total installed capacity of data centres more than doubles from around 100 GW today to around 225 GW in 2030. The total capacity of accelerated servers grows by almost five times, compared to an increase of 1.8 times for conventional servers."
