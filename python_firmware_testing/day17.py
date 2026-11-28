# 1. 固定溫度規格
temperature_limits = (0, 50)

# 2. 感測器回傳的溫度資料
temperatures = [26.8, 55.2, -3.0, 40.0]

# 3. 保存測試結果
test_results = {
    "PASS": 0,
    "FAIL": 0
}

# 4. 逐筆檢查溫度
for temperature in temperatures:

    if temperature_limits[0] <= temperature <= temperature_limits[1]:
        test_results["PASS"] += 1
    else:
        test_results["FAIL"] += 1

# 5. 輸出測試結果
print("===== Temperature Test Summary =====")
print("Total Tests:", len(temperatures))
print("PASS:", test_results["PASS"])
print("FAIL:", test_results["FAIL"])