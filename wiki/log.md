# 紀錄

## 2026-11-27 ingest: iea-energy-ai-2025（第一篇，單獨進）
- 新增：sources/iea-energy-ai-2025、metrics/global-dc-electricity、topics/dc-electricity-demand、topics/grid-bottleneck
- 讀的頁：p14–15（Executive Summary）、p63–64（Global results）
- lint 第一次跑：1 個問題（第 1 項）。來源頁「可信度與口徑」寫了版本年份卻沒附引用，改寫成不含數字的說法後重跑

## 2026-11-27 lint 規則修正
- 故意在研究判斷放「大約要五年」測試，lint 沒抓到：第 5 項只認阿拉伯數字
- 改 tools/lint.py：加中文數字＋單位（五年、兩倍、三成）的比對
- 改完重跑，抓到我自己在 topics/grid-bottleneck 研究判斷寫的「一到兩年」，改成不含數字的說法

## 2026-11-27 格式改版：出處改成註腳，內容改成論點式（我的回饋）
- 我的回饋：「每一句後面括號來源很不好」「每一句都沒什麼內涵」
- 改法：正文只留 [^n] 註腳，原句集中到每頁最後的「出處」；重點改成「粗體論點＋因果＋數字」，不再一句一數字
- lint 跟著改：改讀註腳格式；新增「句子裡的數字要在它引用的原句裡找得到」
- 新檢查第一次跑就抓到 3 個真的錯：945、100 GW／225 GW／1.8 倍、8 顆加速器這幾個數字寫進句子，卻引用了不含這些數字的原句 → 補註腳
- 另一個誤判：PDF 行尾「AI-」斷行，正規化把連字號吃掉導致原句對不上 → 比對時一律忽略連字號
- 注意：上一個 commit 在 lint 還有 1 個問題時就送出了，違反「全過才 commit」。這次補上 lint 修正並重跑全過

## 2026-11-27 用字去 AI 腔（我的回饋）
- 我的回饋：「用字遣詞請去 AI 話」
- 改法：重寫 4 頁正文，改成研究報告的寫法（直接寫判斷、惟／亦接續、研究判斷用「我們認為」），拿掉粗體標語和「不是…而是」「不只是」這類句型
- lint 第 6 項加上 AI 腔句型檢查；拿改寫前的舊版頁面測試，抓到 7 個：粗體標語、「不只是台數」、「換句話說」等；「…是主角，不是配角」這種先肯定再否定的句型沒抓到，之後靠人工看

## 2026-11-30 批次 ingest：其餘 14 份（Q5 的折衷：第一篇確認格式後批次進）
- 流程：3 個 agent 平行讀 raw 寫證據筆記（staging/，每條附頁碼與原句）→ 暫停問我 5 個口徑矛盾（決定記在 interview.md）→ 3 個 agent 依主題分工寫頁 → lint
- ingest: delta-3q25-ir
- ingest: delta-gtc-2026-pr
- ingest: delta-ocp-orv3-psu-shelf
- ingest: delta-ocp-sst
- ingest: epri-powering-intelligence-2026
- ingest: iea-key-questions-2026
- ingest: lbnl-queued-up-2026
- ingest: liteon-gtc-2026-pr
- ingest: nvidia-800vdc-wp
- ingest: nvidia-dgx-gb200-hw
- ingest: technews-800vdc-ir-2026
- ingest: tvbs-avc-2026
- ingest: vertiv-colo-ai-wp
- 新增主題頁：rack-power-density、rack-power-delivery、hvdc-800v、solid-state-transformer、liquid-cooling、taiwan-supply-chain；改寫 dc-electricity-demand、grid-bottleneck
- 新增數字頁：us-dc-electricity、interconnection-queue、rack-power；爭議頁：2030-demand-outlook；公司頁：delta、liteon、avc、auras
- 來源更正：兩份原以為是 OCP 官方規格的檔案，其實是台達電在 OCP 的簡報，改名 delta-ocp-*
- 台達電 3Q25 法說簡報只有財務數字、沒有資料中心產品描述，撐不起台灣供應鏈段 → 加抓台達電、光寶新聞稿、科技新報、TVBS 共 4 份公開資料
- lint 誤判：agent 回報「30 1200」被併成一個數字、型號 GB200 被抽出數字；我試改數字正規化反而讓 11 處原本正確的引用失敗，改回原規則，改由寫頁時換用不會誤判的原句

## 2026-11-30 簡報忠實度審查退回 Wiki 一處
- topics/solid-state-transformer：原寫「台達電的中頻變壓器達 10 kW/L」。審查 AI 追到 raw p10，發現那是 MFT 挑戰頁上 50 Hz 對 <100 kHz 的一般比較，不是台達電的產品規格，主詞寫錯。改成「台達電簡報的比較中…中頻變壓器可達 10 kW/L」。數字比對抓不到這種錯（數字都對），只有讀語意的審查抓得到。
- 更正（2026-11-30）：上面批次 ingest 那筆寫「讓 11 處原本正確的引用失敗」不準。回查當時的 lint 輸出，改規則後第 2 項的問題由 2 個變成 11 個，新增的誤判是 9 個。

## 2026-11-30 簡報第二輪審查退回 Wiki
- topics/rack-power-delivery：原寫 Option A「把 power shelf 與 BBU 放到 compute rack 旁」，引用的原句只有 BBU 規格。補 raw p10「positioned adjacent to compute racks」與 p12「option without BBUs」兩個註腳，改寫成 BBU 為選配。
- topics/dc-electricity-demand：論點句「成長主要來自 AI server 單機功率」「總量照樣翻倍」講太滿，「近半」漏了資料中心範圍和預估，三處改寫。
- topics/liquid-cooling：「殘餘熱仍需氣冷」原句沒講，改成多數機房與氣冷並用。
- companies/avc：「規模最大」原文是媒體用語，改成媒體稱龍頭。
