---
type: metric
title: 美國資料中心用電量
updated: 2026-11-30
key_value: 177–192 TWh
---
# 美國資料中心用電量

## 最新值
- 177–192 TWh：2024 年估計實際值，美國口徑，含加密貨幣挖礦[^1][^2]

## 時間序
| 年份 | 數值 | 口徑 | 出處 |
|---|---|---|---|
| 2024 | 177–192 TWh | 估計實際，美國，含加密貨幣（EPRI） | [^1][^2] |
| 2024 | 184 TWh | 同上，EPRI 文中另給的單一估計值 | [^3] |
| 2024 | 約 180 TWh | 實際，美國，加密貨幣與資料中心分列（IEA） | [^4] |
| 2030 | 383／596／793 TWh | EPRI Low／Medium／High 預測，含加密貨幣 | [^5] |
| 2030 | 較 2024 年增加約 240 TWh | IEA Base Case 預測增量 | [^6] |

### 占美國總用電比重
| 年份 | 數值 | 口徑 | 出處 |
|---|---|---|---|
| 2024 | 4% 以上 | 實際，IEA | [^4] |
| 目前 | 4–5% | EPRI | [^7] |
| 2030 | 9–17% | EPRI 情境預測 | [^7] |

## 口徑說明
- EPRI 含小型與大型資料中心及加密貨幣挖礦[^2]；IEA 把加密貨幣挖礦與資料中心分列[^8]。兩者同一年的數字接近，惟口徑不同，最新值用 EPRI 並標「含加密貨幣」。
- EPRI 的情境預測依公開宣布的專案 pipeline 推估，公開宣布的 MW 只能當 pipeline 指標[^9]；三情境隱含資料中心用電六年間年增 14–27%[^10]。
- 容量與尖峰負載另計。2030 年 nominal IT capacity 為 56／96／132 GW[^11]，peak load 為 45／71／94 GW[^12]，兩種 GW 不能互換。
- 州別集中：Virginia 是目前唯一資料中心占比超過 20% 的州[^13]；同份報告另一頁寫該州占比超過 25%[^14]，依 ingest 時的決定採較保守的 20%。
- 全球口徑見 [[metrics/global-dc-electricity]]；全球與美國展望方向不同，見 [[disputes/2030-demand-outlook]]。

## 出處
[^1]: epri-powering-intelligence-2026|p15|"We estimate that total electricity use from data centers in the U.S. in 2024 was in the range of 177 to 192 TWh, or approximately twice the level of annual electricity use in 2021."
[^2]: epri-powering-intelligence-2026|p4|"Estimates include small- and large-scale data centers as well as cryptocurrency mining."
[^3]: epri-powering-intelligence-2026|p23|"Data center load in 2024 is estimated to be 184 TWh nationally"
[^4]: iea-energy-ai-2025|p57|"Data centres accounted for around 180 TWh of electricity consumption in 2024 in the United  States, nearly 45% of the global total and more than 4% of US electricity consumption from all sources"
[^5]: epri-powering-intelligence-2026|p17|"Projected U.S. total data center energy use, shown in Figure 5, ranges from 383 TWh (Low) to 596 TWh (Medium) to 793 TWh (High) per year by 2030, an increase of between 2x and 4x from 2024."
[^6]: iea-energy-ai-2025|p64|"accounting for nearly 80% of global growth to 2030. Consumption increases by around 240 TWh (up 130%) in the United  States, compared to the 2024 level"
[^7]: epri-powering-intelligence-2026|p3|"EPRI projects data centers to consume 9% to 17% of U.S. electricity by 2030, up from 4% to 5% today."
[^8]: iea-energy-ai-2025|p71|"Global electricity demand from data centres, data transmission networks, devices and cryptocurrency mining, 2015-2023"
[^9]: epri-powering-intelligence-2026|p6|"announced nominal MW for data center projects should be treated as a pipeline indicator rather than a near-term peak forecast"
[^10]: epri-powering-intelligence-2026|p23|"The updated DC projections in this analysis imply an annual growth rate in DC electricity use of 14─27% over six years."
[^11]: epri-powering-intelligence-2026|p12|"Under the three future scenarios, total U.S. nominal IT capacity in 2030 reaches 56 GW (Low), 96 GW (Medium), and 132 GW (High) ."
[^12]: epri-powering-intelligence-2026|p6|"The aggregate peak load for operating U.S. data centers is estimated to be 21─22 GW in 2024, with projected growth by 2030 to between 45 GW (Low), 71 GW (Medium), and 94 GW (High), lower than the corresponding nominal IT capacity estimates."
[^13]: epri-powering-intelligence-2026|p3|"Today, Virginia is the only state where data centers consume over 20% of electricity"
[^14]: epri-powering-intelligence-2026|p21|"with the highest concentration in Virginia, where the DC share exceeds 25%"
