---
type: topic
title: 固態變壓器（SST）
updated: 2026-11-30
---
# 固態變壓器（SST）


> SST 以功率半導體與高頻隔離取代傳統變壓器的銅鐵，可把中壓交流直接轉成高壓直流，是高壓直流架構往上游延伸的終點；目前商用品電壓等級不足，下一代產品仍在開發，短期 data hall 級直流仍以傳統變壓器加整流為主。

## 重點
- SST 用功率半導體取代銅與鐵。SST 以更多功率電子（Si）取代傳統變壓器的銅與鐵[^1]，靠高頻隔離把體積縮小好幾個數量級並減少用銅[^2]。
- 中頻變壓器帶來功率密度。台達電簡報的比較中，傳統 50 Hz 變壓器功率密度 0.11 kW/L，100 kHz 以下的中頻變壓器（MFT）可達 10 kW/L[^3]。MFT 開發的主要挑戰在電氣與熱應力[^4]。
- 系統層級省重量與面積。台達電 1.2 MW 案例中，SST 方案比變壓器加整流器的重量與安裝面積各少 30%[^5]。50% 負載下系統效率由 95.5% 提高到 97.5%[^5][^6]。
- 商用 SST 電壓等級不足。目前商用 SST 多為 15kV 級輸入，hyperscale 常用 34.5kV 中壓配電，仍需在絕緣、保護、散熱與併網上開發[^7]。台達電原型為 13.8 kV 輸入[^8]，亦落在 15kV 級以下[^7]。
- 下一代 SST 時程偏後。NVIDIA 預期下一代 SST 約 2029 年推出[^9]，目標是把 34.5kV AC 直接轉成 800 VDC[^10]。在此之前，Option C 的 power block 可採 TRU 或 SST[^11]，TRU 在約 5 MW 級 power block 仍高度實用[^12]。

## 機制
- 中壓串聯、輸出並聯。SST 為 cascade 架構，中壓輸入端模組串聯、輸出端並聯，可雙向潮流並整合再生能源與儲能[^13]。
- 模組化堆疊功率。台達電以 40 kW 模組堆疊，系統以 1.2 MW 測試[^14]；13.8 kV 輸入、50℃ 環境下的系統規格見 [[sources/delta-ocp-sst]][^8]。
- 單通道效率。台達電 SST 每通道 600 kW，效率 98.5%、THD 低於 5%、PF 0.99[^15]。
- 以冗餘換可用度。每相做 N+1 冗餘，模組交流輸入端設 bypass switch[^16]；Z800 模組 MTBF 為 408,480 小時[^17]。

## 相關數字
- SST 原型規格見 [[sources/delta-ocp-sst]]；下游機櫃供電能力見 [[metrics/rack-power]]

## 相關公司
- 台達電：開發 1.2 MW SST 方案與 Z800 模組[^5][^17]，詳 [[companies/delta]]
- 上游高壓直流架構見 [[topics/hvdc-800v]]；電網端瓶頸見 [[topics/grid-bottleneck]]

## 研究判斷
- 我們認為 SST 為高壓直流架構往上游延伸的下一步，短期仍以傳統變壓器加整流為主，SST 放量需待中壓等級與安規成熟。
- 我們認為 SST 以功率半導體取代銅鐵，價值由變壓器廠往電源與功率半導體廠移動，具中壓模組與系統整合能力的電源廠較具優勢。
- 變壓器交期拉長下，我們認為 SST 的體積與交期優勢可望提高資料中心業者的試用意願。

## 出處
[^1]: delta-ocp-sst|p5|"SST utilizes more power electronics (Si) to replace the traditional Cu and Fe."
[^2]: delta-ocp-sst|p5|"Power Electronics enables HF isolation • Orders of magnitude smaller dimension • Reduce the use of Cu and enclosure material"
[^3]: delta-ocp-sst|p10|"• 50 Hz • 0.11 kW/L • η = 99% • 1000 W loss • <100 kHz • 10 kW/L • η = 99.76% • 450 W Loss"
[^4]: delta-ocp-sst|p10|"Electrical and thermal stress – Main challenges for MFT development!"
[^5]: delta-ocp-sst|p14|"Weight ↓30% Installation Area ↓30% Efficiency @50% load ↑2% Example: 1.2 MW SST-based Solution"
[^6]: delta-ocp-sst|p14|"5.8 ton 4.96 m2 95.5% 4 ton 3.39 m2 97.5%"
[^7]: nvidia-800vdc-wp|p22|"However, most commercially available SST platforms today remain focused on approximately 15kV-class input systems. Since many hyperscale AI Factory deployments utilize 34.5kV medium-voltage distribution, additional development is required to address insulation coordination, protection, thermal management, and utility interconnection requirements at higher voltage levels."
[^8]: delta-ocp-sst|p9|"AC Rated Voltage Module Amount per System System Output Power @ 50℃ ambient 13.8 kV 30 1200 kW"
[^9]: nvidia-800vdc-wp|p23|"The next generation SST is expected to be launched toward 2029."
[^10]: nvidia-800vdc-wp|p23|"Direct 34.5kV AC to 800 VDC conversion"
[^11]: nvidia-800vdc-wp|p18|"The initial implementation covers both Transformer Rectifier Unit (TRU) or Solid-State Transformer (SST) based architectures"
[^12]: nvidia-800vdc-wp|p22|"Current evaluations indicate TRU architectures remain highly practical for approximately 5 MW-class power block deployment."
[^13]: delta-ocp-sst|p9|"• Cascade connection for MV input • Power module MV insulation • Renewable and energy storage integration • Bi-directional power flow"
[^14]: delta-ocp-sst|p9|"Modular approach for different power level Test waveforms @ 1.2MW 40kW module"
[^15]: delta-ocp-sst|p9|"600kW / channel 98.5% eff., < 5% THD, 0.99 PF"
[^16]: delta-ocp-sst|p11|"• N+1 redundancy within each phase • Bypass switch at module AC input"
[^17]: delta-ocp-sst|p12|"Z800 Module MTBF: 408,480 hours"
