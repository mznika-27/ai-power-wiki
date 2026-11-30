---
type: metric
title: 美國併網排隊（發電與儲能）
updated: 2026-11-30
key_value: 2,061 GW
---
# 美國併網排隊（發電與儲能）

## 最新值
- 排隊容量 2,061 GW：截至 2025 年底排隊等併網的發電與儲能 nameplate 容量，美國，較前一年減少 10%[^1]
- 申請到商轉中位數 61 個月：2025 年商轉的專案[^2]
- 完成率 13%：2000–2020 年申請的容量到 2025 年底商轉的比例；依件數為 19%[^3]

## 時間序

### 排隊容量
| 年份 | 數值 | 口徑 | 出處 |
|---|---|---|---|
| 2024 | 2,290 GW | 年底排隊中容量 | [^4] |
| 2025 | 2,061 GW | 年底排隊中容量，較前一年減少 10% | [^1] |
| 2025 | 1,312 GW 發電＋749 GW 儲能 | 排隊容量拆分 | [^5] |
| 2025 | 天然氣 253 GW，年增 86% | 排隊容量中的天然氣 | [^6] |

### 申請到商轉時間（中位數）
| 年份 | 數值 | 口徑 | 出處 |
|---|---|---|---|
| 2008 | 22 個月 | 當年商轉專案，申請到 COD | [^2] |
| 2015 | 36 個月 | 當年商轉專案，申請到 COD | [^2] |
| 2025 | 61 個月 | 當年商轉專案，申請到 COD | [^2] |
| 2008 | 21 個月 | 當年商轉專案，簽 IA 到 COD | [^15] |
| 2025 | 31 個月 | 當年商轉專案，簽 IA 到 COD | [^16] |

### 完成率
| 年份 | 數值 | 口徑 | 出處 |
|---|---|---|---|
| 2000–2020 | 13%（容量）／19%（件數） | 該期間申請、到 2025 年底商轉的比例 | [^3] |
| 2000–2022 | 41% | 已簽 IA 的容量到 2025 年底撤案的比例 | [^8] |
| 2025 | 2% | 2024 年排隊容量中當年商轉的比例（throughput） | [^4] |

## 口徑說明
- 只含要接上輸電網的發電與儲能，資料中心等大型負載另有排隊、不在此指標內[^9]。不能拿來跟資料中心的 nominal capacity 或 peak load 相減。
- 排隊容量是 nameplate，大部分不會蓋成[^10]，solar、storage 對尖峰的貢獻也不能跟天然氣等量齊觀。
- 申請到簽 IA 的中位數近四年，為 45 個月[^11]；簽 IA 之後的延遲主要來自併網程序以外的因素，例如採購／offtake、許可、輸電線完工[^7]。
- 已簽或草簽 IA 的容量，報告中段寫 536 GW[^12]，結論頁寫 549 GW[^13]，依 ingest 時的決定採較保守的 536 GW。
- 時間類指標樣本有缺口，商轉專案只有 73% 有有效的商轉日期[^14]。
- 來源見 [[sources/lbnl-queued-up-2026]]；電網瓶頸的整體說明見 [[topics/grid-bottleneck]]。

## 出處
[^1]: lbnl-queued-up-2026|p14|"Total (cumulative) active capacity in queues decreased 10% in 2025 to 2,061 GW"
[^2]: lbnl-queued-up-2026|p4|"The median project built in 2025 took 61 months from the interconnection request to commercial operations 1, compared to 36 months in 2015 and 22 months in 2008"
[^3]: lbnl-queued-up-2026|p4|"About 19% of projects (13% of capacity) requesting interconnection from 2000-2020 reached commercial operations by the end of 2025"
[^4]: lbnl-queued-up-2026|p12|"Of the 2,290 GW of active capacity in the 2024 interconnection queue, only 53 GW reached operational status in 2025, yielding an annual throughput rate of just 2%."
[^5]: lbnl-queued-up-2026|p55|"As of the end of 2025, there were >8,200 proposed plants actively seeking grid interconnection across the U.S., representing 1,312 GW of generation and approximately 749 GW of storage."
[^6]: lbnl-queued-up-2026|p16|"Active gas (253 GW) capacity in queues increased by 86% year-over-year, whereas solar (773 GW, -19%), storage (749 GW, -16%), and wind (220 GW, -19%) all decreased in 2025"
[^7]: lbnl-queued-up-2026|p48|"Long timelines from IA to COD are largely due to factors outside of the interconnection process, such as procurement / offtake, permitting, and transmission completion"
[^8]: lbnl-queued-up-2026|p38|"41% of capacity that signed IAs 2000-2022 had withdrawn by the end of 2025"
[^9]: lbnl-queued-up-2026|p2|"there are separate queues for large loads and those are not included in this report."
[^10]: lbnl-queued-up-2026|p18|"It is highly unlikely that all of this capacity will be built"
[^11]: lbnl-queued-up-2026|p43|"Duration from interconnection request to interconnection agreement sustaining high values over the past several years, with median time of nearly four years (45 months)"
[^12]: lbnl-queued-up-2026|p25|"26% (536 GW) has a draft or executed interconnection agreement (IA)"
[^13]: lbnl-queued-up-2026|p55|"549 GW of capacity already has a draft or executed interconnection agreement (IA) but has not yet reached commercial operations"
[^14]: lbnl-queued-up-2026|p4|"Valid in-service date was only available for 73% of all operational projects."
[^15]: lbnl-queued-up-2026|p48|"The median was 21 months in 2008"
[^16]: lbnl-queued-up-2026|p48|"The median was 31 months in 2025"
