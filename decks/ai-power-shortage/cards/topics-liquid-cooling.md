# 證據卡：topics/liquid-cooling（自動從 Wiki 句子切出，一個註腳群一張卡）

C205｜氣冷已到實務極限。空氣的熱傳導與熱容量都低於液體，氣冷基礎設施已到實務物理極限｜topics/liquid-cooling｜^1
C206｜功率密度越高越需要冷卻，冷卻又耗電、再產生熱，形成惡性循環｜topics/liquid-cooling｜^2
C207｜氣冷機房的冷卻耗電偏高。氣冷機房 PUE 約 1.5–1.7，最多 30% 電力用在非運算｜topics/liquid-cooling｜^3
C208｜液冷可降低 PUE，直接省下營運成本｜topics/liquid-cooling｜^4
C209｜旗艦機櫃已改 cold plate 液冷。DGX GB rack 的冷卻液經 manifold 在機櫃內上下流動，通過 CPU 與 GPU 上的 cold plate；網路與儲存等元件仍以風扇氣冷｜topics/liquid-cooling｜^5
C210｜液冷系統亦配有漏液偵測｜topics/liquid-cooling｜^6
C211｜Direct-to-chip 帶走大部分熱，多數機房仍與氣冷並用。DtC 液冷一般可帶走機櫃 70% 以上熱負載，其餘約 30% 來自記憶體、網卡與電源｜topics/liquid-cooling｜^7
C212｜故多數高密度環境為液冷與氣冷並用｜topics/liquid-cooling｜^8
C213｜電源本身也開始液冷化。NVIDIA Gen 3 導入 100% 液冷 power shelf｜topics/liquid-cooling｜^9
C214｜下一代 Power Rack 亦改 100% 液冷｜topics/liquid-cooling｜^10
C215｜台達電 HPR2 PSU 仍為內建風扇氣冷，惟操作溫度上限由 45℃ 降到 35℃｜topics/liquid-cooling｜^11^12
C216｜既有機房可分階段改造。colo 業者可加裝 liquid-to-air CDU，不必重新設計周邊空間｜topics/liquid-cooling｜^13
C217｜Colovore 以 RDHx 支援滿載機櫃到 50 kW｜topics/liquid-cooling｜^14
C218｜Vertiv MegaMod CoolChip 以 DtC 液冷支援 100 kW 以上機櫃｜topics/liquid-cooling｜^15
C219｜CDU 是液冷系統核心。CDU 負責把冷卻液送到指定機櫃或機列，並隔離 IT 迴路與廠務水｜topics/liquid-cooling｜^16
C220｜CDU 可放在櫃內、列間或機電走廊｜topics/liquid-cooling｜^17
C221｜CDU 冗餘以 N+1 為主。row 級或 suite 級 N+1 冗餘為常見建議｜topics/liquid-cooling｜^18
C222｜典型 AI rack 的配置亦把 CDU 放進機櫃｜topics/liquid-cooling｜^19
C223｜RDHx 需要氣冷備援。採用 RDHx 時，氣冷系統要能在維修期間暫時負擔高密度機櫃 100% 的冷卻｜topics/liquid-cooling｜^20
