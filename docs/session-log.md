# ESP32 I2C Network — Session Log

Full arc of two working sessions with Claude. Documents what was built, every major problem encountered, and how each was resolved.

---

## Session 1 — Initial Build & Deep Debugging

### Goal
Build a 3-board I2C network using XIAO ESP32C6 boards: one master, two slaves. Master sends an incrementing counter to each slave every 2 seconds, slaves reply with their own I2C address as a confirmation echo.

### Environment Confirmed
- **Board**: Seeed XIAO ESP32C6
- **FQBN**: `esp32:esp32:XIAO_ESP32C6`
- **Toolchain**: `arduino-cli` via Bash (no VS Code needed)
- **Serial port**: `/dev/cu.usbmodem2101`
- **arduino-esp32**: version 3.3.6
- **ESP-IDF**: version 5.5.2
- **GPIO22** = D4 = SDA (default I2C)
- **GPIO23** = D5 = SCL (default I2C)
- **GPIO15** = LED_BUILTIN (active-low)

### Blink Test (Capability Verification)
Before starting I2C work, Claude's compile/upload capability was verified with a 2s ON / 2s OFF blink sketch. Confirmed working — no VS Code needed.

---

### Problem 1: Wire.begin() Overload Resolution Bug

**Symptom:** Slaves appeared to start but the master reported error 2 (NACK) — slaves not found on the bus.

**Root Cause:** C++ overload resolution.

The slave code used:
```cpp
#define MY_ADDRESS 0x08
Wire.begin(MY_ADDRESS, 22, 23);  // 3-argument call
```

The Wire.h header defines two relevant overloads:
```cpp
bool begin(int sda, int scl, uint32_t frequency = 0);         // MASTER — 3 args
bool begin(uint8_t slaveAddr, int sda, int scl, uint32_t frequency);  // SLAVE — 4 args required
```

Because `#define MY_ADDRESS 0x08` resolves to an `int`, the 3-argument call matched the **master** overload — with `sda=8, scl=22, freq=23`. The boards ran as masters on the wrong pins, not as slaves at all.

**Fix:** Provide all 4 arguments and cast explicitly:
```cpp
Wire.begin((uint8_t)MY_ADDRESS, 22, 23, 0);
```

---

### Problem 2: Wire Slave Mode Completely Broken on ESP32C6 + ESP-IDF 5.5.2

**Symptom:** After fixing the overload bug, I2C scanner on master showed "No devices found". `Wire.begin()` was returning `FAILED` internally.

**Root Cause:** `esp32-hal-i2c-slave.c` in arduino-esp32 3.3.6 uses legacy low-level register access functions (`i2c_ll_set_mode`, `i2c_ll_enable_pins_open_drain`, `i2c_ll_enable_fifo_mode`) that are **incompatible with ESP-IDF 5.5.2** on the ESP32C6 silicon. The `i2cSlaveInit()` function returns `ESP_FAIL`.

**Additional discovery:** ESP-IDF debug/error messages (including `Wire.begin` failure messages) print to **UART0 (hardware TX pin)**, not to USB-Serial/JTAG. On XIAO ESP32C6, the USB-Serial/JTAG is a separate peripheral. Without a USB-to-UART adapter connected to the TX pin, these error messages are invisible — making debugging very difficult.

**Fix:** Bypass the Wire library entirely for slave mode. Use the **ESP-IDF 5.x native I2C slave API** directly:
```cpp
#include "driver/i2c_slave.h"
```

Key functions used:
- `i2c_new_slave_device()` — initializes slave peripheral
- `i2c_slave_register_event_callbacks()` — register ISR callback for receive
- `i2c_slave_receive()` — queue async receive buffer
- `i2c_slave_transmit()` — load TX buffer (blocking until master reads or timeout)

---

## Session 2 — Flashing, Wiring, and Fixing Bus Lockup

### Goal
Take the rewritten ESP-IDF slave code, flash all three boards, wire them up, and get reliable communication running.

---

### Wiring Diagram

All three boards share a common I2C bus:

