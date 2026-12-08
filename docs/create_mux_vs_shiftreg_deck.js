// Builds presentation_decks/XIAO ESP32C6 - Shift Register vs Multiplexer.pptx
// Run from docs/:  node create_mux_vs_shiftreg_deck.js
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = path.join(__dirname, "..", "presentation_decks", "XIAO ESP32C6 - Shift Register vs Multiplexer.pptx");

// Same palette as the Mux Piano deck. Amber = multiplexer, teal = shift register.
const K = {
  ink: "1E1B2E", navy: "2E2A4F", white: "FFFFFF", pale: "F1F0F7",
  amber: "F5A524", amberPale: "FFE3A3", teal: "1FA391", tealPale: "CDEFEA",
  red: "D9434F", muted: "7C7896", grid: "D6D4E3",
};

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.title = "Shift Register vs Multiplexer";
pres.author = "Charlotte Latin School";
pres.theme = { headFontFace: "Arial", bodyFontFace: "Calibri" };

// ---------- Layouts ----------
pres.defineSlideMaster({
  title: "DARK",
  background: { color: K.navy },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.6, w: 9, h: 1.2, fontSize: 44, bold: true, color: K.white, align: "left", valign: "bottom", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.5, y: 1.9, w: 9, h: 0.8, fontSize: 20, color: K.amberPale, align: "left", valign: "top", margin: 0 }, text: "" } },
  ],
});
pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: K.white },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 32, bold: true, color: K.navy, align: "left", valign: "middle", margin: 0 }, text: "" } },
    { text: { text: "Shift Register vs Multiplexer  ·  XIAO ESP32-C6", options: { x: 0.5, y: 5.2, w: 6, h: 0.3, fontSize: 10, color: K.muted, margin: 0 } } },
  ],
  slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: K.muted, align: "right" },
});

// ---------- Helpers ----------
function tx(s, text, o) {
  s.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 14, color: K.ink, valign: "top" }, o));
}
function box(s, x, y, w, h, color) {
  s.addShape(pres.shapes.ROUNDED_RECTANGLE, { x, y, w, h, rectRadius: 0.08, fill: { color }, line: { type: "none" } });
}
function line(s, x, y, w, h, color, width, arrow) {
  const l = { color: color || K.navy, width: width || 1.5 };
  if (arrow) l.endArrowType = "triangle";
  s.addShape(pres.shapes.LINE, { x, y, w, h, line: l });
}
function chip(s, x, y, w, h, label, color, textColor) {
  box(s, x, y, w, h, color);
  tx(s, label, { x, y, w, h, fontSize: 14, bold: true, align: "center", valign: "middle", color: textColor || K.white });
}
function content(title) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  s.addText(title, { placeholder: "title" });
  return s;
}
function bullets(items, extra) {
  return items.map((t, i) => {
    const o = Object.assign({ bullet: true }, extra || {});
    if (i < items.length - 1) o.breakLine = true;
    return { text: t, options: o };
  });
}
const HDR = (t, fill) => ({ text: t, options: { bold: true, color: fill === K.navy ? K.white : K.ink, fill: { color: fill } } });
const TABLE = { fontSize: 14, fontFace: "Calibri", color: K.ink, valign: "middle", border: { type: "solid", pt: 0.5, color: K.grid } };

