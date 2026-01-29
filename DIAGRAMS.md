 System Architecture Diagrams

Use these diagrams in your assessment report.

---

 System Overview

```
┌─────────────────────────────────────────────────────────────┐
│                   IoT Sensor Emulator System                 │
└─────────────────────────────────────────────────────────────┘

┌──────────────────────┐
│  Python Emulator     │
│  (sensor_emulator.py)│
│                      │
│  ┌────────────────┐ │
│  │ Temperature    │ │  Generates: 20-30°C
│  │ Sensor         │ │  Interval: 5 seconds
│  └────────────────┘ │  Format: JSON
│                      │
│  ┌────────────────┐ │
│  │ Humidity       │ │  Generates: 40-70%
│  │ Sensor         │ │  Interval: 5 seconds
│  └────────────────┘ │  Format: JSON
│                      │
│  ┌────────────────┐ │
│  │ Digital Switch │ │  States: ON/OFF
│  │ (Actuator)     │ │  Control: MQTT Command
│  └────────────────┘ │
└──────────┬───────────┘
           │
           │ MQTT Messages
           │ (TLS Encrypted)
           │
           ▼
┌──────────────────────┐
│   MQTT Broker        │
│                      │
│  • HiveMQ Cloud OR   │  Port: 8883 (TLS)
│  • Mosquitto OR      │  QoS: 1
│  • Azure IoT Hub     │  Auth: Username/Password or SAS
│                      │
│  Topics:             │
│   telemetry         │  Device  Broker
│   command           │  Broker  Device
└──────────┬───────────┘
           │
           │ MQTT Messages
           │ (TLS Encrypted)
           │
           ▼
┌──────────────────────┐
│  Mobile MQTT Client  │
│                      │
│  • MQTT Tool (iOS)   │  Subscribe: telemetry
│  • MQTT Dashboard    │  Publish: commands
│  • IoT MQTT Panel    │
└──────────────────────┘
```

---

 Message Flow - Telemetry

```
┌─────────────┐                    ┌─────────────┐                    ┌─────────────┐
│  Emulator   │                    │    MQTT     │                    │   Mobile    │
│  (Device)   │                    │   Broker    │                    │     App     │
└──────┬──────┘                    └──────┬──────┘                    └──────┬──────┘
       │                                  │                                  │
       │  1. Generate sensor readings    │                                  │
       │     (temp, humidity, switch)     │                                  │
       │                                  │                                  │
       │  2. PUBLISH                      │                                  │
       │  Topic: iot/device1/telemetry    │                                  │
       │  Payload: JSON                   │                                  │
       │  QoS: 1                          │                                  │
       │─────────────────────────────────>│                                  │
       │                                  │                                  │
       │  3. PUBACK (QoS 1)               │                                  │
       │<─────────────────────────────────│                                  │
       │                                  │                                  │
       │                                  │  4. Forward message              │
       │                                  │     (to subscribed clients)      │
       │                                  │─────────────────────────────────>│
       │                                  │                                  │
       │                                  │  5. Display telemetry            │
       │                                  │     • Temperature                │
       │                                  │     • Humidity                   │
       │                                  │     • Switch state               │
       │                                  │                                  │
       │  6. Wait 5 seconds               │                                  │
       │                                  │                                  │
       │  7. Repeat (continuous loop)     │                                  │
       │                                  │                                  │
```

---

 Message Flow - Command

