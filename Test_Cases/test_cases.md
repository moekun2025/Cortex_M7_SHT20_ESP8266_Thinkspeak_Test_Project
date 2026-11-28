## TC-001 — SHT20 Sensor Reading and COM Port Output Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-001 |
| Test Type | Normal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective

驗證 Cortex-M7 是否能透過 I2C 正常讀取 SHT20 的溫度與濕度資料，並透過 UART 將資料傳送至 CH340，再由 CH340 經 USB 輸出至 PC COM Port。

### 2. Preconditions

1. Cortex-M7 開發板及 SHT20 已正確連接。
2. CH340 與 Cortex-M7 的 UART 連線正常。
3. PC 已透過 USB 連接開發板。
4. 已安裝必要的 CH340 驅動程式。
5. MobaXterm 可以辨識對應的 COM Port。

### 3. Test Steps

1. 使用 USB 將 Cortex-M7 開發板連接至 PC。
2. 開啟 MobaXterm。
3. 選擇正確的 COM Port，並設定正確的 Serial 通訊參數。
4. 燒錄測試韌體至 Cortex-M7。
5. Reset 開發板。
6. 觀察 MobaXterm 的 COM Port 輸出。
7. 記錄初始化訊息、溫度及濕度資料。

### 4. Expected Result

1. Cortex-M7 能正常初始化 I2C。
2. Cortex-M7 能正常讀取 SHT20 的溫度與濕度資料。
3. Cortex-M7 能透過 UART 將資料傳送至 CH340。
4. PC COM Port 能正常顯示初始化訊息、溫度及濕度資料。
5. 溫濕度資料格式符合韌體設計。

### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes

- UART 通訊參數及 COM Port 設定應記錄於測試環境。
- 之前曾觀察到 temp: 27.7 C、humi: 65.3 %RH 等輸出，可作為初步觀察紀錄，但不直接視為本次正式測試結果。

---

## TC-002 — ESP8266 Wi-Fi Connection and ThingSpeak Data Transmission Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-002 |
| Test Type | Normal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective

驗證 ESP-01S 是否能正常連接 Wi-Fi，並透過 TCP 連線及 HTTP GET 請求，將 Cortex-M7 傳送的溫度與濕度資料上傳至 ThingSpeak。

### 2. Preconditions

1. Cortex-M7 開發板可以正常啟動並執行測試韌體。
2. SHT20 可以正常提供溫度與濕度資料。
3. Cortex-M7 可以透過 UART 將資料傳送至 ESP-01S。
4. ESP-01S 已設定正確的 Wi-Fi SSID 及 Password。
5. ESP-01S 已設定正確的 ThingSpeak Server 資訊及 Write API Key。
6. ThingSpeak Channel 已建立，且具有對應的溫度與濕度欄位。
7. PC 可以透過 MobaXterm 觀察 COM Port 輸出。

### 3. Test Steps

1. 啟動 Cortex-M7 開發板。
2. 開啟 MobaXterm，連接正確的 COM Port。
3. 觀察 ESP-01S 初始化訊息。
4. 確認是否出現 Wi-Fi 連線成功訊息，例如 `Link AP OK`。
5. 觀察 TCP Server 連線結果，例如 `Connect to Server:1`。
6. 確認 COM Port 是否持續顯示溫度與濕度資料。
7. 觀察 HTTP GET 請求及 ESP-01S 資料傳送結果，例如 `Send:1`。
8. 開啟 ThingSpeak Channel。
9. 確認 Channel 是否新增溫度與濕度資料紀錄。
10. 比對 COM Port 輸出的溫濕度數值與 ThingSpeak 接收到的資料。
11. 記錄測試結果及相關 Log 證據。

### 4. Expected Result

