 Quick Start Guide

 Getting Started in 3 Steps

 Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

 Step 2: Configure Your Credentials
Edit `config.json` and replace these values:
```json
"username": "your-actual-hivemq-username",
"password": "your-actual-hivemq-password"
```

 Step 3: Run the Emulator
```bash
python sensor_emulator.py
```

---

 Verify Your Setup

Before running the emulator, check your environment:
```bash
python setup_check.py
```

This will verify:
- [OK] Python version (3.7+)
- [OK] paho-mqtt library installed
- [OK] config.json exists and is valid
- [OK] Credentials are configured

---

 Mobile App Quick Setup

 iOS - MQTT Tool
1. Download "MQTT Tool" from App Store
2. Add new broker:
   - Name: HiveMQ Cloud
   - Host: `49c61b879f584ea088a5db4106d1ac39.s1.eu.hivemq.cloud`
   - Port: `8883`
   - TLS: ON
   - Username: (your HiveMQ username)
   - Password: (your HiveMQ password)
3. Subscribe to: `iot/device1/telemetry`
4. To control switch, publish to: `iot/device1/command`
   - Payload: `{"switch": true}` or `{"switch": false}`

 Android - MQTT Dashboard
1. Download "MQTT Dashboard" from Play Store
2. Create new connection:
   - Server: `49c61b879f584ea088a5db4106d1ac39.s1.eu.hivemq.cloud`
   - Port: `8883`
   - SSL: Enabled
   - Username: (your HiveMQ username)
   - Password: (your HiveMQ password)
3. Add subscription: `iot/device1/telemetry`
4. Add publish button: `iot/device1/command`

---

 Testing Commands

 Turn Switch ON
```json
{"switch": true}
```

 Turn Switch OFF
```json
{"switch": false}
```

---

 Common Issues

 "Connection refused - bad username or password"
- Check credentials in config.json
- Ensure no extra spaces in username/password
- Verify HiveMQ/EMQX account is active
- Try regenerating credentials in broker dashboard

 "Connection timeout"
- Check internet connection
- Verify broker address is correct
- Ensure firewall allows port 8883

 "Module not found: paho"
- Run: `pip install paho-mqtt`

---

 Project Structure

```
sensor_and_actuator_emulator/
├── sensor_emulator.py        Main emulator (run this)
├── config.json               MQTT configuration
├── setup_check.py            Setup verification
├── requirements.txt          Python dependencies
├── README.md                Full documentation
├── ASSESSMENT_GUIDE.md      Assessment documentation
├── QUICKSTART.md            This file
└── screenshots/             Place screenshots here
```

---

 Next Steps for Assessment

1. [OK] Run emulator and verify it connects
2. [OK] Connect mobile app and see telemetry
3. [OK] Send command from mobile app
4. [OK] Capture all required screenshots
5. [OK] Include code in your report appendix
6. [OK] Document broker configuration
7. [OK] Submit with screenshots

---

Need Help? Check README.md for detailed documentation.
