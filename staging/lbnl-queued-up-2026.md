# lbnl-queued-up-2026
## 基本資訊
- 發布單位：Lawrence Berkeley National Laboratory（LBNL）與 Interconnection.fyi，"Queued Up: 2026 Edition — Characteristics of Power Plants Seeking Transmission Interconnection"，DOE 出資。
- 發布時間：2026 年 6 月；資料截至 2025 年底。
- 口徑：美國，7 個 ISO/RTO 加 50 個非 ISO 平衡區（約占美國已裝機 98%）；只算要接上輸電網的「發電與儲能」併網申請（供給端），不含大型負載（資料中心）的併網排隊，不含配電端與 behind-the-meter。容量為 nameplate GW，全部是實際統計（非預測）。

## 證據
- E1｜大型負載另有排隊，不在本報告範圍｜p2｜"there are separate queues for large loads and those are not included in this report."
- E2｜約 2,061 GW 在排隊等併網，其中發電 1,312 GW、儲能 749 GW｜p4｜"Roughly 2,061 gigawatts (GW) of capacity was actively seeking interconnection (1,312 GW of generation; 749 GW of storage)"
- E3｜排隊容量 2,061 GW 明顯大於美國現有電廠總裝機 1,374 GW｜p18｜"Active capacity in queues (2,061 GW) is significantly larger than total installed capacity of U.S. power plant fleet (1,374 GW); greater than peak load and installed capacity in most regions"
- E4｜2025 年新申請超過 600 GW、撤案超過 750 GW，排隊量淨減｜p12｜"Over 600 GW of new interconnection requests were submitted in 2025 while over 750 GW were withdrawn, resulting in a net reduction in active queue capacity"
- E5｜2024 年排隊中的 2,290 GW 只有 53 GW 在 2025 年商轉，年 throughput 僅 2%｜p12｜"Of the 2,290 GW of active capacity in the 2024 interconnection queue, only 53 GW reached operational status in 2025, yielding an annual throughput rate of just 2%."
- E6｜天然氣排隊容量 253 GW、年增 86%；solar、storage、wind 都減少｜p16｜"Active gas (253 GW) capacity in queues increased by 86% year-over-year, whereas solar (773 GW, -19%), storage (749 GW, -16%), and wind (220 GW, -19%) all decreased in 2025"
- E7｜MISO、SPP、PJM 新推出的 resource adequacy fast track 以天然氣為主｜p32｜"Gas dominates new resource-adequacy focused fast track interconnection processes in MISO, SPP, and PJM"
- E8｜fast track 號稱從申請到 IA 最快三個月｜p32｜"These processes promise timelines as short as three months from request to IA"
- E9｜fast track 容量：MISO ERAS 29 GW、SPP 15 GW、PJM RRI 8 GW｜p32｜"MISO has 29 GW of active ERAS capacity compared to 15 GW in SPP and 8 GW of RRI in PJM"
- E10｜2025 年商轉專案從申請到 COD 中位數 61 個月，2015 年 36 個月、2008 年 22 個月｜p4｜"The median project built in 2025 took 61 months from the interconnection request to commercial operations 1, compared to 36 months in 2015 and 22 months in 2008"
- E11｜申請到簽 IA 的中位數近四年（45 個月），近年維持高檔｜p43｜"Duration from interconnection request to interconnection agreement sustaining high values over the past several years, with median time of nearly four years (45 months)"
- E12｜簽 IA 之後到 COD 仍會大幅延遲，中位數逐年拉長｜p48｜"Projects can face substantial delays after securing an interconnection agreement (IA). The median duration from IA to commercial operations date (COD) has increased over time"
- E13｜IA 到 COD 的中位數 2025 年為 31 個月｜p48｜"The median was 31 months in 2025"
- E14｜IA 到 COD 拖長主要來自併網程序以外的因素：採購／offtake、許可、輸電線完工｜p48｜"Long timelines from IA to COD are largely due to factors outside of the interconnection process, such as procurement / offtake, permitting, and transmission completion"
- E15｜IA 到 COD 時間各電源都在拉長，只有天然氣縮短、現在最快（樣本限制見口徑注意）｜p50｜"IA to COD duration is increasing across resource types, except for gas plants, which have seen a decline over time and now have the fastest timeline across resource types"
- E16｜規模愈大愈久：100–200 MW 中位數 54 個月，200 MW 以上 59 個月｜p54｜"the median 100 - <200 MW project taking >4 years (54 months) and the median 200+ MW project taking nearly 5 years (59 months) from IR to COD"
- E17｜七成以上申請最後撤案；2000–2020 年申請容量只有 13% 在 2025 年底前商轉｜p35｜"The majority (>70%) of interconnection requests are withdrawn. Just 13% of capacity submitted into queues from 2000-2020 had come online as of the end of 2025"
- E18｜就算簽了 IA，2000–2022 年簽約容量仍有 41% 到 2025 年底撤案｜p38｜"41% of capacity that signed IAs 2000-2022 had withdrawn by the end of 2025"
- E19｜輸電容量不足推高併網升級成本，造成撤案並嚇退新申請｜p15｜"Limited available transmission capacity has resulted in high interconnection upgrade costs, which contributes to high withdrawals and may deter developers from submitting new requests"
- E20｜69%（1,417 GW）排隊容量申報 2029 年前上線；26%（536 GW）有草約或已簽 IA｜p25｜"69% (1,417 GW) of active capacity in queues has proposed online date before 2029; 26% (536 GW) has a draft or executed interconnection agreement (IA)"

