# 證據卡：metrics/rack-power（自動從 Wiki 句子切出，一個註腳群一張卡）

C78｜約 120 kW：DGX GB rack 單櫃實際耗電；手冊同時涵蓋 GB200 與 GB300，供電段落未區分兩者｜metrics/rack-power｜^1^14
C79｜現行（DGX GB rack，頁面未標日期） | 約 120 kW | 單櫃實際耗電｜metrics/rack-power｜^1
C80｜現行（Vertiv 白皮書） | 40–100 kW | AI pod 平均 multi-node 密度｜metrics/rack-power｜^2
C81｜未來幾年 | 100–250 kW | AI pod 平均 multi-node 密度，Vertiv 預估｜metrics/rack-power｜^2
C82｜NVIDIA Gen 1 power rack | 最高 145 kW | power rack 供電能力｜metrics/rack-power｜^3
C83｜NVIDIA Gen 2（Vera Rubin NVL72） | 每櫃 330 kW | 機櫃供電能力，AC 或 DC 輸入｜metrics/rack-power｜^4
C84｜NVIDIA Gen 3（100% 液冷 power shelf） | 最高 570 kW | 單一 rack position 的 power shelf 供電能力｜metrics/rack-power｜^5
C85｜未來 native 800 VDC compute rack | 接近 1 MW | 供電能力展望，未給時程｜metrics/rack-power｜^6
C86｜Rubin Ultra Rack（台達電簡報標註） | 600 kW | 口徑不明，未說明是 TDP、額定或供電能力｜metrics/rack-power｜^7
C87｜Gen 1 對應哪一代 GPU 白皮書未寫明，Gen 2 明寫 Vera Rubin NVL72｜metrics/rack-power｜^3^4
C88｜DGX GB rack 每個 power shelf 輸入 33 kW，8 個 shelf 為 N+N 冗餘，不能以 shelf 數乘 33 kW 推算單櫃功率｜metrics/rack-power｜^8
C89｜Option A 的 Power Rack 初期每座約 660 kW，可依 2:1 供兩櫃 compute rack，屬 power rack 容量，不列入兩表｜metrics/rack-power｜^9^10
C90｜Vertiv AI 參考設計涵蓋每櫃 10 kW 到 140 kW 以上，屬 colo 設計範圍，不列入兩表｜metrics/rack-power｜^11
C91｜Vertiv 個案中，Colovore 以 RDHx 支援到 50 kW、Polar 機房支援到 110 kW，皆為設施設計容量｜metrics/rack-power｜^12^13
