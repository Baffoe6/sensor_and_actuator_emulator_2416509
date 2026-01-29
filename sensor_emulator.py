"""
IoT Sensor and Actuator Emulator
=================================
This module emulates a temperature sensor, humidity sensor, and a digital switch/actuator
that can be controlled remotely via MQTT protocol.

Features:
- Publishes synthetic temperature and humidity readings
- Implements a controllable digital switch (ON/OFF)
- Uses JSON for message payload
- Supports TLS for secure MQTT communication
- Configurable via external JSON configuration file

Author: IoT Assessment
Date: January 2026
"""

import json
import random
import time
import sys
from datetime import datetime
import paho.mqtt.client as mqtt


def _pick_symbol(preferred: str, fallback: str) -> str:
    """
    Return preferred symbol if stdout can encode it, else fallback.
    Prevents UnicodeEncodeError on Windows consoles using legacy code pages.
    """
    encoding = getattr(sys.stdout, "encoding", None) or "utf-8"
    try:
        preferred.encode(encoding)
        return preferred
    except Exception:
        return fallback


OK = _pick_symbol("[OK]", "[OK]")
WARN = _pick_symbol("[WARN]", "[WARN]")
ERR = _pick_symbol("[ERR]", "[ERR]")
ARROW = _pick_symbol("", "->")


