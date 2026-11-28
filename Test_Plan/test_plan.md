
# Cortex-M7 Sensor Data Transmission - Test Plan

## 1. Test Objective

**我的原文:** 本次測試旨在驗證M7開發版是否能夠接收到SHT20感測到的溫溼度，並將溫溼度通過ESP01S傳送到thingspeak，確保監測環境溫濕度並傳送到雲端做記錄的功能可以正常運行。

**修改後的:**
本次測試旨在驗證 Cortex-M7 開發板是否能夠透過 I2C 正常讀取 SHT20 感測器的溫度與濕度資料，並透過 UART 將資料傳送至 ESP-01S，再由 ESP-01S 透過 Wi-Fi 上傳至 ThingSpeak 雲端平台，確保環境溫濕度監測與雲端資料記錄功能能夠正常運作。

## 2. Test Scope

### 2.1 In Scope

本次測試範圍包含以下項目：

1. **I2C Sensor Reading**
   - 驗證 Cortex-M7 是否能透過 I2C 正常讀取 SHT20 的溫度與濕度資料。

2. **UART / USB COM Port Output**
   - 驗證 Cortex-M7 是否能透過 UART 將感測資料傳送至 CH340，再由 CH340 轉換為 USB 通訊，輸出至 PC COM Port。

3. **UART Communication**
   - 驗證 Cortex-M7 是否能透過 UART 正常傳送感測資料至 ESP-01S。

4. **Wi-Fi Connection**
   - 驗證 ESP-01S 是否能成功連接 Wi-Fi。

5. **Cloud Data Transmission**
   - 驗證 ESP-01S 是否能將感測資料成功上傳至 ThingSpeak。

6. **Periodic Data Update**
   - 驗證系統是否能依照預期週期更新溫度與濕度資料。

### 2.2 Out of Scope

本次測試不包含以下項目：

1. **Sensor Accuracy Verification**
   - 不驗證 SHT20 的溫度與濕度測量精度是否符合原廠規格。
   - 原因：本次測試主要驗證資料傳輸流程，未規劃使用標準溫濕度儀器進行精度比對。

2. **Cortex-M7 Performance Testing**
   - 不測試 Cortex-M7 的最高運算效能。
   - 原因：本次測試不以 CPU 效能為目標。

3. **Cloud Service Reliability**
   - 不驗證 ThingSpeak 雲端平台本身的服務可靠性。
   - 原因：本次測試主要驗證裝置端的資料上傳功能。

## 3. Test Environment

### 3.1 Hardware

| Component | Model / Specification | Function |
|---|---|---|
| MCU Development Board | Cortex-M7 (STM32H743) | Read sensor data and control data transmission |
| Temperature / Humidity Sensor | SHT20 | Measure temperature and humidity |
| USB-to-UART Converter | CH340 | Convert UART signals to USB communication |
| Wi-Fi Module | ESP-01S (ESP8266) | Connect to Wi-Fi and upload sensor data |
| PC | Windows 11 Computer | Run development and testing tools |

### 3.2 Hardware Connections

| Connection | Interface | Purpose |
|---|---|---|
| SHT20 ↔ Cortex-M7 | I2C | Sensor data communication |
| Cortex-M7 ↔ CH340 | UART | Transfer debugging messages |
| CH340 ↔ PC | USB | Transfer serial data to PC COM Port |
| Cortex-M7 ↔ ESP-01S | UART | Transfer sensor data |
| ESP-01S ↔ ThingSpeak | Wi-Fi / Internet | Upload sensor data to cloud |

### 3.3 Software

| Software | Version | Function |
|---|---|---|
| Keil µVision | V5.43.1.0 (user-reported) | Firmware development and programming |
| MobaXterm | Not confirmed | Monitor COM Port output |
| Windows | Windows 11 | Operating system |
| ThingSpeak | Cloud platform | Receive and store sensor data |
| Cortex-M7 Firmware | Not confirmed | Execute sensor reading and data transmission |

## 4. Test Strategy

### 4.1 Normal Testing

- 驗證 Cortex-M7 是否能正常讀取 SHT20 的溫度與濕度資料。
- 驗證 Cortex-M7 是否能透過 UART 將資料傳送至 CH340，並經由 USB 輸出至 PC COM Port。
- 驗證 Cortex-M7 是否能透過 UART 將資料傳送至 ESP-01S。
- 驗證 ESP-01S 是否能成功連接 Wi-Fi 並上傳資料至 ThingSpeak。

### 4.2 Abnormal Testing

- 測試 SHT20 未連接時，系統是否能適當處理讀取失敗。
- 測試 Cortex-M7 與 ESP-01S 之間的 USART6 通訊中斷時，系統是否能適當處理通訊異常。
- 測試 Wi-Fi 中斷時，ESP-01S 是否能適當處理連線失敗。

### 4.3 Boundary Testing

- 測試感測器規格允許的溫度與濕度邊界條件。
- 測試 UART 資料長度接近接收緩衝區容量時的處理情況。

### 4.4 Reliability Testing

- 連續執行系統，觀察是否發生當機或停止更新。
- 重複執行資料傳輸，統計成功與失敗次數。
- 觀察長時間運作時資料更新是否穩定。

## 5. Test Schedule

| 項目 | 預計工作內容 |
|---|---|
| Test Plan | 完成測試計畫文件 |
| Test Case Design | 完成 TC-001 ~ TC-006 |
| Normal Testing | 執行正常功能測試 |
| Abnormal Testing | 執行感測器、UART、Wi-Fi 異常測試 |
| Reliability Testing | 執行長時間運作與重複傳輸測試 |
| Test Report | 整理測試結果與 Bug Report |

## 6. Test Deliverables

| 交付項目 | 內容 |
|---|---|
| Test Plan | 測試目的、範圍、環境、策略與時程 |
| Test Cases | TC-001 ~ TC-006 測試案例 |
| Test Results | 各測試案例的實際結果與 PASS/FAIL 狀態 |
| Bug Reports | 測試過程中發現的問題、重現步驟與分析 |
| Test Logs | 測試過程中的 UART / COM Port 訊息紀錄 |
| Test Summary Report | 測試結果統計、問題摘要與測試結論 |