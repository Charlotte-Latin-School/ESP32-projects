const int ledPin = 15;  // Built-in LED

void setup() {
  pinMode(ledPin, OUTPUT);
  Serial.begin(115200);
  Serial.println("ESP32-C6 Blink!");
}

void loop() {
  digitalWrite(ledPin, LOW);   // ON
  delay(300);
  digitalWrite(ledPin, HIGH);  // OFF
  delay(300);
}
