const pptxgen = require("pptxgenjs");

const pres = new pptxgen();
pres.layout  = 'LAYOUT_16x9';
pres.title   = 'Getting 3 Microcontrollers to Talk to Each Other';
pres.author  = 'Tom Dubick';

// ── Palette ───────────────────────────────────────────────────
const C = {
  darkBg:    '0F2B3C',
  lightBg:   'F0F4F5',
  teal:      '0D9488',
  tealDk:    '0D7377',
  tealPale:  'E6F5F3',
  codeBg:    '1E293B',
  navyText:  '1E293B',
  body:      '334155',    // darkened from 64748B for better contrast on white
  white:     'FFFFFF',
  amberBg:   'FEF3C7',   // light amber fill for warning boxes
  amberBdr:  'FDE68A',   // amber border
  amberText: '92400E',   // dark amber text (high contrast on light amber bg)
  green:     '10B981',
  red:       'EF4444',
  codeText:  '5EEAD4',   // bright teal — high contrast on dark codeBg
  divider:   'E2E8F0',
};

// ── Helpers ───────────────────────────────────────────────────

function addBars(slide) {
  slide.addShape(pres.shapes.RECTANGLE, { x: 0, y: 0,     w: 10, h: 0.07, fill: { color: C.teal }, line: { color: C.teal } });
  slide.addShape(pres.shapes.RECTANGLE, { x: 0, y: 5.555, w: 10, h: 0.07, fill: { color: C.teal }, line: { color: C.teal } });
}

function addTitle(slide, text, y = 0.12) {
  slide.addText(text, {
    x: 0.35, y, w: 9.3, h: 0.58,
    fontFace: 'Arial Black', fontSize: 24, bold: true,
    color: C.navyText, align: 'left', valign: 'middle', margin: 0,
  });
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.35, y: y + 0.62, w: 9.3, h: 0.03,
    fill: { color: C.teal, transparency: 65 }, line: { color: C.teal, transparency: 65 },
  });
}

// White card with teal left border
function addCard(slide, x, y, w, h) {
  slide.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: C.white }, line: { color: C.divider, width: 0.5 } });
  slide.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.07, h, fill: { color: C.teal }, line: { color: C.teal } });
}

// Dark code block — bright teal text for readability
function addCodeBlock(slide, x, y, w, h, code) {
  slide.addShape(pres.shapes.RECTANGLE, { x, y, w, h, fill: { color: C.codeBg }, line: { color: C.codeBg } });
  slide.addText(code, {
    x: x + 0.14, y, w: w - 0.2, h,
    fontFace: 'Courier New', fontSize: 10.5, color: C.codeText,
    align: 'left', valign: 'middle', margin: 0,
  });
}

// "Lesson:" / "Analogy:" teal callout bar
function addCallout(slide, label, text, y) {
  addCard(slide, 0.35, y, 9.3, 0.65);
  slide.addText([
    { text: label + '  ', options: { bold: true, color: C.tealDk } },
    { text: text,          options: { color: C.navyText } },
  ], {
    x: 0.55, y, w: 9.0, h: 0.65,
    fontFace: 'Calibri', fontSize: 12.5, valign: 'middle', margin: 0,
  });
}

// Amber warning/analogy box with light amber fill
function addAmberBox(slide, text, y, h = 0.56) {
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.35, y, w: 9.3, h,
    fill: { color: C.amberBg }, line: { color: C.amberBdr, width: 0.5 },
  });
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.35, y, w: 0.07, h,
    fill: { color: 'D97706' }, line: { color: 'D97706' },
  });
  slide.addText(text, {
    x: 0.55, y, w: 9.0, h,
    fontFace: 'Calibri', fontSize: 12.5, italic: true, color: C.amberText,
    valign: 'middle', margin: 0,
  });
}

// Small section label (THE BUG / THE FIX)
function addLabel(slide, text, y, color) {
  slide.addText(text, {
    x: 0.35, y, w: 2.0, h: 0.24,
    fontFace: 'Calibri', fontSize: 9.5, bold: true, color, margin: 0,
  });
}

