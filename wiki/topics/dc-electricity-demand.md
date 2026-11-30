---
type: topic
title: 資料中心用電需求
updated: 2026-11-30
---
# 資料中心用電需求


> 資料中心用電占比不高，但成長在加速，驅動力是 AI server 的單機功率；全球展望被供應鏈瓶頸壓住，美國依專案 pipeline 推估則大幅上修，壓力先出現在局部電網。

## 重點
- 用電占比低，但成長在加速。2024 年資料中心用電約 415 TWh，只占全球 1.5%[^1]。2017 年以來年增約 12%[^14]，2025 年單年成長近 20%[^15]。
- 全球展望被供應鏈瓶頸壓住。IEA 2025 年報告的 Base Case 為 2024–2030 年年增約 15%，2030 年約 945 TWh[^2][^11]。IEA 新版簡報的 central outlook 維持這條軌跡，理由是能源與科技供應鏈瓶頸[^16]。
- 美國依專案 pipeline 推估大幅上修。EPRI 估美國 2024 年用電 177–192 TWh，含加密貨幣挖礦[^17][^18]。2030 年三情境為 383–793 TWh，比 EPRI 2024 年版高約 60%[^19]，與全球口徑的差異詳 [[disputes/2030-demand-outlook]]。
- AI server 單機功率拉高用電。8 顆加速器的 AI server 可破 10 kW，2 顆的不到 2 kW[^3][^12]。accelerated server 用電年增 30%，conventional 為 9%[^4]，前者預估貢獻全球資料中心用電增量近半[^5]。
- 效率在進步，總量仍持續上升。全球平均 PUE 預估從 1.41 降到 1.29[^6]，每單位 IT 用電的冷卻需求少約三成[^7]；美國 2024 年容量加權 PUE 為 1.32[^20]。效率提升的作用在於同一份電網容量能放進更多算力。
- 需求集中在少數地區。美、中、歐 2024 年分占 45%、25%、15%[^8]，美國近半容量集中在五個區域聚落[^9]。Virginia 是目前唯一資料中心占比超過 20% 的州，2030 年可能升到 39–57%[^21]，局部電網的壓力比全球平均更大，詳 [[topics/grid-bottleneck]]。

## 機制說明
- 用電成長主要來自 server 數量與單機瓦數的增加[^22]。全球資料中心裝置容量將從約 100 GW 增至 2030 年約 225 GW；accelerated server 容量成長近五倍，conventional server 只有 1.8 倍[^13]。
- 新使用模式撐起成長預測。模型與硬體能效進步速度快於任何能源技術，用電預測隱含 AI agent 等新模式的爆發[^23]；單純文字生成的耗電極低[^24]。AI workload 目前約占資料中心用電 15–25%，占比在上升[^25]。
- 實際尖峰低於 nameplate。EPRI 估 peak utilization 多在 62–80%[^26]；美國 2024 年 peak load 為 21–22 GW，低於 nominal IT capacity[^27]。
- 電源與散熱的規格要看 nameplate 與機櫃功率，詳 [[topics/rack-power-density]]、[[metrics/rack-power]]。
- 長期預測區間很寬。2035 年各情境用電介於 700–1,700 TWh[^10]，引用時要寫明情境。

## 相關數字
- 全球用電量最新值與時間序：[[metrics/global-dc-electricity]]
- 美國用電量最新值與時間序：[[metrics/us-dc-electricity]]
- 全球與美國展望的口徑差異：[[disputes/2030-demand-outlook]]

## 研究判斷
- 我們認為用電成長的主要驅動為 AI server 單機功率提升，並將往下傳導至機櫃功率密度、機櫃內供電電壓與散熱方式，電源與散熱 content 的成長與 server 瓦數連動，高於與出貨台數的連動。
- 電網受限下，PUE 下降、液冷導入等效率提升決定同一電網接點可部署的 GPU 數量，我們認為相關設備需求將隨之增加。
- 我們認為全球展望未上修主要受電力設備與供應鏈交期壓抑，需求端仍偏強；美國專案 pipeline 的兌現速度，將取決於併網與電源建置進度。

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
[^14]: iea-energy-ai-2025|p14|"Globally, data centre electricity consumption has grown by around 12% per year since 2017"
[^15]: iea-key-questions-2026|p3|"data centre electricity demand grew by almost 20% in 2025."
[^16]: iea-key-questions-2026|p5|"our central data centre demand outlook to 2030 remains close to the trajectory set out in our 2025 report, as bottlenecks in energy and technology supply chains constrain the near-term outlook."
[^17]: epri-powering-intelligence-2026|p15|"We estimate that total electricity use from data centers in the U.S. in 2024 was in the range of 177 to 192 TWh"
[^18]: epri-powering-intelligence-2026|p4|"Estimates include small- and large-scale data centers as well as cryptocurrency mining."
[^19]: epri-powering-intelligence-2026|p17|"Projected U.S. total data center energy use, shown in Figure 5, ranges from 383 TWh (Low) to 596 TWh (Medium) to 793 TWh (High) per year by 2030, an increase of between 2x and 4x from 2024. This range is approximately 60% higher than the scenarios EPRI published in 2024."
[^20]: epri-powering-intelligence-2026|p14|"We estimate that the average PUE across data centers in the U.S. was 1.32 in 2024, based on a capacity-weighted average of facility-level data."
[^21]: epri-powering-intelligence-2026|p3|"Today, Virginia is the only state where data centers consume over 20% of electricity; this share could increase to 39% to 57% by 2030."
[^22]: iea-energy-ai-2025|p63|"The main drivers of growth in electricity consumption from data centres are the increases in the stock and wattage of servers"
[^23]: iea-key-questions-2026|p6|"The efficiency of models and hardware is improving faster than any energy technology in energy history; the level of investments and projected electricity consumption implies surging growth in new modes, like AI agents"
[^24]: iea-key-questions-2026|p6|"Simple text generation consumes so little energy that today’s data centre electricity consumption could generate more text than the entire global adult population together could read in a year"
[^25]: epri-powering-intelligence-2026|p4|"AI workloads are estimated to consume only 15─25% of data center electricity today"
[^26]: epri-powering-intelligence-2026|p15|"Peak utilization is typically in the range of 62% to 80%, implying realized peak demand is lower than maximum/nameplate capacity."
[^27]: epri-powering-intelligence-2026|p6|"The aggregate peak load for operating U.S. data centers is estimated to be 21─22 GW in 2024, with projected growth by 2030 to between 45 GW (Low), 71 GW (Medium), and 94 GW (High), lower than the corresponding nominal IT capacity estimates."
