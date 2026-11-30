# 證據卡：topics/hvdc-800v（自動從 Wiki 句子切出，一個註腳群一張卡）

C160｜低壓配電碰到上限。機櫃功率接近並超過低壓配電的實務上限後，NVIDIA 預期以 Gen 4 native 800 VDC 機櫃架構大幅降低電流，延續 54 VDC 設計撐不住的密度成長｜topics/hvdc-800v｜^1
C161｜台達電亦指出 50V rack bus 與 480Vac 皆已到極限，需要 HVDC 配電｜topics/hvdc-800v｜^2
C162｜降電流即省銅、省空間、省轉換級數。800 VDC 相對 54 VDC 大幅降低電流、縮小配電體積，並減少電源轉換級數｜topics/hvdc-800v｜^3
C163｜台達電試算每 2.5 MW data center cell、同等線損下，800V 直流兩線制的用銅比 480V AC 少 60%｜topics/hvdc-800v｜^4^5
C164｜效率亦較高。台達電估 HVDC 架構滿載效率高 1~1.5%，DC bus 亦便於整合再生能源與儲能｜topics/hvdc-800v｜^6
C165｜先與交流並存。NVIDIA 定位 800 VDC 與既有 415/480 VAC 系統並存，作為額外部署選項｜topics/hvdc-800v｜^7
C166｜Google、Microsoft 與 NVIDIA 已在 2026 GTC Taipei 宣布合作推動｜topics/hvdc-800v｜^8
C167｜部署由機櫃級往 data hall 級擴大。Option A 在 compute rack 旁放 Power Rack，初期每座約 660 kW，沿用既有交流廠務｜topics/hvdc-800v｜^9
C168｜Option B 在 row 尾設 Power Center 集中整流｜topics/hvdc-800v｜^10
C169｜Option C 以約 4.8 MW 的 power block 做 data hall 級直流配電｜topics/hvdc-800v｜^11
C170｜時程分段推進。Power Rack 預計 2026 年第三季量產｜topics/hvdc-800v｜^12
C171｜Option B 最快 2027 年第三季部署｜topics/hvdc-800v｜^13
C172｜下一代 SST 約 2029 年推出｜topics/hvdc-800v｜^26
C173｜Option A 在 power rack 轉 800 VDC。Power Rack 以交流進線，由氣冷 power shelf 轉成 800 VDC，每個 shelf 為 6x18.3 kW PSU｜topics/hvdc-800v｜^14
C174｜電力經 125A 800 VDC 電纜送進 compute rack｜topics/hvdc-800v｜^15
C175｜櫃內以 800 VDC 轉 54 VDC power shelf 降壓，每個 shelf 為 6x15 kW PSU｜topics/hvdc-800v｜^16
C176｜一座 Power Rack 可供兩櫃。Power Rack 可依 2:1 的 compute 對 power rack 比例配置｜topics/hvdc-800v｜^17
C177｜下一代 Power Rack 改 100% 液冷，BBU 與 power shelf 密度提高到每 RU 55 kW｜topics/hvdc-800v｜^18^19
C178｜Option C 以標準 cluster 堆疊。標準 cluster 為 4.8 MW，由約 1.6 MW Power Center 以 4-to-make-3 冗餘組成｜topics/hvdc-800v｜^20
C179｜Option C 再以 20 MW Deployment Unit 為複製單位｜topics/hvdc-800v｜^21
C180｜電壓選項有兩種。台達電並列 ±400VDC 與 800V 兩種 grid-to-chip 架構｜topics/hvdc-800v｜^22
C181｜NVIDIA 白皮書已收斂到 800 VDC｜topics/hvdc-800v｜^7
C182｜直流保護是新課題。DC 系統有持續電弧、接地與故障切斷的挑戰，惟可藉 converter 限流與固態保護更快控制故障電流｜topics/hvdc-800v｜^23
C183｜Option B 初期 125A 分支以 MCCB 保護，清除時間可能達約 20 ms｜topics/hvdc-800v｜^24
C184｜台達電：展示 HVDC CBU（EDLC）16kW 原型，符合 UL1973、UL810A｜topics/hvdc-800v｜^25
