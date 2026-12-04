# Mux Piano

Eight buttons, three slide pots, one NeoPixel strip, and a piezo, all on a XIAO ESP32-C6.
The 74HC151 multiplexer board lets the ESP32 read 8 buttons with only 4 pins.

## Why we need the multiplexer

The XIAO ESP32-C6 has 11 I/O pins. This project needs:

| Part | Pins without mux | Pins with mux |
|---|---|---|
| 8 buttons | 8 | 4 (S0, S1, S2, OUT) |
| 3 slide pots | 3 | 3 |
| NeoPixel strip | 1 | 1 |
| Piezo | 1 | 1 |
| Total | 13 (too many) | 9 (fits) |

The multiplexer is a switch the ESP32 controls. The three select lines (S2 S1 S0) form a binary number from 0 to 7. That number picks which input (I0 to I7) is connected to OUT. The code counts 0 to 7 very fast and reads OUT each time, so it reads all 8 buttons on one pin.

Set `SLOW_SCAN` to `1` in the code to slow the scan down and watch it step through the channels on the strip and in the Serial Monitor.

## Parts

| Item | Qty |
|---|---|
| XIAO ESP32-C6 | 1 |
| Multiplexer board (74HC151) | 1 |
| Momentary pushbutton | 8 |
| 10k resistor | 8 |
| Slide potentiometer | 3 |
| NeoPixel strip, 8 pixels | 1 |
| Passive piezo buzzer | 1 |
| Breadboard | 1 |
| Jumper wires | 1 set |

## Wiring

Multiplexer board, connector J2:

| J2 pin | Connect to |
|---|---|
| 5V0 | XIAO 3V3 (not 5V) |
| S0 | XIAO D3 |
| S1 | XIAO D4 |
| S2 | XIAO D5 |
| GND | XIAO GND |
| ENA | leave unconnected |
| OUT | XIAO D6 |

The connector is labeled 5V0, but power it from 3V3. The ESP32-C6 pins are not 5V tolerant, and the 74HC151 works fine at 3.3V. The board has a 10k resistor that holds ENA low, which keeps the chip turned on.

Buttons, connector J1 (I0 to I7). For each of the 8 buttons:

- One side of the button to 3V3
- Other side of the button to an input pin (I0 to I7)
- A 10k resistor from that same input pin to GND

This is a pull-down resistor. It holds the input LOW until you press the button. The ESP32's built-in pull-ups can't help here, because the buttons connect to the multiplexer, not to the ESP32.

Slide pots. Each pot has two end pins and one wiper pin. Use a multimeter to find the wiper: its resistance to each end changes as you slide it.

| Pot | Ends | Wiper | Controls |
|---|---|---|---|
| 1 | 3V3 and GND | A0 | Octave |
| 2 | 3V3 and GND | A1 | Color |
| 3 | 3V3 and GND | A2 | Brightness |

NeoPixel strip:

| Strip | Connect to |
|---|---|
| 5V | XIAO 5V |
| GND | XIAO GND |
| DIN | XIAO D7 |

Piezo: + to D8, - to GND.

## Library

Install "Adafruit NeoPixel" from the Arduino Library Manager.