// ---------- 1. Title ----------
{
  const s = pres.addSlide({ masterName: "DARK" });
  s.addText("Shift Register vs Multiplexer", { placeholder: "title" });
  s.addText("Two chips that save ESP32 pins, in opposite directions", { placeholder: "body" });
  // mux: 8 in -> 1
  for (let i = 0; i < 8; i++) box(s, 0.6, 3.0 + i * 0.25, 0.4, 0.17, K.amberPale);
  chip(s, 1.2, 2.95, 1.3, 2.0, "MUX", K.amber, K.navy);
  line(s, 2.5, 3.95, 0.9, 0, K.amber, 2.5, true);
  chip(s, 3.5, 3.35, 1.7, 1.2, "ESP32-C6", K.white, K.navy);
  tx(s, "8 inputs → 1 wire", { x: 0.6, y: 5.05, w: 3, h: 0.3, fontSize: 12, color: K.white });
  // shift register: 1 -> 8
  line(s, 5.3, 3.95, 1.0, 0, K.teal, 2.5, true);
  chip(s, 6.4, 2.95, 1.3, 2.0, "SHIFT REG", K.teal);
  for (let i = 0; i < 8; i++) box(s, 7.9, 3.0 + i * 0.25, 0.4, 0.17, K.tealPale);
  tx(s, "1 wire → 8 outputs", { x: 5.6, y: 5.05, w: 3, h: 0.3, fontSize: 12, color: K.white });
  s.addNotes("Use this as a summary after students have built both the Shift Register board and the Multiplexer board.");
}

// ---------- 2. Meet the chips ----------
{
  const s = content("Meet the two chips");
  box(s, 0.5, 1.2, 4.3, 3.7, K.amberPale);
  tx(s, "Multiplexer", { x: 0.75, y: 1.35, w: 3.8, h: 0.45, fontSize: 22, bold: true, color: K.navy });
  tx(s, "74HC151  ·  your Mux Lights board", { x: 0.75, y: 1.8, w: 3.8, h: 0.3, fontSize: 12, color: K.navy });
  tx(s, bullets([
    "Brings 8 inputs into the ESP32",
    "You choose one input with 3 select lines",
    "Reads one input at a time",
    "Used for: buttons and switches",
  ]), { x: 0.75, y: 2.3, w: 3.8, h: 2.4, fontSize: 16, paraSpaceAfter: 8 });
  box(s, 5.2, 1.2, 4.3, 3.7, K.tealPale);
  tx(s, "Shift register", { x: 5.45, y: 1.35, w: 3.8, h: 0.45, fontSize: 22, bold: true, color: K.navy });
  tx(s, "74HC595  ·  your Shift Register board", { x: 5.45, y: 1.8, w: 3.8, h: 0.3, fontSize: 12, color: K.navy });
  tx(s, bullets([
    "Sends 8 outputs out of the ESP32",
    "You send 8 bits down 1 data wire",
    "Holds all 8 outputs at once",
    "Used for: LEDs",
  ]), { x: 5.45, y: 2.3, w: 3.8, h: 2.4, fontSize: 16, paraSpaceAfter: 8 });
}

// ---------- 3. How the mux works ----------
{
  const s = content("How a multiplexer works: pick, then read");
  const top = 1.25;
  for (let i = 0; i < 8; i++) {
    const on = i === 5;
    box(s, 0.5, top + i * 0.42, 0.7, 0.32, on ? K.amber : K.pale);
    tx(s, "I" + i, { x: 0.5, y: top + i * 0.42, w: 0.7, h: 0.32, fontSize: 12, bold: true, align: "center", valign: "middle", color: K.navy });
    line(s, 1.2, top + i * 0.42 + 0.16, 0.5, 0, on ? K.amber : K.muted, on ? 2.5 : 1);
  }
  chip(s, 1.7, top, 1.4, 3.3, "74HC151", K.navy);
  line(s, 3.1, top + 2.26, 0.8, 0, K.amber, 2.5, true);
  tx(s, "OUT", { x: 3.95, y: top + 2.1, w: 0.8, h: 0.32, fontSize: 14, bold: true, color: K.navy, valign: "middle" });
  tx(s, "S2 S1 S0 = 1 0 1", { x: 1.5, y: top + 3.4, w: 2.4, h: 0.3, fontSize: 12, color: K.muted });
  tx(s, [
    { text: "1. Pick: ", options: { bold: true } },
    { text: "put a channel number (0 to 7) on the 3 select lines, in binary.", options: { breakLine: true } },
    { text: "2. Read: ", options: { bold: true } },
    { text: "that one input now appears on OUT.", options: { breakLine: true } },
    { text: "3. Repeat: ", options: { bold: true } },
    { text: "do it for all 8 channels, very fast. This is called scanning." },
  ], { x: 5.2, y: 1.3, w: 4.3, h: 2.6, fontSize: 16, paraSpaceAfter: 12 });
  box(s, 5.2, 4.0, 4.3, 0.85, K.amberPale);
  tx(s, "Like a TV remote: many channels, one screen.", { x: 5.4, y: 4.0, w: 3.9, h: 0.85, fontSize: 14, italic: true, valign: "middle" });
}