1. ESP-01S 能正常完成初始化。
2. ESP-01S 能成功連接指定的 Wi-Fi AP。
3. ESP-01S 能成功建立與 ThingSpeak Server 的 TCP 連線。
4. Cortex-M7 傳送的溫度與濕度資料能正確組成 HTTP GET 請求。
5. ESP-01S 能正常執行資料傳送程序，並取得預期的傳送回應。
6. ThingSpeak Channel 能成功新增溫度與濕度資料紀錄。
7. ThingSpeak 接收到的資料應與 Cortex-M7 輸出的資料相符。

### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes

- `Link AP OK` 可作為 Wi-Fi 連線成功的觀察證據。
- `Connect to Server:1` 代表程式依照其回應判斷邏輯確認 TCP 連線成功。
- `Send:1` 代表程式找到 ESP-01S 回傳的 `SEND OK`。
- `Send:1` 不等於 ThingSpeak 已成功寫入資料，仍須檢查 ThingSpeak Channel。
- 測試時不得將 Write API Key 記錄在公開的測試文件或 GitHub Repository 中。

---

## TC-003 — Temperature and Humidity Periodic Update Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-003 |
| Test Type | Normal Test |
| Priority | Medium |
| Test Status | NOT RUN |

### 1. Test Objective

驗證 Cortex-M7 是否能依照韌體設定的更新週期，定期讀取 SHT20 的溫度與濕度資料，並將資料輸出至 PC COM Port 及傳送至 ESP-01S。

### 2. Preconditions

1. Cortex-M7 開發板可以正常啟動並執行測試韌體。
2. SHT20 可以正常提供溫度與濕度資料。
3. Cortex-M7 與 CH340 之間的 UART 連線正常。
4. PC 可以透過 MobaXterm 觀察 COM Port 輸出。
5. ESP-01S 可以正常接收 Cortex-M7 傳送的資料。

### 3. Test Steps

1. 啟動 Cortex-M7 開發板。
2. 開啟 MobaXterm，連接正確的 COM Port。
3. 確認 COM Port 正常顯示溫度與濕度資料。
4. 持續觀察 COM Port 輸出。
5. 記錄至少 5 次連續溫濕度資料更新的時間。
6. 計算每次資料更新之間的時間間隔。
7. 計算平均資料更新週期。
8. 確認 ESP-01S 是否持續接收到 Cortex-M7 傳送的資料。
9. 記錄測試結果及相關 Log 證據。

### 4. Expected Result

1. Cortex-M7 應依照韌體設定的更新週期，定期讀取 SHT20 的溫度與濕度資料。
2. PC COM Port 應定期顯示新的溫度與濕度資料。
3. Cortex-M7 應依照韌體設計，定期將感測資料傳送至 ESP-01S。
4. 實際更新週期應符合韌體設定及其允許的時間誤差。
5. 測試期間不應發生非預期的資料更新中斷。

### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes

- 先前觀察到溫濕度資料約每 30 秒更新一次，但尚未完成正式量測。
- 實際更新週期及允許的時間誤差，應依照韌體程式設定確認。
- 測試時應記錄連續更新時間，避免僅憑肉眼判斷更新週期。

---

## TC-004：SHT20 Sensor Disconnection Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-004 |
| Test Type | Abnormal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective

驗證當 SHT20 感測器與 Cortex-M7 完全斷開連接時，Cortex-M7 是否能辨識 I2C 讀取失敗、適當處理無效資料，並維持系統正常運作。

### 2. Preconditions

1. Cortex-M7 開發板可以正常啟動並執行測試韌體。
2. SHT20 已正確連接至 Cortex-M7。
3. Cortex-M7 可以正常讀取 SHT20 的溫度與濕度資料。
4. PC 可以透過 CH340 的 USB COM Port 觀察系統輸出。

### 3. Test Steps

1. 啟動 Cortex-M7 開發板。
2. 使用 MobaXterm 連接正確的 COM Port。
3. 確認系統正常輸出溫度與濕度資料。
4. 關閉開發板電源。
5. 移除 SHT20 的所有接線，包含 VCC、GND、SDA 及 SCL。
6. 確認 SHT20 已完全與 Cortex-M7 斷開。
7. 重新啟動 Cortex-M7 開發板。
8. 觀察 COM Port 輸出。
9. 記錄溫濕度數值、I2C 錯誤訊息及系統運作狀態。