// ── SLIDE 1 — Title (dark) ─────────────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };
  addBars(s);

  // Decorative circuit dots
  [0.7, 2.3, 3.9, 5.5, 7.1, 8.7].forEach(cx => {
    s.addShape(pres.shapes.OVAL, {
      x: cx, y: 4.6, w: 0.09, h: 0.09,
      fill: { color: C.teal, transparency: 55 }, line: { color: C.teal, transparency: 55 },
    });
  });

  s.addText('Getting 3 Microcontrollers\nto Talk to Each Other', {
    x: 0.6, y: 1.0, w: 8.8, h: 2.1,
    fontFace: 'Arial Black', fontSize: 38, bold: true,
    color: C.white, align: 'center', valign: 'middle',
  });

  // Subtitle — WHITE for high contrast on dark bg
  s.addText('What We Built, Broke, and Fixed', {
    x: 0.6, y: 3.2, w: 8.8, h: 0.52,
    fontFace: 'Calibri', fontSize: 20, italic: true,
    color: C.white, align: 'center',
  });

  // Tagline — light teal for readability on dark bg
  s.addText('ESP32C6  ·  I2C  ·  Arduino  ·  ESP-IDF', {
    x: 0.6, y: 3.85, w: 8.8, h: 0.38,
    fontFace: 'Calibri', fontSize: 13,
    color: 'A7DDD8', align: 'center',
  });
}

// ── SLIDE 2 — The Goal ─────────────────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.lightBg };
  addBars(s);
  addTitle(s, '🎯  The Goal');

  addCard(s, 0.35, 0.86, 9.3, 3.1);
  s.addText([
    { text: 'Connect 3 tiny computers using a protocol called I2C', options: { bullet: true, breakLine: true, paraSpaceAfter: 12 } },
    { text: 'One master board gives orders; two slave boards listen and reply', options: { bullet: true, breakLine: true, paraSpaceAfter: 12 } },
    { text: 'Every 2 seconds: master sends a counter → each slave replies with its own I2C address', options: { bullet: true, breakLine: true, paraSpaceAfter: 12 } },
    { text: 'Written in C++, compiled and uploaded from the terminal — no GUI needed', options: { bullet: true } },
  ], {
    x: 0.6, y: 0.95, w: 8.9, h: 2.9,
    fontFace: 'Calibri', fontSize: 14.5, color: C.body,
    valign: 'middle',
  });

  // Teal analogy callout with enough gap from card above (card ends at 3.96)
  addCallout(s, '💡  Analogy:', 'Think of it like roll call — the teacher calls a name, the student says "here." The master is the teacher.', 4.12);
}

// ── SLIDE 3 — The Hardware ─────────────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.lightBg };
  addBars(s);
  addTitle(s, '⚙️  The Hardware');

  const cards = [
    { icon: '🖥️',  head: '3× Seeed XIAO ESP32C6',     body: 'Each about the size of a thumb drive, runs at 160 MHz. Fast enough to run a small web server.' },
    { icon: '🔌',  head: '2 Shared Wires: SDA + SCL',  body: 'SDA carries data. SCL keeps everything in sync like a metronome. All 3 boards share the same 2 wires.' },
    { icon: '⚡',  head: 'Pull-Up Resistors (4.7 kΩ)', body: 'Keep signal lines from floating. Without them, the boards hear static instead of real data.' },
    { icon: '💻',  head: 'Terminal-Based Programming',  body: 'Compiled and uploaded with arduino-cli from the terminal. No GUI app needed — Claude ran the whole workflow.' },
  ];

  const colX = [0.3,  5.22];
  const rowY = [0.86, 3.08];
  const cW = 4.5, cH = 1.94;

  cards.forEach((c, i) => {
    const x = colX[i % 2];
    const y = rowY[Math.floor(i / 2)];
    addCard(s, x, y, cW, cH);
    s.addText(c.icon + '  ' + c.head, {
      x: x + 0.2, y: y + 0.12, w: cW - 0.28, h: 0.38,
      fontFace: 'Calibri', fontSize: 13, bold: true, color: C.navyText, margin: 0,
    });
    s.addShape(pres.shapes.RECTANGLE, {
      x: x + 0.2, y: y + 0.54, w: cW - 0.38, h: 0.02,
      fill: { color: C.divider }, line: { color: C.divider },
    });
    s.addText(c.body, {
      x: x + 0.2, y: y + 0.62, w: cW - 0.28, h: cH - 0.72,
      fontFace: 'Calibri', fontSize: 12.5, color: C.body, valign: 'top', margin: 0,
    });
  });
}

// ── SLIDE 4 — Problem 1 ────────────────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.lightBg };
  addBars(s);
  addTitle(s, '🐛  Problem 1: The Wrong Function Got Called');

  addLabel(s, '▸ THE BUG', 0.84, C.red);
  addCodeBlock(s, 0.35, 1.12, 9.3, 0.88,
    'Wire.begin(MY_ADDRESS, 22, 23);   // intended: start as SLAVE\n// C++ picked the MASTER overload — board ran as a master on the wrong pins!');

  addCard(s, 0.35, 2.1, 9.3, 0.76);
  s.addText('In C++, functions can share the same name (overloading). MY_ADDRESS was an int, so the 3-argument call silently matched the master overload — setting sda=8, scl=22, freq=23. No error message, no warning.',
    { x: 0.55, y: 2.12, w: 9.0, h: 0.72, fontFace: 'Calibri', fontSize: 12.5, color: C.body, valign: 'middle', margin: 0 });

  addLabel(s, '▸ THE FIX', 2.98, C.green);
  addCodeBlock(s, 0.35, 3.26, 9.3, 0.58,
    'Wire.begin((uint8_t)MY_ADDRESS, 22, 23, 0);  // explicit cast + all 4 args → correct slave overload');

  addCallout(s, '💡  Lesson:', 'Compilers do exactly what you say, not what you mean. One wrong type silently calls the wrong function.', 3.98);
}

