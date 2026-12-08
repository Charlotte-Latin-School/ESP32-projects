/*
  MuxLights - XIAO ESP32-C6 + 74HC151 Multiplexer Board

  Hold a button and its NeoPixel lights up. Let go and it turns off.
  Button 0 controls pixel 0, button 1 controls pixel 1, and so on.

  The 74HC151 lets the ESP32 read 8 buttons with only 4 pins.

  Wiring:
    Mux board 5V0 -> XIAO 3V3 (NOT 5V)
    Mux board GND -> GND
    S0 -> D3,  S1 -> D4,  S2 -> D5,  OUT -> D6
    ENA -> leave unconnected (the board holds it LOW = enabled)

    Each button: 3V3 -> button -> mux input (I0-I7)
                 10k from that mux input to GND (pull-down)

    NeoPixel strip: 5V -> XIAO 5V, GND -> GND, DIN -> D7

  Library: Adafruit NeoPixel
*/

#include <Adafruit_NeoPixel.h>

const int S0_PIN  = D3;
const int S1_PIN  = D4;
const int S2_PIN  = D5;
const int MUX_OUT = D6;

const int PIXEL_PIN  = D7;
const int NUM_PIXELS = 8;

Adafruit_NeoPixel pixels(NUM_PIXELS, PIXEL_PIN, NEO_GRB + NEO_KHZ800);

void setup() {
  pinMode(S0_PIN, OUTPUT);
  pinMode(S1_PIN, OUTPUT);
  pinMode(S2_PIN, OUTPUT);
  pinMode(MUX_OUT, INPUT);

  pixels.begin();
  pixels.setBrightness(50);  // 0-255, keep it low for USB power
  pixels.clear();
  pixels.show();
}

void loop() {
  pixels.clear();

  for (int ch = 0; ch < 8; ch++) {
    // Put the channel number on the select lines.
    // The channel number is stored in binary.
    digitalWrite(S0_PIN, bitRead(ch, 0));  // S0 gets bit 0 of ch
    digitalWrite(S1_PIN, bitRead(ch, 1));  // S1 gets bit 1 of ch
    digitalWrite(S2_PIN, bitRead(ch, 2));  // S2 gets bit 2 of ch
    delayMicroseconds(5);  // give the mux time to switch

    // If this button is pressed, light its pixel green
    if (digitalRead(MUX_OUT) == HIGH) {
      pixels.setPixelColor(ch, pixels.Color(0, 150, 0));
    }
  }

  pixels.show();
}
