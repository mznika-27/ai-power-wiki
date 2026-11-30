# nvidia-dgx-gb200-hw

## 基本資訊
- 發布單位：NVIDIA，《NVIDIA DGX GB Rack Scale Systems User Guide》Hardware 章節（網頁，p0）。
- 發布時間：頁面未寫日期。
- 口徑：產品使用手冊。頁面同時涵蓋 DGX GB200 與 GB300，供電段落寫的是「DGX GB rack system」，沒有分開 GB200 與 GB300。

## 證據
- E1｜DGX GB 機櫃組成：compute tray、NVLink switch tray、銅纜 backplane、power shelf、bus bar、液冷 manifold｜p0｜"The complete DGX GB rack system comprises compute trays with one or two compute boards, NVLink switch trays, an NVLink passive copper cable backplane, power shelves, a bus bar, and liquid cooling manifolds."
- E2｜NVL72 每櫃 18 個 1RU compute tray，每個 2 顆 Grace CPU＋4 顆 Blackwell GPU｜p0｜"18x 1RU compute trays, each with 2 Grace CPUs and 4 Blackwell GPUs."
- E3｜每櫃 9 個 1RU NVLink switch tray，另有 2 台管理用 TOR switch｜p0｜"9x 1RU NVLink switch trays. 2x TOR Switches for management."
- E4｜CPU、GPU 走 cold plate 液冷，網路與儲存等其餘元件仍靠風扇氣冷｜p0｜"The compute trays are cooled by liquid that runs up and down the rack through manifolds, then through the cold plates that are attached to the CPUs and the GPUs in the tray. The rest of the components like networking and storage devices are air cooled, which is pushed through the system by the fans."
- E5｜機櫃用 bus bar 配電，power whip 從 remote power panel 供電給 power shelf｜p0｜"The DGX GB rack system uses a bus bar structure to distribute power in the rack. Power whips energize power shelves from a remote power panel."
- E6｜Power shelf 把 AC 轉成標稱 50V-51V DC，經 bus bar 送到各元件｜p0｜"The power shelves convert AC power into nominal 50V-51V DC output and distribute it through the bus bar to the rack components."
- E7｜機櫃耗電約 120kW｜p0｜"The rack power consumption is approximately 120kW."
- E8｜每個 power shelf 6 顆氣冷 5.5kW PSU，共 8 個 shelf，N+N 冗餘，每 shelf 輸入功率 33kW｜p0｜"The power shelf uses six air-cooled 5.5kW PSUs in eight power shelves that provide N+N redundancy and the required input power of 33kW per power shelf."
- E9｜NVLink switch 系統在 1U 內提供 57.6 Tbps 全雙工頻寬｜p0｜"The NVLink switch system delivers an unprecedented 57.6 terabits per second (Tbps) of full duplex bandwidth for the fifth-generation NVLink in a 1U design."
- E10｜液冷系統配有漏液偵測｜p0｜"Leak detection in the DGX GB rack system’s liquid cooling system prevents damage to equipment, ensures system reliability and uptime, protects data integrity, and maintains safety."

## 口徑注意
- 120kW 是「rack power consumption」約略值，屬耗電口徑，非 TDP 或供電上限；適用 DGX GB rack（頁面未區分 GB200／GB300）。
- 33kW 是每個 power shelf 的「required input power」（輸入），N+N 冗餘代表 8 個 shelf 不會同時滿載供電，不可把 shelf 數乘 33kW 當機櫃功率。
- PSU 為氣冷，計算元件為液冷；液冷只覆蓋 CPU／GPU cold plate。
- 母線電壓寫「nominal 50V-51V DC」。

## 可能的矛盾
- 單櫃功率：本頁約 120kW（耗電）vs nvidia-800vdc-wp Gen 1 power rack 最高 145 kW（供電能力）。口徑不同。
- 單櫃功率：本頁 120kW vs vertiv-colo-ai-wp 參考設計涵蓋 10 kW 到 140 kW 以上、AI pod 平均 multi-node density 100–250 kW（展望），口徑不同。
- 母線電壓：本頁 50V-51V；NVIDIA 白皮書 54 VDC；Delta 簡報 50V。
- Shelf 功率：本頁每 shelf 輸入 33kW；ocp-orv3-psu-shelf HPR shelf 輸出 33kW（同為 5.5kW 級 PSU）。

## 提到的公司
- NVIDIA｜DGX GB 系統原廠，NVLink、ConnectX、BlueField 皆為 NVIDIA 產品｜p0｜"An NVL72 rack is an NVIDIA rack with 72-GPU NVL domains."
- 台灣公司：頁面未點名。
