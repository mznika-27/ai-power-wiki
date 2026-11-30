---
type: topic
title: 電網瓶頸
updated: 2026-11-30
---
# 電網瓶頸


> 缺電主要卡在時間：資料中心蓋得快，輸電線、變壓器、電廠蓋得慢，新電源併網排隊愈拉愈長，新案又集中在已經很擠的電網區域。

## 重點
- 卡在併網時點。資料中心和發電專案都要排隊併網，流程冗長[^1]。IEA 估計電網風險不解決，約 20% 規劃中的資料中心專案可能延遲[^2]；新版簡報的瓶頸清單亦列入 gas turbine、變壓器、併網與新輸電線[^8]。
- 新電源接上電網愈來愈慢。美國 2025 年商轉的發電與儲能專案，從申請併網到 COD 中位數 61 個月，2008 年只要 22 個月[^9]。此為電源端排隊，資料中心等大型負載另有排隊[^10]。
- 排隊量大，但多半蓋不成。排隊中的發電與儲能容量已大於美國現有電廠總裝機[^11]。2000–2020 年申請的容量只有 13% 商轉[^12]，2024 年排隊容量在 2025 年商轉的比例僅 2%[^13]。
- 供給端設備交期長。先進經濟體新建輸電線要四到八年，變壓器、電纜交期三年內倍增[^3]。燃氣電廠的渦輪機交期也拉長到好幾年，部分機組可能 2030 年以後才併網[^4]；負載成長加上資料中心需求，帶動 gas turbine 訂單暴增[^14]。
- 新案往既有聚落擠。美國開發中的資料中心有 50% 位於既有大型聚落[^5]，Virginia 資料中心用電占比已超過 20%[^15]，局部電網壓力高於全國平均，詳 [[topics/dc-electricity-demand]]。
- 彈性調度與自備發電能緩解，但用得少。選址在電網寬裕的地方、彈性調度 server 和自備發電、儲能都有幫助，目前採用有限[^6]。AI 資料中心的資本密集度是鋁冶煉廠的 10 倍[^7]，降載的代價很高；美國資料中心 onsite 天然氣發電 pipeline 合計 47 GW[^16]，IEA 認為仍有疑問[^14]。

## 機制說明
- 負載建置快於電網。新資料中心規模 100–1,000 MW，相當於 80,000–800,000 戶住宅的負載；電網要好多年才建得好，資料中心幾年內就能蓋好接上[^17]。
- 簽約之後仍會延遲。簽 IA 到 COD 的中位數 2025 年為 31 個月[^18]，拖長主要來自併網程序以外的因素，例如採購／offtake、許可、輸電線完工[^19]。
- 天然氣在排隊中變多。天然氣排隊容量 253 GW、年增 86%，solar、storage、wind 皆減少[^20]；MISO、SPP、PJM 新推出的 fast track 以天然氣為主，號稱最快三個月就能從申請走到 IA[^21][^22]。
- 天然氣新增機組加速。現行政策下 2025–2030 年天然氣機組每年新增 6.6–13.7 GW，高於過去五年平均 5.7 GW[^23]。
- 大型負載本身也影響電網穩定。運算任務同步啟停會造成秒級、次秒級的大幅負載跳動，影響電網運轉可靠度[^24]。

## 相關數字
- 併網排隊容量、申請到商轉時間、完成率：[[metrics/interconnection-queue]]
- 美國資料中心用電與州別集中度：[[metrics/us-dc-electricity]]

## 相關主題
- 能節省電網容量的供電與散熱：[[topics/hvdc-800v]]、[[topics/liquid-cooling]]

## 研究判斷
- 我們認為短期缺電主因為資料中心與電網、電廠的建置時間落差，高效率電源、液冷等能節省電網容量的設備需求可望受惠。
- 變壓器、開關設備交期拉長，電力設備端訂單能見度可望長於 AI server；自備發電與儲能等方案導入時點亦可能提前。
- 我們認為電源端併網排隊拉長，將使資料中心更傾向選擇可較快併網的天然氣與自備電源，資料中心內部的電力品質與儲能設備需求亦將提高，以平滑運算負載跳動。