## 口徑注意
- 本份是「供給端」排隊：電廠與儲能要接上輸電網；資料中心自己的負載併網排隊不在內（E1）。要講資料中心等電的時間，本份只能間接說明「新電源進不來」，不能說成資料中心排隊 GW。
- 2,061 GW 是 nameplate，包含大量 solar、storage；p18 註明不是 resource adequacy 評估，solar／wind 對尖峰的貢獻不能跟 gas 等量齊觀，也「It is highly unlikely that all of this capacity will be built」。
- 部分 hybrid storage 容量是 LBNL 用比例估算補上的（p13 註 1）；600 GW 新申請含約 50 GW 推估的 hybrid storage（p11 註 1）。
- 時間類指標樣本有缺口：COD 日期只有約 73% 的商轉專案有（p4 註 1），IA 日期整體只有 55% 填寫、PJM 只有 9%（p9）；2024–2025 年 IR→IA 樣本以 ERCOT 為大宗，而 ERCOT 處理較快（p43 註 1）。
- E15 天然氣變快的結論，2025 年樣本只有 9 座 gas，且至少 5 座是小型 uprate（p50 註 2）。
- 完成率有兩種算法：依件數 19%、依容量 13%（p4、p35），引用時要寫明。
- 資料多早於 FERC Order 2023 改革實施（p10 註 2），改革效果尚未反映。

## 可能的矛盾
- 有 IA 的容量本份前後不一：p25 寫 536 GW（E20），p55 結論頁寫 "549 GW of capacity already has a draft or executed interconnection agreement (IA) but has not yet reached commercial operations"。差異可能來自 p28 把 suspended 也算進去（"ERCOT has the most capacity with draft or executed IAs (119 GW active; 3 GW suspended)"），本份沒明說，引用時要標頁碼。
- 申請到 COD 的中位數：p4、p51 寫 2025 年 61 個月（E10），p55 結論頁寫 "5 years for those built in 2025"。屬四捨五入差異，數字頁用 61 個月。
- 跟 EPRI 2026 的比較陷阱：EPRI 的 GW（資料中心 nominal capacity 56–132 GW、peak 45–94 GW）是需求端，LBNL 的 2,061 GW 是供給端 nameplate 且大多不會蓋。兩者不能相減算缺口。EPRI 自己引用 LBNL 時指的是另一份 LBNL（2024）資料中心用電報告，不是這份 Queued Up。
- 跟 IEA 2026 的呼應：IEA 把 grid connection、新輸電線列為資料中心部署瓶頸（iea-key-questions-2026 E4），本份給的是發電端的量化證據（61 個月、2% throughput）；兩者口徑不同（負載併網 vs 電源併網），寫成因果時要講清楚是「電源進不來」。