```
┌─────────────┐                    ┌─────────────┐                    ┌─────────────┐
│  Emulator   │                    │    MQTT     │                    │   Mobile    │
│  (Device)   │                    │   Broker    │                    │     App     │
└──────┬──────┘                    └──────┬──────┘                    └──────┬──────┘
       │                                  │                                  │
       │  1. SUBSCRIBE                    │                                  │
       │  Topic: iot/device1/command      │                                  │
       │─────────────────────────────────>│                                  │
       │                                  │                                  │
       │  2. SUBACK                       │                                  │
       │<─────────────────────────────────│                                  │
       │                                  │                                  │
       │                                  │  3. User taps "Switch ON"        │
       │                                  │                                  │
       │                                  │  4. PUBLISH                      │
       │                                  │     Topic: iot/device1/command   │
       │                                  │     Payload: {"switch": true}    │
       │                                  │     QoS: 1                       │
       │                                  │<─────────────────────────────────│
       │                                  │                                  │
       │                                  │  5. PUBACK (QoS 1)               │
       │                                  │─────────────────────────────────>│
       │                                  │                                  │
       │  6. Forward command              │                                  │
       │     (to subscribed device)       │                                  │
       │<─────────────────────────────────│                                  │
       │                                  │                                  │
       │  7. Process command              │                                  │
       │     • Parse JSON                 │                                  │
       │     • Update switch_state        │                                  │
       │     • switch_state = true        │                                  │
       │                                  │                                  │
       │  8. Next telemetry includes      │                                  │
       │     new switch state             │                                  │
       │─────────────────────────────────>│─────────────────────────────────>│
       │                                  │                                  │
```

---

 JSON Message Formats

 Telemetry Message (Device  Broker  Mobile)

```json
{
  "timestamp": "2026-01-10 15:30:46",
  "device_id": "device1-emulator",
  "temperature": 25.34,
  "humidity": 55.67,
  "switch_state": false,
  "message_count": 142
}
```

Field Descriptions:
- `timestamp` - ISO format timestamp of reading
- `device_id` - Unique identifier of the device
- `temperature` - Temperature in Celsius (float)
- `humidity` - Relative humidity percentage (float)
- `switch_state` - Boolean state of digital switch
- `message_count` - Sequential counter of published messages

 Command Message (Mobile  Broker  Device)

```json
{
  "switch": true
}
```

Field Descriptions:
- `switch` - Boolean command (true = ON, false = OFF)

---

 Security Architecture

```
┌──────────────────────────────────────────────────┐
│              Security Layers                     │
└──────────────────────────────────────────────────┘

┌──────────────────────────────────────────────────┐
│  Layer 1: Transport Layer Security (TLS)        │
│                                                  │
│  • Port 8883 (MQTT over TLS)                    │
│  • TLS 1.2 or higher                            │
│  • Certificate validation                       │
│  • Encrypted data in transit                    │
└──────────────┬───────────────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────────────┐
│  Layer 2: Authentication                         │
│                                                  │
│  HiveMQ / Mosquitto:                            │
│  • Username: unique identifier                  │
│  • Password: secure credential                  │
│                                                  │
│  Azure IoT Hub:                                 │
│  • SAS Token: time-limited signature            │
│  • Device identity validation                   │
└──────────────┬───────────────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────────────┐
│  Layer 3: Authorization (Topic-based)           │
│                                                  │
│  • Device can publish to: own telemetry topic   │
│  • Device can subscribe to: own command topic   │
│  • Topic hierarchy prevents cross-device access │
└──────────────┬───────────────────────────────────┘
               │
               ▼
┌──────────────────────────────────────────────────┐
│  Layer 4: Quality of Service (QoS 1)            │
│                                                  │
│  • At least once delivery guarantee             │
│  • Message acknowledgment required              │
│  • Prevents message loss                        │
└──────────────────────────────────────────────────┘
```

---

 Data Flow Diagram

```
START
  │
  ├─► Initialize MQTT Client
  │   ├─ Load config.json
  │   ├─ Set broker, port, credentials
  │   └─ Enable TLS
  │
  ├─► Connect to Broker
  │   ├─ Establish TCP connection
  │   ├─ TLS handshake
  │   ├─ Send CONNECT packet
  │   └─ Wait for CONNACK
  │
  ├─► Subscribe to Command Topic
  │   ├─ Send SUBSCRIBE packet
  │   └─ Wait for SUBACK
  │
  └─► Main Loop (infinite)
      │
      ├─► Generate Sensor Readings
      │   ├─ Random temperature (20-30°C)
      │   ├─ Random humidity (40-70%)
      │   └─ Current switch state
      │
      ├─► Create JSON Payload
      │   ├─ Add timestamp
      │   ├─ Add device_id
      │   ├─ Add sensor readings
      │   └─ Add message_count
      │
      ├─► Publish to Telemetry Topic
      │   ├─ Send PUBLISH packet (QoS 1)
      │   ├─ Wait for PUBACK
      │   └─ Log success/failure
      │
      ├─► Wait 5 seconds
      │
      └─► Check for Commands (async)
          ├─ Receive PUBLISH on command topic
          ├─ Parse JSON payload
          ├─ Extract "switch" field
          ├─ Update switch_state variable
          └─ Log state change
```