### 4. Expected Result

1. Cortex-M7 應能辨識 SHT20 的 I2C 讀取失敗。
2. 系統應輸出適當的錯誤資訊。
3. I2C 讀取失敗時，不應將無效資料當作有效溫濕度資料輸出或傳送。
4. 系統不應因 SHT20 失去供電而發生非預期當機。

### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes

- 本測試採用移除 SHT20 所有接線的方式，模擬感測器完全斷開的異常情況。
- 拆除及重新連接線路時，必須先關閉開發板電源。
- 目前原始碼沒有檢查 I2C_Read() 的回傳值，因此存在未正確處理讀取失敗的風險。
- 1 分鐘逾時及 Interrupt 機制尚未確認，不列入本案例的已知規格。

---

## TC-005：UART Transmission Interruption Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-005 |
| Test Type | Abnormal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective

驗證 Cortex-M7 與 ESP-01S 之間的 USART6 通訊中斷時，系統是否能適當處理通訊異常，並維持 SHT20 感測器讀取功能。

### 2. Preconditions

1. Cortex-M7 可以正常啟動並執行測試韌體。
2. SHT20 可以正常提供溫度與濕度資料。
3. Cortex-M7 可以透過 USART6 與 ESP-01S 正常通訊。
4. PC 可以透過 USART1、CH340 及 USB COM Port 觀察 M7 輸出。

### 3. Test Steps

1. 啟動系統，確認 SHT20 感測器正常運作。
2. 確認 ESP-01S 可以正常接收 M7 傳送的 AT 指令。
3. 關閉系統電源。
4. 中斷 M7 與 ESP-01S 之間 USART6 的 TX/RX 通訊連線。
5. 重新啟動系統。
6. 觀察 M7 是否持續正常讀取 SHT20。
7. 觀察 M7 是否能取得 ESP-01S 的預期回應。
8. 記錄 Connect to Server、Send 等輸出結果。
9. 觀察系統是否發生非預期當機。

### 4. Expected Result

1. USART6 通訊中斷不應影響 M7 透過 I2C 讀取 SHT20。
2. M7 應能透過逾時或回應檢查辨識 ESP-01S 無回應。
3. M7 不應將未取得預期回應的通訊程序判定為成功。
4. 系統不應因 USART6 通訊中斷而發生非預期當機。

### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes

- 本案例測試的是 M7 與 ESP-01S 之間的 USART6，不是 M7 與 CH340 之間的 USART1。
- 目前程式透過等待提示字元及 SEND OK 檢查 ESP-01S 回應。
- 目前沒有明確的 UART 故障診斷訊息。
- 測試時應明確記錄中斷的是 TX、RX，或兩條線路。

---

## TC-006：Wi-Fi Connection Interruption and Recovery Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-006 |
| Test Type | Abnormal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective

驗證 ESP-01S 的 Wi-Fi 連線中斷與恢復時，Cortex-M7 是否能持續讀取 SHT20，以及 ESP-01S 是否能恢復 Wi-Fi 連線與後續資料上傳。

### 2. Preconditions

1. Cortex-M7 可以正常啟動並執行測試韌體。
2. SHT20 可以正常提供溫度與濕度資料。
3. M7 與 ESP-01S 之間的 USART6 通訊正常。
4. ESP-01S 已成功連接 Wi-Fi。
5. ThingSpeak 可以正常接收溫濕度資料。
6. PC 可以透過 MobaXterm 觀察 COM Port 輸出。

### 3. Test Steps

1. 啟動系統，確認 M7 正常讀取 SHT20。
2. 確認 ESP-01S 已成功連接 Wi-Fi。
3. 確認 ThingSpeak 正常接收溫濕度資料。
4. 中斷 ESP-01S 所連接的 Wi-Fi AP。
5. 觀察 M7 是否持續讀取 SHT20。
6. 觀察 ESP-01S 的連線狀態及 TCP 連線結果。
7. 恢復 Wi-Fi AP。
8. 觀察 ESP-01S 是否重新連接 Wi-Fi。
9. 確認 ThingSpeak 是否恢復接收後續溫濕度資料。
10. 記錄系統的連線恢復時間及資料上傳狀態。

