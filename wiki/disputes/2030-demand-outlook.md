---
type: dispute
title: 2030 年資料中心用電展望：IEA 全球維持 vs EPRI 美國上修
updated: 2026-11-30
---
# 2030 年資料中心用電展望：IEA 全球維持 vs EPRI 美國上修

> IEA 新版簡報維持全球原軌跡，EPRI 新版把美國情境上修約六成；兩家範圍、方法、比較基準都不同，數字分開放、並列講。

## 各家說法
- IEA 新版簡報（全球）：central outlook 至 2030 年大致維持 2025 年報告的軌跡，理由是能源與科技供應鏈瓶頸壓住近期展望[^1]。
- IEA《Energy and AI》（全球）：Base Case 下 2030 年資料中心用電約 945 TWh[^2]。
- IEA《Energy and AI》（美國）：2030 年較 2024 年增加約 240 TWh[^3]。
- EPRI 新版（美國）：2030 年 Low／Medium／High 為 383／596／793 TWh，比 EPRI 2024 年版高約 60%[^4]。
- ERCOT 單一區域：2025–2030 年資料中心加加密貨幣負載成長近 30 GW，高於 EPRI 的情境[^5]。

## 口徑差在哪
- 地理範圍不同。IEA 的「維持」講全球，EPRI 的「上修」講美國；美國只是全球的一部分，兩者方向不一致不代表互相矛盾。
- 比較基準不同。EPRI 的上修是相對自己 2024 年發布的情境[^4]，IEA 的維持是相對自己 2025 年報告[^1]，兩家各自跟舊版比。
- 方法不同。IEA 的 central outlook 明講受供應鏈瓶頸壓抑[^1]；EPRI 依公開宣布的專案 pipeline 與各階段完成率推估，公開宣布的 MW 只能當 pipeline 指標[^6]。
- 加密貨幣口徑不同。EPRI 含加密貨幣挖礦[^7]，IEA 把加密貨幣挖礦與資料中心分列[^8]。
- IEA 新版文字沒有給 2030 年的新 TWh 數字，945 TWh 仍是 2025 年報告的值[^1][^2]，不能當成新版的預測。
- 單位不同。ERCOT 的近 30 GW 是負載成長[^5]，EPRI、IEA 的展望以年用電 TWh 為主，不能直接比高低。

## 我的決定（2026-11-27）
- 數字分放：全球放 [[metrics/global-dc-electricity]]，美國放 [[metrics/us-dc-electricity]]，不合併成單一數字。
- 簡報兩邊都講，每個數字標口徑：全球或美國、哪個情境、含不含加密貨幣、相對哪一版。

## 研究判斷
- 我們認為兩家方向差異主要來自口徑，惟亦反映供應鏈瓶頸對實際落地的壓抑；美國專案 pipeline 能兌現多少，取決於電網與電力設備交期，詳 [[topics/grid-bottleneck]]。

## 出處
[^1]: iea-key-questions-2026|p5|"our central data centre demand outlook to 2030 remains close to the trajectory set out in our 2025 report, as bottlenecks in energy and technology supply chains constrain the near-term outlook."
[^2]: iea-energy-ai-2025|p14|"Data centre electricity consumption is set to more than double to around 945 TWh by 2030."
[^3]: iea-energy-ai-2025|p64|"accounting for nearly 80% of global growth to 2030. Consumption increases by around 240 TWh (up 130%) in the United  States, compared to the 2024 level"
[^4]: epri-powering-intelligence-2026|p17|"Projected U.S. total data center energy use, shown in Figure 5, ranges from 383 TWh (Low) to 596 TWh (Medium) to 793 TWh (High) per year by 2030, an increase of between 2x and 4x from 2024. This range is approximately 60% higher than the scenarios EPRI published in 2024."
[^5]: epri-powering-intelligence-2026|p20|"Even after the adjustment, forecasted load growth in these two categories between 2025 and 2030 accounts for nearly 30 GW of data center load growth, much higher than the scenarios modeled here."
[^6]: epri-powering-intelligence-2026|p6|"announced nominal MW for data center projects should be treated as a pipeline indicator rather than a near-term peak forecast"
[^7]: epri-powering-intelligence-2026|p4|"Estimates include small- and large-scale data centers as well as cryptocurrency mining."
[^8]: iea-energy-ai-2025|p71|"Global electricity demand from data centres, data transmission networks, devices and cryptocurrency mining, 2015-2023"