// ---------- 4. How the shift register works ----------
{
  const s = content("How a shift register works: shift, then latch");
  const bits = [1, 0, 1, 1, 0, 0, 1, 0];
  tx(s, "Data wire sends one bit per clock tick", { x: 0.5, y: 1.2, w: 4.6, h: 0.3, fontSize: 12, color: K.muted });
  bits.forEach((b, i) => {
    box(s, 0.5 + i * 0.55, 1.55, 0.45, 0.45, b ? K.teal : K.pale);
    tx(s, String(b), { x: 0.5 + i * 0.55, y: 1.55, w: 0.45, h: 0.45, fontSize: 16, bold: true, align: "center", valign: "middle", color: b ? K.white : K.navy });
  });
  line(s, 2.4, 2.1, 0, 0.55, K.navy, 1.5, true);
  tx(s, "Latch: copy all 8 bits to the outputs at once", { x: 0.5, y: 2.75, w: 4.6, h: 0.3, fontSize: 12, color: K.muted });
  bits.forEach((b, i) => {
    s.addShape(pres.shapes.OVAL, { x: 0.55 + i * 0.55, y: 3.15, w: 0.35, h: 0.35, fill: { color: b ? K.amber : K.pale }, line: { color: K.grid, width: 0.5 } });
  });
  tx(s, "8 LEDs, all lit or off together", { x: 0.5, y: 3.6, w: 4.6, h: 0.3, fontSize: 12, color: K.muted });
  tx(s, [
    { text: "1. Shift: ", options: { bold: true } },
    { text: "send 8 bits one at a time on the data wire. Each clock tick pushes them along.", options: { breakLine: true } },
    { text: "2. Latch: ", options: { bold: true } },
    { text: "one pulse copies all 8 bits to the outputs.", options: { breakLine: true } },
    { text: "3. Hold: ", options: { bold: true } },
    { text: "the outputs stay that way until you send new bits." },
  ], { x: 5.2, y: 1.3, w: 4.3, h: 2.6, fontSize: 16, paraSpaceAfter: 12 });
  box(s, 5.2, 4.0, 4.3, 0.85, K.tealPale);
  tx(s, "Like a line of people passing notes, then everyone holds up their note at once.", { x: 5.4, y: 4.0, w: 3.9, h: 0.85, fontSize: 14, italic: true, valign: "middle" });
}

// ---------- 5. Same ----------
{
  const s = content("How they're the same");
  const same = [
    ["Save pins", "Both let a few ESP32 pins handle 8 signals."],
    ["8 channels", "Both chips have 8 inputs or 8 outputs."],
    ["Binary", "Both talk in bits: you give the mux a channel number in binary, and the 595 a row of 8 bits."],
    ["Same family", "Both are 74HC logic chips, and both are digital: only HIGH or LOW."],
  ];
  same.forEach(([h, b], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.2 + Math.floor(i / 2) * 1.85;
    box(s, x, y, 4.4, 1.65, K.pale);
    tx(s, h, { x: x + 0.25, y: y + 0.15, w: 3.9, h: 0.45, fontSize: 20, bold: true, color: K.navy });
    tx(s, b, { x: x + 0.25, y: y + 0.65, w: 3.9, h: 0.9, fontSize: 14 });
  });
}

