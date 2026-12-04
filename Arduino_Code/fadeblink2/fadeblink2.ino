const int ledPin = 15;  // Built-in LED (active LOW)

void setup() {
  pinMode(ledPin, OUTPUT);
  analogWrite(ledPin, 255);  // Start with LED off
  Serial.begin(115200);
  Serial.println("ESP32-C6 Fade Blink 2!");
}

void loop() {
  // Step 1: Instantly full bright, hold 1 second
  analogWrite(ledPin, 0);
  delay(1000);

  // Step 2: Instantly full dark, hold 1 second
  analogWrite(ledPin, 255);
  delay(1000);

  // Step 3: Slowly fade in (dark → bright)
  for (int brightness = 255; brightness >= 0; brightness -= 5) {
    analogWrite(ledPin, brightness);
    delay(15);
  }

  // Step 4: Slowly fade out (bright → dark), then repeat
  for (int brightness = 0; brightness <= 255; brightness += 5) {
    analogWrite(ledPin, brightness);
    delay(15);
  }
}
