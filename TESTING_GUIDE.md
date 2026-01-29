 Testing & Validation Guide

This guide helps you systematically test and validate your IoT emulator for the assessment.

---

 Pre-Testing Checklist

Before starting tests, ensure:

- [ ] Python 3.7+ installed
- [ ] `pip install -r requirements.txt` completed
- [ ] HiveMQ credentials updated in `config.json`
- [ ] Mobile MQTT app installed
- [ ] Screenshots folder ready
- [ ] Good internet connection

---

 Test Suite

 Test 1: Environment Validation

Objective: Verify setup is correct

Steps:
```bash
python setup_check.py
```

Expected Output:
```
[OK] Python version: 3.x.x
[OK] paho-mqtt library is installed
[OK] config.json file found and valid
[OK] MQTT credentials are configured
[OK] ALL CHECKS PASSED!
```

Pass Criteria:
- All checks show [OK]
- No errors displayed

Screenshot: [NO] Not required

---

 Test 2: Emulator Connection

Objective: Verify emulator connects to MQTT broker

Steps:
1. Run emulator:
   ```bash
   python sensor_emulator.py
   ```

2. Observe output for connection message

Expected Output:
```
[2026-01-10 15:30:46] Connected successfully
[2026-01-10 15:30:46] Subscribed to command topic: iot/device1/command
[2026-01-10 15:30:46] Device: Temperature & Humidity Sensor with Switch
```

Pass Criteria:
- Connection successful message appears
- No error codes (1-5)
- Subscribed message appears

Screenshot: [YES] Required - `emulator_running.png`

---

 Test 3: Telemetry Generation

Objective: Verify sensor readings are generated and published

Steps:
1. Let emulator run for 30 seconds
2. Observe telemetry messages

Expected Output:
```
[2026-01-10 15:30:46] Published 1: Temp: 25.34°C, Humidity: 55.67%, Switch:  OFF
[2026-01-10 15:30:51] Published 2: Temp: 27.89°C, Humidity: 62.34%, Switch:  OFF
[2026-01-10 15:30:56] Published 3: Temp: 22.45°C, Humidity: 48.91%, Switch:  OFF
```

Pass Criteria:
- Messages published every 5 seconds
- Temperature: 20.00 - 30.00°C
- Humidity: 40.00 - 70.00%
- Switch state shown
- Message counter increments

Screenshot: [YES] Included in Test 2 screenshot

---

 Test 4: Mobile App Connection

Objective: Verify mobile app connects to same broker

Steps:
1. Open mobile MQTT app
2. Configure connection:
   - Host: `49c61b879f584ea088a5db4106d1ac39.s1.eu.hivemq.cloud`
   - Port: `8883`
   - Username: (your HiveMQ username)
   - Password: (your HiveMQ password)
   - TLS: ON
3. Connect

Expected Result:
- Status shows "Connected" or green indicator
- No error messages

Pass Criteria:
- Connection successful
- Settings visible in screenshot
- Connection status clearly shown

Screenshot: [YES] Required - `mobile_connected.png`

---

 Test 5: Telemetry Reception on Mobile

Objective: Verify mobile app receives sensor data

Steps:
1. In mobile app, subscribe to topic: `iot/device1/telemetry`
2. Set QoS: 1
3. Wait for messages to arrive

Expected Result:
- Messages appear every 5 seconds
- JSON format visible
- All fields present:
  - timestamp
  - device_id
  - temperature
  - humidity
  - switch_state
  - message_count

Example Message:
```json
{
  "timestamp": "2026-01-10 15:30:46",
  "device_id": "device1-emulator",
  "temperature": 25.34,
  "humidity": 55.67,
  "switch_state": false,
  "message_count": 8
}
```

Pass Criteria:
- Multiple messages received
- All JSON fields present
- Values within expected ranges
- Continuous updates

Screenshot: [YES] Required - `telemetry_received.png`

---

 Test 6: Switch Control - Turn ON

Objective: Verify switch can be turned ON via mobile app

Steps:
1. In mobile app, prepare to publish:
   - Topic: `iot/device1/command`
   - QoS: 1
   - Payload: `{"switch": true}`
2. Send message
3. Observe emulator console

Expected Output (Emulator):
```
[2026-01-10 15:31:15] Received command: {"switch": true}
[2026-01-10 15:31:15] [OK] Switch state changed: False  True (ON)
[2026-01-10 15:31:16] Published 14: Temp: 26.78°C, Humidity: 58.23%, Switch:  ON
```

Expected Result (Mobile):
- Next telemetry message shows: `"switch_state": true`

