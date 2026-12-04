# Module 6 Stepper Board (TB6612FNG) with Tutorial Background

Updated 2026-10-18. Part 1 is our board. Part 2 is the teaching progression. Part 3 is a summary of an outside tutorial, kept as background.

## Part 1: Module 6 on our board

Source: Module 5/6 KiCad schematic (SEEEDXIAOESP32C6_DCDriver) and StepperMotorCode.ino in the Learning-Module-Boards folder. Modules 5 (DC) and 6 (stepper) share this board as-is; changes deferred to the next board version.

### Hardware
- Driver: TB6612FNG dual H-bridge. 1.2A continuous, 3.2A peak per channel. No STEP/DIR pin, no microstepping, no Vref trimmer.
- Board: XIAO ESP32-C6.
- Motor power: 5V 5A transformer on J3 (VMOTOR). Supply headroom is not a concern.
- Grounds: XIAO and transformer grounds tied together across the breadboard.
- Bulk and decoupling: 100uF (C2) plus two 0.1uF (C1, C3).
- Motor connector J5: pin 4 = A1, pin 3 = A2, pin 2 = B1, pin 1 = B2.
- Motor: 17HS4401 NEMA17, 42x38mm, 2-phase 4-wire, 1.8 deg (200 steps/rev), listed 1.5A and 3.8V.

### Pin map (from the sketch)
- AIN1 = D2, AIN2 = D4, PWMA = D5
- BIN1 = D7, BIN2 = D8, PWMB = D6
- STBY = D9 (low = driver off)

### How the sketch works
- Full-step, two-phase-on sequence: the four coil inputs step through (1,0,1,0), (0,1,1,0), (0,1,0,1), (1,0,0,1). 200 steps = one revolution.
- Step delay sets speed: 5 ms = 200 steps/s, 10 ms = 100 steps/s, 3 ms = 333 steps/s.
- Current limiting is by PWM duty, not a chopper: duty = (I_LIMIT x R_PHASE) / VMOTOR, scaled to 0-255, at 20 kHz. Hold duty is half of run duty. release() turns both coils off and pulls STBY low so nothing heats while idle.
- This is open-loop. It is only as accurate as the measured coil resistance. Good teaching point versus a real current-limiting driver.

### Assumptions to confirm (not yet verified)
- Coil resistance is about 2.5 ohm (3.8V / 1.5A from the listing). Measure one coil with a multimeter.
- The sketch has R_PHASE = 1.4 ohm and I_LIMIT = 0.5A. With the real motor at 5V, 1.4 ohm gives about 14% duty and only about 0.28A. About 2.5 ohm gives about 25% duty and 0.5A as intended. Update R_PHASE to the measured value.
- Full duty into 2.5 ohm at 5V is 2A, under the 3.2A peak, but over the 1.2A continuous rating, so keep the duty limit in place.

### Expected behavior and limits
- 0.5A is about a third of the motor's 1.5A rating, so holding torque is well below rated. Fine for teaching, runs cool.
- The TB6612FNG cannot deliver the motor's full 1.5A continuously. Full torque would need another driver (A4988, DRV8825) on a future board.
- NEMA17 torque falls as step rate rises at 5V. 333 steps/s may be near the limit; slow down if the motor stalls or skips.
- Possible lesson comparisons: measure R_PHASE, compute duty, then compare measured current to the target.

### Where the tutorial still applies
- Stepping concept, coil-pair identification, decoupling cap on the motor supply, reducing current to cut heat (our hold duty).
- AccelStepper concepts (acceleration, run() vs runToPosition()). AccelStepper supports 4-wire H-bridge mode if we later want acceleration.
- Does not apply: A4988/DRV8825/TMC2208 wiring, Vref current formulas, microstepping pins.

### Open items
- Confirm the XIAO's USB and the transformer share a common ground on the breadboard.
- Update the Module 6 presentation once the new modules' datasheets arrive (expected 2026-10-19).

## Part 2: Teaching progression

Decision: start with our own sketch on the TB6612FNG board. Revisit the other approaches later and compare.

### Stage 1: Module 6, custom sketch (current plan)
- Students see the coil sequence, the H-bridge inputs, PWM current limiting and release.
- Teaches: what the driver does, why current must be limited, why measure R_PHASE.

### Stage 2: Arduino built-in Stepper library on the same board
- Library four-wire sequence (from the library source on GitHub): pin 1-4 = 1010, 0110, 0101, 1001, the same as our sketch. step() blocks; delay per step = 60,000,000 / (steps x RPM) microseconds.
- Constructor order would be AIN1, AIN2, BIN1, BIN2 = D2, D4, D7, D8 (pins 1-2 one coil, 3-4 the other).
- Library only drives the four coil pins. Students must still set STBY high, set PWMA/PWMB to a limited duty, and release the coils. Without that, PWM pins tied high put full 5V on the coils (about 2A into 2.5 ohm, above the 1.2A rating) and the last step stays energized.
- Install via Library Manager (not confirmed whether bundled in Arduino IDE 2.x; check on a student machine).
- Pros: shortest code, familiar, RPM-based speed. Cons: hides the sequence, no current limit, no release.
- Possible split: 6a library, 6b manual sequence.

