# 紀錄

## 2026-11-27 ingest: iea-energy-ai-2025（第一篇，單獨進）
- 新增：sources/iea-energy-ai-2025、metrics/global-dc-electricity、topics/dc-electricity-demand、topics/grid-bottleneck
- 讀的頁：p14–15（Executive Summary）、p63–64（Global results）
- lint 第一次跑：1 個問題（第 1 項）。來源頁「可信度與口徑」寫了版本年份卻沒附引用，改寫成不含數字的說法後重跑

## 2026-11-27 lint 規則修正
- 故意在研究判斷放「大約要五年」測試，lint 沒抓到：第 5 項只認阿拉伯數字
- 改 tools/lint.py：加中文數字＋單位（五年、兩倍、三成）的比對
- 改完重跑，抓到我自己在 topics/grid-bottleneck 研究判斷寫的「一到兩年」，改成不含數字的說法
