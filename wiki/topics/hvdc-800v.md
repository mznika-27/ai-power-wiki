---
type: topic
title: 800V 高壓直流（HVDC）
updated: 2026-11-30
---
# 800V 高壓直流（HVDC）


> 機櫃功率逼近低壓配電上限，NVIDIA 帶頭改用高壓直流以降低電流、銅用量與轉換級數；過渡期先以側邊 Power Rack 接既有交流廠務，再往 row 級與 data hall 級直流配電推進，最上游接到 SST。

## 重點
- 低壓配電碰到上限。機櫃功率接近並超過低壓配電的實務上限後，NVIDIA 預期以 Gen 4 native 800 VDC 機櫃架構大幅降低電流，延續 54 VDC 設計撐不住的密度成長[^1]。台達電亦指出 50V rack bus 與 480Vac 皆已到極限，需要 HVDC 配電[^2]。
- 降電流即省銅、省空間、省轉換級數。800 VDC 相對 54 VDC 大幅降低電流、縮小配電體積，並減少電源轉換級數[^3]。台達電試算每 2.5 MW data center cell、同等線損下，800V 直流兩線制的用銅比 480V AC 少 60%[^4][^5]。
- 效率亦較高。台達電估 HVDC 架構滿載效率高 1~1.5%，DC bus 亦便於整合再生能源與儲能[^6]。
- 先與交流並存。NVIDIA 定位 800 VDC 與既有 415/480 VAC 系統並存，作為額外部署選項[^7]。Google、Microsoft 與 NVIDIA 已在 2026 GTC Taipei 宣布合作推動[^8]。
- 部署由機櫃級往 data hall 級擴大。Option A 在 compute rack 旁放 Power Rack，初期每座約 660 kW，沿用既有交流廠務[^9]。Option B 在 row 尾設 Power Center 集中整流[^10]，Option C 以約 4.8 MW 的 power block 做 data hall 級直流配電[^11]。
- 時程分段推進。Power Rack 預計 2026 年第三季量產[^12]，Option B 最快 2027 年第三季部署[^13]。下一代 SST 約 2029 年推出[^26]，詳 [[topics/solid-state-transformer]]。

## 機制
- Option A 在 power rack 轉 800 VDC。Power Rack 以交流進線，由氣冷 power shelf 轉成 800 VDC，每個 shelf 為 6x18.3 kW PSU[^14]。
- 進機櫃後仍先降回 54 VDC。電力經 125A 800 VDC 電纜送進 compute rack[^15]，櫃內以 800 VDC 轉 54 VDC power shelf 降壓，每個 shelf 為 6x15 kW PSU[^16]。
- 一座 Power Rack 可供兩櫃。Power Rack 可依 2:1 的 compute 對 power rack 比例配置[^17]。下一代 Power Rack 改 100% 液冷，BBU 與 power shelf 密度提高到每 RU 55 kW[^18][^19]。
- Option C 以標準 cluster 堆疊。標準 cluster 為 4.8 MW，由約 1.6 MW Power Center 以 4-to-make-3 冗餘組成[^20]。Option C 再以 20 MW Deployment Unit 為複製單位[^21]。
- 電壓選項有兩種。台達電並列 ±400VDC 與 800V 兩種 grid-to-chip 架構[^22]，NVIDIA 白皮書已收斂到 800 VDC[^7]。
- 直流保護是新課題。DC 系統有持續電弧、接地與故障切斷的挑戰，惟可藉 converter 限流與固態保護更快控制故障電流[^23]。Option B 初期 125A 分支以 MCCB 保護，清除時間可能達約 20 ms[^24]。

## 相關數字
- 單櫃功率（供電能力路線）：[[metrics/rack-power]]

## 相關公司
- 台達電：展示 HVDC CBU（EDLC）16kW 原型，符合 UL1973、UL810A[^25]，詳 [[companies/delta]]
- 光寶：[[companies/liteon]]
- 現行低壓架構見 [[topics/rack-power-delivery]]；供應鏈全貌見 [[topics/taiwan-supply-chain]]

## 研究判斷
- 我們認為高壓直流由側邊 Power Rack 先行，row 級與 data hall 級方案隨後跟上，過渡期交流與直流並存，電源廠須同時具備兩種產品。
- 我們認為導入高壓直流後，電源價值由櫃內 power shelf 往上游整流設備、直流保護元件與儲能移動，具整櫃與廠務級整合能力的業者較為受惠。
- 直流電弧保護、認證與標準仍在發展，我們認為大規模導入的時點取決於安規進度，早期出貨以試點與特定客戶為主。

