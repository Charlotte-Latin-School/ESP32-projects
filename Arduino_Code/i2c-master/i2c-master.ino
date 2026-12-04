#include <Arduino.h>
#include <Wire.h>

// I2C Master
// ----------
// Wiring (all three boards share these lines):
//   D4 (SDA) ──── D4 (SDA) ──── D4 (SDA)   + 4.7kΩ pull-up to 3.3V
//   D5 (SCL) ──── D5 (SCL) ──── D5 (SCL)   + 4.7kΩ pull-up to 3.3V
//   GND      ──── GND      ──── GND
//
// Slave addresses:
//   Slave 1: 0x08
//   Slave 2: 0x09

#define SLAVE1_ADDR 0x08
#define SLAVE2_ADDR 0x09

int counter = 0;

void setup() {
  Serial.begin(115200);
  Wire.begin(22, 23);       // SDA=GPIO22 (D4), SCL=GPIO23 (D5)
  Wire.setClock(100000);    // 100kHz standard mode
  Wire.setTimeOut(3000);
  Serial.println("I2C Master ready");
}

void resetBus() {
  Wire.end();
  delay(10);

  // Bit-bang 9 SCL pulses to free any slave holding SDA low
  pinMode(22, OUTPUT_OPEN_DRAIN);  // SDA
  pinMode(23, OUTPUT_OPEN_DRAIN);  // SCL
  digitalWrite(22, HIGH);
  for (int i = 0; i < 9; i++) {
    digitalWrite(23, LOW);
    delayMicroseconds(5);
    digitalWrite(23, HIGH);
    delayMicroseconds(5);
  }
  // STOP condition: SDA low -> SCL high -> SDA high
  digitalWrite(22, LOW);
  delayMicroseconds(5);
  digitalWrite(23, HIGH);
  delayMicroseconds(5);
  digitalWrite(22, HIGH);
  delayMicroseconds(5);

  delay(50);
  Wire.begin(22, 23);
  Wire.setClock(100000);
  Wire.setTimeOut(3000);
  Serial.println("  [Bus reset]");
}

void pingSlaveAndRead(uint8_t address) {
  // Send counter value to slave
  Wire.beginTransmission(address);
  Wire.write(counter);
  uint8_t error = Wire.endTransmission();

  if (error == 0) {
    Serial.printf("  Sent %d to slave 0x%02X — OK\n", counter, address);
  } else {
    Serial.printf("  Slave 0x%02X not found (error %d)\n", address, error);
    if (error == 4) resetBus();
    return;
  }

  delay(50);  // Give slave time to reload TX buffer

  // Request 1 byte back from slave
  Wire.requestFrom(address, (uint8_t)1);
  if (Wire.available()) {
    uint8_t reply = Wire.read();
    Serial.printf("  Reply from 0x%02X: 0x%02X\n", address, reply);
  } else {
    Serial.printf("  No reply from 0x%02X\n", address);
  }
}

void loop() {
  Serial.printf("\n[Master] Counter = %d\n", counter);
  pingSlaveAndRead(SLAVE1_ADDR);
  pingSlaveAndRead(SLAVE2_ADDR);
  counter++;
  delay(2000);
}
