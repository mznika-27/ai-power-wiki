---
type: topic
title: 電網瓶頸
updated: 2026-11-27
---
# 電網瓶頸

## 重點
- **缺的是接點，不只是電。** 資料中心和發電專案都要排隊併網，流程又長又複雜[^1]；在電網問題沒解決的情況下，約 20% 規劃中的資料中心專案有延遲風險[^2]。所以「有沒有電」常常變成「能不能在需要的時間點接上電網」。
- **時間錯配。** 先進經濟體蓋一條新輸電線要四到八年，變壓器、電纜等關鍵設備的交期三年內翻倍[^3]，燃氣電廠的渦輪機交期也拉長到好幾年，可能延到 2030 年以後才併網[^4]。資料中心的建置速度遠快於這些，供給端追不上。
- **集中加劇壓力。** 美國開發中的資料中心有一半蓋在既有的大型聚落[^5]，同一個電網區域短時間湧入大量負載，比全球平均數字反映的更緊，見 [[topics/dc-electricity-demand]]。
- **彈性是被低估的解法。** 把資料中心蓋在電網寬裕的地方、讓 server 或自備發電與儲能彈性調度，可以緩解瓶頸，但這些做法還很少被用[^6]；AI 資料中心的資本密度是鋁冶煉廠的十倍，降載本身很貴[^7]。

## 研究判斷
- 缺電的本質是時間差：資料中心蓋得快，電網和電廠蓋得慢，所以短期最有價值的是能「省電、省電網容量」的設備，例如效率更高的電源、讓同一接點放更多算力的液冷。
- 變壓器、開關設備交期拉長，代表電力設備端的訂單能見度會比 AI server 本身更長；自備發電、儲能這類「不等電網」的方案會被迫提前。

## 出處
[^1]: iea-energy-ai-2025|p15|"Grid connection queues for both supply and consumption projects, including data centres, are long and complex."
[^2]: iea-energy-ai-2025|p15|"we estimate that unless these risks are addressed, around 20% of planned data centre projects could be at risk of delays."
[^3]: iea-energy-ai-2025|p15|"Building new transmission lines can take four to eight years in advanced economies and wait times for critical grid components such as transformers and cables have doubled in the p ast three years ."
[^4]: iea-energy-ai-2025|p15|"Turbine deliveries for new gas -fired power plants now face lead times of several years , potentially delaying their commissioning beyond 2030."
[^5]: iea-energy-ai-2025|p15|"We find that 50% of data centres under development in the United States are in pre-existing large clusters, potentially raising risks of local bottlenecks."
[^6]: iea-energy-ai-2025|p15|"Key options to mitigate these risks include locating new data centres in areas of high power and grid availability, and operating either data centre servers or their onsite power generation and storage assets more flexibly. These strategies are still underexplored."
[^7]: iea-energy-ai-2025|p15|"An AI- focused data centre is 10 times more capital -intensive than an aluminium smelter"
