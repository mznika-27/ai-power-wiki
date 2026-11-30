---
type: source
title: NVIDIA DGX GB Rack Scale Systems User Guide：Hardware
updated: 2026-11-30
url: https://docs.nvidia.com/dgx/dgxgb200-user-guide/hardware.html
published: 未標日期
ingested: 2026-11-30
---
# NVIDIA DGX GB Rack Scale Systems User Guide：Hardware

NVIDIA DGX GB 機櫃系統的使用手冊硬體章節（網頁），同頁涵蓋 DGX GB200 與 GB300，為單櫃實際耗電與現行 power shelf 配置的原廠出處[^1][^10]。

## 這份在講什麼
- 機櫃組成。DGX GB rack 由 compute tray、NVLink switch tray、銅纜 backplane、power shelf、bus bar 與液冷 manifold 組成[^2]。NVL72 每櫃 18 個 compute tray，每個 tray 含 2 顆 Grace CPU 與 4 顆 Blackwell GPU[^3]。
- 供電路徑。power whip 由 remote power panel 供電給 power shelf，機櫃內以 bus bar 配電[^4]。power shelf 把 AC 轉成標稱 50V-51V DC 送到各元件[^5]。
- 耗電與 shelf 配置。機櫃耗電約 120 kW[^6]。每個 power shelf 用 6 顆氣冷 5.5 kW PSU，共 8 個 shelf 做 N+N 冗餘，每 shelf 輸入功率 33 kW[^7]。
- 散熱。CPU 與 GPU 走 cold plate 液冷，網路與儲存等元件仍以風扇氣冷[^8]；液冷系統配有漏液偵測[^9]。

## 可信度與口徑
- 原廠手冊，120 kW 為約略的機櫃耗電值，屬實際耗電口徑[^6]。
- 供電段落寫的是 DGX GB rack system，沒有分開 GB200 與 GB300[^4][^10]。
- 33 kW 為每個 shelf 的輸入功率，N+N 冗餘下各 shelf 不會同時滿載，不能以 shelf 數乘 33 kW 推算機櫃功率[^7]。

## 使用注意
- 頁面未標日期；母線電壓寫標稱 50V-51V DC，Wiki 與其他來源的母線電壓統一寫成級距[^5]，見 [[topics/rack-power-delivery]]。

## 對研究的用處
- 單櫃實際耗電的最新值出處；PSU 顆數、shelf 數可用來推算現行機櫃的電源 content。

## 被哪些頁引用
- [[metrics/rack-power]]
- [[topics/rack-power-density]]
- [[topics/rack-power-delivery]]
- [[topics/liquid-cooling]]

## 出處
[^1]: nvidia-dgx-gb200-hw|p0|"DGX Grace Blackwell rack scale systems are rack scale solutions for graphics processing units (GPUs) connected by NVLink through the NVLink passive copper cable cartridge backplane."
[^2]: nvidia-dgx-gb200-hw|p0|"The complete DGX GB rack system comprises compute trays with one or two compute boards, NVLink switch trays, an NVLink passive copper cable backplane, power shelves, a bus bar, and liquid cooling manifolds."
[^3]: nvidia-dgx-gb200-hw|p0|"18x 1RU compute trays, each with 2 Grace CPUs and 4 Blackwell GPUs."
[^4]: nvidia-dgx-gb200-hw|p0|"The DGX GB rack system uses a bus bar structure to distribute power in the rack. Power whips energize power shelves from a remote power panel."
[^5]: nvidia-dgx-gb200-hw|p0|"The power shelves convert AC power into nominal 50V-51V DC output and distribute it through the bus bar to the rack components."
[^6]: nvidia-dgx-gb200-hw|p0|"The rack power consumption is approximately 120kW."
[^7]: nvidia-dgx-gb200-hw|p0|"The power shelf uses six air-cooled 5.5kW PSUs in eight power shelves that provide N+N redundancy and the required input power of 33kW per power shelf."
[^8]: nvidia-dgx-gb200-hw|p0|"The compute trays are cooled by liquid that runs up and down the rack through manifolds, then through the cold plates that are attached to the CPUs and the GPUs in the tray. The rest of the components like networking and storage devices are air cooled, which is pushed through the system by the fans."
[^9]: nvidia-dgx-gb200-hw|p0|"Leak detection in the DGX GB rack system’s liquid cooling system prevents damage to equipment, ensures system reliability and uptime, protects data integrity, and maintains safety."
[^10]: nvidia-dgx-gb200-hw|p0|"DGX GB300 Rack Configuration - Front view of four 72-GPU racks"
