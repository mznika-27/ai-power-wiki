# 證據卡：topics/rack-power-delivery（自動從 Wiki 句子切出，一個註腳群一張卡）

C138｜現行架構為交流直送機櫃、櫃內轉直流。NVIDIA 現行基準為 480 VAC 配電、100A AC power whip、4-to-make-3 冗餘｜topics/rack-power-delivery｜^1
C139｜交流直接進 compute rack 的 power shelf，在櫃內轉成低壓直流｜topics/rack-power-delivery｜^2
C140｜DGX GB rack 的 power shelf 輸出標稱 50V-51V DC｜topics/rack-power-delivery｜^3
C141｜NVIDIA 白皮書寫 54 VDC，台達電簡報寫 50V 與 48V｜topics/rack-power-delivery｜^4^5^6
C142｜單櫃功率上升，shelf 功率跟著放大。DGX GB rack 共 8 個 power shelf 做 N+N 冗餘，每個 shelf 用 6 顆氣冷 5.5 kW PSU｜topics/rack-power-delivery｜^7
C143｜台達電 ORV3 power shelf 輸出由 HPR 的 33 kW 提高到 HPR2 的 72 kW｜topics/rack-power-delivery｜^8
C144｜NVIDIA 亦為 Vera Rubin 開發 AC 轉 54 VDC 的 110 kW power shelf｜topics/rack-power-delivery｜^9
C145｜電流變大，連接方式跟著改。HPR2 shelf 輸入由 2x 30A 改為 2x 60A｜topics/rack-power-delivery｜^10
C146｜輸出端由 bar clip 改為 bolted busbar｜topics/rack-power-delivery｜^11
C147｜AI 負載波動帶出儲能需求。GPU 負載常由 30% 以下跳到 100%，毫秒內峰值可達額定 150%｜topics/rack-power-delivery｜^12
C148｜台達電以 CBU 儲能削減 AC PSU 輸入端的功率尖峰｜topics/rack-power-delivery｜^13
C149｜NVIDIA 亦在機櫃內或旁以電解電容做 peak shaving 與 slew rate control｜topics/rack-power-delivery｜^14
C150｜機櫃空間不足，電源移往側邊。典型 AI rack 四分之三空間被 AI server 占用，沒有空間再加 power shelf 與 BBU｜topics/rack-power-delivery｜^15
C151｜NVIDIA Option A 的 Power Rack 即把 power shelf 與 BBU 放到 compute rack 旁，BBU 可支援 80 kW、60 秒｜topics/rack-power-delivery｜^16
C152｜供電路徑為 remote power panel、power whip、power shelf、bus bar。power whip 由 remote power panel 供電給 power shelf，機櫃內以 bus bar 配電到各元件｜topics/rack-power-delivery｜^17
C153｜低壓需要大電流。低電壓下支撐高密度機櫃需要更大電流，造成損耗、發熱與線材變粗，最終限制機櫃功率密度｜topics/rack-power-delivery｜^18
C154｜BBU 由交流斷電訊號觸發。ORV3 HPR 與 HPR2 皆由 PSU shelf 送出 AC_LOSS 訊號給 BBU shelf 啟動備援｜topics/rack-power-delivery｜^19
C155｜PSU 規格開始納入 AI 脈衝負載。HPR2 的 AI pulse load 規格由 136% 提高到 140%（≤50ms）｜topics/rack-power-delivery｜^20
C156｜DGX GB rack 的 power shelf 輸出標稱 50V-51V DC｜topics/rack-power-delivery｜^3
C157｜NVIDIA 54 VDC｜topics/rack-power-delivery｜^4
C158｜台達電 50V／48V｜topics/rack-power-delivery｜^5^6
C159｜台達電：ORV3 HPR 33 kW、HPR2 72 kW power shelf 與 CBU shelf 已列為原型或量產品｜topics/rack-power-delivery｜^21^22^23
