uart_data = " Device:SHT20,Temperature:26.8,Humidity:58.4 "

cleaned_data = uart_data.strip().split(",")

temperature = float(cleaned_data[1].split(":")[1])
humidity = float(cleaned_data[2].split(":")[1])

if 0 <= temperature <= 50:
    temperature_test_result = "PASS"
else:
    temperature_test_result = "FAIL"

if 20 <= humidity <= 90:
    humidity_test_result = "PASS"
else:
    humidity_test_result = "FAIL"

print("Temperature:", temperature, temperature_test_result)
print("Humidity:", humidity, humidity_test_result)