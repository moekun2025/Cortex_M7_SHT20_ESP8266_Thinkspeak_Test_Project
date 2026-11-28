---

## Proposed Practice Cases Notice

> TC-007～TC-014 為韌體測試學習用的提案案例，尚未列入 rev04 已確認的正式需求。  
> 執行前須確認測試版韌體、資料長度定義、錯誤處理規則及 PASS/FAIL 準則。  
> 未經確認前，測試結果應記錄為「觀察結果」，不可直接判定產品功能不符合需求。

---

## TC-007 — UART Data Length: 0 Bytes Practice Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-007 |
| Test Type | Boundary Test — Proposed Practice Case |
| Priority | Low |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

觀察 ESP-01S UART 傳送函式在指定傳送長度為 0 bytes 時的系統行為。

### 2. Preconditions

1. 使用經同意的測試版韌體。
2. 測試版韌體可呼叫 ESP-01S 資料傳送函式，並指定傳送資料與長度。
3. PC 可透過 COM Port 記錄 Cortex-M7 與 ESP-01S 的 Log。

### 3. Test Steps

1. 啟動測試版韌體。
2. 建立長度為 0 bytes 的測試輸入。
3. 呼叫資料傳送流程。
4. 記錄 AT 指令、ESP-01S 回應及系統是否持續運作。
5. 記錄觀察結果。

### 4. Expected Result

目前尚無正式需求定義 0-byte 資料的預期行為。應記錄韌體是否送出傳送指令、ESP-01S 回應及系統是否發生非預期當機，供後續確認需求。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- 本案例為邊界條件練習，不代表正式功能需求。
- 正式化前須決定 0-byte 輸入應被拒絕、略過或允許傳送。

---

## TC-008 — UART Data Length: 1 Byte Practice Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-008 |
| Test Type | Boundary Test — Proposed Practice Case |
| Priority | Low |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

觀察 ESP-01S UART 傳送函式在指定傳送長度為 1 byte 時的系統行為。

### 2. Preconditions

同 TC-007。

### 3. Test Steps

1. 啟動測試版韌體。
2. 準備 1 byte 的可辨識資料，例如 `A`。
3. 呼叫資料傳送流程，指定長度為 1 byte。
4. 記錄 AT 指令、ESP-01S 回應及接收資料。
5. 記錄觀察結果。

### 4. Expected Result

目前尚無正式需求定義 1-byte 資料的預期行為。應觀察指定的 1 byte 是否完整送出，以及系統是否持續正常運作。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- 本案例用於了解「指定長度」與「實際送出資料」的關係。

---

## TC-009 — UART Data Length: 2 Bytes Practice Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-009 |
| Test Type | Boundary Test — Proposed Practice Case |
| Priority | Low |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

觀察 ESP-01S UART 傳送函式在指定傳送長度為 2 bytes 時，資料是否依序完整送出。

### 2. Preconditions

同 TC-007。

### 3. Test Steps

1. 啟動測試版韌體。
2. 準備 2 bytes 的可辨識資料，例如 `AB`。
3. 呼叫資料傳送流程，指定長度為 2 bytes。
4. 比對送出與接收的資料順序及內容。
5. 記錄觀察結果。

### 4. Expected Result

目前尚無正式需求定義 2-byte 資料的預期行為。應記錄資料內容、順序及系統運作狀態。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- 本案例用於觀察短資料傳送，不可據此推論正式 UART 協定規格。

---

## TC-010 — UART Data Length: 99 Bytes Practice Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-010 |
| Test Type | Boundary Test — Proposed Practice Case |
| Priority | Low |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

觀察 ESP-01S UART 傳送函式在指定傳送長度為 99 bytes 時的資料完整性與系統行為。

### 2. Preconditions

同 TC-007。

### 3. Test Steps

1. 啟動測試版韌體。
2. 準備長度為 99 bytes 的可辨識測試資料。
3. 呼叫資料傳送流程，指定長度為 99 bytes。
4. 擷取送出端與接收端 Log。
5. 比對資料長度、內容及順序。
6. 記錄觀察結果。

