---
type: topic
title: 資料中心用電需求
updated: 2026-11-27
---
# 資料中心用電需求

## 重點
- **看增量，不要看存量。** 資料中心 2024 年只吃掉全球用電約 1.5%，絕對量 415 TWh[^1]，占比看起來不大；但 2024–2030 年用電要翻倍到約 945 TWh，年增約 15%，是其他部門合計成長速度的四倍多[^2][^11]。對電網來說，資料中心是邊際需求的主角，不是配角。
- **成長來自單機瓦數，不只是台數。** 一台裝 8 顆加速器的 AI server 額定功率可以破 10 kW，只裝 2 顆的不到 2 kW[^3][^12]。所以全球資料中心裝置容量從約 100 GW 翻倍到 2030 年的 225 GW，速度比 server 台數還快；accelerated server 的容量成長將近五倍，conventional server 只有 1.8 倍[^13]。用電面也一樣：accelerated server 用電年增 30%，conventional 只有 9%[^4]，前者貢獻 2030 年前全球用電增量的將近一半[^5]。
- **效率改善抵銷不了量的成長。** 全球平均 PUE 從 1.41 降到 1.29[^6]，冷卻用電相對 IT 用電少了約三成[^7]，但總用電仍然翻倍。換句話說，散熱技術進步的價值在於讓同一份電網容量撐住更多算力，而不是讓用電下降。
- **需求高度集中，局部比全球緊。** 美國、中國、歐洲分別占 45%、25%、15%[^8]，美國將近一半的資料中心容量集中在五個區域聚落[^9]。全球占比的平均數會低估單一電網區域承受的壓力，見 [[topics/grid-bottleneck]]。
- **更長期的區間很寬。** 各情境的 2035 年用電從 700 到 1,700 TWh[^10]，差距超過兩倍；做研究時用情境區間思考，不要死守單一預測值。

## 相關數字
- 全球用電量最新值與時間序：[[metrics/global-dc-electricity]]

## 研究判斷
- 用電成長的核心驅動是 AI server 單機功率暴增，這會一路往下傳導：機櫃功率密度拉高、機櫃內供電電壓要升、氣冷撐不住要換液冷。電源和散熱的 content 成長跟 server 瓦數綁在一起，比跟出貨台數綁得更緊。
- 效率改善（PUE 下降、液冷普及）在電網受限的環境下反而是需求，因為它決定同一個電網接點能放多少 GPU。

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