### 4. Expected Result

1. Wi-Fi 中斷不應影響 M7 透過 I2C 讀取 SHT20。
2. Wi-Fi 中斷時，ESP-01S 應無法正常完成雲端資料上傳。
3. Wi-Fi 恢復後，ESP-01S 應能重新建立 Wi-Fi 連線。
4. Wi-Fi 恢復後，系統應能恢復後續資料上傳。
5. 系統不應因 Wi-Fi 中斷而發生非預期當機。

### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes

- 目前 ESP-01S 程式不具備斷線期間的資料暫存與補傳功能。
- Wi-Fi 中斷期間未成功上傳的資料，依目前功能設計允許遺失。
- AutoLink() 目前只在 main() 進入主迴圈前執行一次。
- ESP-01S 是否能透過 AT 韌體本身的自動重連機制恢復連線，尚待實際確認。
- 本案例主要驗證 Wi-Fi 中斷及恢復後的系統行為。

---

## TC-007：UART 資料長度邊界測試

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-007 |
| Test Type | Abnormal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective


### 2. Preconditions


### 3. Test Steps


### 4. Expected Result


### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes


---

## TC-008：UART 資料傳輸完整性測試

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-008 |
| Test Type | Abnormal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective


### 2. Preconditions


### 3. Test Steps


### 4. Expected Result


### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes


---

## TC-009：HTTP GET 資料格式與欄位測試

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-009 |
| Test Type | Abnormal Test |
| Priority | High |
| Test Status | NOT RUN |

### 1. Test Objective


### 2. Preconditions


### 3. Test Steps


### 4. Expected Result


### 5. Actual Result

待正式執行測試後填寫。

### 6. Notes


---

| Test Case ID | Test Objective | Test Steps | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-PY-001 | 確認 Python 已安裝並可呼叫 | 執行 `python --version` | 顯示 Python 版本 | Python 3.15.2 | PASS |
| TC-PY-002 | 確認 Python Interpreter 能執行程式碼 | 執行 `python -c "print('Hello, Firmware Testing!')"` | 正確輸出指定文字 | Hello, Firmware Testing! | PASS |
| TC-PY-003 | 確認 Python 能執行 .py 檔案 | 建立 hello.py 並執行 `python hello.py` | 正確顯示所有預期內容 | 正確顯示所有測試文字 | PASS |


| 欄位 | 內容 |
|---|---|
| Test Case ID | TC-PY-004 |
| Test Objective | 確認 Python 能建立變數並正確輸出儲存的資料 |
| Preconditions | Python 環境正常，已建立 hello.py |
| Test Steps | 1. 建立 int、float、str 變數 2. 使用 print() 輸出變數 3. 執行 Python 程式 |
| Test Input | temperature=26.8、humidity=58.4、retry_count=3、wifi_status="Connected"、test_result="PASS" |
| Expected Result | 所有變數的值均正確輸出 |
| Actual Result | 待測試 |
| Status | Not Executed |

| 欄位 | 內容 |
|---|---|
| Test Case ID | TC-PY-005 |
| Test Objective | 確認 Python 變數具有預期的資料型態 |
| Preconditions | 已建立 temperature、humidity、retry_count、wifi_status、test_result 變數 |
| Test Steps | 1. 使用 type() 查看變數型態 2. 執行程式 3. 確認輸出結果 |
| Test Input | temperature=26.8、humidity=58.4、retry_count=3、wifi_status="Connected"、test_result="PASS" |
| Expected Result | temperature、humidity 為 float；retry_count 為 int；wifi_status、test_result 為 str |
| Actual Result | temperature=float、humidity=float、retry_count=int、wifi_status=str、test_result=str |
| Status | PASS |