// ---------- 6. Different ----------
{
  const s = content("How they're different");
  const rows = [
    [HDR("", K.navy), HDR("Multiplexer (74HC151)", K.amber), HDR("Shift register (74HC595)", K.teal)],
    ["Direction", "Inputs into the ESP32", "Outputs from the ESP32"],
    ["ESP32 pins used", "4 (S0, S1, S2, OUT)", "3 (data, clock, latch)"],
    ["How you talk to it", "Pick a channel, read it", "Shift 8 bits in, then latch"],
    ["At any moment", "You see 1 input", "All 8 outputs are on together"],
    ["Need more channels?", "Bigger chip, more select lines", "Chain another 595, same 3 pins"],
  ].map((r, i) => i === 0 ? r : r.map((c, j) => ({ text: c, options: j === 0 ? { bold: true } : {} })));
  s.addTable(rows, Object.assign({ x: 0.5, y: 1.2, w: 9, colW: [2.4, 3.3, 3.3], rowH: 0.55, align: "left" }, TABLE));
  tx(s, "Our Shift Register board doesn't bring out the chain pin, so chaining needs a new board version.", { x: 0.5, y: 4.75, w: 9, h: 0.35, fontSize: 12, italic: true, color: K.muted });
  s.addNotes("Pin counts: both boards hold their enable pins with 10k resistors, so the mux needs 4 pins and the 595 needs 3. The original 595 code also drives Output Enable and Clear (5 pins); those are optional. Chaining: the 595's Q7' pin is marked NC on our board.");
}

// ---------- 7. Pros and cons ----------
{
  const s = content("Advantages and disadvantages");
  const col = (x, title, fill, pros, cons) => {
    box(s, x, 1.2, 4.4, 0.5, fill);
    tx(s, title, { x: x + 0.2, y: 1.2, w: 4.0, h: 0.5, fontSize: 18, bold: true, color: fill === K.teal ? K.white : K.navy, valign: "middle" });
    tx(s, "Advantages", { x: x + 0.1, y: 1.85, w: 4.2, h: 0.3, fontSize: 14, bold: true, color: K.teal });
    tx(s, bullets(pros), { x: x + 0.1, y: 2.15, w: 4.2, h: 1.25, fontSize: 14, paraSpaceAfter: 4 });
    tx(s, "Disadvantages", { x: x + 0.1, y: 3.45, w: 4.2, h: 0.3, fontSize: 14, bold: true, color: K.red });
    tx(s, bullets(cons), { x: x + 0.1, y: 3.75, w: 4.2, h: 1.25, fontSize: 14, paraSpaceAfter: 4 });
  };
  col(0.5, "Multiplexer", K.amber,
    ["Simple: pick a channel, read it", "Easy code to write and explain", "Analog versions exist (74HC4051)"],
    ["Only one input at a time", "More channels need more select pins", "Can't drive outputs and hold them"]);
  col(5.1, "Shift register", K.teal,
    ["Holds all 8 outputs on at once", "Chain many chips on the same 3 pins", "Great for lots of LEDs"],
    ["Harder to understand: clock and latch", "Must resend all 8 bits to change one", "Outputs only (the 74HC165 does inputs)"]);
}

// ---------- 8. When to use which ----------
{
  const s = content("When to use which");
  const rows = [
    ["You want to...", "Use"],
    ["Read up to 8 buttons simply", "Multiplexer (74HC151)"],
    ["Read sliders or sensors (analog)", "Analog multiplexer (74HC4051)"],
    ["Read lots of buttons with few pins", "Input shift register (74HC165)"],
    ["Light up 8 LEDs", "Shift register (74HC595)"],
    ["Light up 16, 24, 32 LEDs", "Chain several 74HC595s"],
  ].map((r, i) => i === 0 ? [HDR(r[0], K.navy), HDR(r[1], K.navy)] : [{ text: r[0] }, { text: r[1], options: { bold: true } }]);
  s.addTable(rows, Object.assign({ x: 0.5, y: 1.2, w: 9, colW: [4.8, 4.2], rowH: 0.55, align: "left" }, TABLE));
  tx(s, "Rule of thumb: reading things in, think multiplexer. Sending things out, think shift register.", { x: 0.5, y: 4.7, w: 9, h: 0.4, fontSize: 14, bold: true, color: K.navy });
}

