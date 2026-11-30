---
slide: 9
title: 負載會跳、機櫃又塞滿，電源開始搬出機櫃
layout: cards
kicker: 4｜機櫃供電
---
- 150%｜GPU 負載常由 30% 以下跳到 100%，毫秒內峰值可達額定 150% {C147}
- CBU｜台達電以 CBU 儲能削減 PSU 輸入端的功率尖峰 {C148}
- 電容｜NVIDIA 在機櫃內或旁用電解電容做 peak shaving {C149}
- 四分之三｜典型 AI rack 四分之三空間被 AI server 占用，沒有空間再加 power shelf 與 BBU {C269}
- Power Rack｜NVIDIA Option A 把 Power Rack 放在 compute rack 旁，BBU 為選配 {C151}
- 140%｜HPR2 的 AI pulse load 規格由 136% 提高到 140%（≤50ms） {C155}
- 台達電 660kW power rack 每個 shelf 內建 80kW BBU；光寶科 BBU 約占雲端產品營收 20%～25% {C229}{C228}

→ 原因｜GPU 同步啟停讓負載在毫秒內大幅跳動，櫃內空間又被 server 吃掉。
→ 影響｜BBU、CBU 等儲能需求提高，電源搬到側邊 power rack，變成一個獨立的新產品。
→ 追蹤｜BBU 與 CBU 的搭載率、PSU 脈衝負載規格是否持續上調。
