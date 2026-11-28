# Cortex-M7 Sensor Data Transmission & Testing Project

## 1. Project Overview

本專案使用 Cortex-M7 開發板讀取 SHT20 溫濕度感測器，並透過 UART 將感測資料輸出至電腦 COM Port，同時利用 ESP-01S 將資料傳送至 ThingSpeak 雲端平台。

## 2. System Architecture

### 2.1 Architecture Diagram

```mermaid
flowchart TD
    A["SHT20 Sensor"] -->|"I2C"| B["Cortex-M7"]

    B -->|"UART"| C["CH340"]
    B -->|"UART"| D["ESP-01S"]

	C -->|"USB"| F["PC / Virtual COM Port"]
    D -->|"Wi-Fi / Internet"| E["ThingSpeak Cloud"]
```

### 2.2 Hardware Components

| Component | Interface | Function |
|---|---|---|
| SHT20 | I2C | Measure temperature and humidity |
| Cortex-M7 | I2C / UART | Read sensor data and transmit data |
| CH340 | UART / USB | Convert UART signals to USB communication |
| ESP-01S | UART / Wi-Fi | Upload sensor data to the cloud |
| PC | USB / Virtual COM Port | Display sensor data through COM Port |
| ThingSpeak | Internet | Receive and store sensor data |

### 2.3 Data Flow

1. **Sensor Reading:** Cortex-M7 communicates with SHT20 through I2C to obtain temperature and humidity data.

2. **Serial Output:** Cortex-M7 transmits sensor readings through UART to the CH340, which converts UART signals to USB communication for the PC COM Port.

3. **Wireless Transmission:** Cortex-M7 sends sensor data to ESP-01S through UART.

4. **Cloud Upload:** ESP-01S connects to Wi-Fi and uploads sensor data to ThingSpeak.

## 3. Testing Scope

This project focuses on the following test items:

| Test ID | Test Item |
|---|---|
| TC-001 | SHT20 Sensor Reading and USB-to-UART Serial Output Test |
| TC-002 | ESP-01S Wi-Fi connection and ThingSpeak data transmission |
| TC-003 | Periodic temperature and humidity updates |
| TC-004 | SHT20 Sensor Disconnection Test |
| TC-005 | UART Transmission Interruption Test |
| TC-006 | Wi-Fi Connection Interruption and Recovery Test |
