 Public MQTT Brokers Setup Guide

This guide covers setup for HiveMQ Cloud and EMQX Cloud - both excellent free public brokers with TLS support.

---

 Overview

Both HiveMQ and EMQX offer:
- [YES] Free tier (sufficient for assessment)
- [YES] Cloud-based (no local installation)
- [YES] TLS/SSL encryption
- [YES] Web dashboard
- [YES] MQTT 3.1.1 support
- [YES] Easy setup

---

 Option 1: HiveMQ Cloud [RECOMMENDED] RECOMMENDED

Current Configuration: Already set up in `config.json`

 Features
- Free Tier: 100 concurrent connections, 10 GB data/month
- TLS: Included
- Regions: Global (auto-selected)
- Dashboard: Web-based monitoring
- Best for: Quick setup, reliable service

 Setup Steps

 1. Create Account
1. Visit: https://console.hivemq.cloud/
2. Click "Sign Up" (free, no credit card required)
3. Verify email address

 2. Create Cluster
1. Login to HiveMQ Console
2. Click "Create Cluster"
3. Select:
   - Plan: Free
   - Name: my-iot-cluster (or any name)
   - Region: Auto (or nearest to you)
4. Click "Create" (takes 1-2 minutes)

 3. Get Connection Details
1. Open your cluster
2. Note the Cluster URL (format: `xxxxx.s1.eu.hivemq.cloud`)
3. This is your broker address

 4. Create Credentials
1. In cluster dashboard, go to "Access Management"
2. Click "Add Credentials"
3. Enter:
   - Username: device1 (or any name)
   - Password: (create strong password)
4. Click "Add"
5. Important: Save these credentials!

 5. Update config.json
```json
{
  "mqtt": {
    "broker": "YOUR-CLUSTER-URL.s1.eu.hivemq.cloud",
    "port": 8883,
    "username": "device1",
    "password": "your-password",
    "client_id": "device1-emulator",
    "use_tls": true,
    "qos": 1
  }
}
```

 6. Test Connection
```bash
python sensor_emulator.py
```

Expected output:
```
[2026-01-10 15:30:46] Connected successfully
```

 HiveMQ Dashboard Features
- Overview: Connection statistics
- Clients: Active client list
- Activity: Message flow visualization
- Logs: Connection and error logs

---

 Option 2: EMQX Cloud (Alternative)

 Features
- Free Tier: 25 concurrent connections, 1 GB data/month
- TLS: Included
- Regions: Multiple (choose nearest)
- Dashboard: Advanced monitoring
- Best for: Those familiar with EMQX

 Setup Steps

 1. Create Account
1. Visit: https://www.emqx.com/en/cloud
2. Click "Start Free" or "Sign Up"
3. Register with email
4. Verify email address

 2. Create Deployment
1. Login to EMQX Cloud Console
2. Click "New Deployment"
3. Select:
   - Plan: Serverless (Free)
   - Region: Choose nearest region
   - Name: iot-emulator-broker
4. Click "Deploy" (takes 2-3 minutes)

 3. Get Connection Details
1. Open your deployment
2. Click "Overview"
3. Note:
   - Address: your-deployment.emqxsl.com
   - Port: 8883 (TLS)
   - Status: Running

 4. Create Authentication
1. In deployment dashboard, go to "Authentication"
2. Click "Add"
3. Select "Username/Password"
4. Enter:
   - Username: device1
   - Password: (create strong password)
5. Click "Confirm"
6. Important: Save credentials!

 5. Update config.json
```json
{
  "mqtt": {
    "broker": "your-deployment.emqxsl.com",
    "port": 8883,
    "username": "device1",
    "password": "your-password",
    "client_id": "device1-emulator",
    "use_tls": true,
    "qos": 1
  }
}
```

 6. Test Connection
```bash
python sensor_emulator.py
```

 EMQX Dashboard Features
- Overview: Real-time metrics
- Clients: Connected devices
- Topics: Topic tree visualization
- Monitoring: Advanced analytics
- Rules: Message routing (advanced)

---

 Comparison Table

| Feature | HiveMQ Cloud | EMQX Cloud |
|---------|--------------|------------|
| Free Connections | 100 | 25 |
| Free Data/Month | 10 GB | 1 GB |
| Setup Time | 2-3 minutes | 3-4 minutes |
| Dashboard | Simple, clear | Advanced |
| TLS Certificate | Auto | Auto |
| Regions | Auto/Global | Multiple choice |
| Best For | Quick start | Advanced users |
| Reliability | Excellent | Excellent |
| Documentation | Good | Extensive |

Recommendation: Start with HiveMQ Cloud - it's simpler and has more generous free tier.

---

 Connection Configuration

 For Both Brokers

Required Settings:
- Port: 8883 (MQTT over TLS)
- Protocol: MQTT 3.1.1
- TLS: Enabled
- Clean Session: True
- Keep Alive: 60 seconds

Topics:
- Telemetry: `iot/device1/telemetry` (publish)
- Command: `iot/device1/command` (subscribe)

QoS:
- Use QoS 1 for both publish and subscribe
- Guarantees "at least once" delivery

---

 Testing Your Broker

 Quick Test Commands

Using Mosquitto Clients (if installed):

Subscribe to telemetry:
```bash
mosquitto_sub -h YOUR-BROKER-URL -p 8883 \
  -t "iot/device1/telemetry" \
  -u "device1" -P "your-password" \
  --capath /etc/ssl/certs/
```

Publish command:
```bash
mosquitto_pub -h YOUR-BROKER-URL -p 8883 \
  -t "iot/device1/command" \
  -u "device1" -P "your-password" \
  -m '{"switch": true}' \
  --capath /etc/ssl/certs/
```

Using Python Emulator:
Simply run:
```bash
python sensor_emulator.py
```