class SensorActuatorEmulator:
    """Emulates IoT sensors and actuators with MQTT communication."""
    
    def __init__(self, config_file='config.json'):
        """
        Initialize the emulator with configuration from file.
        
        Args:
            config_file (str): Path to JSON configuration file
        """
        self.config = self._load_config(config_file)
        self.switch_state = self.config['device']['initial_switch_state']
        self.client = None
        self.connected = False
        self.message_count = 0
        
    def _load_config(self, config_file):
        """Load configuration from JSON file."""
        try:
            with open(config_file, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Error: Configuration file '{config_file}' not found!")
            sys.exit(1)
        except json.JSONDecodeError as e:
            print(f"Error: Invalid JSON in configuration file: {e}")
            sys.exit(1)
    
    def _on_connect(self, client, userdata, flags, rc):
        """Callback when client connects to MQTT broker."""
        connection_status = {
            0: "Connected successfully",
            1: "Connection refused - incorrect protocol version",
            2: "Connection refused - invalid client identifier",
            3: "Connection refused - server unavailable",
            4: "Connection refused - bad username or password",
            5: "Connection refused - not authorized"
        }
        
        status_msg = connection_status.get(rc, f"Unknown error (code: {rc})")
        print(f"[{self._get_timestamp()}] {status_msg}")
        
        if rc == 0:
            self.connected = True
            command_topic = self.config['topics']['command']
            client.subscribe(command_topic)
            print(f"[{self._get_timestamp()}] Subscribed to command topic: {command_topic}")
            print(f"[{self._get_timestamp()}] Device: {self.config['device']['name']}")
            print(f"[{self._get_timestamp()}] Location: {self.config['device']['location']}")
        else:
            self.connected = False
            print(f"[{self._get_timestamp()}] Failed to connect. Please check your credentials.")
    
    def _on_disconnect(self, client, userdata, rc):
        """Callback when client disconnects from MQTT broker."""
        self.connected = False
        if rc != 0:
            print(f"[{self._get_timestamp()}] Unexpected disconnection (code: {rc}). Attempting to reconnect...")
    
    def _on_message(self, client, userdata, msg):
        """
        Callback when a message is received on subscribed topic.
        
        Expected command format: {"switch": true/false}
        """
        try:
            data = json.loads(msg.payload.decode())
            print(f"[{self._get_timestamp()}] Received command: {data}")
            
            if "switch" in data:
                old_state = self.switch_state
                self.switch_state = bool(data["switch"])
                state_str = "ON" if self.switch_state else "OFF"
                print(
                    f"[{self._get_timestamp()}] {OK} Switch state changed: "
                    f"{old_state} {ARROW} {self.switch_state} ({state_str})"
                )
            else:
                print(f"[{self._get_timestamp()}] {WARN} Warning: Command does not contain 'switch' field")
                
        except json.JSONDecodeError as e:
            print(f"[{self._get_timestamp()}] {ERR} Error: Invalid JSON in command message: {e}")
        except Exception as e:
            print(f"[{self._get_timestamp()}] {ERR} Error processing command: {e}")
    
    def _on_publish(self, client, userdata, mid):
        """Callback when a message is published."""
        self.message_count += 1
    
    def _get_timestamp(self):
        """Get current timestamp string."""
        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    def _generate_sensor_readings(self):
        """
        Generate synthetic sensor readings.
        
        Returns:
            dict: Sensor readings with temperature, humidity, and switch state
        """
        sensor_config = self.config['sensor']
        
        temperature = round(
            random.uniform(sensor_config['temperature_min'], sensor_config['temperature_max']), 
            2
        )
        humidity = round(
            random.uniform(sensor_config['humidity_min'], sensor_config['humidity_max']), 
            2
        )
        
        payload = {
            "timestamp": self._get_timestamp(),
            "device_id": self.config['mqtt']['client_id'],
            "temperature": temperature,
            "humidity": humidity,
            "switch_state": self.switch_state,
            "message_count": self.message_count
        }
        
        return payload
    
    def setup_mqtt_client(self):
        """Initialize and configure MQTT client."""
        mqtt_config = self.config['mqtt']
        
        print(f"[{self._get_timestamp()}] Initializing MQTT client...")
        print(f"[{self._get_timestamp()}] Broker: {mqtt_config['broker']}:{mqtt_config['port']}")
        print(f"[{self._get_timestamp()}] TLS: {'Enabled' if mqtt_config['use_tls'] else 'Disabled'}")
        
        # Create MQTT client.
        # - paho-mqtt 1.6.x: does NOT have CallbackAPIVersion and uses v1 callbacks by default
        # - paho-mqtt 2.x: defaults to v2 callbacks; request v1 for compatibility with our handlers
        client_kwargs = {"client_id": mqtt_config["client_id"]}
        if hasattr(mqtt, "CallbackAPIVersion"):
            client_kwargs["callback_api_version"] = mqtt.CallbackAPIVersion.VERSION1
        self.client = mqtt.Client(**client_kwargs)
        
        # Set username and password
        self.client.username_pw_set(mqtt_config['username'], mqtt_config['password'])
        
        # Enable TLS if configured
        if mqtt_config['use_tls']:
            self.client.tls_set()
        
        # Set callbacks
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.client.on_publish = self._on_publish
        
        return self.client
    
    def connect(self):
        """Connect to MQTT broker."""
        mqtt_config = self.config['mqtt']
        try:
            self.client.connect(mqtt_config['broker'], mqtt_config['port'], keepalive=60)
            self.client.loop_start()
            
            # Wait for connection
            timeout = 10
            start_time = time.time()
            while not self.connected and (time.time() - start_time) < timeout:
                time.sleep(0.1)
            
            if not self.connected:
                print(f"[{self._get_timestamp()}] {ERR} Connection timeout. Please verify:")
                print("  - Broker address and port")
                print("  - Username and password in config.json")
                print("  - Internet connectivity")
                return False
            
            return True
            
        except Exception as e:
            print(f"[{self._get_timestamp()}] {ERR} Connection error: {e}")
            return False
    
    def run(self):
        """Main loop - generate and publish sensor readings."""
        mqtt_config = self.config['mqtt']
        sensor_config = self.config['sensor']
        telemetry_topic = self.config['topics']['telemetry']
        publish_interval = sensor_config['publish_interval']
        
        print(f"[{self._get_timestamp()}] Starting sensor emulation...")
        print(f"[{self._get_timestamp()}] Publishing to: {telemetry_topic}")
        print(f"[{self._get_timestamp()}] Interval: {publish_interval} seconds")
        print(f"[{self._get_timestamp()}] Press Ctrl+C to stop\n")
        print("-" * 80)
        
        try:
            while True:
                if self.connected:
                    # Generate sensor readings
                    payload = self._generate_sensor_readings()
                    
                    # Publish to MQTT broker
                    result = self.client.publish(
                        telemetry_topic, 
                        json.dumps(payload), 
                        qos=mqtt_config['qos']
                    )
                    
                    if result.rc == mqtt.MQTT_ERR_SUCCESS:
                        switch_indicator = "ON" if self.switch_state else "OFF"
                        print(f"[{self._get_timestamp()}] Published #{self.message_count}: "
                              f"Temp: {payload['temperature']}°C, "
                              f"Humidity: {payload['humidity']}%, "
                              f"Switch: {switch_indicator}")
                    else:
                        print(f"[{self._get_timestamp()}] {ERR} Publish failed with code: {result.rc}")
                else:
                    print(f"[{self._get_timestamp()}] {WARN} Not connected. Waiting for connection...")
                
                time.sleep(publish_interval)
                
        except KeyboardInterrupt:
            print(f"\n[{self._get_timestamp()}] Shutting down emulator...")
            self.disconnect()
    
    def disconnect(self):
        """Disconnect from MQTT broker and cleanup."""
        if self.client:
            self.client.loop_stop()
            self.client.disconnect()
            print(f"[{self._get_timestamp()}] Disconnected from broker")
            print(f"[{self._get_timestamp()}] Total messages published: {self.message_count}")


def main():
    """Main entry point for the emulator."""
    print("=" * 80)
    print("IoT SENSOR AND ACTUATOR EMULATOR")
    print("=" * 80)
    print()
    
    # Create and run emulator
    emulator = SensorActuatorEmulator('config.json')
    emulator.setup_mqtt_client()
    
    if emulator.connect():
        emulator.run()
    else:
        print("\nFailed to connect to MQTT broker. Exiting.")
        sys.exit(1)


if __name__ == "__main__":
    main()
