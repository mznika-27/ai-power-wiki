# iea-key-questions-2026
## 基本資訊
- 發布單位：International Energy Agency（IEA），簡報 "Key questions on energy and AI"，場次標題 "Powering the Digital Economy: Turning Data Center Growth into Energy Transition Opportunity"，講者 Natalie Kauf。
- 發布時間：2026-06-11（p2）。
- 口徑：全球；2025 年為實際成長率，2030／2035 為 IEA central outlook 預測。全份是 14 頁投影片，文字只有標題與圖表標籤，絕對值（TWh、PUE）幾乎都只在圖表座標軸上，沒有寫成句子。

## 證據
- E1｜五家科技公司的 capex（多數投向資料中心）已超過全球油氣生產投資；資料中心用電 2025 年成長近 20%｜p3｜"Capital expenditure from just five technology companies – largely on data centres – is now larger than global investment in oil and natural gas production; data centre electricity demand grew by almost 20% in 2025."
- E2｜IEA 2030 年資料中心用電 central outlook 大致維持 2025 年報告的軌跡，原因是能源與科技供應鏈瓶頸壓住近期展望｜p5｜"our central data centre demand outlook to 2030 remains close to the trajectory set out in our 2025 report, as bottlenecks in energy and technology supply chains constrain the near-term outlook."
- E3｜資料中心部署面臨的實體瓶頸｜p5｜"AI is hitting real-world speed bumps"
- E4｜瓶頸時程圖列出的六項：gas turbine、變壓器、併網、新輸電線、記憶體、先進封裝（圖上未逐項標年數）｜p5｜"Gas turbines Transformers Grid connection New transmission lines Memory Advanced packaging"
- E5｜模型與硬體能效進步速度超過能源史上任何技術，故用電成長預測要靠 AI agent 這類新使用模式撐起｜p6｜"The efficiency of models and hardware is improving faster than any energy technology in energy history; the level of investments and projected electricity consumption implies surging growth in new modes, like AI agents"
- E6｜單純文字生成耗電極低，用電成長的主力在其他模式｜p6｜"Simple text generation consumes so little energy that today’s data centre electricity consumption could generate more text than the entire global adult population together could read in a year"
- E7｜每次查詢耗能（Wh）圖把 Agentic 與 Text gen 並列，Agentic 用另一個量級的座標軸｜p7｜"Energy intensity per query (Wh) Text gen 15 30 45 60 Agentic"
- E8｜AI-optimised 資料中心主導產業用電成長，其特殊用電需求逼著電力設備與供應鏈加速演進｜p8｜"AI-optimised data centres drive electricity demand growth from the sector; their unique power needs are pushing electrical technologies and supply chains to evolve at unprecedented speeds."
- E9｜AI 資料中心更耗電、電力系統更複雜（圖上標 3X 與 +40%，未說明分母）｜p8｜"AI data centres are more power hungry and complex 3X +40%"
- E10｜美國 21 座興建中大型 AI 資料中心有 19 座距離人口 100 000 以上城市 65 km 內｜p9｜"19 of the 21 large AI data centres under construction in the United States are within 65 km of a city with a population of at least 100 000."
- E11｜科技業仍是最大的企業 renewables PPA 買家，並帶頭簽既有核電與 SMR、電池的 offtake｜p10｜"The tech sector continues to be the largest corporate procurer of renewables PPAs, but has also led the way in contracting existing nuclear and signing offtake agreements with novel technologies like SMRs and batteries"
- E12｜負載成長與電氣化加上部分地區資料中心需求，帶動 gas turbine 訂單暴增；onsite 發電興趣升高但仍有疑問｜p11｜"A generalised trend of load growth and electrification, combined with data centre demand in some regions, has led to a surge in turbine orders; there is growing interest in onsite projects, but questions remain."
- E13｜美國資料中心 onsite 天然氣發電專案 pipeline 合計 47 GW（含開發中與提案）｜p11｜"Pipeline of onsite natural gas power projects for data centres in the United States Total = 47 GW"
- E14｜負載成長不一定推升單位電價，惟資料中心有特殊挑戰｜p12｜"Load growth does not necessarily raise per unit prices, but data centres present specific challenges;"
- E15｜負載率與容量利用率是決定電力成本的關鍵｜p12｜"Load factors and capacity utilisation play a key role in determining costs"
- E16｜IEA 新模型顯示 AI 帶動 GDP 成長，不會讓能源需求等比例增加｜p13｜"New IEA modelling shows that an AI-driven GDP boost would not lead to a proportional increase in energy demand;"

## 口徑注意
- 全份為投影片，文字裡沒有 2025 年資料中心用電 TWh 絕對值、2030 年預測值、PUE、地區別占比；這些只出現在圖表座標軸（例如 p5 用電圖軸刻度 400–1 600 TWh、p8 軸刻度 250–500 TWh），不能當成數字引用。要用絕對值仍得回 iea-energy-ai-2025。
- E1 的「almost 20%」是用電量成長率；p3 同頁圖上另有「+17%」標籤，未說明是哪個序列，不要混用。
- E9 的「3X」「+40%」只是圖示標籤，沒寫分母（單位功率？用電量？2025→2030？），不可拿來寫成事實。
- E13 的 47 GW 是美國 onsite 天然氣「專案 pipeline」（Under active development＋Proposed），屬容量，跟用電量 TWh 不同。
- 沒說明是否含加密貨幣挖礦；iea-energy-ai-2025 的資料中心口徑另需對照。
- 「AI-optimised」與「Conventional」的分類定義本份沒寫。

## 可能的矛盾
- 2025 年成長率：本份說 2025 年資料中心用電成長「almost 20%」（E1），iea-energy-ai-2025 p14 寫 2017 年以來年增約 12%（"Globally, data centre electricity consumption has grown by around 12% per year since 2017"）。兩者期間不同（單年 vs 長期平均），惟顯示 2025 年明顯加速，數字頁要分開列。
- 2030 年預測：IEA 2025 版 2030 年 945 TWh（Base Case），本份只說 central outlook「remains close to」2025 年報告軌跡（E2），沒給新數字。不能把 945 TWh 當成 2026 版的值，也不能說 2026 版已下修或上修。
- 本份把 2030 年預測維持不變的理由歸於供應鏈瓶頸（E2、E4），EPRI 2026 美國口徑卻比 2024 年版上修約 60%（見 epri-powering-intelligence-2026 E3）。一邊是全球、central case 且受瓶頸壓抑，一邊是美國、依專案 pipeline 推估，方向差異要在爭議頁說明。
