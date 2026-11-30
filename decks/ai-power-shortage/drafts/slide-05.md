---
slide: 5
title: GPU 塞進同一櫃，單櫃功率一路往上
layout: bars
kicker: 2｜源頭
---
- 實際耗電：DGX GB rack｜約 120 kW {C63}
- 供電能力：Gen 1 power rack｜最高 145 kW {C64}
- 供電能力：Vera Rubin NVL72（Gen 2）｜330 kW {C65}
- 供電能力：Gen 3｜最高 570 kW {C66}
- 供電能力：未來 native 800 VDC rack｜接近 1 MW {C68}

- NVLink 走銅線、距離有限，GPU 只能集中在同一櫃；同一 NVLink domain 內 GPU 越多，每 token 成本與耗能越低 {C61}{C60}
- DGX GB rack 每櫃 18 個 compute tray，每個 tray 含 2 顆 Grace CPU 與 4 顆 Blackwell GPU {C62}
- colo 市場平均落後旗艦：Vertiv 預估 AI pod 平均密度由 40–100 kW 提高到 100–250 kW {C70}

→ 原因｜NVLink 走銅線、距離有限，要擴大同一 domain 就只能把 GPU 塞進同一櫃。
→ 影響｜單櫃功率是整條供應鏈的源頭變數，每往上一級，供電電壓、儲能與散熱都要換代。
→ 追蹤｜新平台的 NVLink domain 大小與單櫃實際耗電，colo 市場平均密度的追趕速度。