// ── SLIDE 5 — Problem 2 ────────────────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.lightBg };
  addBars(s);
  addTitle(s, '🔍  Problem 2: The Library Was Broken');

  addCard(s, 0.35, 0.86, 9.3, 1.3);
  s.addText('Even after fixing the function call, slaves still didn\'t appear. We read through the Arduino Wire library source code and found that slave mode was incompatible with ESP-IDF 5.5.2 on this chip. The init function returned FAILED silently — no error messages, just nothing.',
    { x: 0.55, y: 0.88, w: 9.0, h: 1.26, fontFace: 'Calibri', fontSize: 13, color: C.body, valign: 'middle', margin: 0 });

  // Amber warning — now has proper light amber background for readability
  addAmberBox(s, '⚠️  Bonus problem: Error messages printed to a hardware UART pin — not the USB port. Completely invisible without a special adapter.', 2.28, 0.54);

  addLabel(s, '▸ THE FIX', 2.94, C.green);
  addCodeBlock(s, 0.35, 3.22, 9.3, 0.6,
    '#include "driver/i2c_slave.h"   // ESP-IDF 5.x native API — bypasses the broken Wire slave mode entirely');

  addCallout(s, '💡  Lesson:', 'Libraries sit on top of other libraries. When one layer breaks, you may need to go one level deeper.', 3.96);
}

// ── SLIDE 6 — Problem 3 ────────────────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.lightBg };
  addBars(s);
  addTitle(s, '⚡  Problem 3: The Bus Got Permanently Stuck');

  addCard(s, 0.35, 0.86, 9.3, 1.06);
  s.addText('The system worked for ~20 seconds, then froze with "error 4" on every ping. Error 4 = I2C bus stuck — a wire is being held LOW and nothing can move. Culprit: clock stretching (stretch_en = 1) allowed the slave to hold the clock line LOW forever when its reply buffer was empty.',
    { x: 0.55, y: 0.88, w: 9.0, h: 1.02, fontFace: 'Calibri', fontSize: 13, color: C.body, valign: 'middle', margin: 0 });

  // Amber analogy — now has amber fill background
  addAmberBox(s, '🎹  Like holding down a key on a keyboard and never letting go — the bus stayed stuck even with software recovery tricks.', 2.04, 0.54);

  addLabel(s, '▸ THE FIX', 2.70, C.green);
  addCard(s, 0.35, 2.98, 9.3, 1.1);
  s.addText([
    { text: '1.  Disable clock stretching ', options: { breakLine: false } },
    { text: '(stretch_en = 0)', options: { fontFace: 'Courier New', bold: true, color: C.teal, breakLine: true } },
    { text: '    Slaves can no longer hold the clock line low indefinitely', options: { color: C.body, breakLine: true } },
    { text: '2.  Increase timeout: ', options: { breakLine: false } },
    { text: '100 ms → 5000 ms', options: { fontFace: 'Courier New', bold: true, color: C.teal, breakLine: true } },
    { text: '    Plenty of time for master to come read the slave\'s reply', options: { color: C.body } },
  ], {
    x: 0.55, y: 3.0, w: 9.0, h: 1.06,
    fontFace: 'Calibri', fontSize: 13, color: C.navyText, valign: 'middle', margin: 0,
  });

  addCallout(s, '💡  Lesson:', 'Hardware bugs are real. A software setting caused a physical wire to get permanently stuck.', 4.2);
}

