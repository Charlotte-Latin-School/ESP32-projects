// StepperA4988.ino
// XIAO ESP32-C6 + A4988 (HR4988, HW-134A module) + 17HS4401 NEMA 17 stepper
// Charlotte Latin School Fab Lab
//
// Wiring (breadboard):
//   XIAO D2  -> A4988 STEP
//   XIAO D4  -> A4988 DIR
//   XIAO D5  -> A4988 ENABLE   (LOW = coils on, HIGH = coils off)
//   XIAO 3V3 -> A4988 VDD      (logic power)
//   XIAO GND -> A4988 GND      (shared ground)
//   A4988 RESET <-> SLEEP      (jumper the two pins together)
//   A4988 MS1, MS2, MS3        (leave open = full step, 200 steps per turn)
//   12 V supply + -> VMOT, 12 V supply - -> GND, 47-100 uF capacitor across VMOT and GND
//   Coil pair 1 -> 1A and 1B,  coil pair 2 -> 2A and 2B
//
// Current is set by the Vref trimmer on the module, not by this code.
//   Our boards: R10 sense resistors (0.1 ohm), Vref = 1.0 V
//   Limit = Vref / (8 x 0.1) = 1.25 A; in full step each coil runs at about 70% (~0.9 A).
//
// Library: AccelStepper by Mike McCauley (install from the Library Manager).
// Plug the motor in before turning on 12 V. Never unplug it with 12 V on.

#include <AccelStepper.h>

// --- Pins ---
const int STEP_PIN = D2;   // 1 pulse = 1 step
const int DIR_PIN  = D4;   // HIGH or LOW sets direction
const int EN_PIN   = D5;   // LOW = driver on

// --- Motion settings ---
const long STEPS_PER_REV = 200;    // 1.8 degrees per step, full step
const float MAX_SPEED    = 400.0;  // steps per second (400 = 2 turns per second)
const float ACCEL        = 400.0;  // steps per second per second
const unsigned long PAUSE_MS = 1000;  // wait at each end

AccelStepper stepper(AccelStepper::DRIVER, STEP_PIN, DIR_PIN);

long target = STEPS_PER_REV;       // first move: one turn forward
bool pausing = false;
unsigned long pauseStart = 0;

void setup() {
  Serial.begin(115200);
  delay(500);

  // ENABLE is active LOW, so invert the enable pin (STEP and DIR are normal).
  stepper.setPinsInverted(false, false, true);
  stepper.setEnablePin(EN_PIN);     // sets ENABLE LOW: coils on
  stepper.setMaxSpeed(MAX_SPEED);
  stepper.setAcceleration(ACCEL);

  stepper.setCurrentPosition(0);    // call wherever the shaft is now "0"
  stepper.moveTo(target);

  Serial.println("A4988 stepper: one turn forward, pause, one turn back.");
}

void loop() {
  // run() sends a STEP pulse whenever one is due. Call it as often as possible:
  // no delay() in loop(), or the motor stutters.
  stepper.run();

  if (stepper.distanceToGo() == 0) {
    if (!pausing) {
      // Just arrived at the target: report it and start the pause.
      pausing = true;
      pauseStart = millis();
      Serial.print("At position ");
      Serial.print(stepper.currentPosition());
      Serial.println(" steps");
    } else if (millis() - pauseStart >= PAUSE_MS) {
      // Pause is over: head back the other way.
      pausing = false;
      target = (target == 0) ? STEPS_PER_REV : 0;
      stepper.moveTo(target);
    }
  }
}