```
Master (D4) ──┬── Slave1 (D4) ──── Slave2 (D4)    [SDA]
              │
           4.7kΩ to 3.3V

Master (D5) ──┬── Slave1 (D5) ──── Slave2 (D5)    [SCL]
              │
           4.7kΩ to 3.3V

Master GND ───┴── Slave1 GND ─── Slave2 GND
```

Pull-up resistors are required — the I2C bus is open-drain, lines float without them.

---

### Problem 3: Serial Port Busy During Upload

**Symptom:** Upload failed with "port busy" error.

**Root Cause:** Serial monitor (`cat` or `screen`) was holding `/dev/cu.usbmodem2101` open.

**Fix:** Close the monitor with `Ctrl+C` before uploading. Check with:
```bash
lsof /dev/cu.usbmodem2101
kill <PID>
```

---

### Problem 4: Slaves Had No Power

**Symptom:** Master reported "Slave not found (error 2)" even after all boards were flashed.

**Root Cause:** Slaves were connected to the I2C bus (SDA/SCL/GND wires) but had no power supply. Only the master was USB-connected to the Mac.

**Fix:** Power slaves from a USB charger or power bank. They do not need to be connected to the Mac — just powered. The Mac connection is only needed for flashing and serial monitoring.

---

### First Success
Once all boards were powered and flashed with the Wire-bypassed ESP-IDF slave code, the system worked:
```
[Master] Counter = 16
  Sent 16 to slave 0x08 — OK
  Reply from 0x08: 0x08
  Sent 16 to slave 0x09 — OK
  Reply from 0x09: 0x09
```

---

### Problem 5: Bus Permanently Locks Up (Error 4)

**Symptom:** After working for ~10-20 cycles, the master began reporting error 4 on every ping and could not recover:
```
[Master] Counter = 36
  Slave 0x08 not found (error 4)
  Slave 0x09 not found (error 4)
```

**Error 4** in arduino-esp32 Wire = `I2C_ERROR_BUS` — the bus is stuck, SCL or SDA is held low.

**Root Cause (two interacting bugs):**

**Bug A — Clock stretching (`stretch_en = 1`) enabling permanent lockup.**
When `stretch_en = 1`, the slave's I2C hardware holds SCL low if the TX buffer is empty when the master issues a read request. This is intended as a "wait" mechanism, but if the TX buffer never gets refilled, SCL stays low forever.

**Bug B — `i2c_slave_transmit()` timeout too short (100ms).**
The slave's loop called `i2c_slave_transmit(handle, &data, 1, 100)` — a blocking call that waits up to 100ms for the master to read the TX data. But the master only reads every 2 seconds (after a 2000ms delay). So the transmit call timed out every cycle, leaving the TX buffer empty for the next master read request — directly triggering Bug A.

**Why bit-bang recovery didn't work:**
A software fix was added to the master: when error 4 is detected, drive SCL low/high 9 times (standard I2C bus recovery) then call `Wire.end()` + `Wire.begin()`. This didn't work because the slave was actively pulling SCL low via clock stretching with enough drive strength to overwhelm the 4.7kΩ pull-up resistors. The master cannot force SCL high against a slave that is actively driving it low.

**Fix:**

In both slave sketches:
1. **Disable clock stretching** — prevents permanent SCL lockup:
   ```cpp
   cfg.flags.stretch_en = 0;
   ```
2. **Increase `i2c_slave_transmit` timeout to 5000ms** — ensures TX buffer stays active long enough for the master's delayed read:
   ```cpp
   i2c_slave_transmit(slave_handle, &addr_byte, 1, 5000);
   ```

With these two changes, the system ran 15+ consecutive clean cycles with zero errors.

---

## Final Working State

All three boards flashed and communicating reliably:

```
[Master] Counter = N
  Sent N to slave 0x08 — OK
  Reply from 0x08: 0x08
  Sent N to slave 0x09 — OK
  Reply from 0x09: 0x09
```

**To monitor live output:**
```bash
stty -f /dev/cu.usbmodem2101 115200 && cat /dev/cu.usbmodem2101
```
Press `Ctrl+C` to stop.
