# 證據卡：topics/rack-power-density（自動從 Wiki 句子切出，一個註腳群一張卡）

C60｜NVLink domain 擴大推升單櫃功率。模型參數與 expert 增加，同一 NVLink domain 內的 GPU 越多，每 token 的成本與耗能越低｜topics/rack-power-density｜^1
C61｜NVLink 走銅線、距離有限，GPU 只能集中在同一櫃，局部功率需求隨之上升｜topics/rack-power-density｜^2
C62｜現行旗艦機櫃耗電已達百 kW 級。DGX GB rack 每櫃 18 個 compute tray，每個 tray 含 2 顆 Grace CPU 與 4 顆 Blackwell GPU｜topics/rack-power-density｜^3
C63｜機櫃實際耗電約 120 kW｜topics/rack-power-density｜^4
C64｜供電能力路線逐代放大。NVIDIA Gen 1 power rack 供電能力最高 145 kW｜topics/rack-power-density｜^5
C65｜Vera Rubin NVL72 的 Gen 2 提高到每櫃 330 kW｜topics/rack-power-density｜^6
C66｜Gen 3 改用 100% 液冷 power shelf，單一 rack position 最高可支援 570 kW｜topics/rack-power-density｜^7
C67｜長期目標為 MW 級機櫃。NVIDIA 稱機櫃密度將由數百 kW 走向 MW 級｜topics/rack-power-density｜^8
C68｜未來 native 800 VDC compute rack 供電能力接近 1 MW｜topics/rack-power-density｜^9
C69｜台達電簡報標示 Rubin Ultra 機櫃 600 kW，惟未說明口徑｜topics/rack-power-density｜^10
C70｜colo 市場平均密度落後旗艦平台。Vertiv 預估 AI pod 平均 multi-node 密度將由 40–100 kW 提高到 100–250 kW｜topics/rack-power-density｜^11
C71｜其 AI 參考設計涵蓋每櫃 10 kW 到 140 kW 以上｜topics/rack-power-density｜^12
C72｜功率密度上升把壓力推給供電與散熱。低電壓需要大電流，損耗、發熱與線材變粗，最終限制機櫃功率密度｜topics/rack-power-density｜^13
C73｜氣冷亦已到實務物理極限｜topics/rack-power-density｜^14
C74｜密度提升換來每瓦效能改善。GPU 塞進同一櫃雖推高局部功率密度，整體每瓦效能與電力利用率反而改善｜topics/rack-power-density｜^15
C75｜機櫃空間被 AI server 吃掉。典型 AI rack 四分之三空間由 AI server 占用，沒有空間再加 power shelf 與 BBU｜topics/rack-power-density｜^16
C76｜冷卻與功率互相推升。功率密度越高越需要冷卻，冷卻又耗電、再產生熱，形成惡性循環｜topics/rack-power-density｜^17
C77｜台達電：在 OCP 展示 ORV3 power shelf、side power rack 與 HVDC 原型｜topics/rack-power-density｜^18^19
