/*
  MuxTest - 74HC151 Multiplexer Board channel test (XIAO ESP32-C6)

  Reads all 8 inputs (I0-I7) and prints HIGH or LOW for each one.

  Wiring (same as Mux Piano, so students only wire the board once):
    J2 5V0  -> XIAO 3V3 (NOT 5V; the ESP32-C6 is not 5V tolerant)
    J2 S0   -> D3
    J2 S1   -> D4
    J2 S2   -> D5
    J2 GND  -> GND
    J2 ENA  -> leave unconnected (the board's 10k holds it LOW = enabled)
    J2 OUT  -> D6
*/

const int S0_PIN   = D3;
const int S1_PIN   = D4;
const int S2_PIN   = D5;
const int DATA_PIN = D6;

void setup() {
  Serial.begin(115200);
  pinMode(S0_PIN, OUTPUT);
  pinMode(S1_PIN, OUTPUT);
  pinMode(S2_PIN, OUTPUT);
  pinMode(DATA_PIN, INPUT);
}

void loop() {
  for (uint8_t ch = 0; ch < 8; ch++) {
    // The channel number is stored in binary.
    digitalWrite(S0_PIN, bitRead(ch, 0));  // S0 gets bit 0 of ch
    digitalWrite(S1_PIN, bitRead(ch, 1));  // S1 gets bit 1 of ch
    digitalWrite(S2_PIN, bitRead(ch, 2));  // S2 gets bit 2 of ch
    delayMicroseconds(5);
    Serial.print("CH");
    Serial.print(ch);
    Serial.print(": ");
    Serial.println(digitalRead(DATA_PIN) ? "HIGH" : "LOW");
  }
  Serial.println();
  delay(1000);
}
