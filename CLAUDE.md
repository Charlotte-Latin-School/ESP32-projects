# CLAUDE.md

Project context for Claude Code. Read this first each session.

## What this repo is

Teaching materials for electronics and the Fab Academy at Charlotte Latin School (Charlotte, NC): a series of small PCBs, code, and student decks. The boards teach soldering fundamentals and how to think about what belongs in a project design. Most boards use the Seeed XIAO ESP32-C6. Some use the XIAO ESP32-S3 or RP2040.

This repo is public. Never commit student names, rosters, grades, credentials, API keys, Wi-Fi passwords, or local settings files.

## Layout

- Arduino_Code/: sketches (blink, fadeblink, i2c-master/slave, uln2003_stepper, shiftregister, template)
- Learning-Module-Boards-Orginal/Modules/: numbered module boards with KiCad files, Gerbers, BOMs, code. The folder name keeps its original spelling.
- Learning-Module-Boards-Modified-Latin-CNC/: board variants adjusted for our CNC milling (555 and NeoPixel)
- presentation_decks/: student decks, named "XIAO ESP32C6 - <topic>"
- docs/: handoff notes, session log, I2C presentation, and docs/project-files/ (stepper tutorial, RP2040 links)
- Misc/, FilesfromMacBookAirEsp32/: older guides and scripts

## How to work with me

- Ask clarifying questions until you are about 95% sure of the answer.
- Keep answers short and concise.
- Push back when my suggestion looks wrong.
- Say when you are making an assumption.
- Check files in this repo first. If you go to the Internet, tell me.
- Do not write code without permission. If I say at the start of a session that you may code, that covers the whole session: do not ask again for each piece of code.
- Avoid heavy bold and long divider lines in replies.

## Conventions

- For module code, use a built-in Arduino example when one exists. Write custom code otherwise.
- Student BOMs list only item name and quantity, so students can find parts in the lab.
- Prefer internal pull-ups over external resistors where it works.
- In student materials, never tell students to touch hot chips or heat sinks to judge temperature. Have them measure with the multimeter's temperature probe.
- Module 5 (DC) and Module 6 (stepper) share the TB6612FNG board. Design changes are deferred to the next board version.

## Git

- Remote: github.com/Charlotte-Latin-School/ESP32-projects (public), branch main.
- This Mac folder (~/Documents/GitHub/esp32-projects) is the working copy. The old Google Drive esp32-projects folder is a backup, not the master.
- Do not push, force-push, or rewrite history without asking.
- Licenses: MIT for code (LICENSE), CC BY-SA 4.0 for designs, BOMs, docs and decks (LICENSE-DESIGNS.md).
- .gitignore excludes .DS_Store, node_modules, Google Docs stubs (.gdoc, .gsheet), zips, and .claude/settings.local.json files.
