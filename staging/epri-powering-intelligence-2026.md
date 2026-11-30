# epri-powering-intelligence-2026
## 基本資訊
- 發布單位：Electric Power Research Institute（EPRI），白皮書 "Powering Intelligence 2026: Updated Scenarios of U.S. Data Center Electricity Use and Power Strategies"。
- 發布時間：2026 年 2 月（各頁頁首 "February 2026"）。
- 口徑：美國、州別；2024 年為估計實際值，2030 年為 Low／Medium／High 三情境預測（依商業專案開發資料：興建中、Announced (Advanced)、Announced (Early) 的完成率假設）。2035 年以後為外推。含加密貨幣挖礦。同時給三種量：nominal IT capacity（GW）、peak load（GW）、年用電（TWh）。

## 證據
- E1｜AI workload 目前約占資料中心用電 15–25%，占比上升中，非 AI 需求也持續成長（此數字引用 IEA 2025 與 JLL 2026）｜p4｜"AI workloads are estimated to consume only 15─25% of data center electricity today (IEA (2025), JLL (2026)), that share is rising even as non-AI data center demands continue to grow steadily."
- E2｜美國資料中心 2024 年用電 177–192 TWh，約為 2021 年的兩倍；同期 nominal capacity 成長約 3–4 倍｜p15｜"We estimate that total electricity use from data centers in the U.S. in 2024 was in the range of 177 to 192 TWh, or approximately twice the level of annual electricity use in 2021. Over the same period, nominal data center capacity is estimated to have increased by a factor of roughly 3─4."
- E3｜2030 年美國資料中心年用電 383／596／793 TWh（Low／Medium／High），為 2024 年的 2–4 倍，比 EPRI 2024 年版高約 60%｜p17｜"Projected U.S. total data center energy use, shown in Figure 5, ranges from 383 TWh (Low) to 596 TWh (Medium) to 793 TWh (High) per year by 2030, an increase of between 2x and 4x from 2024. This range is approximate- ly 60% higher than the scenarios EPRI published in 2024."
- E4｜資料中心占美國用電從目前 4–5% 升到 2030 年 9–17%｜p3｜"EPRI projects data centers to consume 9% to 17% of U.S. electricity by 2030, up from 4% to 5% today."
- E5｜三情境隱含資料中心用電六年間年增 14–27%｜p23｜"The updated DC projections in this analysis imply an annual growth rate in DC electric - ity use of 14─27% over six years."
- E6｜美國總用電 2025–2030 年年增 2–3.6%，2019–2024 年五年平均只有 0.8%｜p21｜"In the updated scenarios presented here, total U.S. electric - ity demand grows at an annual rate of 2% to 3.6% between 2025 and 2030, compared to a five-year average of 0.8% between 2019 and 2024."
- E7｜2024 年美國 nominal IT capacity 35–44 GW，是 2021 年約 11 GW 的三倍以上｜p12｜"estimate total nominal data center capacity in the U.S. in 2024 to be 35─44 GW.13 This range reflects an increase of more than a factor of three relative to estimated nominal capacity of around 11 GW in 2021."
- E8｜2030 年美國 nominal IT capacity 56／96／132 GW（Low／Medium／High）｜p12｜"Under the three future scenarios, total U.S. nominal IT capacity in 2030 reaches  56 GW (Low), 96 GW (Medium), and 132 GW (High) ."
- E9｜美國資料中心合計 peak load 2024 年 21–22 GW，2030 年 45／71／94 GW，低於 nominal capacity｜p6｜"The aggregate peak load for operating U.S. data centers is estimated to be 21─22 GW in 2024, with projected growth by 2030 to between 45 GW (Low), 71 GW (Medium), and 94 GW (High), lower than the corresponding nominal IT capacity estimates."
- E10｜宣布的 nominal MW 只能當 pipeline 指標，不能直接當近期 peak 預測｜p6｜"announced nominal MW for data center projects should be treated as a pipeline indicator rather than a near-term peak forecast"
- E11｜2024 年美國資料中心平均 PUE 1.32（容量加權）；舊世代 enterprise 機房 PUE 1.5 以上｜p14｜"We estimate that the average PUE across data centers in the U.S. was 1.32 in 2024, based on a capacity-weighted average of facility-level data. While earlier generations of smaller enterprise data centers had a PUE of 1.5 or higher, shifts toward better heat management, higher chip operat - ing temperatures, increasing facility scale, and a recent shift towards liquid cooling have driven, and are expected to continue to drive, reductions in the fleet-average PUE over time."
- E12｜新廠上線第一年只啟用 20% nominal capacity，之後每年再加 20%（模型的 ramp 假設）｜p14｜"we assume that when a facility comes online, only 20% of its full nominal capacity is active in the first year, ramping up by 20% each year until the facility is fully deployed."
- E13｜實測 peak utilization 相對 nameplate 約 62–80%，實際 peak 低於 nameplate｜p15｜"Peak utilization is typically in the range of 62% to 80%, implying realized peak demand is lower than maximum/nameplate capacity."
- E14｜運算任務同步啟停造成秒級、次秒級的大幅負載跳動，影響電網運轉可靠度｜p15｜"abrupt and large changes in load at second and sub-second times - cales (that result from coordinated computing tasks stopping and starting) can have significant implications for operational reliability of the grid"
- E15｜Virginia 是目前唯一資料中心用電占比超過 20% 的州，2030 年可能升到 39–57%｜p3｜"Today, Virginia is the only state where data centers consume over 20% of electricity; this share could increase to 39% to 57% by 2030."
- E16｜Medium 情境下 2030 年另有七州資料中心占比超過 20%｜p22｜"By 2030, seven additional states—Oregon, Iowa, Nebraska, Nevada, Wyo - ming, Arizona, and Indiana—could see data centers exceed - ing a 20% share (Medium scenario)."
- E17｜現行政策下 2025–2030 年天然氣機組每年新增 6.6–13.7 GW，高於過去五年平均 5.7 GW｜p7｜"Projected annual natural gas capacity builds from 2025 to 2030 range from 6.6 to 13.7 GW per year with reference policies, higher than the average of 5.7 GW per year over the past five years."
- E18｜100–1,000 MW 的資料中心等於 80,000 到 800,000 戶住宅的負載；電網要好多年才建得好，資料中心幾年內就能蓋好接上｜p26｜"A typical new data center of 100 to 1,000 megawatts represents a load equal to that of a new neighborhood of 80,000 to 800,000 average homes. While neighborhoods and the grid require many years to plan and build, data centers can be developed and connected in a few years."
- E19｜從設備製造到許可、選址的供應鏈瓶頸，可能限制發電與輸電容量的新增｜p7｜"supply chain bottlenecks from equipment manufacturing to permitting and siting processes could constrain additions of both generation and transmission capacity."
- E20｜ERCOT 預測 2025–2030 年資料中心加加密貨幣負載成長近 30 GW，遠高於 EPRI 情境｜p20｜"Even after the adjustment, forecasted load growth in these two cat - egories between 2025 and 2030 accounts for nearly 30 GW of data center load growth, much higher than the scenarios modeled here."

