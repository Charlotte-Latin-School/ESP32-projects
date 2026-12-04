# ESP32 Projects

Learning boards, code, and teaching materials for electronics and the Fab Academy program at Charlotte Latin School. Students solder the boards, then learn the fundamentals of microcontrollers and of deciding what belongs in a project design.

Most boards use the Seeed XIAO ESP32-C6.

## Contents

| Folder | What is in it |
|---|---|
| Arduino_Code | Example sketches: blink, fade, I2C master and slaves, ULN2003 stepper, shift register, sketch template |
| Learning-Module-Boards-Orginal/Modules | The numbered module boards: KiCad projects, Gerbers, BOMs, and code (555, FTDI/ATtiny, Basic ESP32-C6, accelerometer, motor driver, NeoPixel, multiplexer, shift register, servo tester, LiPo BMS) |
| Learning-Module-Boards-Modified-Latin-CNC | 555 and NeoPixel board variants adjusted for our CNC milling |
| presentation_decks | Student decks, one per module |
| docs | Handoff notes, session log, I2C network presentation, stepper tutorial and RP2040 links in docs/project-files |
| Misc, FilesfromMacBookAirEsp32 | Older setup and troubleshooting guides and the scripts that generated them |

The folder name "Orginal" is spelled as it was created.

## Getting started

1. Install the Arduino IDE 2.x and the ESP32 board package from Espressif.
2. Select the XIAO ESP32-C6 board and open a sketch from Arduino_Code.
3. Setup and troubleshooting guides are in Misc.

## Using the boards

Each module folder holds the KiCad project, the Gerbers to send to a fab, a BOM, and example code. Student BOMs list item names and quantities only.

## Credits

The original Learning Module Boards were designed by Nicholas Niles for Charlotte Latin School. His earlier repository is github.com/nick1076/Learning-Module-Boards. Modifications and teaching materials are by Charlotte Latin School's Innovation and Design Department.

## License

- Code (.ino, .py, .js): MIT License, see LICENSE
- Board designs, BOMs, docs and decks: CC BY-SA 4.0, see LICENSE-DESIGNS.md
