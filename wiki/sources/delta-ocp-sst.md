---
type: source
title: 台達電 OCP 簡報《Solid-State-Transformers for AI/ML Datacenter Power Infrastructure》
updated: 2026-11-30
url: https://www.opencompute.org
published: 未標日期
ingested: 2026-11-30
---
# 台達電 OCP 簡報《Solid-State-Transformers for AI/ML Datacenter Power Infrastructure》

台達電 R&D 副總在 OCP Rack & Power 發表的 SST 技術簡報，說明現行交流配電的極限、HVDC 架構與台達電 SST 原型。這是台達電的廠商簡報，不是 OCP 官方規格書；數字多為台達電原型或試算[^1]。

## 這份在講什麼
- 現行配電已到極限。現行架構由 10~35 kVac 進線、降到 480Vac，再於機櫃內轉 50 Vdc[^2]；簡報指出 50V rack bus 與 480Vac 皆已到極限，需要 HVDC 配電[^3]。
- 高壓直流省銅。每 2.5 MW data center cell、同等線損下，800V 直流兩線制的用銅比 480V AC 少 60%[^4][^5]。
- SST 以矽取代銅鐵。SST 以功率電子取代傳統變壓器的銅與鐵[^6]，中頻變壓器功率密度達 10 kW/L，傳統 50 Hz 變壓器為 0.11 kW/L[^7]。
- 原型系統省重量與面積。台達電 1.2 MW SST 方案比變壓器加整流器重量與安裝面積各少 30%[^8]，50% 負載效率由 95.5% 提高到 97.5%[^9]。
- 機櫃功率標註。簡報標示 Rubin Ultra 機櫃 600kW[^10]。

## 可信度與口徑
- 台達電簡報，講者為台達電 R&D 副總，屬廠商資料，不是 OCP 正式規格書[^1]。
- Rubin Ultra 機櫃 600kW 只是投影片標註，沒說明是 TDP、額定還是供電能力[^10]。
- 用銅比較同頁有兩個基準，表頭為同等損耗 35 kW，頁尾為每 2.5 MW data center cell，簡報沒有說明兩者關係[^5][^11]。
- 600kW／channel 的效率 98.5% 為單通道測試條件，95.5%／97.5% 為 50% 負載下的整套系統效率，兩者口徑不同[^8][^9][^12]。

## 使用注意
- 美國資料中心用電占比圖的各數字無法對應年份，不從這份引用。
- 架構圖上各段轉換效率抽字後無法對應到哪一級，未引用。

## 對研究的用處
- 台達電 SST 原型規格與 HVDC 省銅試算的出處，可對照 NVIDIA 白皮書的 SST 時程。

## 被哪些頁引用
- [[metrics/rack-power]]
- [[topics/hvdc-800v]]
- [[topics/solid-state-transformer]]
- [[topics/rack-power-delivery]]
- [[topics/rack-power-density]]

## 出處
[^1]: delta-ocp-sst|p2|"VP, R&D Delta Electronics RACK & POWER"
[^2]: delta-ocp-sst|p4|"10 ~ 35 kVac 480 Vac Diesel Generator ATS 277 / 480VacSubstation Transformer 50 Vdc AI Server Racks"
[^3]: delta-ocp-sst|p4|"Better Electricity Distribution • Limitation of the 50V rack bus • Limitation of existing 480Vac • HVDC distribution required"
[^4]: delta-ocp-sst|p7|"480V AC* 1.53 m3 600V AC 0.98 m3 (36%↓) 800 DC, 2W 0.61 m3 (60%↓) ±400V DC, 3W 0.92 m3 (40%↓)"
[^5]: delta-ocp-sst|p7|"For Identical Cable Loss Per 2.5 MW Data Center Cell"
[^6]: delta-ocp-sst|p5|"SST utilizes more power electronics (Si) to replace the traditional Cu and Fe."
[^7]: delta-ocp-sst|p10|"• 50 Hz • 0.11 kW/L • η = 99% • 1000 W loss • <100 kHz • 10 kW/L • η = 99.76% • 450 W Loss"
[^8]: delta-ocp-sst|p14|"Weight ↓30% Installation Area ↓30% Efficiency @50% load ↑2% Example: 1.2 MW SST-based Solution"
[^9]: delta-ocp-sst|p14|"5.8 ton 4.96 m2 95.5% 4 ton 3.39 m2 97.5%"
[^10]: delta-ocp-sst|p3|"Rubin Ultra Rack: 600kW"
[^11]: delta-ocp-sst|p7|"Voltage Cu utilization for identical loss (35 kW)"
[^12]: delta-ocp-sst|p9|"600kW / channel 98.5% eff., < 5% THD, 0.99 PF"