## 出處
[^1]: nvidia-800vdc-wp|p6|"However, as rack power approaches and eventually exceeds practical low-voltage distribution limits, the future native 800 VDC rack architecture (Gen 4) is expected to provide a more scalable path forward by significantly reducing current, simplifying power delivery, and enabling continued compute density growth beyond the capabilities of traditional 54 VDC designs."
[^2]: delta-ocp-sst|p4|"Better Electricity Distribution • Limitation of the 50V rack bus • Limitation of existing 480Vac • HVDC distribution required"
[^3]: nvidia-800vdc-wp|p7|"Operating at 800 VDC significantly reduces current and shrinks the power distribution footprint compared to lower-voltage systems (e.g., 54 VDC). It also enables alignment between rack- and data hall-level architectures, minimizing power conversion stages and simplifying overall system design."
[^4]: delta-ocp-sst|p7|"480V AC* 1.53 m3 600V AC 0.98 m3 (36%↓) 800 DC, 2W 0.61 m3 (60%↓) ±400V DC, 3W 0.92 m3 (40%↓)"
[^5]: delta-ocp-sst|p7|"For Identical Cable Loss Per 2.5 MW Data Center Cell"
[^6]: delta-ocp-sst|p6|"• 1~1.5% higher efficiency @ full load • DC Bus provide RE/ESS integration capability"
[^7]: nvidia-800vdc-wp|p3|"It is important to emphasize that 800 VDC is not intended to replace existing 415/480 VAC systems, but rather to complement and coexist alongside them as an additional deployment option."
[^8]: nvidia-800vdc-wp|p6|"Figure 2 demonstrates the joint collaboration among Google, Microsoft, and NVIDIA announced during 2026 GTC Taipei."
[^9]: nvidia-800vdc-wp|p10|"Initially, the architecture supports approximately 660 kW per Power Rack and enables early adoption of 800 VDC while maintaining compatibility with existing AC facility infrastructure."
[^10]: nvidia-800vdc-wp|p14|"This approach introduces 800 VDC at cluster-level using centralized (end-of-row) rectification and row-level DC distribution."
[^11]: nvidia-800vdc-wp|p18|"targets centralized power blocks at approximately 4.8 MW and beyond, enabling direct data hall-level 800 VDC distribution through high-capacity DC switchboards and busway systems."
[^12]: nvidia-800vdc-wp|p11|"The Power Rack is entering production in Q3 2026."
[^13]: nvidia-800vdc-wp|p17|"The expected Option B deployment will be as soon as Q3 2027."
[^14]: nvidia-800vdc-wp|p12|"The 800 VDC power shelves are air-cooled with 6x18.3kW PSUs. These PSUs take AC and convert to 800 VDC."
[^15]: nvidia-800vdc-wp|p12|"The BBUs and PSUs then tie to a 125A 800 VDC cross cable used for connecting from the power rack into the compute rack."
[^16]: nvidia-800vdc-wp|p14|"Internal to the compute rack is an 800 VDC to 54 VDC power shelf with 6x15 kW PSUs."
[^17]: nvidia-800vdc-wp|p13|"it is also possible to power racks in a 2:1 compute to power rack ratio"
[^18]: nvidia-800vdc-wp|p14|"The next generation of power racks will transition to 100% liquid-cooled designs to minimize facility cooling needs driven by power rack density increases."
[^19]: nvidia-800vdc-wp|p14|"In addition, the BBU power density and power shelf density will continue to increase to 55kW per RU."
[^20]: nvidia-800vdc-wp|p19|"This aligns with the Option B deployment philosophy utilizing approximately 1.6 MW Power Centers configured in a 4-to-make-3 redundancy architecture, resulting in the same effective cluster power capacity at 4.8MW."
[^21]: nvidia-800vdc-wp|p20|"Option C is designed around a standardized 20 MW Deployment Unit (DU) consisting of four Scalable Units (SUs)."
[^22]: delta-ocp-sst|p6|"Grid-to-Chip Power Architectures ±400VDC or 800V"
[^23]: nvidia-800vdc-wp|p23|"While DC systems introduce unique challenges associated with sustained arcing, grounding, and fault interruption, they also enable faster fault current control through converter-limited architectures and emerging solid-state protection technologies."
[^24]: nvidia-800vdc-wp|p16|"At the 125A branch level, MCCBs can support initial tap can protection needs, although clearing time may be up to approximately 20 ms"
[^25]: delta-ocp-orv3-psu-shelf|p18|"HVDC CBU EDLC 16kW UL1973, UL810A compliance"
[^26]: nvidia-800vdc-wp|p23|"The next generation SST is expected to be launched toward 2029."
