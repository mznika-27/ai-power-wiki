---
type: topic
title: 電網瓶頸
updated: 2026-11-27
---
# 電網瓶頸


> 缺電主要卡在時間：資料中心蓋得快，輸電線、變壓器、電廠蓋得慢，新案又集中在已經很擠的電網區域。

## 重點
- 卡在併網時點。資料中心和發電專案都要排隊併網，流程冗長[^1]。IEA 估計電網風險不解決，約 20% 規劃中的資料中心專案可能延遲[^2]。
- 供給端建得慢。先進經濟體新建輸電線要四到八年，變壓器、電纜交期三年內倍增[^3]。燃氣電廠的渦輪機交期也拉長到好幾年，部分機組可能 2030 年以後才併網[^4]。
- 新案往既有聚落擠。美國開發中的資料中心有 50% 位於既有大型聚落[^5]，局部電網壓力高於全國平均，詳 [[topics/dc-electricity-demand]]。
- 彈性調度能緩解，但用得少。選址在電網寬裕的地方、彈性調度 server 和自備發電、儲能都有幫助，目前採用有限[^6]。AI 資料中心的資本密集度是鋁冶煉廠的 10 倍[^7]，降載的代價很高。

## 研究判斷
- 我們認為短期缺電主因為資料中心與電網、電廠的建置時間落差，高效率電源、液冷等能節省電網容量的設備需求可望受惠。
- 變壓器、開關設備交期拉長，電力設備端訂單能見度可望長於 AI server；自備發電與儲能等方案導入時點亦可能提前。

## 出處
[^1]: iea-energy-ai-2025|p15|"Grid connection queues for both supply and consumption projects, including data centres, are long and complex."
[^2]: iea-energy-ai-2025|p15|"we estimate that unless these risks are addressed, around 20% of planned data centre projects could be at risk of delays."
[^3]: iea-energy-ai-2025|p15|"Building new transmission lines can take four to eight years in advanced economies and wait times for critical grid components such as transformers and cables have doubled in the p ast three years ."
[^4]: iea-energy-ai-2025|p15|"Turbine deliveries for new gas -fired power plants now face lead times of several years , potentially delaying their commissioning beyond 2030."
[^5]: iea-energy-ai-2025|p15|"We find that 50% of data centres under development in the United States are in pre-existing large clusters, potentially raising risks of local bottlenecks."
[^6]: iea-energy-ai-2025|p15|"Key options to mitigate these risks include locating new data centres in areas of high power and grid availability, and operating either data centre servers or their onsite power generation and storage assets more flexibly. These strategies are still underexplored."
[^7]: iea-energy-ai-2025|p15|"An AI- focused data centre is 10 times more capital -intensive than an aluminium smelter"
