# Mux Lights

Hold a button and its NeoPixel lights up. Let go and it turns off.
Button 0 lights pixel 0, button 1 lights pixel 1, and so on.

The 74HC151 multiplexer board lets the XIAO ESP32-C6 read 8 buttons with 4 pins instead of 8.

## Parts

| Item | Qty |
|---|---|
| XIAO ESP32-C6 | 1 |
| Multiplexer board (74HC151) | 1 |
| Momentary pushbutton | 8 |
| 10k resistor | 8 |
| NeoPixel strip, 8 pixels | 1 |
| Breadboard | 1 |
| Jumper wires | 1 set |

## Wiring

### 1. Multiplexer board to XIAO

| Mux board pin (J2) | XIAO pin |
|---|---|
| 5V0 | 3V3 (not 5V) |
| S0 | D3 |
| S1 | D4 |
| S2 | D5 |
| GND | GND |
| ENA | leave unconnected |
| OUT | D6 |

The pin is labeled 5V0, but power it from 3V3. 5V on OUT can damage the ESP32-C6.

### 2. Buttons to the multiplexer board

Do this for each of the 8 buttons, one button per input I0 to I7:

```
3V3 ──[button]──┬── mux input (I0…I7)
                │
              [10k]
                │
               GND
```

- One leg of the button goes to 3V3.
- The other leg goes to a mux input (I0 to I7).
- A 10k resistor goes from that same mux input to GND.
- The button never connects straight to GND.

Connect the breadboard's ground rail to the XIAO's GND pin. If you skip this, the 10k resistors have nowhere to go: one press lights every pixel, and they slowly fade out.

### 3. NeoPixel strip to XIAO

| Strip | XIAO pin |
|---|---|
| 5V | 5V |
| GND | GND |
| DIN | D7 |

## Upload

1. Install "Adafruit NeoPixel" from the Arduino Library Manager.
2. Select the board XIAO_ESP32C6.
3. Open `MuxLights.ino` and upload.
4. Hold each button. Its pixel should light green.

## If something doesn't work

| Problem | Check |
|---|---|
| All pixels light up, then slowly fade | Breadboard ground rail is not connected to XIAO GND |
| A pixel flickers when nothing is pressed | Missing or loose 10k on that input |
| A button never lights its pixel | Button goes to 3V3 and to the right input? |
| The wrong pixel lights | S0, S1, S2 wires swapped |
| No pixels at all | DIN on D7? Strip 5V and GND connected? |

Run `MuxTest` to see in the Serial Monitor exactly which inputs read HIGH.