Pass Criteria:
- Emulator receives command
- State change message appears
- Subsequent telemetry shows switch ON
- Mobile app sees updated state

Screenshot: [YES] Required - `command_sent.png` (mobile app)
Screenshot: [YES] Required - `emulator_response.png` (emulator console)

---

 Test 7: Switch Control - Turn OFF

Objective: Verify switch can be turned OFF via mobile app

Steps:
1. In mobile app, publish:
   - Topic: `iot/device1/command`
   - Payload: `{"switch": false}`
2. Send message
3. Observe emulator console

Expected Output (Emulator):
```
[2026-01-10 15:32:00] Received command: {"switch": false}
[2026-01-10 15:32:00] [OK] Switch state changed: True  False (OFF)
[2026-01-10 15:32:01] Published 23: Temp: 24.12°C, Humidity: 51.67%, Switch:  OFF
```

Pass Criteria:
- Emulator receives command
- State change confirmed
- Subsequent telemetry shows switch OFF
- Mobile app sees updated state

Screenshot: [YES] Can use same screenshots from Test 6

---

 Test 8: Multiple State Toggles

Objective: Verify switch can be toggled multiple times

Steps:
1. Send command: `{"switch": true}` - wait 10 seconds
2. Send command: `{"switch": false}` - wait 10 seconds
3. Send command: `{"switch": true}` - wait 10 seconds
4. Send command: `{"switch": false}` - wait 10 seconds

Expected Result:
- Each command acknowledged
- State changes reflected in telemetry
- No errors or delays

Pass Criteria:
- All commands processed successfully
- State always matches last command
- No command lost

Screenshot: [NO] Not required (functionality test)

---

 Test 9: Invalid Command Handling

Objective: Verify emulator handles invalid commands gracefully

Steps:
1. Send invalid JSON: `{switch: true}` (missing quotes)
2. Send wrong field: `{"relay": true}`
3. Send empty payload: `{}`

Expected Output:
```
[2026-01-10 15:33:00] [ERR] Error: Invalid JSON in command message
[2026-01-10 15:33:05] [WARN] Warning: Command does not contain 'switch' field
[2026-01-10 15:33:10] [WARN] Warning: Command does not contain 'switch' field
```

Pass Criteria:
- Emulator logs errors appropriately
- Emulator continues running (no crash)
- Switch state unchanged
- Telemetry continues publishing

Screenshot: [NO] Not required

---

 Test 10: Disconnection & Reconnection

Objective: Verify emulator handles network interruptions

Steps:
1. Let emulator run for 30 seconds
2. Disconnect internet or stop broker (if local)
3. Wait 10 seconds
4. Reconnect internet

Expected Output:
```
[2026-01-10 15:34:00] [WARN] Not connected. Waiting for connection...
[2026-01-10 15:34:05] [WARN] Not connected. Waiting for connection...
[2026-01-10 15:34:10] Connected successfully
[2026-01-10 15:34:10] Subscribed to command topic: iot/device1/command
[2026-01-10 15:34:11] Published 47: Temp: 28.56°C, Humidity: 63.42%, Switch:  OFF
```

Pass Criteria:
- Emulator detects disconnection
- Automatic reconnection attempt
- Telemetry resumes after reconnection
- No data loss (except during outage)

Screenshot: [NO] Not required

---

 Test 11: Long-Running Stability

Objective: Verify emulator runs reliably over extended period

Steps:
1. Run emulator for 5 minutes
2. Monitor for any issues

Expected Result:
- Continuous telemetry publishing
- No memory leaks
- No unexpected errors
- Message counter increments correctly (should reach ~60)

Pass Criteria:
- Emulator runs without crashes
- Memory usage stable
- All messages published successfully

Screenshot: [NO] Not required

---

 Test 12: Graceful Shutdown

Objective: Verify emulator shuts down cleanly

Steps:
1. While emulator is running, press `Ctrl+C`
2. Observe shutdown process

Expected Output:
```
^C
[2026-01-10 15:35:00] Shutting down emulator...
[2026-01-10 15:35:00] Disconnected from broker
[2026-01-10 15:35:00] Total messages published: 73
```

Pass Criteria:
- Shutdown message displayed
- Clean disconnection from broker
- Message count displayed
- No errors or exceptions

Screenshot: [NO] Not required

---

 Test Results Summary

Fill this table for your assessment documentation:

