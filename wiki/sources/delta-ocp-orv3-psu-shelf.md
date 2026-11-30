---
type: source
title: 台達電 OCP 簡報《Considerations of Next Generation ORV3 PSU and Power Shelves》
updated: 2026-11-30
url: https://www.opencompute.org
published: 未標日期
ingested: 2026-11-30
---
# 台達電 OCP 簡報《Considerations of Next Generation ORV3 PSU and Power Shelves》

台達電 R&D 主管在 OCP Rack & Power 發表的技術簡報，比較 ORV3 HPR 與 HPR2 兩代 PSU 與 power shelf，並展示 CBU 與 HVDC 原型。這是台達電的廠商簡報，不是 OCP 官方規格書[^1]。

## 這份在講什麼
- shelf 功率一代翻倍以上。ORV3 HPR power shelf 輸出 33 kW、HPR2 為 72 kW[^2]；單顆 PSU 由 5500W 提高到 12kW[^3][^4]。
- 效率持平、散熱條件變嚴。兩代含風扇損耗的效率同為峰值 97.5%、滿載 96.5%[^5]；HPR2 操作溫度上限由 45℃ 降到 35℃，兩代都用內建風扇氣冷[^6][^7]。
- 規格加入 AI 負載波動。HPR2 的 AI pulse load 規格由 136% 提高到 140%（≤50ms）[^8]；台達電以 CBU 儲能削減 AC PSU 輸入端的功率尖峰，CBU shelf 為 24kW pulse[^9][^10]。
- 機櫃空間不足，電源移往側邊。典型 AI rack 四分之三空間被 AI server 占用，沒有空間再加 power shelf 與 BBU[^11]，簡報以 side power rack 收納 PDU、BBU、CBU 與 power shelf[^12]。
- HVDC 原型。台達電展示 HVDC CBU（EDLC）16kW 原型，符合 UL1973、UL810A[^13]。

## 可信度與口徑
- 台達電簡報，講者為台達電 R&D 主管，屬廠商規格，不是 OCP 正式規格書[^1]。
- 規格表標題寫 PSU，惟 33 kW／72 kW 在產品頁對應的是 power shelf 輸出，單顆 PSU 為 5500W／12kW[^2][^3][^4]。
- 母線電壓只寫 12V/50V，沒有機櫃總功率數字[^14]。
- 效率為含風扇損耗的廠商規格值[^5]。

## 使用注意
- 效率曲線、GPU load profile、CBU 運作原理等頁只有標題，圖表沒有抽出文字。
- 33 kW 與 DGX 手冊每 shelf 33 kW 數字相同，口徑為輸出與輸入之差[^2]，見 [[sources/nvidia-dgx-gb200-hw]]。

## 對研究的用處
- 台達電 ORV3 power shelf、PSU、CBU 的規格出處，可推算每櫃電源 content 隨世代的變化。

## 被哪些頁引用
- [[topics/rack-power-delivery]]
- [[topics/rack-power-density]]
- [[topics/hvdc-800v]]
- [[topics/liquid-cooling]]

## 出處
[^1]: delta-ocp-orv3-psu-shelf|p2|"R&D Engineering Director/ Delta Electronics RACK & POWER"
[^2]: delta-ocp-orv3-psu-shelf|p5|"Input Voltage range 180 ~ 305Vac 180 ~ 305Vac Output Power 33kW 72kW"
[^3]: delta-ocp-orv3-psu-shelf|p14|"ORV3 HPR 1OU 33kW Power Shelf ORV3 HPR 5500W PSU"
[^4]: delta-ocp-orv3-psu-shelf|p14|"ORV3 HPR2 1OU 72kW Power Shelf ORV3 HPR2 12kW PSU"
[^5]: delta-ocp-orv3-psu-shelf|p5|"Efficiency (incl. Fan power losses) 97.5%  peak  ; 96.5 @ 100% load"
[^6]: delta-ocp-orv3-psu-shelf|p5|"Operating Temperature -5℃ ~ +45℃ -5℃ ~ +35℃"
[^7]: delta-ocp-orv3-psu-shelf|p5|"Cooling Internal fan Internal fan"
[^8]: delta-ocp-orv3-psu-shelf|p7|"Updated AI pulse load ≤136% ≤50ms, ≤160% ≤400us, ≤100% ≥1s ≤140% ≤50ms, ≤160% ≤400us,"
[^9]: delta-ocp-orv3-psu-shelf|p11|"Energy storage systems help to reduce input side power peaks of the AC PSU and improve system reliability"
[^10]: delta-ocp-orv3-psu-shelf|p14|"CBU Shelf  24kW pulse"
[^11]: delta-ocp-orv3-psu-shelf|p16|"• ¾ of the Rack occupied by AI servers • No room for additional Power Shelves (needed for further power increase) • No room for BBU (needed for Backup)"
[^12]: delta-ocp-orv3-psu-shelf|p16|"Side Power Rack PDU BBU CBU Power Shelf"
[^13]: delta-ocp-orv3-psu-shelf|p18|"HVDC CBU EDLC 16kW UL1973, UL810A compliance"
[^14]: delta-ocp-orv3-psu-shelf|p4|"HPR, HPR2 12V/50V distributed serverDistributed PSU"
