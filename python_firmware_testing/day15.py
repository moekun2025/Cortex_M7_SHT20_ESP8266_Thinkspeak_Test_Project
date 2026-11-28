temperature = 52.0

if temperature < 0:
    print("Temperature: Too Low")
elif temperature <= 50:
    print("Temperature: PASS")
else:
    print("Temperature: Too High: ",temperature)

print("===== Firmware Test Loop =====")

for i in range(5):
    print("Test Number:", i + 1, i + 2)

print("===== Temperature Test =====")

temperatures = [26.8, 27.5, 55.2, 24.6, -3.0]
# temperatures = [26.8]
for temperature in temperatures:
    if temperature < 0:
        print(temperature, "Too Low")
    elif temperature <= 50:
        print(temperature, "PASS")
    else:
        print(temperature, "Too High")

print("===== While Loop Test =====")

count = 0

while count < 5:
    print("Wi-Fi Check:", count + 1)
    count = count + 1


wifi_status_list = [
    "Disconnected",
    "Disconnected",
    "Disconnected",
    "Connected",
    "Disconnected"
]

index = 0

while wifi_status_list[index] != "Connected":
    print("Wi-Fi Status: Disconnected")
    index = index + 1

print("Wi-Fi Status: Connected")
print("Wi-Fi Reconnection: PASS")

####################################################
print("===== While Loop Test =====")

wifi_status_list = [
    "Disconnected",
    "Disconnected",
    "Disconnected",
    "Disconnected",
    "Disconnected",
    "Disconnected"
]

index = 0
max_retry = 5

while index < max_retry:
    if wifi_status_list[index] == "Connected":
        print("Wi-Fi Status: Connected")
        print("Wi-Fi Reconnection: PASS")
        break

    print("Wi-Fi Status: Disconnected")
    index = index + 1

if index == max_retry:
    print("Wi-Fi Reconnection: FAIL")

############################################

print("===== Firmware Test Summary =====")

temperatures = [26.8, 55.2, 24.6]
wifi_status_list = ["Connected", "Connected", "Disconnected"]

for i in range(3):
    print("Test Number:", i + 1)

    if temperatures[i] >= 0 and temperatures[i] <= 50:
        print("Temperature: PASS")
    else:
        print("Temperature: FAIL")

    if wifi_status_list[i] == "Connected":
        print("Wi-Fi: PASS")
    else:
        print("Wi-Fi: FAIL")

    print("--------------------")