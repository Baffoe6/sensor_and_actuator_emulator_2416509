 IoT Sensor and Actuator Emulator

This project implements a Python-based IoT device emulator that simulates:
-  Temperature Sensor (20-30°C range)
-  Humidity Sensor (40-70% range)
-  Digital Switch/Actuator (ON/OFF controllable via MQTT)

  Assessment Requirements

This emulator fulfills Step 1 of the IoT assessment by implementing the Python emulator option using Paho-MQTT library.

 Features
- [YES] Generates synthetic temperature and humidity readings
- [YES] Implements digital switch/actuator controlled via MQTT commands
- [YES] Uses compact JSON payloads for sensor data
- [YES] Supports secure TLS/SSL connections
- [YES] Configurable QoS levels
- [YES] Real-time command processing
- [YES] Comprehensive error handling and logging

  Architecture

```
┌─────────────────────────────────────┐
│   Sensor & Actuator Emulator        │
│   (sensor_emulator.py)              │
│                                     │
│  ┌──────────────┐  ┌─────────────┐│
│  │ Temperature  │  │  Humidity   ││
│  │   Sensor     │  │   Sensor    ││
│  └──────────────┘  └─────────────┘│
│                                     │
│  ┌──────────────────────────────┐ │
│  │   Digital Switch/Actuator    │ │
│  │   (Controllable via MQTT)    │ │
│  └──────────────────────────────┘ │
└─────────────────────────────────────┘
           │           ▲
           │ Telemetry │ Commands
           │ (Publish) │ (Subscribe)
           ▼           │
┌─────────────────────────────────────┐
│        MQTT Broker (TLS)            │
│   HiveMQ Cloud / Mosquitto /        │
│   Azure IoT Hub                     │
└─────────────────────────────────────┘
           │           ▲
           │           │
           ▼           │
┌─────────────────────────────────────┐
│   Mobile MQTT Client App            │
│   (MQTT Tool / MQTT Dashboard)      │
└─────────────────────────────────────┘
```

  Installation

 Prerequisites
- Python 3.7 or higher
- pip (Python package manager)
- Internet connection

 Setup Steps

1. Clone or download the project:
   ```bash
   cd c:\Users\BAFFO\Downloads\sensor_and_actuator_emulator
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure MQTT broker settings:
   Edit `config.json` and update the following fields:
   ```json
   {
     "mqtt": {
       "username": "your-actual-username",
       "password": "your-actual-password"
     }
   }
   ```

  Configuration

The `config.json` file contains all configuration parameters:

```json
{
  "mqtt": {
    "broker": "49c61b879f584ea088a5db4106d1ac39.s1.eu.hivemq.cloud",
    "port": 8883,
    "username": "your-hivemq-username",
    "password": "your-hivemq-password",
    "client_id": "device1-emulator",
    "use_tls": true,
    "qos": 1
  },
  "topics": {
    "telemetry": "iot/device1/telemetry",
    "command": "iot/device1/command"
  },
  "sensor": {
    "temperature_min": 20.0,
    "temperature_max": 30.0,
    "humidity_min": 40.0,
    "humidity_max": 70.0,
    "publish_interval": 5
  }
}
```

 Configuration Parameters

| Parameter | Description | Default |
|-----------|-------------|---------|
| `broker` | MQTT broker hostname | HiveMQ Cloud |
| `port` | MQTT broker port (8883 for TLS) | 8883 |
| `username` | MQTT authentication username | - |
| `password` | MQTT authentication password | - |
| `client_id` | Unique client identifier | device1-emulator |
| `use_tls` | Enable TLS/SSL encryption | true |
| `qos` | Quality of Service (0, 1, or 2) | 1 |
| `publish_interval` | Seconds between readings | 5 |

  Usage

 Running the Emulator

```bash
python sensor_emulator.py
```

 Expected Output

```
================================================================================
IoT SENSOR AND ACTUATOR EMULATOR
================================================================================

[2026-01-10 15:30:45] Initializing MQTT client...
[2026-01-10 15:30:45] Broker: 49c61b879f584ea088a5db4106d1ac39.s1.eu.hivemq.cloud:8883
[2026-01-10 15:30:45] TLS: Enabled
[2026-01-10 15:30:46] Connected successfully
[2026-01-10 15:30:46] Subscribed to command topic: iot/device1/command
[2026-01-10 15:30:46] Device: Temperature & Humidity Sensor with Switch
[2026-01-10 15:30:46] Location: Room A
[2026-01-10 15:30:46] Starting sensor emulation...
[2026-01-10 15:30:46] Publishing to: iot/device1/telemetry
[2026-01-10 15:30:46] Interval: 5 seconds
[2026-01-10 15:30:46] Press Ctrl+C to stop

