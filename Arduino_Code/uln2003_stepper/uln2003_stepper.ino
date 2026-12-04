// uln2003_stepper.ino
// XIAO ESP32-C6 + ULN2003 driver board + 28BYJ-48 (5 V) stepper
// Charlotte Latin School Fab Lab
//
// Wiring:
//   28BYJ-48 plug -> white 5-pin socket on the ULN2003 board
//   XIAO D0  -> IN1     (LED A)
//   XIAO D1  -> IN2     (LED B)
//   XIAO D2  -> IN3     (LED C)
//   XIAO D3  -> IN4     (LED D)
//   XIAO 5V  -> board + (5 V only: 3V3 is too weak, 12 V overheats this 5 V motor)
//   XIAO GND -> board - (shared ground)
//   Power jumper on to run the motor. Pull it to cut motor power.
//
// Current is set by the coil's own resistance, not by this code.
//   About 4 V reaches the coil: 4 V / 50 ohm = 80 mA per coil half, two halves on per step.
//   XIAO 5V is live only on USB power.
//
// No library needed: the sketch sets the four pins itself. Full step, 2048 steps per turn.

// --- Pins ---
const int IN1 = D0;  // LED A
const int IN2 = D1;  // LED B
const int IN3 = D2;  // LED C
const int IN4 = D3;  // LED D

// --- Motion settings ---
const int STEPS_PER_REV = 2048;       // full steps for about one turn of the output shaft
const int STEP_MS       = 3;          // wait between steps: 3 ms is about 10 RPM, under 2 ms it skips
const unsigned long HOLD_MS  = 1000;  // coils on at the end of each turn
const unsigned long PAUSE_MS = 1000;  // coils released before the next turn

// --- Step sequence: full step, two coil halves on per row ---
// IN1, IN2, IN3, IN4
const bool STEP_SEQ[4][4] = {
  { 1, 1, 0, 0 },
  { 0, 1, 1, 0 },
  { 0, 0, 1, 1 },
  { 1, 0, 0, 1 }
};

int stepIndex = 0;   // the row of STEP_SEQ that is on now

// Set all four driver inputs together. HIGH turns on one coil half and its LED.
void setCoils(bool in1, bool in2, bool in3, bool in4) {
  digitalWrite(IN1, in1);
  digitalWrite(IN2, in2);
  digitalWrite(IN3, in3);
  digitalWrite(IN4, in4);
}

// Put one row of STEP_SEQ on the pins.
void applyStep(int row) {
  setCoils(STEP_SEQ[row][0], STEP_SEQ[row][1], STEP_SEQ[row][2], STEP_SEQ[row][3]);
}

// Take a number of steps. Positive = forward (rows 0 to 3), negative = reverse (rows 3 to 0).
void moveSteps(long steps) {
  long count = (steps >= 0) ? steps : -steps;
  for (long i = 0; i < count; i++) {
    if (steps >= 0) {
      stepIndex = (stepIndex + 1) & 3;   // forward: next row, & 3 wraps row 3 back to row 0
    } else {
      stepIndex = (stepIndex + 3) & 3;   // reverse: adding 3 moves back one row
    }
    applyStep(stepIndex);
    delay(STEP_MS);
  }
}

// Hold, then release: the last row stays on, then all coils go off.
void holdThenRelease() {
  applyStep(stepIndex);
  delay(HOLD_MS);          // hold: the shaft resists turning, but the coils draw current and warm up

  setCoils(0, 0, 0, 0);    // release: all LEDs off, no heat
  delay(PAUSE_MS);
}

void setup() {
  Serial.begin(115200);
  delay(500);

  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  setCoils(0, 0, 0, 0);    // start with every coil off

  Serial.println("ULN2003 stepper: one turn forward, hold, release, one turn back.");
}

void loop() {
  Serial.println("Forward one turn");
  moveSteps(STEPS_PER_REV);
  holdThenRelease();

  Serial.println("Back one turn");
  moveSteps(-STEPS_PER_REV);
  holdThenRelease();
}