// ── SLIDE 7 — The Result ───────────────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.lightBg };
  addBars(s);
  addTitle(s, '✅  The Result');

  // Code output block
  addCodeBlock(s, 0.35, 0.86, 6.0, 2.9,
    '[Master] Counter = 16\n  Sent 16 to slave 0x08 — OK\n  Reply from 0x08: 0x08\n  Sent 16 to slave 0x09 — OK\n  Reply from 0x09: 0x09\n\n[Master] Counter = 17\n  Sent 17 to slave 0x08 — OK\n  Reply from 0x08: 0x08\n  Sent 17 to slave 0x09 — OK\n  Reply from 0x09: 0x09');

  // Stat box — all text WHITE for readability on teal bg
  s.addShape(pres.shapes.RECTANGLE, { x: 6.55, y: 0.86, w: 3.1, h: 2.9, fill: { color: C.teal }, line: { color: C.teal } });
  s.addText('15+', {
    x: 6.55, y: 1.05, w: 3.1, h: 1.15,
    fontFace: 'Arial Black', fontSize: 58, color: C.white,
    align: 'center', valign: 'middle', margin: 0,
  });
  s.addText('consecutive\nclean cycles', {
    x: 6.55, y: 2.26, w: 3.1, h: 0.68,
    fontFace: 'Calibri', fontSize: 14, bold: true, color: C.white,
    align: 'center', valign: 'middle', margin: 0,
  });
  s.addText('Zero errors', {
    x: 6.55, y: 3.05, w: 3.1, h: 0.38,
    fontFace: 'Calibri', fontSize: 12, italic: true,
    color: C.white,       // WHITE — sufficient contrast on teal bg
    align: 'center', valign: 'middle', margin: 0,
  });

  // Summary card
  addCard(s, 0.35, 3.88, 9.3, 0.72);
  s.addText('Three boards. One shared wire pair. Two hardware-level bugs found and fixed. All communicating reliably every 2 seconds.',
    { x: 0.55, y: 3.9, w: 9.0, h: 0.68, fontFace: 'Calibri', fontSize: 13.5, color: C.body, valign: 'middle', margin: 0 });
}

// ── SLIDE 8 — Key Takeaways (dark) ────────────────────────────
{
  const s = pres.addSlide();
  s.background = { color: C.darkBg };
  addBars(s);

  // Added emoji to match all other slides
  s.addText('📌  Key Takeaways', {
    x: 0.35, y: 0.12, w: 9.3, h: 0.62,
    fontFace: 'Arial Black', fontSize: 28, bold: true,
    color: C.white, align: 'left', valign: 'middle', margin: 0,
  });

  const items = [
    { n: '1', head: 'Read the Source Code',          body: 'When something breaks, the answer is often in the library or driver code — not just your own.' },
    { n: '2', head: 'Types Matter in C++',            body: 'One wrong argument type silently calls the wrong function. No warning, no error.' },
    { n: '3', head: 'Hardware & Software Interact',   body: 'A software setting (stretch_en) caused a physical wire to get permanently stuck. Software is physical.' },
    { n: '4', head: 'Debugging Is Most of the Job',   body: 'The final working code is ~80 lines. Finding why it wasn\'t working took hours of detective work.' },
  ];

  const colX = [0.3,  5.22];
  const rowY = [1.0,  3.08];
  const cW = 4.52, cH = 1.86;

  items.forEach((item, i) => {
    const x = colX[i % 2];
    const y = rowY[Math.floor(i / 2)];

    s.addShape(pres.shapes.RECTANGLE, { x, y, w: cW, h: cH, fill: { color: C.white }, line: { color: C.white } });
    s.addShape(pres.shapes.RECTANGLE, { x, y, w: 0.07, h: cH, fill: { color: C.teal }, line: { color: C.teal } });

    // Dark navy number badge (high contrast: white on navy)
    s.addShape(pres.shapes.OVAL, { x: x + 0.18, y: y + 0.18, w: 0.44, h: 0.44, fill: { color: C.navyText }, line: { color: C.navyText } });
    s.addText(item.n, {
      x: x + 0.18, y: y + 0.18, w: 0.44, h: 0.44,
      fontFace: 'Arial Black', fontSize: 15, color: C.white,
      align: 'center', valign: 'middle', margin: 0,
    });

    s.addText(item.head, {
      x: x + 0.74, y: y + 0.18, w: cW - 0.87, h: 0.44,
      fontFace: 'Calibri', fontSize: 14, bold: true, color: C.navyText,
      valign: 'middle', margin: 0,
    });

    s.addShape(pres.shapes.RECTANGLE, {
      x: x + 0.18, y: y + 0.67, w: cW - 0.28, h: 0.02,
      fill: { color: C.divider }, line: { color: C.divider },
    });

    s.addText(item.body, {
      x: x + 0.18, y: y + 0.75, w: cW - 0.28, h: cH - 0.87,
      fontFace: 'Calibri', fontSize: 12.5, color: C.body, valign: 'top', margin: 0,
    });
  });
}

// ── Write ──────────────────────────────────────────────────────
pres.writeFile({ fileName: '/Users/tom.dubick/Documents/esp32-projects/docs/I2C_Network_Presentation.pptx' })
  .then(() => console.log('✅  Saved: I2C_Network_Presentation.pptx'))
  .catch(err => console.error('❌  Error:', err));