--------------------------------------------------------------------------------
[2026-01-10 15:30:46] Published 1: Temp: 25.34°C, Humidity: 55.67%, Switch:  OFF
[2026-01-10 15:30:51] Published 2: Temp: 27.89°C, Humidity: 62.34%, Switch:  OFF
```

  Mobile App Integration (Step 3)

 Recommended Mobile MQTT Apps

iOS:
- MQTT Tool (Free)
- MQTT Explorer

Android:
- MQTT Dashboard
- IoT MQTT Panel
- Linear MQTT Dashboard

 Mobile App Configuration

1. Connection Settings:
   - Host: `49c61b879f584ea088a5db4106d1ac39.s1.eu.hivemq.cloud`
   - Port: `8883`
   - Client ID: `mobile-client-001` (or any unique ID)
   - Username: Your HiveMQ username
   - Password: Your HiveMQ password
   - SSL/TLS: Enabled
   - Protocol: MQTT 3.1.1 or 5.0

2. Subscribe to Telemetry:
   - Topic: `iot/device1/telemetry`
   - QoS: 1

3. Publish Commands:
   - Topic: `iot/device1/command`
   - QoS: 1
   - Payload examples:
     ```json
     {"switch": true}   // Turn switch ON
     {"switch": false}  // Turn switch OFF
     ```

  Message Formats

 Telemetry Message (Published by Emulator)

```json
{
  "timestamp": "2026-01-10 15:30:46",
  "device_id": "device1-emulator",
  "temperature": 25.34,
  "humidity": 55.67,
  "switch_state": false,
  "message_count": 1
}
```

 Command Message (Received by Emulator)

```json
{
  "switch": true
}
```

Valid values:
- `true` or `1`  Turn switch ON
- `false` or `0`  Turn switch OFF

  Troubleshooting

 Connection Issues

Problem: "Connection refused - bad username or password"
- Solution: Verify credentials in `config.json`

Problem: "Connection timeout"
- Solution: 
  - Check internet connectivity
  - Verify broker address and port
  - Ensure firewall allows port 8883

Problem: "Certificate verify failed"
- Solution: Ensure `use_tls` is set to `true` and Python has CA certificates installed

 Message Not Received

Problem: Mobile app doesn't receive messages
- Solution:
  - Verify topic names match exactly (case-sensitive)
  - Check QoS settings
  - Ensure mobile app is connected and subscribed

  Testing Checklist

- [ ] Emulator connects successfully to broker
- [ ] Temperature readings are generated (20-30°C)
- [ ] Humidity readings are generated (40-70%)
- [ ] Messages published every 5 seconds
- [ ] Mobile app receives telemetry messages
- [ ] Switch can be controlled from mobile app
- [ ] Switch state reflected in telemetry messages
- [ ] Screenshots captured for documentation

  MQTT Broker Options (Step 2)

 Option 1: HiveMQ Cloud [OK] (Current Configuration)
- Host: `49c61b879f584ea088a5db4106d1ac39.s1.eu.hivemq.cloud`
- Port: 8883 (TLS)
- Security: TLS/SSL + Username/Password
- QoS: 1 (At least once delivery)
- Free Tier: 100 connections, 10 GB/month
- Website: https://www.hivemq.com/mqtt-cloud-broker/

 Option 2: EMQX Cloud (Alternative Public Broker)
```json
"broker": "your-deployment.emqxsl.com",
"port": 8883,
"username": "your-emqx-username",
"password": "your-emqx-password",
"use_tls": true
```
- Free Tier: 25 connections, 1 GB/month
- Website: https://www.emqx.com/en/cloud

 Option 3: Local Mosquitto
```bash
 Install Mosquitto
 Windows: Download from https://mosquitto.org/download/
 Ubuntu: sudo apt-get install mosquitto mosquitto-clients

 Update config.json:
"broker": "localhost",
"port": 1883,
"use_tls": false
```

 Option 4: Azure IoT Hub (Optional Advanced)
See [AZURE_IOT_HUB_GUIDE.md](AZURE_IOT_HUB_GUIDE.md) for detailed setup instructions.

Note: Azure IoT Hub is optional and more complex. The public brokers (HiveMQ/EMQX) are sufficient for the assessment.

---

 🆚 Public Broker Comparison

| Feature | HiveMQ Cloud | EMQX Cloud | Mosquitto |
|---------|--------------|------------|------------|
| Free Tier | Yes (100 conn) | Yes (25 conn) | Yes (unlimited) |
| Setup | Easy | Easy | Moderate |
| TLS | Yes | Yes | Optional |
| Cloud-based | Yes | Yes | No (local) |
| Dashboard | Yes | Yes | No |
| Recommended | [OK][OK][OK] | [OK][OK] | [OK] |
```json
{
  "broker": "your-iothub-name.azure-devices.net",
  "port": 8883,
  "username": "your-iothub-name.azure-devices.net/device1",
  "password": "SharedAccessSignature sr=...",
  "use_tls": true
}
```

  Code Structure

```
sensor_and_actuator_emulator/
│
├── sensor_emulator.py       Main emulator code
├── config.json              Configuration file
├── requirements.txt         Python dependencies
├── README.md               This file
└── screenshots/            Screenshots for assessment
    ├── connection.png
    ├── telemetry.png
    └── command.png
```

  Assessment Documentation

 What to Include in Your Report

1. Code Listing: Include `sensor_emulator.py` in appendix
2. Configuration: Document broker settings from `config.json`
3. JSON Payload: Show example telemetry message
4. Screenshots:
   - Emulator running and publishing
   - Mobile app connected to broker
   - Mobile app receiving telemetry
   - Sending command from mobile app
   - Emulator responding to command

5. Technical Specifications:
   - Broker: HiveMQ Cloud
   - Port: 8883 (TLS)
   - Protocol: MQTT 3.1.1
   - QoS Level: 1
   - Security: TLS/SSL encryption + Username/Password authentication
   - Topics:
     - Telemetry: `iot/device1/telemetry`
     - Command: `iot/device1/command`

  License

This project is for educational purposes as part of an IoT assessment.

  Author

IoT Assessment Project - January 2026

---

Note: Remember to update your HiveMQ credentials in `config.json` before running the emulator!
