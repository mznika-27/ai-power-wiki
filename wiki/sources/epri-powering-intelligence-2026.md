---
type: source
title: EPRI《Powering Intelligence 2026》
updated: 2026-11-30
url: https://esca.epri.com/products/3002034696/
published: 2026-02
ingested: 2026-11-30
---
# EPRI《Powering Intelligence 2026》

美國電力研究院的資料中心用電情境更新，美國與州別口徑，以公開宣布的專案 pipeline 由下而上推估，含加密貨幣挖礦[^1]。

## 這份在講什麼
- 美國用電已翻倍。2024 年美國資料中心用電估計 177–192 TWh，約為 2021 年的兩倍[^2]。
- 2030 年情境大幅上修。Low／Medium／High 三情境為 383／596／793 TWh，比 EPRI 2024 年版高約 60%[^3]；占美國用電從目前 4–5% 升到 9–17%[^4]。
- 容量與尖峰負載分開估。2030 年 nominal IT capacity 為 56／96／132 GW[^5]，peak load 為 45／71／94 GW，低於 nominal capacity[^6]。
- 負載集中在少數州。Virginia 是目前唯一資料中心占比超過 20% 的州，2030 年可能升到 39–57%[^7]。
- 電網建置跟不上負載。新資料中心規模 100–1,000 MW，相當於 80,000–800,000 戶住宅；電網要好多年才建得好，資料中心幾年內就能蓋好接上[^8]。

## 可信度與口徑
- 美國口徑，含小型與大型資料中心及加密貨幣挖礦[^1]。
- 公開宣布的 nominal MW 只能當 pipeline 指標，不能直接當近期尖峰預測[^9]。

## 使用注意
- 同份報告的 GW 有三種：nominal IT capacity（只算 IT 負載）、nameplate（乘上 PUE，對應向電力公司申請的容量）、peak load（再扣 ramp 與利用率），不能互換；跟併網排隊的發電端 GW 更不能比。
- peak load 是各州尖峰相加，且是需量反應之前的值。
- 新廠 ramp、利用率是用少數設施資料校準的模型假設，非全美實測。
- Virginia 占比前後寫法不一，依決定採較保守的寫法，另一個寫法列在 [[metrics/us-dc-electricity]] 口徑說明。
- AI workload 占資料中心用電的比例是引用其他機構，非本份自估。

## 對研究的用處
- 美國資料中心用電、容量、尖峰負載的最新情境值；州別集中度可用來說明局部電網壓力。

## 被哪些頁引用
- [[metrics/us-dc-electricity]]
- [[topics/dc-electricity-demand]]
- [[topics/grid-bottleneck]]
- [[disputes/2030-demand-outlook]]

## 出處
[^1]: epri-powering-intelligence-2026|p4|"Estimates include small- and large-scale data centers as well as cryptocurrency mining."
[^2]: epri-powering-intelligence-2026|p15|"We estimate that total electricity use from data centers in the U.S. in 2024 was in the range of 177 to 192 TWh, or approximately twice the level of annual electricity use in 2021."
[^3]: epri-powering-intelligence-2026|p17|"Projected U.S. total data center energy use, shown in Figure 5, ranges from 383 TWh (Low) to 596 TWh (Medium) to 793 TWh (High) per year by 2030, an increase of between 2x and 4x from 2024. This range is approximately 60% higher than the scenarios EPRI published in 2024."
[^4]: epri-powering-intelligence-2026|p3|"EPRI projects data centers to consume 9% to 17% of U.S. electricity by 2030, up from 4% to 5% today."
[^5]: epri-powering-intelligence-2026|p12|"Under the three future scenarios, total U.S. nominal IT capacity in 2030 reaches 56 GW (Low), 96 GW (Medium), and 132 GW (High) ."
[^6]: epri-powering-intelligence-2026|p6|"The aggregate peak load for operating U.S. data centers is estimated to be 21─22 GW in 2024, with projected growth by 2030 to between 45 GW (Low), 71 GW (Medium), and 94 GW (High), lower than the corresponding nominal IT capacity estimates."
[^7]: epri-powering-intelligence-2026|p3|"Today, Virginia is the only state where data centers consume over 20% of electricity; this share could increase to 39% to 57% by 2030."
[^8]: epri-powering-intelligence-2026|p26|"A typical new data center of 100 to 1,000 megawatts represents a load equal to that of a new neighborhood of 80,000 to 800,000 average homes. While neighborhoods and the grid require many years to plan and build, data centers can be developed and connected in a few years."
[^9]: epri-powering-intelligence-2026|p6|"announced nominal MW for data center projects should be treated as a pipeline indicator rather than a near-term peak forecast"
