uart_data_list = [
    "Device:SHT20,Temperature:26.8",
    "Device:SHT20,Temperature:ERROR",
    "Device:SHT20",
    "Device:SHT20,Temperature:30.5"
]

pass_count = 0
fail_count = 0

for uart_data in uart_data_list:

    try:
        data_list = uart_data.split(",")

        temperature_data = data_list[1]
        temperature = float(temperature_data.split(":")[1])

        print("Temperature:", temperature)
        pass_count += 1

    except ValueError:
        print("Invalid Temperature Data")
        fail_count += 1

    except IndexError:
        print("UART Data Format Error")
        fail_count += 1

print("===== Test Summary =====")
print("Total Tests:", len(uart_data_list))
print("PASS:", pass_count)
print("FAIL:", fail_count)