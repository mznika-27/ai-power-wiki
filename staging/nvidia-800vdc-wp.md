# nvidia-800vdc-wp

## 基本資訊
- 發布單位：NVIDIA（作者 Jared Huntington、Mike Tu），標題《800 VDC Architecture: Industry Alignment & Execution》。
- 發布時間：文件內未寫明確日期；版權頁為 2026，文中提到 2026 GTC Taipei，並說第一版 800 VDC 白皮書發表於 2025 年 10 月（p3，本份為續篇）。
- 定位：800 VDC 與既有 415/480 VAC 並存，作為額外部署選項（p3）；未來 12 個月重點是設備開發、驗證、試點與標準（p4）。
- 口徑：NVIDIA 自家 rack power roadmap 與 800 VDC 部署選項（Existing／Option A／B／C）。kW 數字多為「power rack／power shelf 可支援的供電能力」，不等於 compute rack 實際耗電。

## 證據
- E1｜AI 負載同步波動，設計上用機櫃內或旁邊的少量儲能（電解電容）做 peak shaving、power smoothing 與 slew rate control｜p4｜"The design approach prioritizes localized peak shaving, power smoothing, and slew rate control using minimal energy storage (e.g., electrolytic capacitors) deployed within or near the compute racks."
- E2｜機櫃功率上升的根因：NVLink 銅線傳輸距離有限，GPU 必須塞進同一個機櫃｜p6｜"The limit of this copper reach requires that more GPUs are put into a small area to maximize performance. This increases local power demands as more GPUs are pushed into the compute rack."
- E3｜機櫃功率超過低壓配電的實務上限後，Gen 4 native 800 VDC 以大幅降低電流延續密度成長，超越 54 VDC 的能力｜p6｜"However, as rack power approaches and eventually exceeds practical low-voltage distribution limits, the future native 800 VDC rack architecture (Gen 4) is expected to provide a more scalable path forward by significantly reducing current, simplifying power delivery, and enabling continued compute density growth beyond the capabilities of traditional 54 VDC designs."
- E4｜Gen 1 power rack 最高 145 kW，用 60A power whip、8-to-make-6 配置｜p7｜"The Gen 1 power racks support up to 145 kW utilizing 60A power whips in an 8 to make 6 configuration."
- E5｜Gen 2（Vera Rubin NVL72）每櫃供電能力提高到 330 kW，有 AC 與 DC 輸入兩種｜p7｜"The Gen 2 newly released power architecture with Vera Rubin NVL72 increases the rack power capability to 330 kW per rack with both AC input and DC input options."
- E6｜Gen 3 導入 100% 液冷 power shelf，單一機櫃位置最高 570kW｜p7｜"Gen 3 introduces 100% liquid-cooled power shelves which can support up to 570kW in a single rack position."
- E7｜800 VDC 相對 54 VDC 大幅降低電流、縮小配電體積，並減少電源轉換級數｜p7｜"Operating at 800 VDC significantly reduces current and shrinks the power distribution footprint compared to lower-voltage systems (e.g., 54 VDC). It also enables alignment between rack- and data hall-level architectures, minimizing power conversion stages and simplifying overall system design."
- E8｜現行基準架構：480 VAC、100A AC power whip、4-to-make-3 供電冗餘｜p9｜"Current  high-density  compute  racks  are  powered  through:  ●  480  VAC  power  distribution  ●  100A  AC  power  whips  ●  4-to-make-3  power  feed  architecture  for  rack-level  redundancy  and  availability"
- E9｜Option A 在 compute rack 旁放 Power Rack，初期每座約 660 kW，可沿用既有 AC 廠務｜p10｜"Initially, the architecture supports approximately 660 kW per Power Rack and enables early adoption of 800 VDC while maintaining compatibility with existing AC facility infrastructure."
- E10｜Power Rack 預計 2026 年第三季量產｜p11｜"The Power Rack is entering production in Q3 2026."
- E11｜VR Power Rack 的 800 VDC power shelf 為氣冷，6 顆 18.3kW PSU，AC 轉 800 VDC｜p12｜"The  800  VDC  power  shelves  are  air-cooled  with  6x18.3kW  PSUs.  These  PSUs  take  AC  and convert to 800 VDC."
- E12｜Power Rack 的 BBU 以 4 顆 20kW 提供 80 kW、60 秒｜p12｜"The BBUs support 80 kW for 60 seconds with 4x20kW BBUs."
- E13｜Vera Rubin 已開發 AC 轉 54 VDC 110kW power shelf，Power Rack 直接沿用｜p13｜"This helps to eliminate a rack AC power distribution unit, DC power distribution unit and allows leveraging the existing AC to 54 VDC 110kW power shelf solution developed for Vera Rubin."
- E14｜compute rack 內部用 800 VDC 轉 54 VDC power shelf，6 顆 15 kW PSU｜p14｜"Internal  to  the  compute  rack  is  an  800  VDC  to  54  VDC  power  shelf  with  6x15  kW  PSUs."
- E15｜下一代 Power Rack 改 100% 液冷，BBU 與 power shelf 密度提高到每 RU 55kW｜p14｜"In addition, the BBU power density and power shelf density will continue to increase to 55kW per RU."
- E16｜Option B（end-of-row Power Center）最快 2027 年第三季部署｜p17｜"The expected Option B deployment will be as soon as Q3 2027."
- E17｜Option C 的標準 cluster 為 4.8MW，由約 1.6 MW Power Center 以 4-to-make-3 冗餘組成｜p19｜"This aligns with the Option B deployment philosophy utilizing approximately 1.6 MW Power Centers configured in a 4-to-make-3 redundancy architecture, resulting in the same effective cluster power capacity at 4.8MW."
- E18｜未來 native 800 VDC compute rack 接近 1 MW｜p20｜"This  architecture  can  efficiently  support  current  NVL72  deployments  while  maintaining readiness for future native 800 VDC compute racks approaching 1 MW."
- E19｜SST 目前商用品多為 15kV 級輸入，hyperscale 常用 34.5kV 中壓，需再開發｜p22｜"However, most commercially available SST platforms today remain focused on approximately 15kV-class input systems. Since many hyperscale AI Factory deployments utilize 34.5kV medium-voltage distribution, additional development is required to address insulation coordination, protection, thermal management, and utility interconnection requirements at higher voltage levels."
- E20｜下一代 SST（34.5kV AC 直轉 800 VDC）預計 2029 年前後推出｜p23｜"The next generation SST is expected to be launched toward 2029."