### 4. Expected Result

目前尚無正式需求將 99 bytes 定義為邊界。應記錄資料是否完整送出、ESP-01S 回應及系統是否持續運作。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- 目前正常 HTTP 範例字串的實際長度會隨感測值格式而改變。
- 99 bytes 是練習用測試長度，不是已確認的產品限制。

---

## TC-011 — UART Data Length: 100 Bytes Practice Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-011 |
| Test Type | Boundary Test — Proposed Practice Case |
| Priority | Low |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

觀察 ESP-01S UART 傳送函式在指定傳送長度為 100 bytes 時的資料完整性與系統行為。

### 2. Preconditions

同 TC-007。

### 3. Test Steps

1. 啟動測試版韌體。
2. 準備長度為 100 bytes 的可辨識測試資料。
3. 呼叫資料傳送流程，指定長度為 100 bytes。
4. 擷取並比對送出端與接收端資料。
5. 記錄觀察結果。

### 4. Expected Result

目前尚無正式需求將 100 bytes 定義為邊界。應記錄資料完整性、ESP-01S 回應及系統運作狀態。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- 不可將 100 bytes 視為目前韌體已確認的 UART 緩衝區限制。

---

## TC-012 — UART Data Length: 101 Bytes Practice Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-012 |
| Test Type | Boundary Test — Proposed Practice Case |
| Priority | Medium |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

觀察 ESP-01S UART 傳送函式在指定傳送長度為 101 bytes 時的資料完整性與系統行為。

### 2. Preconditions

同 TC-007。

### 3. Test Steps

1. 啟動測試版韌體。
2. 準備長度為 101 bytes 的可辨識測試資料。
3. 呼叫資料傳送流程，指定長度為 101 bytes。
4. 擷取並比對送出端與接收端資料。
5. 記錄 ESP-01S 回應及系統運作狀態。

### 4. Expected Result

目前尚無正式需求將 101 bytes 定義為邊界。應記錄資料完整性、ESP-01S 回應及系統是否發生非預期行為。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- 現有韌體主流程以固定值 `101` 作為 HTTP 資料傳送長度；這是實作現況，不等於已確認的通訊規格。
- 正式測試前應確認傳送長度是否應由實際字串長度計算。

---

## TC-013 — Temperature and Humidity HTTP Data Integrity Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-013 |
| Test Type | Integration Test — Proposed Practice Case |
| Priority | Medium |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

驗證 Cortex-M7 建立的 HTTP 資料中，溫度與濕度數值是否分別對應至 `field1` 與 `field2`，並在資料傳送流程中維持一致。

### 2. Preconditions

1. Cortex-M7、SHT20、ESP-01S、CH340 與 PC 已正確連接。
2. 系統可正常讀取溫度與濕度資料。
3. 可取得 COM Port Log，並可查看 ThingSpeak Channel。
4. 測試文件及 Log 不得公開 Write API Key。

### 3. Test Steps

1. 啟動系統並記錄一筆 COM Port 顯示的溫度與濕度資料。
2. 記錄該次建立的 HTTP GET 字串，但遮蔽 API Key。
3. 確認 `field1` 的數值是否與溫度資料相同。
4. 確認 `field2` 的數值是否與濕度資料相同。
5. 若資料成功上傳，與 ThingSpeak 對應欄位比對。
6. 記錄測試結果與證據。

### 4. Expected Result

1. 現有韌體實作預定將溫度帶入 `field1`、濕度帶入 `field2`。
2. HTTP 字串中的欄位名稱、數值及分隔符號應可被清楚辨識。
3. 若 ThingSpeak 成功新增紀錄，其欄位數值應與同一筆 COM Port 資料一致。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- `field1` 對應溫度、`field2` 對應濕度是由目前程式碼可確認的實作行為。
- 完整性驗證不應把額外位元組、重複欄位或資料截斷自動判定為正式需求違反；須先定義通訊規格。