---

 Mobile App Configuration

 For HiveMQ Cloud

```
Server: YOUR-CLUSTER-URL.s1.eu.hivemq.cloud
Port: 8883
Client ID: mobile-client-001
Username: device1
Password: your-password
SSL/TLS: ON
Protocol: MQTT 3.1.1
```

 For EMQX Cloud

```
Server: your-deployment.emqxsl.com
Port: 8883
Client ID: mobile-client-001
Username: device1
Password: your-password
SSL/TLS: ON
Protocol: MQTT 3.1.1
```

---

 Troubleshooting

 Connection Issues

Problem: "Connection refused - bad username or password"

HiveMQ Solution:
1. Go to HiveMQ Console
2. Access Management  Credentials
3. Verify username exists
4. Delete and recreate if needed

EMQX Solution:
1. Go to EMQX Console
2. Authentication  Username/Password
3. Verify credentials
4. Edit or recreate if needed

---

Problem: "Connection timeout"

Solution (Both):
1. Check internet connection
2. Verify broker URL is correct (no http://, no spaces)
3. Ensure port is 8883
4. Check firewall allows outbound port 8883
5. Verify deployment is "Running" in dashboard

---

Problem: "TLS handshake failed"

Solution (Both):
1. Ensure `use_tls` is `true` in config.json
2. Check Python has CA certificates:
   ```bash
   pip install certifi
   ```
3. Update paho-mqtt to latest:
   ```bash
   pip install --upgrade paho-mqtt
   ```

---

Problem: "Client ID already in use"

Solution (Both):
1. Change `client_id` in config.json to unique value
2. Or enable "Clean Session" (already default)
3. Stop any other instances of emulator

---

 Monitoring Your Broker

 HiveMQ Cloud Dashboard

View Connection:
1. Login to HiveMQ Console
2. Open your cluster
3. Go to "Clients" tab
4. Look for "device1-emulator"
5. Should show "Connected"

View Messages:
1. Go to "Activity" tab
2. See real-time message flow
3. Monitor publish/subscribe activity

 EMQX Cloud Dashboard

View Connection:
1. Login to EMQX Console
2. Open your deployment
3. Go to "Clients" tab
4. Look for "device1-emulator"
5. Check connection status

View Topics:
1. Go to "Topics" tab
2. See topic tree
3. Monitor message rates

---

 Security Best Practices

 For Both Brokers

1. Strong Passwords:
   - Minimum 12 characters
   - Mix of letters, numbers, symbols
   - Use password manager

2. Unique Client IDs:
   - Different for each device
   - Don't share between emulator and mobile app

3. TLS Always On:
   - Never use port 1883 (unencrypted)
   - Always use port 8883 (TLS)

4. Credentials Security:
   - Don't commit to Git
   - Don't share publicly
   - Rotate periodically

5. Topic Permissions:
   - HiveMQ: All topics by default
   - EMQX: Configure ACLs if needed

---

 Free Tier Limits

 HiveMQ Cloud Free

- [YES] 100 concurrent connections
- [YES] 10 GB data transfer/month
- [YES] Unlimited messages
- [YES] All features enabled
- [YES] Community support

For Assessment: More than sufficient

 EMQX Cloud Serverless

- [YES] 25 concurrent connections
- [YES] 1 GB data transfer/month
- [YES] 1 million messages/month
- [YES] Basic features
- [YES] Community support

For Assessment: Sufficient (1 device + 1 mobile = 2 connections)

---

 Which Should You Choose?

 Choose HiveMQ Cloud if:
- [YES] You want simplest setup
- [YES] You prefer generous free tier
- [YES] You want reliable service
- [YES] You're new to MQTT
- [YES] RECOMMENDED FOR ASSESSMENT

 Choose EMQX Cloud if:
- You want advanced dashboard
- You're familiar with EMQX
- You need detailed analytics
- You want to explore advanced features

 Choose Local Mosquitto if:
- You want no internet dependency
- You want full control
- You're comfortable with command line
- You don't need TLS (testing only)

---

 Assessment Documentation

 What to Include in Report

Broker Information:
```
Broker: HiveMQ Cloud (or EMQX Cloud)
Host: [your-broker-url]
Port: 8883
Protocol: MQTT 3.1.1
Security: TLS/SSL encryption
Authentication: Username/Password
QoS Level: 1 (At least once delivery)
```

Topics:
```
Telemetry Topic: iot/device1/telemetry
Command Topic: iot/device1/command
```

Security:
```
Transport Security: TLS 1.2+
Application Security: Username/Password authentication
Message Integrity: QoS 1 acknowledgments
```

---

 Support Resources

 HiveMQ Cloud
- Documentation: https://docs.hivemq.com/hivemq-cloud/
- Support: support@hivemq.com
- Community: https://community.hivemq.com/

 EMQX Cloud
- Documentation: https://docs.emqx.com/en/cloud/
- Support: cloud-support@emqx.io
- Community: https://askemq.com/

---

 Quick Reference Card

HiveMQ Cloud Setup:
1. Visit console.hivemq.cloud
2. Sign up (free)
3. Create cluster
4. Add credentials
5. Copy broker URL
6. Update config.json

EMQX Cloud Setup:
1. Visit emqx.com/en/cloud
2. Sign up (free)
3. Create deployment
4. Add authentication
5. Copy broker URL
6. Update config.json

Mobile App Setup:
1. Install MQTT app
2. Add new connection
3. Enter broker URL
4. Port: 8883, TLS: ON
5. Enter credentials
6. Connect

Test:
1. Run: `python sensor_emulator.py`
2. Check: "Connected successfully"
3. Open mobile app
4. Subscribe: `iot/device1/telemetry`
5. See messages arriving

---

You're now ready to use public MQTT brokers for your assessment! 
