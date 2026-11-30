# delta-ocp-sst

## 基本資訊
- 發布單位：Delta Electronics（台達電），講者 Peter Barbosa（VP, R&D），OCP Rack & Power 簡報《Solid-State-Transformers for AI/ML Datacenter Power Infrastructure》。
- 發布時間：簡報內未寫日期；引用資料最新為 OCP workshop April 2025、APEC 2025，故不早於 2025 年。
- 口徑：廠商簡報，數字多為 Delta 自家 SST 原型或試算（1.2 MW 系統、40kW 模組），並非 OCP 正式規格書。

## 證據
- E1｜AI 資料中心單座用電約 100MW 到 GW 級｜p3｜"Single GPU Chip: Blackwell 208B Transistors Power Consumption/DC: ~100MW ~ GW,"
- E2｜簡報標示 Rubin Ultra 機櫃 600kW｜p3｜"Vacuum Tubes Blackwell GPU Rubin Ultra Rack: 600kW"
- E3｜負載特性已改變，但配電基礎設施幾乎沒變｜p3｜"Load Characteristic Changed: Power distribution infrastructure remains nearly the same!"
- E4｜現行架構：10~35 kVac 進線、變壓器降到 480Vac、機櫃內 50 Vdc｜p4｜"10 ~ 35 kVac 480 Vac Diesel Generator ATS 277 / 480VacSubstation Transformer 50 Vdc AI Server Racks"
- E5｜50V rack bus 與 480Vac 都已到極限，需要 HVDC 配電｜p4｜"Better Electricity Distribution • Limitation of the 50V rack bus • Limitation of existing 480Vac • HVDC distribution required"
- E6｜SST 以功率半導體（Si）取代傳統變壓器的銅與鐵｜p5｜"SST utilizes more power electronics (Si) to replace the traditional Cu and Fe."
- E7｜SST 靠高頻隔離，體積小好幾個數量級、少用銅｜p5｜"Power Electronics enables HF isolation • Orders of magnitude smaller dimension • Reduce the use of Cu and enclosure material"
- E8｜Grid-to-chip 架構改用 ±400VDC 或 800V｜p6｜"Grid-to-Chip Power Architectures ±400VDC or 800V"
- E9｜HVDC 架構滿載效率高 1~1.5%，DC bus 可整合再生能源與儲能｜p6｜"• 1~1.5% higher efficiency @ full load • DC Bus provide RE/ESS integration capability"
- E10｜同等線損下，800 DC 兩線制用銅 0.61 m3，比 480V AC 的 1.53 m3 少 60%｜p7｜"480V AC* 1.53 m3 600V AC 0.98 m3 (36%↓) 800 DC, 2W 0.61 m3 (60%↓) ±400V DC, 3W 0.92 m3 (40%↓)"
- E11｜上述銅用量比較的基準是每 2.5 MW data center cell、同等線損｜p7｜"For Identical Cable Loss Per 2.5 MW Data Center Cell"
- E12｜SST 為 cascade 架構：中壓輸入串聯、輸出並聯，可雙向潮流並整合儲能｜p9｜"• Cascade connection for MV input • Power module MV insulation • Renewable and energy storage integration • Bi-directional power flow"
- E13｜13.8 kV 輸入用 30 個模組，50℃ 下系統輸出 1200 kW｜p9｜"AC Rated Voltage Module Amount per System System Output Power @ 50℃ ambient 13.8 kV 30 1200 kW"
- E14｜每通道 600kW，效率 98.5%、THD <5%、PF 0.99｜p9｜"600kW / channel 98.5% eff., < 5% THD, 0.99 PF"
- E15｜中頻變壓器（MFT）功率密度 10 kW/L、效率 99.76%，傳統 50 Hz 為 0.11 kW/L、99%｜p10｜"• 50 Hz • 0.11 kW/L • η = 99% • 1000 W loss • <100 kHz • 10 kW/L • η = 99.76% • 450 W Loss"
- E16｜MFT 主要挑戰是電氣與熱應力｜p10｜"Electrical and thermal stress – Main challenges for MFT development!"
- E17｜每相 N+1 冗餘，模組 AC 輸入有 bypass switch｜p11｜"• N+1 redundancy within each phase • Bypass switch at module AC input"
- E18｜Z800 模組 MTBF 408,480 小時｜p12｜"MVAC DC bus N Z800 Module MTBF: 408,480 hours"
- E19｜1.2 MW 案例：SST 比變壓器＋整流器重量少 30%、面積少 30%、50% 負載效率高 2%｜p14｜"Weight ↓30% Installation Area ↓30% Efficiency @50% load ↑2% Example: 1.2 MW SST-based Solution"
- E20｜1.2 MW 案例原值：傳統 5.8 ton、4.96 m2、95.5%；SST 4 ton、3.39 m2、97.5%｜p14｜"5.8 ton 4.96 m2 95.5% 4 ton 3.39 m2 97.5%"

## 口徑注意
- p7 同頁出現兩個基準：表頭寫「identical loss (35 kW)」，頁尾寫「Per 2.5 MW Data Center Cell」，簡報沒說兩者關係，引用時兩個都要標。
- p3 的 Rubin Ultra Rack 600kW 只是投影片標註，沒說是 TDP、額定還是供電能力。
- p4 的 4.4%／12%／6.7% 是引自《2024 Report on U.S. Data Center Energy Use》的圖表標註，抽取文字無法確定各自對應年份，不建議從這份引用。
- SST 效率 98.5% 為 600kW／channel 測試條件；p14 的 95.5%／97.5% 是 50% 負載下整套系統效率，兩者口徑不同。
- p6 圖上各段效率（98%、98.5%、99%）在抽取後無法對應到哪一級轉換，未列為證據。

## 可能的矛盾
- 單櫃功率：本份 Rubin Ultra Rack 600kW vs nvidia-800vdc-wp Gen 3 單一 rack position 570kW 與 Vera Rubin NVL72 330 kW。本份未說口徑，NVIDIA 為 power shelf 供電能力。
- SST 輸入電壓：本份 Delta 1.2 MW 系統為 13.8 kV；nvidia-800vdc-wp 指商用 SST 多為 15kV 級、hyperscale 用 34.5kV，次世代 SST 約 2029。兩者一致指向目前 SST 停在 15kV 級以下。
- 機櫃母線：本份寫 50V rack bus／48VDC；NVIDIA 白皮書 54 VDC；DGX 頁 nominal 50V-51V DC。
- 配電電壓：本份並列 ±400VDC 與 800V；NVIDIA 白皮書已收斂到 800 VDC。

## 提到的公司
- Delta Electronics（台達電，台灣）｜簡報作者，開發 1.2 MW SST 與 Z800 模組｜p14｜"Efficiency @50% load ↑2% Example: 1.2 MW SST-based Solution"
- Delta Electronics｜碳足跡比較圖中的 Delta 1200kW SST｜p13｜"Cabinet LFT solution 1200kW* Delta 1200kW"
- NVIDIA｜p4 架構圖標示 power shelf 為 nvidia｜p4｜"0.8 Vdc BBU nvidia Power Shelf AC-DC"
