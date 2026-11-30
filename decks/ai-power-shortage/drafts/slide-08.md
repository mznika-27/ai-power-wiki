---
slide: 8
title: 現行 AI 機櫃怎麼供電
layout: flow
kicker: 4｜機櫃供電
---
1. Remote power panel：供電給 power whip {C152}
2. Power whip：480 VAC 送進機櫃 {C138}
3. Power shelf：櫃內轉成 50V 級直流 {C139}{C140}
4. Bus bar：配電到各元件 {C152}

- NVIDIA 現行基準：480 VAC 配電、100A AC power whip、4-to-make-3 冗餘 {C138}
- DGX GB rack 共 8 個 power shelf 做 N+N 冗餘，每個 shelf 用 6 顆 5.5 kW PSU {C142}
- shelf 越做越大：台達電 ORV3 由 33 kW 提高到 72 kW，輸入由 2x 30A 改為 2x 60A {C143}{C145}
- NVIDIA 為 Vera Rubin 開發 AC 轉 54 VDC 的 110 kW power shelf {C144}
- 低壓需要大電流，損耗、發熱與線材變粗，最後限制機櫃功率密度 {C153}

→ 原因｜低壓配電要靠大電流撐功率，損耗、發熱與線材都跟著放大。
→ 影響｜shelf 功率與電流規格一路放大，連接方式改用 busbar，電源廠的單櫃 content 提高。
→ 追蹤｜新平台 power shelf 的功率規格與每櫃 shelf 數量。