## 出處
[^1]: iea-energy-ai-2025|p15|"Grid connection queues for both supply and consumption projects, including data centres, are long and complex."
[^2]: iea-energy-ai-2025|p15|"we estimate that unless these risks are addressed, around 20% of planned data centre projects could be at risk of delays."
[^3]: iea-energy-ai-2025|p15|"Building new transmission lines can take four to eight years in advanced economies and wait times for critical grid components such as transformers and cables have doubled in the p ast three years ."
[^4]: iea-energy-ai-2025|p15|"Turbine deliveries for new gas -fired power plants now face lead times of several years , potentially delaying their commissioning beyond 2030."
[^5]: iea-energy-ai-2025|p15|"We find that 50% of data centres under development in the United States are in pre-existing large clusters, potentially raising risks of local bottlenecks."
[^6]: iea-energy-ai-2025|p15|"Key options to mitigate these risks include locating new data centres in areas of high power and grid availability, and operating either data centre servers or their onsite power generation and storage assets more flexibly. These strategies are still underexplored."
[^7]: iea-energy-ai-2025|p15|"An AI- focused data centre is 10 times more capital -intensive than an aluminium smelter"
[^8]: iea-key-questions-2026|p5|"Gas turbines Transformers Grid connection New transmission lines Memory Advanced packaging"
[^9]: lbnl-queued-up-2026|p4|"The median project built in 2025 took 61 months from the interconnection request to commercial operations 1, compared to 36 months in 2015 and 22 months in 2008"
[^10]: lbnl-queued-up-2026|p2|"there are separate queues for large loads and those are not included in this report."
[^11]: lbnl-queued-up-2026|p18|"Active capacity in queues (2,061 GW) is significantly larger than total installed capacity of U.S. power plant fleet (1,374 GW)"
[^12]: lbnl-queued-up-2026|p4|"About 19% of projects (13% of capacity) requesting interconnection from 2000-2020 reached commercial operations by the end of 2025"
[^13]: lbnl-queued-up-2026|p12|"Of the 2,290 GW of active capacity in the 2024 interconnection queue, only 53 GW reached operational status in 2025, yielding an annual throughput rate of just 2%."
[^14]: iea-key-questions-2026|p11|"A generalised trend of load growth and electrification, combined with data centre demand in some regions, has led to a surge in turbine orders; there is growing interest in onsite projects, but questions remain."
[^15]: epri-powering-intelligence-2026|p3|"Today, Virginia is the only state where data centers consume over 20% of electricity"
[^16]: iea-key-questions-2026|p11|"Pipeline of onsite natural gas power projects for data centres in the United States Total = 47 GW"
[^17]: epri-powering-intelligence-2026|p26|"A typical new data center of 100 to 1,000 megawatts represents a load equal to that of a new neighborhood of 80,000 to 800,000 average homes. While neighborhoods and the grid require many years to plan and build, data centers can be developed and connected in a few years."
[^18]: lbnl-queued-up-2026|p48|"The median was 31 months in 2025"
[^19]: lbnl-queued-up-2026|p48|"Long timelines from IA to COD are largely due to factors outside of the interconnection process, such as procurement / offtake, permitting, and transmission completion"
[^20]: lbnl-queued-up-2026|p16|"Active gas (253 GW) capacity in queues increased by 86% year-over-year, whereas solar (773 GW, -19%), storage (749 GW, -16%), and wind (220 GW, -19%) all decreased in 2025"
[^21]: lbnl-queued-up-2026|p32|"Gas dominates new resource-adequacy focused fast track interconnection processes in MISO, SPP, and PJM"
[^22]: lbnl-queued-up-2026|p32|"These processes promise timelines as short as three months from request to IA"
[^23]: epri-powering-intelligence-2026|p7|"Projected annual natural gas capacity builds from 2025 to 2030 range from 6.6 to 13.7 GW per year with reference policies, higher than the average of 5.7 GW per year over the past five years."
[^24]: epri-powering-intelligence-2026|p15|"abrupt and large changes in load at second and sub-second timescales (that result from coordinated computing tasks stopping and starting) can have significant implications for operational reliability of the grid"
