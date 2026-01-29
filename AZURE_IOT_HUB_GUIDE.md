 Azure IoT Hub Integration Guide

 Overview

For maximum assessment marks, configure the emulator to work with Azure IoT Hub using MQTT protocol with proper security (TLS and SAS tokens).

 Prerequisites

1. Azure account with student free credits
2. Azure IoT Hub resource created
3. Device registered in IoT Hub

---

 Step 1: Create Azure IoT Hub

 Using Azure Portal

1. Sign in to Azure Portal:
   - Go to https://portal.azure.com
   - Sign in with your student account

2. Create IoT Hub:
   - Click "Create a resource"
   - Search for "IoT Hub"
   - Click "Create"
   
3. Configure IoT Hub:
   - Subscription: Your student subscription
   - Resource Group: Create new (e.g., "iot-assessment-rg")
   - IoT Hub Name: Choose unique name (e.g., "my-iot-hub-2026")
   - Region: Choose closest region
   - Tier: F1 (Free) - sufficient for assessment
   - Click "Review + Create"

4. Wait for Deployment:
   - Takes 2-3 minutes
   - Click "Go to resource" when complete

---

 Step 2: Register Device

1. Navigate to IoT Hub:
   - In Azure Portal, go to your IoT Hub resource

2. Add Device:
   - Left menu: Click "Devices"
   - Click "+ Add Device"
   - Device ID: `device1-emulator`
   - Authentication type: Symmetric key (default)
   - Auto-generate keys: Yes (checked)
   - Click "Save"

3. Get Device Connection Details:
   - Click on your device (`device1-emulator`)
   - Copy these values:
     - Primary Key
     - Connection String

---

 Step 3: Generate SAS Token

Azure IoT Hub requires a Shared Access Signature (SAS) token for authentication.

 Option A: Using Azure CLI (Recommended)

```bash
 Install Azure CLI if not already installed
 Windows: Download from https://aka.ms/installazurecliwindows

 Login
az login

 Generate SAS token (valid for 1 hour)
az iot hub generate-sas-token \
  --hub-name <your-iot-hub-name> \
  --device-id device1-emulator \
  --duration 3600
```

 Option B: Using Python Script

Create `generate_sas_token.py`:

```python
import base64
import hmac
import hashlib
import time
from urllib.parse import quote_plus

def generate_sas_token(uri, key, policy_name, expiry=3600):
    ttl = time.time() + expiry
    sign_key = "%s\n%d" % ((quote_plus(uri)), int(ttl))
    signature = base64.b64encode(
        hmac.HMAC(
            base64.b64decode(key), 
            sign_key.encode('utf-8'), 
            hashlib.sha256
        ).digest()
    )
    
    rawtoken = {
        'sr': uri,
        'sig': signature,
        'se': str(int(ttl))
    }
    
    if policy_name is not None:
        rawtoken['skn'] = policy_name
    
    return 'SharedAccessSignature ' + '&'.join(
        ['%s=%s' % (k, quote_plus(v)) for k, v in rawtoken.items()]
    )

 Configuration
iot_hub_name = "your-iot-hub-name"
device_id = "device1-emulator"
device_key = "your-device-primary-key"   From Azure Portal

 Generate URI
uri = f"{iot_hub_name}.azure-devices.net/devices/{device_id}"

 Generate token (valid for 1 hour)
sas_token = generate_sas_token(uri, device_key, None, expiry=3600)

print("SAS Token:")
print(sas_token)
```

Run it:
```bash
python generate_sas_token.py
```

---

 Step 4: Configure Emulator for Azure IoT Hub

Update `config.json`:

```json
{
    "mqtt": {
        "broker": "your-iot-hub-name.azure-devices.net",
        "port": 8883,
        "username": "your-iot-hub-name.azure-devices.net/device1-emulator/?api-version=2021-04-12",
        "password": "SharedAccessSignature sr=your-iot-hub-name.azure-devices.net%2Fdevices%2Fdevice1-emulator&sig=...&se=...",
        "client_id": "device1-emulator",
        "use_tls": true,
        "qos": 1
    },
    "topics": {
        "telemetry": "devices/device1-emulator/messages/events/",
        "command": "devices/device1-emulator/messages/devicebound/"
    },
    "sensor": {
        "temperature_min": 20.0,
        "temperature_max": 30.0,
        "humidity_min": 40.0,
        "humidity_max": 70.0,
        "publish_interval": 5
    },
    "device": {
        "name": "Temperature & Humidity Sensor with Switch",
        "location": "Room A",
        "initial_switch_state": false
    }
}
```

 Important Azure IoT Hub Settings:

| Setting | Value | Notes |
|---------|-------|-------|
| Broker | `<hub-name>.azure-devices.net` | Replace with your IoT Hub name |
| Port | `8883` | MQTT over TLS |
| Username | `<hub-name>.azure-devices.net/<device-id>/?api-version=2021-04-12` | Include API version |
| Password | SAS Token | Generated in Step 3 |
| Telemetry Topic | `devices/<device-id>/messages/events/` | Azure-specific format |
| Command Topic | `devices/<device-id>/messages/devicebound/` | Wildcard subscription |