---

 Network Configuration

```
┌─────────────────────────────────────────────────┐
│              Network Settings                    │
└─────────────────────────────────────────────────┘

Device (Emulator)              MQTT Broker
─────────────────              ───────────────────
IP: DHCP assigned              Host: 49c61b879...hivemq.cloud
Port: Dynamic (ephemeral)      Port: 8883 (MQTT-TLS)
Protocol: TCP/IP               Protocol: TCP/IP
TLS: Client                    TLS: Server
Client ID: device1-emulator    Clean Session: true

Topics:
──────
Publish:  iot/device1/telemetry   (QoS 1)
Subscribe: iot/device1/command    (QoS 1)

Message Size:
────────────
Telemetry: ~180 bytes
Command:   ~20 bytes

Bandwidth:
──────────
Telemetry: 180 bytes × 12 msg/min = 2.16 KB/min
Command:   20 bytes × variable = minimal
```

---

 Component Interaction

```
┌──────────────────────────────────────────────────┐
│            Component Relationships               │
└──────────────────────────────────────────────────┘

Configuration (config.json)
         │
         │ Loads settings
         ▼
SensorActuatorEmulator Class
         │
         ├─► MQTT Client (Paho)
         │   │
         │   ├─► Connects to Broker
         │   ├─► Publishes telemetry
         │   └─► Receives commands
         │
         ├─► Sensor Simulator
         │   │
         │   ├─► Temperature Generator
         │   └─► Humidity Generator
         │
         └─► Actuator Controller
             │
             └─► Switch State Manager

Callbacks:
──────────
on_connect()     Called when connected
on_disconnect()  Called when disconnected
on_message()     Called when command received
on_publish()     Called when telemetry sent
```

---

 Quality of Service (QoS) Levels

```
┌──────────────────────────────────────────────────┐
│              MQTT QoS Levels                     │
└──────────────────────────────────────────────────┘

QoS 0 - At most once
────────────────────────
Sender ──────────────────> Receiver
       (Fire and forget)

[ERR] Not used in this project


QoS 1 - At least once [OK] USED
──────────────────────────────
Sender ──── PUBLISH ────────> Receiver
       <─── PUBACK ──────────
       (Acknowledged delivery)

[OK] Used for telemetry
[OK] Used for commands


QoS 2 - Exactly once
────────────────────────
Sender ──── PUBLISH ────────> Receiver
       <─── PUBREC ──────────
       ──── PUBREL ────────>
       <─── PUBCOMP ─────────
       (Guaranteed unique delivery)

[ERR] Not needed for this project
```

---

 Error Handling Flow

```
┌──────────────────────────────────────────────────┐
│              Error Handling                      │
└──────────────────────────────────────────────────┘

Connection Attempt
        │
        ├─► Success?
        │   ├─ YES  Proceed to subscribe
        │   └─ NO  Check error code
        │            │
        │            ├─ Code 1: Protocol version
        │            ├─ Code 2: Invalid client ID
        │            ├─ Code 3: Server unavailable
        │            ├─ Code 4: Bad credentials [OK]
        │            └─ Code 5: Not authorized
        │                       │
        │                       └─► Display error
        │                           Suggest fixes
        │                           Exit gracefully
        │
Command Received
        │
        ├─► Parse JSON
        │   ├─ Valid?  Process command
        │   └─ Invalid?  Log error
        │                Continue operation
        │
Publish Attempt
        │
        ├─► Network OK?
        │   ├─ YES  Send packet
        │   └─ NO  Log warning
        │           Retry on reconnect
```

---

Use these diagrams in your assessment report to demonstrate understanding of:
- System architecture
- Message flows
- Security implementation
- Error handling
- Component interactions
