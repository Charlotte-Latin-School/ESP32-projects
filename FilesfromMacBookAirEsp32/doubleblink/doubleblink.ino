const int ledPin = 15;  // Built-in LED (active LOW)

void setup() {
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, HIGH);  // Start with LED off
  Serial.begin(115200);
  Serial.println("ESP32-C6 Double Blink!");
}

void loop() {
  // Two quick blinks
  for (int i = 0; i < 2; i++) {
    digitalWrite(ledPin, LOW);   // ON
    delay(100);
    digitalWrite(ledPin, HIGH);  // OFF
    delay(100);
  }

  // Pause
  delay(400);

  // Three slow blinks
  for (int i = 0; i < 3; i++) {
    digitalWrite(ledPin, LOW);   // ON
    delay(300);
    digitalWrite(ledPin, HIGH);  // OFF
    delay(300);
  }

  // Long pause before repeating
  delay(800);
}