| Test  | Test Name | Status | Notes |
|--------|-----------|--------|-------|
| 1 | Environment Validation | ⬜ Pass / Fail | |
| 2 | Emulator Connection | ⬜ Pass / Fail | |
| 3 | Telemetry Generation | ⬜ Pass / Fail | |
| 4 | Mobile App Connection | ⬜ Pass / Fail | |
| 5 | Telemetry Reception | ⬜ Pass / Fail | |
| 6 | Switch Control - ON | ⬜ Pass / Fail | |
| 7 | Switch Control - OFF | ⬜ Pass / Fail | |
| 8 | Multiple Toggles | ⬜ Pass / Fail | |
| 9 | Invalid Commands | ⬜ Pass / Fail | |
| 10 | Reconnection | ⬜ Pass / Fail | |
| 11 | Long-Running | ⬜ Pass / Fail | |
| 12 | Graceful Shutdown | ⬜ Pass / Fail | |

---

 Troubleshooting Failed Tests

 Test 2 Failed: "Connection refused - bad username or password"

Solution:
1. Open `config.json`
2. Verify credentials are correct
3. Check for extra spaces or special characters
4. Ensure HiveMQ account is active

 Test 3 Failed: No telemetry published

Solution:
1. Check if connection successful (Test 2)
2. Verify topic name in config.json
3. Check firewall settings
4. Ensure QoS is set to 1

 Test 5 Failed: Mobile app not receiving messages

Solution:
1. Verify mobile app is connected
2. Check subscription topic matches exactly: `iot/device1/telemetry`
3. Ensure QoS is set to 1
4. Try reconnecting mobile app

 Test 6/7 Failed: Commands not working

Solution:
1. Verify command topic: `iot/device1/command`
2. Check JSON format: `{"switch": true}` (with quotes)
3. Ensure QoS is set to 1
4. Verify emulator is subscribed (check Test 2 output)

---

 Performance Metrics

Document these for your report:

| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Message frequency | Every 5s | | ⬜ |
| Connection time | < 5s | | ⬜ |
| Command response | < 1s | | ⬜ |
| Message size | ~180 bytes | | ⬜ |
| Memory usage | < 50MB | | ⬜ |
| CPU usage | < 5% | | ⬜ |

---

 Quality Attributes

Evaluate and document:

 Reliability
- [ ] Connects consistently
- [ ] Messages delivered reliably (QoS 1)
- [ ] Handles disconnections gracefully
- [ ] No data corruption

 Performance
- [ ] Publishes on schedule (every 5s)
- [ ] Low latency for commands (< 1s)
- [ ] Efficient resource usage
- [ ] Scales to longer run times

 Security
- [ ] TLS encryption enabled
- [ ] Authentication required
- [ ] Credentials not exposed in logs
- [ ] Secure configuration management

 Usability
- [ ] Clear console output
- [ ] Informative error messages
- [ ] Easy configuration
- [ ] Comprehensive documentation

 Maintainability
- [ ] Well-structured code
- [ ] Clear comments
- [ ] Modular design
- [ ] Configuration file separate from code

---

 Test Data Samples

Collect these for your report:

 Sample Telemetry Messages (5 examples)
```
1. {"timestamp": "...", "temperature": 25.34, ...}
2. {"timestamp": "...", "temperature": 27.89, ...}
3. {"timestamp": "...", "temperature": 22.45, ...}
4. {"timestamp": "...", "temperature": 29.12, ...}
5. {"timestamp": "...", "temperature": 24.67, ...}
```

 Sample Commands
```
Turn ON:  {"switch": true}
Turn OFF: {"switch": false}
```

 Temperature Statistics
```
Minimum: ___ °C
Maximum: ___ °C
Average: ___ °C
```

 Humidity Statistics
```
Minimum: ___ %
Maximum: ___ %
Average: ___ %
```

---

 Final Validation

Before submitting assessment:

- [ ] All tests completed
- [ ] All required screenshots captured
- [ ] Screenshots are clear and readable
- [ ] Test results documented
- [ ] Performance metrics recorded
- [ ] Code runs without errors
- [ ] Documentation is complete
- [ ] Config file has correct credentials
- [ ] Mobile app demonstrated working
- [ ] Command control demonstrated

---

 Assessment Evidence Checklist

Include in your report:

- [ ] Test results summary table
- [ ] Screenshot: Emulator running
- [ ] Screenshot: Mobile app connected
- [ ] Screenshot: Telemetry received
- [ ] Screenshot: Command sent
- [ ] Screenshot: Emulator response
- [ ] Sample telemetry JSON
- [ ] Sample command JSON
- [ ] Performance metrics
- [ ] Quality attributes evaluation
- [ ] Troubleshooting notes (if any issues)

---

All tests completed? You're ready to submit! 
