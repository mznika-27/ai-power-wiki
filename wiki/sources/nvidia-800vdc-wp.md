---
type: source
title: NVIDIA《800 VDC Architecture: Industry Alignment & Execution》
updated: 2026-11-30
url: https://www.nvidia.com/en-us/data-center/technologies/800-vdc-architecture/
published: 2026（文件未標月日）
ingested: 2026-11-30
---
# NVIDIA《800 VDC Architecture: Industry Alignment & Execution》

NVIDIA 800 VDC 白皮書的續篇，第一版於 2025 年發表，本份重點由可行性評估轉向執行[^1][^2]。內容涵蓋 NVIDIA 機櫃供電路線、800 VDC 部署選項、SST 與直流保護。

## 這份在講什麼
- 機櫃供電路線逐代放大。Gen 1 power rack 最高 145 kW[^3]，Gen 2（Vera Rubin NVL72）每櫃 330 kW[^4]。Gen 3 導入 100% 液冷 power shelf，單一 rack position 最高 570 kW[^5]；未來 native 800 VDC compute rack 接近 1 MW[^6]。
- 800 VDC 與交流並存。800 VDC 定位為與既有 415/480 VAC 並存的額外部署選項[^7]，Option A 讓按交流設計的機房也能接 800 VDC 輸入機櫃並配 BBU[^8]。
- 時程由機櫃級往 data hall 級推進。Power Rack 預計 2026 年第三季量產[^9]，Option B 最快 2027 年第三季部署[^10]；下一代 SST 約 2029 年推出[^11]。
- SST 電壓等級仍待開發。商用 SST 多為 15kV 級輸入，hyperscale 常用 34.5kV 中壓，需在絕緣、保護、散熱與併網上再開發[^12]。
- 直流保護是新課題。DC 系統有持續電弧、接地與故障切斷的挑戰，惟可藉 converter 限流與固態保護更快控制故障電流[^13]。

## 可信度與口徑
- NVIDIA 自家路線圖，kW 數字多為 power rack／power shelf 的供電能力（support up to、rack power capability），不等於 compute rack 實際耗電[^3][^4]。
- Gen 1 對應哪一代 GPU 文件未寫明；Gen 2 明寫 Vera Rubin NVL72[^3][^4]。
- 本份對 800 VDC 與 54 VDC 的比較只有定性說法，沒有電流、用銅的量化數字[^14]。
- 量產與部署時程皆為 NVIDIA 預期[^9][^10]。

## 使用注意
- 570 kW 指單一 rack position 的 power shelf 供電能力[^5]；Option A 側邊 Power Rack 初期約 660 kW，可依 2:1 供兩櫃 compute rack，屬 power rack 容量[^15][^16]。
- 接近 1 MW 屬展望[^6]。

## 對研究的用處
- 機櫃供電能力路線、高壓直流部署選項與時程的一手出處；電源廠的 power shelf、power rack、BBU 規格可從這份對照。

## 被哪些頁引用
- [[metrics/rack-power]]
- [[topics/rack-power-density]]
- [[topics/rack-power-delivery]]
- [[topics/hvdc-800v]]
- [[topics/solid-state-transformer]]
- [[topics/liquid-cooling]]

## 出處
[^1]: nvidia-800vdc-wp|p3|"The initial 800 VDC white paper, published in October 2025, established the technical rationale and feasibility of transitioning to 800 VDC distribution to address these challenges."
[^2]: nvidia-800vdc-wp|p4|"This document reflects a transition from conceptual evaluation to coordinated execution."
[^3]: nvidia-800vdc-wp|p7|"The Gen 1 power racks support up to 145 kW utilizing 60A power whips in an 8 to make 6 configuration."
[^4]: nvidia-800vdc-wp|p7|"The Gen 2 newly released power architecture with Vera Rubin NVL72 increases the rack power capability to 330 kW per rack with both AC input and DC input options."
[^5]: nvidia-800vdc-wp|p7|"Gen 3 introduces 100% liquid-cooled power shelves which can support up to 570kW in a single rack position."
[^6]: nvidia-800vdc-wp|p20|"This architecture can efficiently support current NVL72 deployments while maintaining readiness for future native 800 VDC compute racks approaching 1 MW."
[^7]: nvidia-800vdc-wp|p3|"It is important to emphasize that 800 VDC is not intended to replace existing 415/480 VAC systems, but rather to complement and coexist alongside them as an additional deployment option."
[^8]: nvidia-800vdc-wp|p8|"Option A enables 800 VDC input racks in facilities designed for AC and enables BBUs"
[^9]: nvidia-800vdc-wp|p11|"The Power Rack is entering production in Q3 2026."
[^10]: nvidia-800vdc-wp|p17|"The expected Option B deployment will be as soon as Q3 2027."
[^11]: nvidia-800vdc-wp|p23|"The next generation SST is expected to be launched toward 2029."
[^12]: nvidia-800vdc-wp|p22|"However, most commercially available SST platforms today remain focused on approximately 15kV-class input systems. Since many hyperscale AI Factory deployments utilize 34.5kV medium-voltage distribution, additional development is required to address insulation coordination, protection, thermal management, and utility interconnection requirements at higher voltage levels."
[^13]: nvidia-800vdc-wp|p23|"While DC systems introduce unique challenges associated with sustained arcing, grounding, and fault interruption, they also enable faster fault current control through converter-limited architectures and emerging solid-state protection technologies."
[^14]: nvidia-800vdc-wp|p7|"Operating at 800 VDC significantly reduces current and shrinks the power distribution footprint compared to lower-voltage systems (e.g., 54 VDC)."
[^15]: nvidia-800vdc-wp|p10|"Initially, the architecture supports approximately 660 kW per Power Rack and enables early adoption of 800 VDC while maintaining compatibility with existing AC facility infrastructure."
[^16]: nvidia-800vdc-wp|p13|"it is also possible to power racks in a 2:1 compute to power rack ratio"
