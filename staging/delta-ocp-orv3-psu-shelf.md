# delta-ocp-orv3-psu-shelf

## 基本資訊
- 發布單位：Delta Electronics（台達電），講者 Jakrapong Wong（R&D Engineering Director），OCP Rack & Power 簡報《Considerations of Next Generation ORV3 PSU and Power Shelves》。
- 發布時間：簡報內未寫日期。
- 口徑：簡報投影片（多為表格與圖，p9、p10、p12、p13 只有標題、圖無文字）。比較 ORV3 HPR 與 HPR2 兩代 PSU／power shelf，屬廠商規格。檔名雖叫 OCP spec，內容是 Delta 在 OCP 的簡報，並非 OCP 正式規格書。

## 證據
- E1｜資料中心現行架構：HPR／HPR2 為 12V/50V 分散式 server 供電｜p4｜"HPR, HPR2 12V/50V distributed serverDistributed PSU"
- E2｜HPR 與 HPR2 輸入電壓同為 180~305Vac，Output Power 分別 33kW 與 72kW｜p5｜"Input Voltage range 180 ~ 305Vac 180 ~ 305Vac Output Power 33kW 72kW"
- E3｜兩代效率相同：含風扇損耗峰值 97.5%、滿載 96.5%｜p5｜"Efficiency (incl. Fan power losses) 97.5%  peak  ; 96.5 @ 100% load"
- E4｜HPR2 操作溫度上限由 45℃ 降到 35℃｜p5｜"Operating Temperature -5℃ ~ +45℃ -5℃ ~ +35℃"
- E5｜HPR2 尺寸由 640mm 加長到 790mm，兩代都用內建風扇氣冷｜p5｜"Size L x W x H 640mm (L) * 73.5mm (W) * 40mm (H) 790mm (L) * 83.4mm (W) * 40mm (H) Cooling Internal fan Internal fan"
- E6｜BBU 觸發方式兩代相同：由 PSU shelf 送 AC_LOSS 訊號給 BBU shelf｜p7｜"BBU Activation Method AC_LOSS signal from PSU Shelf to BBU Shelf Same"
- E7｜AI pulse load 規格：HPR2 可承受 140%／50ms（HPR 為 136%）、160%／400us｜p7｜"Updated AI pulse load ≤136% ≤50ms, ≤160% ≤400us, ≤100% ≥1s ≤140% ≤50ms, ≤160% ≤400us, ≤100% ≥1s"
- E8｜輸出端由 Bar Clip 改為 Bolted Busbar，shelf 深度由 788.7mm 增到 905mm｜p7｜"O/P Connector Bar Clip + NTC Bolted Busbar Dimension 537 x 46.2 x 788.7mm 537 x 46.2 x 905mm"
- E9｜Shelf 輸入由 2x 30A 升級為 2x 60A｜p8｜"HPR Shelf HPR V2 Shelf 2x 30A 2x 60A"
- E10｜CBU（Capacitor Bank Unit）用儲能削減 AC PSU 輸入端的功率尖峰｜p11｜"Energy storage systems help to reduce input side power peaks of the AC PSU and improve system reliability"
- E11｜Delta 產品：ORV3 HPR 1OU 33kW power shelf、5500W PSU｜p14｜"ORV3 HPR 1OU 33kW Power Shelf ORV3 HPR 5500W PSU"
- E12｜Delta 產品：CBU shelf 24kW pulse、ORV3 HPR2 1OU 72kW power shelf、12kW PSU｜p14｜"CBU Shelf  24kW pulse ORV3 HPR2 1OU 72kW Power Shelf ORV3 HPR2 12kW PSU"
- E13｜典型 AI rack：9 個 compute node＋9 個 NVLink switch＋power shelf＋CDU｜p16｜"Power Shelf 9 x Compute Node 9 x NVIDIA® NVLink® Switch 9 x Compute Node Power Shelf CDU Typical AI Rack"
- E14｜AI server 占掉機櫃四分之三，沒有空間加 power shelf 與 BBU，故需要 side power rack｜p16｜"• ¾ of the Rack occupied by AI servers • No room for additional Power Shelves (needed for further power increase) • No room for BBU (needed for Backup)"
- E15｜也沒有空間放應付 GPU 動態負載的 Power-Cap Shelves（PCS）｜p16｜"No room for Power-Cap Shelves „PCS“ (needed for increased GPU dynamics)"
- E16｜Delta HVDC 原型：HVDC CBU（EDLC 超級電容）16kW，符合 UL1973、UL810A｜p18｜"HVDC CBU EDLC 16kW UL1973, UL810A compliance"

## 口徑注意
- p5 表格標題是「PSU」比較，但 Output Power 33kW／72kW 在 p14 對應的是 Power Shelf（1OU 33kW／72kW Power Shelf），單顆 PSU 是 5500W／12kW。引用時要寫 shelf 輸出，不能當單顆 PSU 功率。
- 效率 97.5%／96.5% 含風扇損耗，為廠商規格值。
- 簡報只寫「12V/50V」，沒有出現 48V 或 54V 字樣；HVDC 部分（p15、p17）只有標題，沒有電壓與時程數字。
- 沒有機櫃總功率數字。

## 可能的矛盾
- Shelf 功率：本份 HPR shelf 33kW（輸出）vs nvidia-dgx-gb200-hw 每 shelf「required input power of 33kW」（輸入）。數字相同、口徑不同（輸出 vs 輸入），PSU 同為 5.5kW 級。
- Shelf 功率：本份 HPR2 72kW vs nvidia-800vdc-wp 的 Vera Rubin AC→54 VDC 110kW power shelf，世代與廠商口徑不同。
- 母線電壓：本份「12V/50V」；DGX 頁 nominal 50V-51V DC；NVIDIA 白皮書 54 VDC。
- BBU：本份 BBU 由 AC_LOSS 觸發，未給容量；NVIDIA 白皮書 Power Rack BBU 為 4x20kW、80 kW／60 秒（800V 側）。

## 提到的公司
- Delta Electronics（台達電，台灣）｜簡報作者，展示 ORV3 HPR／HPR2 PSU、power shelf、CBU 與 HVDC 原型｜p14｜"Available Delta Prototype & MP Units"
- Delta Electronics｜HVDC 原型開發｜p18｜"Delta Prototype on HVDC RACK & POWER HVDC CBU EDLC 16kW"
- NVIDIA｜典型 AI rack 圖中的 NVLink switch｜p16｜"9 x Compute Node 9 x NVIDIA® NVLink® Switch"
