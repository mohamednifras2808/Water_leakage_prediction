const int SENSOR_PIN = 2;
const int RELAY_PIN = 5; 
volatile long pulseCount = 0;
float calibrationFactor = 7.5; // Custom to your sensor (YF-S201)

void IRAM_ATTR pulseCounter() { pulseCount++; }

void setup() {
  Serial.begin(115200);
  pinMode(SENSOR_PIN, INPUT_PULLUP);
  pinMode(RELAY_PIN, OUTPUT);
  digitalWrite(RELAY_PIN, LOW); // Valve Open
  attachInterrupt(digitalPinToInterrupt(SENSOR_PIN), pulseCounter, FALLING);
}

void loop() {
  static unsigned long lastMillis = 0;
  if (millis() - lastMillis > 1000) {
    float flowRate = (pulseCount / calibrationFactor);
    pulseCount = 0;
    // Format: flow_rate
    Serial.println(flowRate);
    lastMillis = millis();
  }

  // Listen for emergency shutoff from ML Script
  if (Serial.available() > 0) {
    String cmd = Serial.readStringUntil('\n');
    if (cmd == "CLOSE_VALVE") digitalWrite(RELAY_PIN, HIGH);
    if (cmd == "OPEN_VALVE") digitalWrite(RELAY_PIN, LOW);
  }
}