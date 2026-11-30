---
type: source
title: LBNL《Queued Up: 2026 Edition》
updated: 2026-11-30
url: https://eta-publications.lbl.gov/sites/default/files/2026-06/queued_up_2026_edition.pdf
published: 2026-06
ingested: 2026-11-30
---
# LBNL《Queued Up: 2026 Edition》

勞倫斯柏克萊國家實驗室整理的美國發電與儲能併網排隊統計，資料截至 2025 年底[^1]。只算要接上輸電網的電源與儲能，大型負載（資料中心）的排隊不在範圍內[^2]。

## 這份在講什麼
- 排隊量遠大於現有電廠。排隊中容量 2,061 GW，大於美國現有電廠總裝機 1,374 GW[^3]。
- 新電源接上電網愈來愈慢。2025 年商轉專案從申請到 COD 的中位數 61 個月，2015 年為 36 個月、2008 年為 22 個月[^4]。
- 排隊消化速度極低。2024 年排隊中的 2,290 GW 只有 53 GW 在 2025 年商轉，年 throughput 僅 2%[^5]。
- 多數申請最後撤案。2000–2020 年申請的專案約 19% 商轉，以容量計只有 13%[^6]。
- 排隊組成轉向天然氣。天然氣排隊容量 253 GW、年增 86%，solar、storage、wind 皆減少[^7]。

## 可信度與口徑
- 美國口徑，只含要接上輸電網的發電與儲能，大型負載另有排隊、不在本報告內[^2]。
- 排隊容量是 nameplate，大部分不會蓋成[^8]。
- 時間類指標樣本有缺口，商轉專案只有 73% 有有效的商轉日期[^9]。

## 使用注意
- 排隊 GW 屬供給端，不能跟資料中心的 nominal capacity 或 peak load 相減算缺口。
- 完成率有依件數、依容量兩種算法，引用時寫明。
- 已簽或草簽 IA 的容量前後頁數字不同，依決定採較小的數字，另一個列在 [[metrics/interconnection-queue]] 口徑說明。
- 天然氣 IA 到 COD 變快的結論樣本很小。
- 資料多早於 FERC Order 改革實施，改革效果尚未反映。

## 對研究的用處
- 電網瓶頸的量化證據：新電源要排多久、多少蓋得成；用來說明資料中心等電的上游原因。

## 被哪些頁引用
- [[metrics/interconnection-queue]]
- [[topics/grid-bottleneck]]

## 出處
[^1]: lbnl-queued-up-2026|p2|"The 2026 edition of Queued Up summarizes interconnection queue data through the end of 2025."
[^2]: lbnl-queued-up-2026|p2|"there are separate queues for large loads and those are not included in this report."
[^3]: lbnl-queued-up-2026|p18|"Active capacity in queues (2,061 GW) is significantly larger than total installed capacity of U.S. power plant fleet (1,374 GW); greater than peak load and installed capacity in most regions"
[^4]: lbnl-queued-up-2026|p4|"The median project built in 2025 took 61 months from the interconnection request to commercial operations 1, compared to 36 months in 2015 and 22 months in 2008"
[^5]: lbnl-queued-up-2026|p12|"Of the 2,290 GW of active capacity in the 2024 interconnection queue, only 53 GW reached operational status in 2025, yielding an annual throughput rate of just 2%."
[^6]: lbnl-queued-up-2026|p4|"About 19% of projects (13% of capacity) requesting interconnection from 2000-2020 reached commercial operations by the end of 2025"
[^7]: lbnl-queued-up-2026|p16|"Active gas (253 GW) capacity in queues increased by 86% year-over-year, whereas solar (773 GW, -19%), storage (749 GW, -16%), and wind (220 GW, -19%) all decreased in 2025"
[^8]: lbnl-queued-up-2026|p18|"It is highly unlikely that all of this capacity will be built"
[^9]: lbnl-queued-up-2026|p4|"Valid in-service date was only available for 73% of all operational projects."
