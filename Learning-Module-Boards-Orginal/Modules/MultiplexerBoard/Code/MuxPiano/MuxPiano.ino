/*
  MuxPiano - XIAO ESP32-C6 + 74HC151 Multiplexer Board

  8 momentary pushbuttons go through the 74HC151 (8-to-1 multiplexer).
  The ESP32 reads all 8 buttons with only 4 pins: 3 select lines + 1 data line.

  3 slide pots go straight to the ESP32's analog pins (A0-A2).
  The 74HC151 is DIGITAL: it only passes HIGH or LOW, so the pots must NOT
  go through it.

  Outputs:
    - Passive piezo plays a note for the pressed key
    - NeoPixel strip lights the pixel for each pressed key

  Pins (XIAO ESP32-C6):
    A0 (D0)  slide pot 1  -> octave
    A1 (D1)  slide pot 2  -> color (hue)
    A2 (D2)  slide pot 3  -> brightness
    D3       mux S0
    D4       mux S1
    D5       mux S2
    D6       mux OUT (Y)
    D7       NeoPixel data in
    D8       piezo (+)
    mux ENA  leave unconnected (the board's 10k holds it LOW = enabled)

  Power the multiplexer board from 3V3, NOT 5V.
  The ESP32-C6 pins are not 5V tolerant.

  Library: Adafruit NeoPixel (Library Manager)
*/

#include <Adafruit_NeoPixel.h>

// ---- Pins ----
const int OCTAVE_POT = A0;
const int HUE_POT    = A1;
const int BRIGHT_POT = A2;

const int S0_PIN  = D3;
const int S1_PIN  = D4;
const int S2_PIN  = D5;
const int MUX_OUT = D6;

const int PIXEL_PIN = D7;
const int PIEZO_PIN = D8;

// ---- Settings ----
const int NUM_KEYS   = 8;
const int NUM_PIXELS = 8;      // change to match your strip
const int MAX_BRIGHT = 80;     // 0-255, keep low to protect USB power

// Set to 1 to slow the scan down so you can SEE the mux step through channels.
#define SLOW_SCAN 0
const int SLOW_SCAN_MS = 250;

// C major scale, C4 to C5 (Hz)
const int NOTES[NUM_KEYS] = {262, 294, 330, 349, 392, 440, 494, 523};

Adafruit_NeoPixel strip(NUM_PIXELS, PIXEL_PIN, NEO_GRB + NEO_KHZ800);

bool keyDown[NUM_KEYS];

// Put a channel number (0-7) on the select lines S2 S1 S0.
void selectChannel(int ch) {
  // The channel number is stored in binary.
  digitalWrite(S0_PIN, bitRead(ch, 0));  // S0 gets bit 0 of ch
  digitalWrite(S1_PIN, bitRead(ch, 1));  // S1 gets bit 1 of ch
  digitalWrite(S2_PIN, bitRead(ch, 2));  // S2 gets bit 2 of ch
  delayMicroseconds(5);  // give the 74HC151 time to switch
}

// Average a few readings to steady the slide pot.
int readPot(int pin) {
  long total = 0;
  for (int i = 0; i < 4; i++) total += analogRead(pin);
  return total / 4;  // 0-4095
}

void setup() {
  Serial.begin(115200);

  pinMode(S0_PIN, OUTPUT);
  pinMode(S1_PIN, OUTPUT);
  pinMode(S2_PIN, OUTPUT);
  pinMode(MUX_OUT, INPUT);  // buttons have external 10k pull-downs on the board inputs

  strip.begin();
  strip.show();
}

void loop() {
  // 1. Read the sliders
  int octave     = map(readPot(OCTAVE_POT), 0, 4095, -1, 2);  // -1, 0, +1, +2
  uint16_t hue   = map(readPot(HUE_POT), 0, 4095, 0, 65535);
  int brightness = map(readPot(BRIGHT_POT), 0, 4095, 2, MAX_BRIGHT);

  // 2. Scan the 8 buttons through the multiplexer
  int firstKey = -1;
  for (int ch = 0; ch < NUM_KEYS; ch++) {
    selectChannel(ch);
    keyDown[ch] = digitalRead(MUX_OUT) == HIGH;
    if (keyDown[ch] && firstKey < 0) firstKey = ch;

#if SLOW_SCAN
    // Show which channel the mux is reading right now
    strip.clear();
    strip.setPixelColor(ch % NUM_PIXELS, strip.Color(20, 20, 20));
    strip.show();
    Serial.printf("CH%d: %s\n", ch, keyDown[ch] ? "HIGH" : "LOW");
    delay(SLOW_SCAN_MS);
#endif
  }

  // 3. Play the lowest pressed key
  if (firstKey >= 0) {
    int freq = NOTES[firstKey];
    if (octave > 0) freq <<= octave;
    if (octave < 0) freq >>= -octave;
    tone(PIEZO_PIN, freq);
  } else {
    noTone(PIEZO_PIN);
  }

  // 4. Light a pixel for each pressed key
  strip.setBrightness(brightness);
  strip.clear();
  uint32_t color = strip.gamma32(strip.ColorHSV(hue));
  for (int ch = 0; ch < NUM_KEYS && ch < NUM_PIXELS; ch++) {
    if (keyDown[ch]) strip.setPixelColor(ch, color);
  }
  strip.show();
}
