# ESP32 I2C Network — Handoff Document

Everything a future developer or Claude session needs to understand the project, replicate the setup, and continue development.

Fritzing https://fritzing.org/ might be a great way to diagram the electronics for presentations

---

## Project Summary

A 3-board I2C network using Seeed XIAO ESP32C6 microcontrollers. One master polls two slaves every 2 seconds: it sends an incrementing counter, then requests 1 byte back. Each slave replies with its own I2C address as a confirmation echo.

**Status: Working and stable as of April 2026.**

---

## Hardware

| Board   | Role    | I2C Address | MAC Address           |
|---------|---------|-------------|----------------------|
| Master  | Master  | N/A         | 98:a3:16:85:1a:64    |
| Slave 1 | Slave   | 0x08        | b4:3a:45:89:e9:f4    |
| Slave 2 | Slave   | 0x09        | b4:3a:45:89:f2:b4    |

**Pin mapping (XIAO ESP32C6):**
| Label | GPIO | Function         |
|-------|------|------------------|
| D4    | 22   | SDA (I2C data)   |
| D5    | 23   | SCL (I2C clock)  |
| LED_BUILTIN | 15 | Onboard LED (active-low) |

---

## Wiring

```
Master (D4) ──┬── Slave1 (D4) ──── Slave2 (D4)    SDA
              │
           4.7kΩ to 3.3V

Master (D5) ──┬── Slave1 (D5) ──── Slave2 (D5)    SCL
              │
           4.7kΩ to 3.3V

Master GND ───┴── Slave1 GND ─── Slave2 GND
```

Pull-up resistors to 3.3V on both SDA and SCL are **required**.

---

## Project File Structure

```
esp32-projects/
├── blink/
│   └── blink.ino              # LED blink test (2s ON / 2s OFF)
├── i2c-master/
│   └── i2c-master.ino         # Master — uses Arduino Wire library (master mode only)
├── i2c-slave1/
│   └── i2c-slave1.ino         # Slave at 0x08 — uses ESP-IDF 5.x native slave API
├── i2c-slave2/
│   └── i2c-slave2.ino         # Slave at 0x09 — uses ESP-IDF 5.x native slave API
└── docs/
    ├── handoff.md             # This file
    └── session-log.md         # Full session history with problems and solutions
```

---

## Toolchain

- **Compiler/Uploader**: `arduino-cli` (installed at `/opt/homebrew/bin/arduino-cli`)
- **Board package**: `esp32:esp32` (Espressif)
- **FQBN**: `esp32:esp32:XIAO_ESP32C6`
- **Serial port**: `/dev/cu.usbmodem2101` (when one board is connected)
- **No VS Code required** — Claude handles everything via Bash

### Compile
```bash
arduino-cli compile --fqbn esp32:esp32:XIAO_ESP32C6 /path/to/sketch/folder
```

### Upload
```bash
arduino-cli upload --fqbn esp32:esp32:XIAO_ESP32C6 --port /dev/cu.usbmodem2101 /path/to/sketch/folder
```

### Monitor Serial Output
```bash
stty -f /dev/cu.usbmodem2101 115200 && cat /dev/cu.usbmodem2101
```
Press `Ctrl+C` to stop. If port is busy, run:
```bash
lsof /dev/cu.usbmodem2101   # find PID
kill <PID>
```

---

## Critical Technical Knowledge

### Why slaves do NOT use the Wire library

The Arduino `Wire` library's slave mode is **broken on ESP32C6 with ESP-IDF 5.5.2** (arduino-esp32 3.3.6). The underlying `esp32-hal-i2c-slave.c` uses legacy `i2c_ll_*` register access functions that are incompatible with this IDF version. `Wire.begin()` returns `FAILED` silently (error messages go to hardware UART0, not USB-Serial/JTAG).

**Both slaves use the ESP-IDF 5.x native slave API instead:**
```cpp
#include "driver/i2c_slave.h"
```

Do not attempt to revert to Wire for slave mode unless arduino-esp32 is updated to a version that fixes this.

### Wire.begin() overload trap

If you ever need to call `Wire.begin()` in slave mode, you MUST provide all 4 arguments and cast the address explicitly:
```cpp
Wire.begin((uint8_t)MY_ADDRESS, SDA_PIN, SCL_PIN, 0);  // correct
Wire.begin(MY_ADDRESS, SDA_PIN, SCL_PIN);               // WRONG — calls master overload
```
The 3-argument form matches the master overload (sda, scl, freq), not the slave overload.

### Clock stretching must be disabled

`cfg.flags.stretch_en = 0` in both slaves. With `stretch_en = 1`, if the slave's TX buffer is empty when the master issues a read, the slave holds SCL low indefinitely — permanently locking the bus. The master cannot recover from this via software.

### i2c_slave_transmit timeout must be long

`i2c_slave_transmit()` is a blocking call. Set timeout to at least `5000` (ms):
```cpp
i2c_slave_transmit(slave_handle, &addr_byte, 1, 5000);
```
A short timeout (e.g. 100ms) causes the TX buffer to expire before the master's next `requestFrom`, leaving the buffer empty and triggering error 4 on the master.

### Debug messages are invisible on USB-Serial/JTAG

ESP-IDF log output (`ESP_LOGE`, etc.) goes to **UART0 (hardware TX pin)**, not the USB-Serial/JTAG port that appears as `/dev/cu.usbmodem*`. `Serial.print()` from Arduino code uses USB-Serial/JTAG and IS visible. If you need IDF-level debug output, you need a USB-to-UART adapter on the TX pin.

---

## Flashing Procedure

Only one board can be connected to the Mac at a time for flashing. Slaves are powered separately (USB charger/power bank) during normal operation.

**To flash all three boards:**
1. Connect Slave 1 to Mac → compile & upload `i2c-slave1`
2. Disconnect Slave 1, connect Slave 2 → compile & upload `i2c-slave2`
3. Disconnect Slave 2, connect Master → compile & upload `i2c-master`
4. Power Slave 1 and Slave 2 from USB chargers
5. Master (connected to Mac) starts pinging automatically

**Power-on order:** Slaves should be powered before or at the same time as the master. If master boots first, it will log "not found" errors for the first cycle or two, then recover automatically once slaves are ready.

---

## Expected Serial Output (Master)

```
[Master] Counter = N
  Sent N to slave 0x08 — OK
  Reply from 0x08: 0x08
  Sent N to slave 0x09 — OK
  Reply from 0x09: 0x09
```

If you see `error 4` and `[Bus reset]` messages, a slave is in a bad state. Power-cycle the slaves (unplug/replug USB power) and they will recover.

---

## Known Limitations & Future Ideas

- **Single byte only**: The current protocol sends 1 byte (counter) and receives 1 byte (address). Extend by increasing buffer sizes and updating the protocol.
- **Slave serial output invisible during normal operation**: Slaves print received data to their own Serial, but since they're on USB power (not Mac), you can't see it. To debug a slave, temporarily connect it to the Mac.
- **No error recovery on slave side**: If a slave crashes, it must be power-cycled. A watchdog timer could be added to auto-reset.
- **Fixed addresses**: Slave addresses (0x08, 0x09) are hardcoded. Could be set via a config pin or stored in NVS flash.
