const int ledPin = 15;  // Built-in LED (active LOW)

void setup() {
  pinMode(ledPin, OUTPUT);
  Serial.begin(115200);
  Serial.println("ESP32-C6 Fade Blink!");
}

void loop() {
  // Fade ON (255 = off, 0 = full brightness because active LOW)
  for (int brightness = 255; brightness >= 0; brightness -= 5) {
    analogWrite(ledPin, brightness);
    delay(15);
  }

  // Fade OFF
  for (int brightness = 0; brightness <= 255; brightness += 5) {
    analogWrite(ledPin, brightness);
    delay(15);
  }

  delay(200);  // Brief pause before next breath
}