---

 Step 5: Run Emulator with Azure IoT Hub

```bash
python sensor_emulator.py
```

Expected output:
```
================================================================================
IoT SENSOR AND ACTUATOR EMULATOR
================================================================================

[2026-01-10 15:30:45] Initializing MQTT client...
[2026-01-10 15:30:45] Broker: your-iot-hub-name.azure-devices.net:8883
[2026-01-10 15:30:45] TLS: Enabled
[2026-01-10 15:30:46] Connected successfully
[2026-01-10 15:30:46] Subscribed to command topic: devices/device1-emulator/messages/devicebound/
[2026-01-10 15:30:46] Device: Temperature & Humidity Sensor with Switch
[2026-01-10 15:30:46] Starting sensor emulation...
```

---

 Step 6: Monitor Messages in Azure Portal

 View Telemetry:

1. Navigate to IoT Hub
2. Click "Overview"
3. View "Device to cloud messages" metric
4. Or use Azure IoT Explorer:
   - Download: https://github.com/Azure/azure-iot-explorer/releases
   - Connect to your IoT Hub
   - Select device `device1-emulator`
   - Click "Telemetry"  "Start"

 Send Commands:

1. Using Azure Portal:
   - Navigate to your device
   - Click "Message to Device"
   - Enter: `{"switch": true}`
   - Click "Send Message"

2. Using Azure CLI:
   ```bash
   az iot device c2d-message send \
     --hub-name your-iot-hub-name \
     --device-id device1-emulator \
     --data '{"switch": true}'
   ```

---

 Step 7: Mobile App with Azure IoT Hub

Most mobile MQTT apps can connect to Azure IoT Hub:

 Configuration:
```
Host: your-iot-hub-name.azure-devices.net
Port: 8883
Client ID: device1-emulator
Username: your-iot-hub-name.azure-devices.net/device1-emulator/?api-version=2021-04-12
Password: [SAS Token]
TLS: Enabled
```

 Subscribe:
- Topic: `devices/device1-emulator/messages/events/`

 Publish:
- Topic: `devices/device1-emulator/messages/devicebound/`
- Payload: `{"switch": true}`

---

 Comparison: HiveMQ vs Azure IoT Hub

| Feature | HiveMQ Cloud | Azure IoT Hub |
|---------|-------------|---------------|
| Setup Complexity | Easy | Moderate |
| Free Tier | Yes | Yes (F1 tier) |
| TLS Support | Yes | Yes |
| Authentication | Username/Password | SAS Token |
| Topic Format | Custom | Azure-specific |
| Management UI | Basic | Comprehensive |
| Assessment Marks | Good | Highest |
| Learning Value | Basic MQTT | Enterprise IoT |

---

 Troubleshooting Azure IoT Hub

 "Connection refused - not authorized"
- Solution: Regenerate SAS token (tokens expire)
- Check: Username format includes `/?api-version=2021-04-12`

 "Connection timeout"
- Solution: Verify IoT Hub name is correct
- Check: Port 8883 is not blocked by firewall

 "Invalid topic"
- Solution: Use Azure-specific topic format
- Telemetry: `devices/<device-id>/messages/events/`
- Commands: `devices/<device-id>/messages/devicebound/`

---

 Benefits for Assessment

Using Azure IoT Hub demonstrates:

1. [YES] Enterprise-grade IoT platform
2. [YES] Advanced security (SAS tokens)
3. [YES] Cloud integration knowledge
4. [YES] Azure services familiarity
5. [YES] Professional IoT implementation
6. [YES] Higher assessment marks

---

 Assessment Documentation

Include in your report:

 Technical Specifications:
- Platform: Azure IoT Hub
- Hub Name: your-iot-hub-name.azure-devices.net
- Device ID: device1-emulator
- Protocol: MQTT 3.1.1 over TLS
- Port: 8883
- Authentication: Shared Access Signature (SAS)
- Security: TLS 1.2 encryption
- QoS Level: 1

 Screenshots Required:
1. Azure Portal showing IoT Hub resource
2. Device registered in IoT Hub
3. Emulator connected to Azure IoT Hub
4. Telemetry visible in Azure IoT Explorer
5. Command sent from Azure Portal
6. Emulator responding to Azure command

---

 Resources

- Azure IoT Hub Docs: https://docs.microsoft.com/azure/iot-hub/
- MQTT Support: https://docs.microsoft.com/azure/iot-hub/iot-hub-mqtt-support
- Azure IoT Explorer: https://github.com/Azure/azure-iot-explorer
- Student Free Credits: https://azure.microsoft.com/free/students/

---

Note: SAS tokens expire! Regenerate tokens if connection fails after some time.