## 口徑注意
- 145／330／570 kW 是 power rack 世代的「供電能力」（support up to／rack power capability），570kW 指單一 rack position；660 kW 是 Option A 側邊 Power Rack 的容量（可供 2:1 兩櫃 compute rack，p13），都不是 compute rack 實測耗電。
- 1 MW 是「approaching 1 MW」的未來 native 800 VDC compute rack，屬展望。
- Gen 1 對應哪一代 GPU 文件沒寫；Gen 2 明寫 Vera Rubin NVL72。
- 本份沒有 54V 與 800V 的電流、銅用量、效率具體數字（只有定性 "significantly reduces current"）；量化數字在 2025 年 10 月第一版白皮書，raw 裡沒有。
- 時程（Q3 2026、Q3 2027、2029）皆為 NVIDIA 預期。

## 可能的矛盾
- 單櫃功率：本份 Gen 1 power rack 145 kW（供電能力）vs nvidia-dgx-gb200-hw 的 GB rack 約 120kW（rack power consumption，耗電）。口徑不同（能力 vs 耗電），且 Gen 1 是否即 GB200 文件沒明說。
- 單櫃功率：本份 Gen 3 570kW（單一 rack position 的 power shelf 能力）vs ocp-sst-spec 的 Rubin Ultra Rack 600kW（Delta 簡報，未說口徑）。
- Power shelf：本份 VR 的 AC→54 VDC shelf 110kW、800V→54V shelf 6x15 kW PSU、AC→800V shelf 6x18.3kW PSU；DGX 頁 GB rack 每 shelf 輸入 33kW（6 顆 5.5kW PSU）；ocp-orv3-psu-shelf 的 HPR shelf 33kW、HPR2 shelf 72kW。三者分屬不同世代與不同電壓級。
- 母線電壓：本份寫 54 VDC；DGX 頁寫 nominal 50V-51V DC；Delta 兩份簡報寫 50V／12V/50V／48VDC。

## 提到的公司
- NVIDIA｜白皮書作者，主導 rack power roadmap、DSX reference design 與 SSCB 規格｜p6｜"To  support  this  scaling  trajectory,  NVIDIA  is  evolving  rack-level  power  architectures  in parallel with compute development."
- Google｜與 NVIDIA、Microsoft 共同在 2026 GTC Taipei 宣布 800 VDC 合作｜p6｜"Figure  2  demonstrates  the  joint  collaboration  among  Google, Microsoft, and NVIDIA announced during 2026 GTC Taipei."
- Microsoft｜同上｜p6｜"Figure  2  demonstrates  the  joint  collaboration  among  Google, Microsoft, and NVIDIA announced during 2026 GTC Taipei."
- UL Solutions｜與 NVIDIA、CSP、OEM 合作制定認證策略｜p31｜"Significant progress has been made through direct collaboration among NVIDIA, cloud service providers (CSPs), OEM partners, and UL Solutions to establish a practical and deployment-focused certification strategy."
- Siemens｜Figure 15 DC 短路清除比較圖的資料來源｜p30｜"Figure  15:  DC  Short  circuit  fault  clearing  performance  among  fuse,  mechanical  circuit  breaker,  and  solid-state  circuit  breaker  (Source:  Siemens  -  Protections  for  Data  Centers  Powered  by  Direct  Current)"
- 台灣公司：文件未點名任何台灣公司（僅提到 GTC Taipei 這個活動）。