// ---------- 9. The family ----------
{
  const s = content("The bigger picture: four chips, two jobs");
  tx(s, "One at a time", { x: 2.3, y: 1.15, w: 3.4, h: 0.35, fontSize: 14, bold: true, align: "center", color: K.muted });
  tx(s, "All 8 at once", { x: 5.9, y: 1.15, w: 3.4, h: 0.35, fontSize: 14, bold: true, align: "center", color: K.muted });
  tx(s, "Inputs", { x: 0.5, y: 1.55, w: 1.6, h: 1.5, fontSize: 18, bold: true, color: K.navy, valign: "middle" });
  tx(s, "Outputs", { x: 0.5, y: 3.25, w: 1.6, h: 1.5, fontSize: 18, bold: true, color: K.navy, valign: "middle" });
  const cell = (x, y, chipName, desc, fill, mark) => {
    box(s, x, y, 3.4, 1.5, fill);
    tx(s, chipName, { x: x + 0.2, y: y + 0.15, w: 3.0, h: 0.4, fontSize: 18, bold: true, color: K.navy });
    tx(s, desc, { x: x + 0.2, y: y + 0.6, w: 3.0, h: 0.8, fontSize: 14 });
    if (mark) tx(s, mark, { x: x + 2.2, y: y + 0.15, w: 1.0, h: 0.35, fontSize: 11, bold: true, align: "right", color: K.navy });
  };
  cell(2.3, 1.55, "74HC151", "Multiplexer. Pick one input and read it.", K.amberPale, "OUR BOARD");
  cell(5.9, 1.55, "74HC165", "Input shift register. Grab all 8 inputs, then shift them in.", K.pale);
  cell(2.3, 3.25, "74HC138", "Demultiplexer. Turn on one output at a time.", K.pale);
  cell(5.9, 3.25, "74HC595", "Output shift register. Shift 8 bits out, then latch.", K.tealPale, "OUR BOARD");
  s.addNotes("The 74HC165 and 74HC138 are for reference only; we don't have boards for them. A student may ask whether there is a shift register for inputs: yes, the 74HC165.");
}

// ---------- 10. Check your understanding ----------
{
  const s = pres.addSlide({ masterName: "DARK" });
  s.addText("Check your understanding", { placeholder: "title" });
  s.addText("Multiplexer or shift register? Explain why.", { placeholder: "body" });
  const q = [
    "A keypad with 8 buttons",
    "A row of 8 LEDs that make patterns",
    "A scoreboard with 32 LEDs",
    "Why can't a multiplexer keep 3 LEDs on at once?",
  ];
  q.forEach((t, i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 2.9 + Math.floor(i / 2) * 1.1;
    s.addShape(pres.shapes.OVAL, { x, y: y + 0.1, w: 0.5, h: 0.5, fill: { color: K.amber }, line: { type: "none" } });
    tx(s, String(i + 1), { x, y: y + 0.1, w: 0.5, h: 0.5, fontSize: 18, bold: true, align: "center", valign: "middle", color: K.navy });
    tx(s, t, { x: x + 0.7, y, w: 3.7, h: 0.75, fontSize: 16, color: K.white, valign: "middle" });
  });
  s.addNotes("Answers: 1) Multiplexer: reading inputs. 2) Shift register: outputs held on together. 3) Chained shift registers (four 595s on the same 3 pins). 4) A mux connects only one channel at a time, so the others go off when it switches away.");
}

pres.writeFile({ fileName: OUT }).then(() => console.log("Wrote " + OUT));
