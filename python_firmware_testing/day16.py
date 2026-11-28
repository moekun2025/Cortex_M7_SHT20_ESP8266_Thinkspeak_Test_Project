def test_sensor(temperature, humidity, wifi_status):

    if temperature >= 0 and temperature <= 50:
        temperature_result = "PASS"
    else:
        temperature_result = "FAIL"

    if humidity >= 0 and humidity <= 100:
        humidity_result = "PASS"
    else:
        humidity_result = "FAIL"

    if wifi_status == "Connected":
        wifi_result = "PASS"
    else:
        wifi_result = "FAIL"

    return temperature_result, humidity_result, wifi_result

temperature_result, humidity_result, wifi_result = test_sensor(55.8, 13.4, "Disconnected")

print("Temperature:", temperature_result)
print("Humidity:", humidity_result)
print("Wi-Fi:", wifi_result)

if temperature_result == "PASS" and humidity_result == "PASS" and wifi_result == "PASS":
    print("Overall Test Result: PASS")
else:
    print("Overall Test Result: FAIL")