## 口徑注意
- 含加密貨幣挖礦：p4 "Estimates include small- and large-scale data centers as well as cryptocurrency mining."；p6 註 4 明講 LBNL（2024）不含："The LBNL study’s projections also exclude cryptocurrency load, which is included in EPRI’s estimates."
- 三種「GW」意義不同（p18）：nominal IT capacity 只算 IT 負載、不含冷卻；nameplate = nominal × PUE，對應向電力公司申請的容量；peak load 再扣 ramp 與利用率。E8 的 132 GW 與 E9 的 94 GW 不能互換，跟 LBNL 的併網排隊 GW（發電端）更不能比。
- 預測方法是 bottom-up 專案 pipeline（依州別公開宣布專案），LBNL 2024 是用晶片與 IT 設備出貨推估（p19）；EPRI 自承依賴公開宣布，各州揭露時點不一（p5 註 3）。
- E12 的 20%／年 ramp、E13 的利用率是 EPRI 用少數匿名設施資料校準的模型假設，非全美實測。
- peak load 是各州 peak 相加（non-coincident），且是彈性調度（demand response）之前的值（p18、註 17）。
- E1 的 AI 占比 15–25% 是引用 IEA (2025)、JLL (2026)，非 EPRI 自估。
- FERC／ISO 預測可能重複計算同一專案的多次併網申請（p19："there is the pos - sibility of double-counting data center projects that may have submitted multiple interconnection requests."）。

## 可能的矛盾
- 美國 2024 年用電：EPRI 177–192 TWh（含加密貨幣，E2），p23 另用單值 184 TWh；iea-energy-ai-2025 p57 為 around 180 TWh（"Data centres accounted for around 180 TWh of electricity consumption in 2024 in the United  States"）。數字接近，惟 EPRI 明確含 crypto，IEA 口徑需再確認。
- 美國 2030 年：EPRI 383–793 TWh（E3）；iea-energy-ai-2025 p64 只給增量「increases by around 240 TWh (up 130%) in the United  States, compared to the 2024 level」。兩者情境設計不同（EPRI 專案 pipeline 三情境 vs IEA Base Case），不能直接比高低，進爭議頁時要並列。
- 占美國用電比重：EPRI 說目前 4–5%（E4）；iea-energy-ai-2025 p57 寫「more than 4% of US electricity consumption」。區間相容。
- Virginia 占比本份前後寫法不一：p3／p22 寫「over 20%」（E15），p21 寫「where the DC share exceeds 25% 」，p22 又寫「from around 25%」。不衝突但引用時要統一用哪一句。
- PUE：EPRI 美國 2024 年 1.32（E11）；iea-energy-ai-2025 p62 全球加權平均「decreasing from 1.4 1 to 1.29」（2024→2030）。一個是美國、一個是全球，不要放在同一數字頁當同口徑。
- 2030 年峰值：EPRI 全美 peak 增量與 ERCOT 單一區就近 30 GW（E20）差距大；EPRI 自己的解釋是 ERCOT 假設的完成率較高、且有未公開的申請。FERC 預測與 EPRI High 情境較接近（p6）。