---

## TC-014 — HTTP GET Parameter Format Test

| 項目 | 內容 |
|---|---|
| Test Case ID | TC-014 |
| Test Type | Interface Test — Proposed Practice Case |
| Priority | Medium |
| Test Status | DRAFT / NOT RUN |

### 1. Test Objective

確認正常韌體流程建立的 HTTP GET 請求，是否包含可辨識的 `field1`、`field2`、`=` 與 `&` 格式；並以異常格式作為資料解析觀念練習。

### 2. Preconditions

1. 系統可正常建立並輸出 HTTP GET 字串。
2. 可取得 COM Port Log 或傳送前資料內容。
3. 若要送出刻意異常的字串，必須使用經同意的測試版韌體。

### 3. Test Steps

1. 啟動正常韌體流程。
2. 擷取一筆 HTTP GET 字串，並遮蔽 API Key。
3. 確認字串包含 `field1=<溫度>&field2=<濕度>`。
4. 確認每個欄位名稱與數值之間使用 `=`。
5. 確認兩個欄位之間使用 `&`。
6. 選擇性地使用測試版韌體建立下列異常格式，僅記錄接收端行為：
   - 缺少 `&`
   - 重複 `field1`
   - 額外欄位
   - `field1` 與 `field2` 順序互換

### 4. Expected Result

1. 正常流程建立的字串應可辨識 `field1`、`field2`、`=` 及 `&`。
2. 現有程式將溫度與濕度資料以兩個欄位組成 GET 參數。
3. 對於缺少分隔符號、重複欄位、額外欄位或欄位順序的行為，目前沒有已確認的韌體需求；僅記錄解析或雲端回應結果。

### 5. Actual Result

待執行測試後填寫。

### 6. Notes

- 欄位順序不同不必然代表功能錯誤；若接收端依欄位名稱解析，資料意義可能相同。
- ESP-01S 在此流程主要負責轉送資料，不應假設它必須驗證 HTTP 參數語意。
- 若未來要將異常格式納入正式測試，必須先定義預期處理方式，例如拒絕、接受或回報錯誤。


## TC-A：Normal Test

| Field | Description |
|---|---|
| Test Case ID | TC-A |
| Test Case Title | 驗證M7溫濕度讀取、UART傳輸及ThingSpeak資料上傳功能 |
| Precondition | 1. M7、SHT20及ESP-01S已完成接線。<br>2. M7已透過USB-CH340連接至PC。<br>3. MobaXterm已設定正確的COM Port及通訊參數。<br>4. Wi-Fi AP及Internet正常。<br>5. ThingSpeak Channel及Write API Key已設定完成，且已確認可以接收資料。 |
| Test Steps | 1. 啟動M7開發板。<br>2. 觀察MobaXterm上的初始化資訊，確認有顯示「Link AP OK」。<br>3. 觀察MobaXterm是否持續且週期性顯示溫度及濕度資料。<br>4. 開啟ThingSpeak Channel，確認是否持續且週期性更新溫度及濕度資料。<br>5. 比較ThingSpeak與MobaXterm顯示的溫度及濕度資料，確認數值是否一致。 |
| Expected Result | 1. MobaXterm正常顯示初始化資訊，且包含「Link AP OK」。<br>2. MobaXterm持續且週期性顯示溫度及濕度資料。<br>3. ThingSpeak持續且週期性接收溫度及濕度資料。<br>4. ThingSpeak接收的溫度及濕度資料與MobaXterm顯示的資料一致。 |
| PASS Criteria | 1. 初始化資訊正常顯示，包含「Link AP OK」。<br>2. MobaXterm持續顯示溫度及濕度資料。<br>3. ThingSpeak持續接收溫度及濕度資料。<br>4. ThingSpeak與MobaXterm的溫度及濕度資料一致。<br>5. 資料更新頻率符合系統設定。 |