### Stage 3: A4988 StepStick module with heat sink (not yet specified)
- Uses STEP and DIR only; MS pins add microstepping. Best matched with AccelStepper in two-pin mode.
- Motor supply per the tutorial is 8-36V, so the 5V 5A transformer will not work. A 12V supply (2-3A) would be typical. Not verified against a datasheet for the specific module.
- Logic power per the tutorial is 3-5V, so the XIAO's 3.3V should work. Verify on the datasheet.
- Current limit by Vref trimmer: Vref / (8 x Rcs), where Rcs is the module's sense resistor (varies by manufacturer). Need the actual Rcs from the listing.
- 17HS4401 is rated 1.5A and the A4988 about 1A recommended, 2A peak, so the heat sink matters.

### Comparison to build once datasheets arrive
Compare per stage: wiring, code length, what students see, current control, power supply needed, torque and speed achieved, and failure modes. Use measured current, temperature and top reliable speed from the lab.

## Part 3: Tutorial summary (HowToMechatronics)

Link: https://howtomechatronics.com/tutorials/arduino/stepper-motors-and-arduino-the-ultimate-guide/

Source note: summary of the web article. It is Arduino-based, not ESP32/XIAO-specific. Not covered: ULN2003 drivers, unipolar vs bipolar wiring in depth, half-stepping.

### How steppers work
- Permanent-magnet rotor, stator coils energized in sequence; each step is a discrete move.
- NEMA17: 200 steps/rev (1.8 deg). Microstepping subdivides this.
- Four-wire motor = two phases; current must reverse, so drivers use H-bridges.

### Stepping modes
- Full-step: 200 steps/rev (the article's example code assumes this).
- Microstepping: A4988 up to 16 (3200/rev), DRV8825 up to 32, TMC2208 interpolates to 256.

### Drivers
| Driver | Key specs | Notes |
|---|---|---|
| A4988 | ~1A recommended, 2A peak, 8-36V motor supply | Most popular for NEMA17 |
| DRV8825 | 1.5A without extra cooling, 45V max, 32 microsteps | Pin-compatible with A4988, check orientation |
| TMC2208 | 1.2A rated, 2A peak | Nearly silent (~41 dB vs ~65 dB for A4988), UART option |

### Wiring (A4988)
- VMOT/GND: motor power 8-36V, add a decoupling electrolytic cap of at least 47 uF.
- 1A/1B, 2A/2B: motor phases. Find pairs by turning the shaft by hand (harder when shorted) or by continuity test.
- VDD/GND: logic power 3-5V.
- STEP/DIR: any GPIO. Each STEP pulse = one step; DIR sets direction.
- SLP and RST: active low, tie together if unused.
- EN: active low (enabled unless pulled HIGH).
- MS1-MS3: microstep select; unconnected = full-step.
- DRV8825: same, FAULT pin sits where A4988's logic pin is (can tie to 5V). TMC2208: two MS pins, tie EN to GND.

### Current limit
- A4988: I = Vref / (8 x Rcs). Rcs 0.1 ohm, Vref 0.7 V gives 0.875 A.
- DRV8825: I = Vref x 2.
- TMC2208: I = Vref x 0.71.
- Or measure with an ammeter in series with one coil in full-step mode (multiply by 1.3 in microstep modes).
- Keep the limit at or below the motor's rating. A reader comment disputes the article's overheating claim, so treat it as a discussion point.

### Code approaches
Plain code: set DIR, toggle STEP with delayMicroseconds(). Shorter delay = faster. In the article's pot example the motor skipped steps below ~300 us.

AccelStepper (Mike McCauley):
- AccelStepper stepper(1, STEP_PIN, DIR_PIN); the 1 means a two-pin driver.
- setMaxSpeed() in steps/sec (above ~1000 can be unreliable on AVR).
- setSpeed() + runSpeed(): constant speed.
- setAcceleration() + moveTo() + runToPosition(): smooth, blocking.
- run(): non-blocking, so other code can run.
- MultiStepper: coordinated moves of several motors, no acceleration.

### Article errors, usable as teaching points
- First example's comment says 200 pulses but the loop sends 800.
- AccelStepper pot example has a missing parenthesis in the setSpeed() line.

### Multi-motor and projects
- Arduino CNC shield on an UNO drives up to four steppers (section marked incomplete in the article).
- Example projects: camera slider with pan/tilt, wire bending machine, foam cutter, laser engraver, pen plotter, 4-axis SCARA arm.
