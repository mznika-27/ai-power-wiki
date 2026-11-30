---
slide: 12
title: 散熱：高密度機櫃改 cold plate 液冷，氣冷轉為輔助
layout: cards
kicker: 5｜散熱
---
- 旗艦機櫃的冷卻液經 manifold 流過 CPU 與 GPU 上的 cold plate {C209}
- PUE 1.5–1.7｜氣冷機房最多 30% 電力用在非運算 {C207}
- 70% 以上｜DtC 液冷帶走的熱負載，其餘約 30% 來自記憶體、網卡與電源 {C211}
- 並用｜多數高密度環境液冷與氣冷並用 {C212}
- CDU｜液冷系統核心，送冷卻液並隔離 IT 迴路與廠務水 {C219}
- 電源也液冷化：NVIDIA Gen 3 導入 100% 液冷 power shelf；台達電 HPR2 PSU 仍是風扇氣冷，操作溫度上限由 45℃ 降到 35℃ {C213}{C215}
- 既有機房可分階段改：加裝 liquid-to-air CDU；Colovore 以 RDHx 撐到 50 kW，Vertiv 以 DtC 支援 100 kW 以上 {C216}{C217}{C218}

→ 原因｜單櫃功率上升後氣冷撐不住，cold plate 直接貼晶片才帶得走熱。
→ 影響｜CDU、manifold 與水冷板需求跟著液冷滲透率上升，氣冷仍要負擔殘餘熱，產品線兩邊都要有。
→ 追蹤｜新機櫃的液冷比例、CDU 單機規格與既有機房改造的節奏。
