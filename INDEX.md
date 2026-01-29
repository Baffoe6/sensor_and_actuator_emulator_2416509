  Documentation Index

Welcome! This guide helps you navigate all the documentation for your IoT Sensor & Actuator Emulator project.

---

  Getting Started (Start Here!)

New to the project? Start with these files in order:

1. [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Project overview and status
2. [QUICKSTART.md](QUICKSTART.md) - Get running in 3 steps
3. [README.md](README.md) - Complete documentation

---

  Documentation Files

 Essential Files

| File | Purpose | When to Use |
|------|---------|-------------|
| [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) | Project overview, status, and quick reference | First time overview |
| [QUICKSTART.md](QUICKSTART.md) | Quick setup and running instructions | Want to start immediately |
| [README.md](README.md) | Complete system documentation | Need detailed information |
| [PUBLIC_BROKERS_GUIDE.md](PUBLIC_BROKERS_GUIDE.md) | HiveMQ & EMQX setup guide | Setting up broker |

 Assessment Help

| File | Purpose | When to Use |
|------|---------|-------------|
| [ASSESSMENT_GUIDE.md](ASSESSMENT_GUIDE.md) | Step-by-step assessment documentation | Writing your report |
| [TESTING_GUIDE.md](TESTING_GUIDE.md) | Complete test suite and validation | Testing your system |
| [DIAGRAMS.md](DIAGRAMS.md) | System architecture diagrams | Need visuals for report |

 Advanced Topics (Optional)

| File | Purpose | When to Use |
|------|---------|-------------|
| [AZURE_IOT_HUB_GUIDE.md](AZURE_IOT_HUB_GUIDE.md) | Azure IoT Hub integration (optional) | Exploring enterprise IoT |
| [screenshots/README.md](screenshots/README.md) | Screenshot requirements | Capturing evidence |

---

 ️ Files by Task

 I want to...

 ...set up the project
1. Read: [QUICKSTART.md](QUICKSTART.md)
2. Run: `python setup_check.py`
3. Edit: `config.json` (add credentials)
4. Run: `python sensor_emulator.py`

 ...understand the system
1. Read: [README.md](README.md) - Features section
2. Read: [DIAGRAMS.md](DIAGRAMS.md) - System architecture
3. Review: `sensor_emulator.py` - Code structure

 ...test everything
1. Read: [TESTING_GUIDE.md](TESTING_GUIDE.md)
2. Run: All tests in sequence
3. Document: Test results

 ...write my assessment report
1. Read: [ASSESSMENT_GUIDE.md](ASSESSMENT_GUIDE.md)
2. Use: [DIAGRAMS.md](DIAGRAMS.md) for visuals
3. Capture: Screenshots per [screenshots/README.md](screenshots/README.md)
4. Include: Code from `sensor_emulator.py`
5. Document: Configuration from `config.json`

 ...set up HiveMQ or EMQX broker
1. Read: [PUBLIC_BROKERS_GUIDE.md](PUBLIC_BROKERS_GUIDE.md)
2. Choose: HiveMQ Cloud (recommended) or EMQX Cloud
3. Follow: Step-by-step setup
4. Update: `config.json` with credentials
5. Test: Connection and messaging

 ...use Azure IoT Hub (optional)
1. Read: [AZURE_IOT_HUB_GUIDE.md](AZURE_IOT_HUB_GUIDE.md)
2. Follow: Step-by-step setup
3. Update: `config.json` with Azure settings
4. Test: Connection and messaging

 ...configure the mobile app
1. Read: [QUICKSTART.md](QUICKSTART.md) - Mobile App section
2. Or: [README.md](README.md) - Mobile App Integration section
3. Configure: App settings from `config.json`
4. Test: Subscribe and publish

 ...troubleshoot issues
1. Run: `python setup_check.py`
2. Check: [README.md](README.md) - Troubleshooting section
3. Review: [TESTING_GUIDE.md](TESTING_GUIDE.md) - Troubleshooting Failed Tests
4. Verify: `config.json` credentials

---

  Code Files

| File | Description |
|------|-------------|
| `sensor_emulator.py` | Main emulator implementation (10KB) |
| `config.json` | Configuration file (UPDATE CREDENTIALS!) |
| `setup_check.py` | Setup validation script |
| `requirements.txt` | Python dependencies |

---

  Assessment Steps

 Step 1: Emulate Sensors & Actuator [OK]

Implementation: `sensor_emulator.py`
Documentation: [README.md](README.md)
Key Features:
- Temperature sensor (20-30°C)
- Humidity sensor (40-70%)
- Digital switch (ON/OFF)
- JSON payload format

 Step 2: MQTT Broker Setup [OK]

Configuration: `config.json`
Documentation: [README.md](README.md) - MQTT Broker Options
Broker: HiveMQ Cloud (default) or Azure IoT Hub (highest marks)
Security: TLS/SSL, Username/Password or SAS Token

 Step 3: Mobile MQTT App 

Documentation: [QUICKSTART.md](QUICKSTART.md) - Mobile App Section
Screenshots: [screenshots/README.md](screenshots/README.md)
Tasks:
- Install mobile MQTT app
- Connect to broker
- Subscribe to telemetry
- Publish commands
- Capture screenshots

---

  Quick Reference

 Configuration File
```
config.json
├── mqtt (broker settings)
├── topics (telemetry & command)
├── sensor (ranges & interval)
└── device (name & location)
```

 Topics
- Telemetry: `iot/device1/telemetry` (publish)
- Command: `iot/device1/command` (subscribe)

 Commands
```bash
 Verify setup
python setup_check.py

 Run emulator
python sensor_emulator.py

 Stop emulator
Ctrl+C
```

 JSON Payloads
```json
// Telemetry
{
  "timestamp": "2026-01-10 15:30:46",
  "temperature": 25.34,
  "humidity": 55.67,
  "switch_state": false
}

// Command
{"switch": true}   // Turn ON
{"switch": false}  // Turn OFF
```

---

  Screenshots Needed

1. [YES] `emulator_running.png` - Emulator console output
2. [YES] `mobile_connected.png` - Mobile app connected
3. [YES] `telemetry_received.png` - Telemetry on mobile
4. [YES] `command_sent.png` - Command from mobile
5. [YES] `emulator_response.png` - Emulator responds to command

Details: See [screenshots/README.md](screenshots/README.md)

---

  Assessment Checklist

 Code Implementation
- [ ] Sensor emulation working
- [ ] Actuator control working
- [ ] JSON payloads correct
- [ ] Error handling implemented
- [ ] Code well-commented

 MQTT Configuration
- [ ] Broker connected
- [ ] Topics configured
- [ ] TLS enabled
- [ ] QoS set to 1
- [ ] Authentication working

 Mobile Integration
- [ ] App connected to broker
- [ ] Receiving telemetry
- [ ] Sending commands
- [ ] Commands working
- [ ] Screenshots captured

 Documentation
- [ ] Code in appendix
- [ ] Configuration documented
- [ ] Broker details specified
- [ ] Topic structure explained
- [ ] Security described
- [ ] Screenshots included

---

  Tips for Success

1. Read in Order:
   - PROJECT_SUMMARY.md  QUICKSTART.md  README.md

2. Test Early:
   - Run `setup_check.py` first
   - Follow [TESTING_GUIDE.md](TESTING_GUIDE.md)
   - Capture screenshots as you go

3. Documentation:
   - Use [ASSESSMENT_GUIDE.md](ASSESSMENT_GUIDE.md) as template
   - Include diagrams from [DIAGRAMS.md](DIAGRAMS.md)
   - Show understanding, not just code

4. For Maximum Marks:
   - Follow [AZURE_IOT_HUB_GUIDE.md](AZURE_IOT_HUB_GUIDE.md)
   - Demonstrate enterprise IoT platform
   - Show advanced security (SAS tokens)

---

 🆘 Need Help?

 Common Questions

Q: Which file should I read first?
A: Start with [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) for overview, then [QUICKSTART.md](QUICKSTART.md) to get running.

Q: How do I update my credentials?
A: Edit `config.json`, replace `your-hivemq-username` and `your-hivemq-password` with actual credentials.

Q: What screenshots do I need?
A: See [screenshots/README.md](screenshots/README.md) for complete list and requirements.

Q: How do I get maximum marks?
A: Use a public broker (HiveMQ or EMQX) with TLS enabled, proper testing, clear screenshots, and good documentation. Azure IoT Hub is optional for those wanting to explore enterprise platforms.

Q: My emulator won't connect. What do I do?
A: 
1. Run `python setup_check.py`
2. Check [README.md](README.md) - Troubleshooting section
3. Verify credentials in `config.json`

Q: Where do I find diagrams for my report?
A: [DIAGRAMS.md](DIAGRAMS.md) has all system architecture diagrams.

---

  Documentation Structure

```
Documentation Files
│
├── Getting Started
│   ├── PROJECT_SUMMARY.md     (Overview)
│   ├── QUICKSTART.md          (Quick setup)
│   └── README.md              (Complete docs)
│
├── Assessment
│   ├── ASSESSMENT_GUIDE.md    (Report help)
│   ├── TESTING_GUIDE.md       (Test suite)
│   └── screenshots/README.md  (Screenshot guide)
│
├── Technical
│   ├── DIAGRAMS.md            (Architecture)
│   └── sensor_emulator.py     (Code)
│
├── Advanced
│   └── AZURE_IOT_HUB_GUIDE.md (Azure setup)
│
└── Reference
    ├── INDEX.md               (This file)
    ├── config.json            (Configuration)
    └── requirements.txt       (Dependencies)
```

---

  Recommended Reading Order

 For Quick Start:
1. PROJECT_SUMMARY.md
2. QUICKSTART.md
3. Run emulator

 For Complete Understanding:
1. PROJECT_SUMMARY.md
2. README.md
3. DIAGRAMS.md
4. sensor_emulator.py (code review)

 For Assessment:
1. All above, then:
2. ASSESSMENT_GUIDE.md
3. TESTING_GUIDE.md
4. screenshots/README.md

 For Broker Setup:
1. PUBLIC_BROKERS_GUIDE.md (HiveMQ/EMQX)
2. Or AZURE_IOT_HUB_GUIDE.md (optional advanced)

---

  File Quick Links

| Need | File | Section |
|------|------|---------|
| Setup | QUICKSTART.md | Step 1-3 |
| Config | config.json | mqtt section |
| Run | README.md | Usage |
| Test | TESTING_GUIDE.md | Test Suite |
| Mobile | QUICKSTART.md | Mobile App |
| Report | ASSESSMENT_GUIDE.md | All |
| Diagrams | DIAGRAMS.md | All |
| Azure | AZURE_IOT_HUB_GUIDE.md | All |
| Troubleshoot | README.md | Troubleshooting |

---

Ready to start? Go to [QUICKSTART.md](QUICKSTART.md)!

Writing your report? Go to [ASSESSMENT_GUIDE.md](ASSESSMENT_GUIDE.md)!

Setting up broker? Go to [PUBLIC_BROKERS_GUIDE.md](PUBLIC_BROKERS_GUIDE.md)!

---

Last updated: January 10, 2026
