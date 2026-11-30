# 目錄

## 主題
- [[topics/dc-electricity-demand]]｜資料中心用電需求｜資料中心用電占比不高，但成長在加速，驅動力是 AI server 的單機功率；全球展望被供應鏈瓶頸壓住，美國依專案 pipeline 推估則大幅上修，壓力先出現在局部電網。
- [[topics/grid-bottleneck]]｜電網瓶頸｜缺電主要卡在時間：資料中心蓋得快，輸電線、變壓器、電廠蓋得慢，新電源併網排隊愈拉愈長，新案又集中在已經很擠的電網區域。
- [[topics/hvdc-800v]]｜800V 高壓直流（HVDC）｜機櫃功率逼近低壓配電上限，NVIDIA 帶頭改用高壓直流以降低電流、銅用量與轉換級數；過渡期先以側邊 Power Rack 接既有交流廠務，再往 row 級與 data hall 級直流配電推進，最上游接到 SST。
- [[topics/liquid-cooling]]｜液冷與 CDU｜單櫃功率上升後氣冷已到物理極限，GPU、CPU 改走 cold plate 液冷，CDU 成為液冷系統的核心；記憶體、網卡與電源的殘餘熱仍靠氣冷，氣液並存，連電源本身也開始液冷化。
- [[topics/rack-power-delivery]]｜現行機櫃供電（48–54V）｜現行 AI 機櫃由 power shelf 把交流轉成低壓直流，經 bus bar 送到各 tray；單櫃功率上升使 shelf 越做越大，AI 負載波動又帶出 BBU、CBU 等儲能需求，機櫃內已放不下，電源開始移到側邊 power rack。
- [[topics/rack-power-density]]｜單櫃功率密度｜單櫃功率一路往上的源頭在 NVLink：銅線傳輸距離有限，GPU 只能往同一櫃塞，旗艦機櫃由百 kW 級往 MW 級走，壓力往下傳到機櫃供電電壓與散熱方式。
- [[topics/solid-state-transformer]]｜固態變壓器（SST）｜SST 以功率半導體與高頻隔離取代傳統變壓器的銅鐵，可把中壓交流直接轉成高壓直流，是高壓直流架構往上游延伸的終點；目前商用品電壓等級不足，下一代產品仍在開發，短期 data hall 級直流仍以傳統變壓器加整流為主。
- [[topics/taiwan-supply-chain]]｜台灣電源與散熱供應鏈｜台廠在 AI 機櫃的供電與散熱兩端都有公開產品，電源端由台達電、光寶科從 power shelf、BBU 延伸到高壓直流 power rack 與 SST，散熱端的營收重心則由風扇移向水冷板、manifold、CDU 與熱交換器。

## 數字
- [[metrics/global-dc-electricity]]｜全球資料中心用電量｜最新值 415 TWh
- [[metrics/interconnection-queue]]｜美國併網排隊（發電與儲能）｜最新值 2,061 GW
- [[metrics/rack-power]]｜單櫃功率｜最新值 120 kW
- [[metrics/us-dc-electricity]]｜美國資料中心用電量｜最新值 177–192 TWh

## 公司
- [[companies/auras]]｜雙鴻（3324）
- [[companies/avc]]｜奇鋐（3017）
- [[companies/delta]]｜台達電（2308）
- [[companies/liteon]]｜光寶科（2301）

## 爭議
- [[disputes/2030-demand-outlook]]｜2030 年資料中心用電展望：IEA 全球維持 vs EPRI 美國上修

## 來源
- [[sources/delta-3q25-ir]]｜台達電 3Q25 法說會簡報
- [[sources/delta-gtc-2026-pr]]｜台達電 GTC 2026 新聞稿（800 VDC 電源、液冷與微電網）
- [[sources/delta-ocp-orv3-psu-shelf]]｜台達電 OCP 簡報《Considerations of Next Generation ORV3 PSU and Power Shelves》
- [[sources/delta-ocp-sst]]｜台達電 OCP 簡報《Solid-State-Transformers for AI/ML Datacenter Power Infrastructure》
- [[sources/epri-powering-intelligence-2026]]｜EPRI《Powering Intelligence 2026》
- [[sources/iea-energy-ai-2025]]｜IEA《Energy and AI》
- [[sources/iea-key-questions-2026]]｜IEA《Key questions on energy and AI》
- [[sources/lbnl-queued-up-2026]]｜LBNL《Queued Up: 2026 Edition》
- [[sources/liteon-gtc-2026-pr]]｜光寶科 GTC 2026 新聞稿（800 VDC 與 Vera Rubin 平台方案）
- [[sources/nvidia-800vdc-wp]]｜NVIDIA《800 VDC Architecture: Industry Alignment & Execution》
- [[sources/nvidia-dgx-gb200-hw]]｜NVIDIA DGX GB Rack Scale Systems User Guide：Hardware
- [[sources/technews-800vdc-ir-2026]]｜科技新報：台達電、光寶科第三季法說前瞻（800 VDC 進度）
- [[sources/tvbs-avc-2026]]｜TVBS World Taiwan：奇鋐、雙鴻領漲台灣 AI 散熱族群
- [[sources/vertiv-colo-ai-wp]]｜Vertiv《Transforming colocation facilities to meet demand for AI compute》
