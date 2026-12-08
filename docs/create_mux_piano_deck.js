// Builds presentation_decks/XIAO ESP32C6 - Mux Piano.pptx
// Run from docs/:  node create_mux_piano_deck.js
const path = require("path");
const pptxgen = require("pptxgenjs");

const OUT = path.join(__dirname, "..", "presentation_decks", "XIAO ESP32C6 - Mux Piano.pptx");
const POT_PHOTO = path.join(__dirname, "..", "Screenshots", "attachment-5.jpeg");

const THEME = {
  name: "Mux Piano",
  headFontFace: "Arial",
  bodyFontFace: "Calibri",
  colors: {
    dk1: "1E1B2E", lt1: "FFFFFF", dk2: "2E2A4F", lt2: "F1F0F7",
    accent1: "F5A524", // amber: the "lit key"
    accent2: "6C5CE7", // violet
    accent3: "1FA391", // teal (good / pass)
    accent4: "D9434F", // red (warning)
    accent5: "7C7896", // muted
    accent6: "FFE3A3", // pale amber
    hlink: "6C5CE7", folHlink: "7C7896",
  },
};

const pres = new pptxgen();
pres.layout = "LAYOUT_16x9"; // 10 x 5.625 in
pres.title = "Mux Piano";
pres.author = "Charlotte Latin School";
pres.theme = { headFontFace: THEME.headFontFace, bodyFontFace: THEME.bodyFontFace };
const K = THEME.colors;
const S = { text1: K.dk1, text2: K.dk2, background1: K.lt1, background2: K.lt2,
  accent1: K.accent1, accent2: K.accent2, accent3: K.accent3, accent4: K.accent4, accent5: K.accent5, accent6: K.accent6 };

// ---------- Layouts ----------
pres.defineSlideMaster({
  title: "DARK",
  background: { color: S.text2 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.6, w: 9, h: 1.2, fontSize: 48, bold: true, color: S.background1, align: "left", valign: "bottom", margin: 0 }, text: "" } },
    { placeholder: { options: { name: "body", type: "body", x: 0.5, y: 1.9, w: 9, h: 0.9, fontSize: 20, color: S.accent6, align: "left", valign: "top", margin: 0 }, text: "" } },
  ],
});

pres.defineSlideMaster({
  title: "CONTENT",
  background: { color: S.background1 },
  objects: [
    { placeholder: { options: { name: "title", type: "title", x: 0.5, y: 0.3, w: 9, h: 0.7, fontSize: 32, bold: true, color: S.text2, align: "left", valign: "middle", margin: 0 }, text: "" } },
    { text: { text: "Mux Piano  ·  XIAO ESP32-C6  ·  74HC151", options: { x: 0.5, y: 5.2, w: 6, h: 0.3, fontSize: 10, color: S.accent5, margin: 0 } } },
  ],
  slideNumber: { x: 9.0, y: 5.2, w: 0.5, h: 0.3, fontSize: 10, color: S.accent5, align: "right" },
});

// ---------- Helpers ----------
function tx(slide, text, o) {
  slide.addText(text, Object.assign({ isTextBox: true, margin: 0, fontSize: 14, color: S.text1, valign: "top" }, o));
}
function box(slide, o) {
  slide.addShape(pres.shapes.ROUNDED_RECTANGLE, Object.assign({ rectRadius: 0.08, line: { type: "none" } }, o));
}
function tint(slide, x, y, w, h, color) {
  box(slide, { x, y, w, h, fill: { color: color || S.background2 } });
}
function circleNum(slide, n, x, y, color) {
  slide.addShape(pres.shapes.OVAL, { x, y, w: 0.5, h: 0.5, fill: { color: color || S.accent1 }, line: { type: "none" } });
  tx(slide, String(n), { x, y, w: 0.5, h: 0.5, fontSize: 18, bold: true, color: S.text2, align: "center", valign: "middle" });
}
function line(slide, x, y, w, h, color, width, arrow) {
  const l = { color: color || S.text2, width: width || 1.5 };
  if (arrow) l.endArrowType = "triangle";
  slide.addShape(pres.shapes.LINE, { x, y, w, h, line: l });
}
function content(title) {
  const s = pres.addSlide({ masterName: "CONTENT" });
  s.addText(title, { placeholder: "title" });
  return s;
}
const HDR = (t) => ({ text: t, options: { bold: true, color: S.background1, fill: { color: S.text2 } } });

// ---------- 1. Title ----------
{
  const s = pres.addSlide({ masterName: "DARK" });
  s.addText("Mux Piano", { placeholder: "title" });
  s.addText("Read 8 buttons with only 4 pins using a multiplexer", { placeholder: "body" });
  // piano keys, one lit
  for (let i = 0; i < 8; i++) {
    const x = 0.5 + i * 1.13;
    box(s, { x, y: 3.1, w: 1.03, h: 1.7, rectRadius: 0.06, fill: { color: i === 4 ? S.accent1 : S.background1 } });
    tx(s, "I" + i, { x, y: 4.35, w: 1.03, h: 0.35, fontSize: 14, bold: true, align: "center", color: S.text2 });
  }
  tx(s, "XIAO ESP32-C6  ·  74HC151 multiplexer board", { x: 0.5, y: 5.0, w: 9, h: 0.35, fontSize: 12, color: S.background1 });
  s.addNotes("Hook: hold up the finished piano. Ask how the ESP32 can read 8 keys plus sliders, a light strip and a speaker when it has only 11 pins.");
}

// ---------- 2. The problem ----------
{
  const s = content("We don't have enough pins");
  tint(s, 0.5, 1.25, 2.6, 2.4);
  tx(s, "13", { x: 0.5, y: 1.35, w: 2.6, h: 1.3, fontSize: 66, bold: true, color: S.accent4, align: "center", valign: "middle" });
  tx(s, "pins this project needs", { x: 0.6, y: 2.75, w: 2.4, h: 0.7, fontSize: 14, align: "center" });
  tint(s, 3.4, 1.25, 2.6, 2.4);
  tx(s, "11", { x: 3.4, y: 1.35, w: 2.6, h: 1.3, fontSize: 66, bold: true, color: S.text2, align: "center", valign: "middle" });
  tx(s, "I/O pins on the XIAO ESP32-C6", { x: 3.5, y: 2.75, w: 2.4, h: 0.7, fontSize: 14, align: "center" });
  tx(s, [
    { text: "8 buttons → 8 pins", options: { breakLine: true } },
    { text: "3 slide pots → 3 pins", options: { breakLine: true } },
    { text: "NeoPixel strip → 1 pin", options: { breakLine: true } },
    { text: "Piezo → 1 pin" },
  ], { x: 6.4, y: 1.4, w: 3.1, h: 2.2, fontSize: 16, paraSpaceAfter: 8 });
  tint(s, 0.5, 4.0, 9, 0.8, S.accent6);
  tx(s, [
    { text: "With a multiplexer: ", options: { bold: true } },
    { text: "the 8 buttons share 4 pins.  4 + 3 + 1 + 1 = 9 pins. It fits." },
  ], { x: 0.75, y: 4.0, w: 8.5, h: 0.8, fontSize: 16, valign: "middle" });
  s.addNotes("Let students add it up themselves before revealing the answer.");
}

// ---------- 3. What a mux does ----------
{
  const s = content("A multiplexer is a switch the ESP32 controls");
  const top = 1.2, step = 0.42;
  for (let i = 0; i < 8; i++) {
    const y = top + i * step, on = i === 3;
    box(s, { x: 0.5, y, w: 0.7, h: 0.32, fill: { color: on ? S.accent1 : S.background2 } });
    tx(s, "I" + i, { x: 0.5, y, w: 0.7, h: 0.32, fontSize: 12, bold: true, align: "center", valign: "middle", color: S.text2 });
    line(s, 1.2, y + 0.16, 0.6, 0, on ? S.accent1 : S.accent5, on ? 2.5 : 1);
  }
  box(s, { x: 1.8, y: top, w: 1.5, h: 3.3, fill: { color: S.text2 } });
  tx(s, "74HC151", { x: 1.8, y: top + 1.3, w: 1.5, h: 0.5, fontSize: 16, bold: true, align: "center", valign: "middle", color: S.background1 });
  line(s, 3.3, top + 1.55, 0.9, 0, S.accent1, 2.5, true);
  box(s, { x: 4.25, y: top + 1.35, w: 1.1, h: 0.4, fill: { color: S.accent1 } });
  tx(s, "OUT → D6", { x: 4.25, y: top + 1.35, w: 1.1, h: 0.4, fontSize: 12, bold: true, align: "center", valign: "middle", color: S.text2 });
  tx(s, "S0  S1  S2 from D3, D4, D5", { x: 1.5, y: top + 3.4, w: 3.2, h: 0.3, fontSize: 12, color: S.accent5 });
  tx(s, [
    { text: "8 inputs go in. 1 comes out.", options: { bold: true, breakLine: true } },
    { text: "Three select lines (S0, S1, S2) choose which input reaches OUT.", options: { breakLine: true } },
    { text: "Here the select lines pick input I3, so OUT shows button 3." },
  ], { x: 5.8, y: 1.25, w: 3.7, h: 2.2, fontSize: 16, paraSpaceAfter: 10 });
  tint(s, 5.8, 3.6, 3.7, 1.25, S.accent6);
  tx(s, "Like a TV: many channels, one screen. The select lines are the remote.", { x: 6.0, y: 3.6, w: 3.3, h: 1.25, fontSize: 14, italic: true, valign: "middle" });
}

// ---------- 4. Binary ----------
{
  const s = content("Select lines count in binary");
  const rows = [[HDR("S2"), HDR("S1"), HDR("S0"), HDR("Channel")]];
  for (let ch = 0; ch < 8; ch++) {
    const hl = ch === 5;
    const o = hl ? { bold: true, fill: { color: S.accent1 } } : {};
    rows.push([(ch >> 2) & 1, (ch >> 1) & 1, ch & 1, "I" + ch].map((v) => ({ text: String(v), options: o })));
  }
  s.addTable(rows, { x: 0.5, y: 1.2, w: 4.2, colW: [0.9, 0.9, 0.9, 1.5], rowH: 0.36, fontSize: 14, fontFace: "Calibri", color: S.text1, align: "center", valign: "middle", border: { type: "solid", pt: 0.5, color: "D6D4E3" } });
  tx(s, [
    { text: "3 wires can make 8 patterns: 2 × 2 × 2 = 8.", options: { breakLine: true } },
    { text: "To read button 5, set S2 = 1, S1 = 0, S0 = 1.", options: { breakLine: true } },
    { text: "101 in binary is 5.", options: { bold: true } },
  ], { x: 5.2, y: 1.3, w: 4.3, h: 2.0, fontSize: 16, paraSpaceAfter: 10 });
  tint(s, 5.2, 3.5, 4.3, 1.1);
  tx(s, "How many select lines would 16 buttons need?", { x: 5.4, y: 3.5, w: 3.9, h: 1.1, fontSize: 16, bold: true, valign: "middle", color: S.text2 });
  s.addNotes("Answer: 4 select lines (2^4 = 16). That is the 74HC4067.");
}

// ---------- 5. Scanning ----------
{
  const s = content("Scanning: checking every key, very fast");
  const steps = ["Set channel on S0, S1, S2", "Wait 5 microseconds", "Read OUT (HIGH or LOW)", "Next channel, 0 to 7"];
  steps.forEach((t, i) => {
    const x = 0.5 + i * 2.32;
    tint(s, x, 1.35, 2.0, 1.7);
    circleNum(s, i + 1, x + 0.75, 1.5);
    tx(s, t, { x: x + 0.15, y: 2.1, w: 1.7, h: 0.85, fontSize: 14, align: "center" });
    if (i < 3) line(s, x + 2.02, 2.2, 0.28, 0, S.text2, 1.5, true);
  });
  tx(s, "The ESP32 checks all 8 keys hundreds of times a second, so pressing a key feels instant.", { x: 0.5, y: 3.35, w: 9, h: 0.6, fontSize: 16 });
  tint(s, 0.5, 4.1, 9, 0.8, S.accent6);
  tx(s, [
    { text: "Watch it happen: ", options: { bold: true } },
    { text: "set SLOW_SCAN to 1 in the code. The strip and Serial Monitor show each channel as it is read." },
  ], { x: 0.75, y: 4.1, w: 8.5, h: 0.8, fontSize: 14, valign: "middle" });
}

// ---------- 6. Digital vs analog ----------
{
  const s = content("Buttons go through the mux. Sliders don't.");
  tint(s, 0.5, 1.25, 4.3, 2.6);
  tx(s, "Through the mux", { x: 0.75, y: 1.4, w: 3.8, h: 0.4, fontSize: 20, bold: true, color: S.text2 });
  tx(s, "Buttons are ON or OFF. The 74HC151 is a digital chip: it only passes HIGH or LOW.", { x: 0.75, y: 1.9, w: 3.8, h: 1.0, fontSize: 14 });
  ["LOW", "HIGH"].forEach((t, i) => {
    box(s, { x: 0.75 + i * 1.3, y: 3.0, w: 1.1, h: 0.55, fill: { color: i ? S.accent1 : S.background1 } });
    tx(s, t, { x: 0.75 + i * 1.3, y: 3.0, w: 1.1, h: 0.55, fontSize: 14, bold: true, align: "center", valign: "middle" });
  });
  tint(s, 5.2, 1.25, 4.3, 2.6);
  tx(s, "Straight to the ESP32", { x: 5.45, y: 1.4, w: 3.8, h: 0.4, fontSize: 20, bold: true, color: S.text2 });
  tx(s, "Slide pots give any voltage from 0 to 3.3 V. They go to the analog pins A0, A1, A2.", { x: 5.45, y: 1.9, w: 3.8, h: 1.0, fontSize: 14 });
  const shades = ["FFF4DA", "FFE3A3", "F9C55E", "F5A524", "C98010"];
  shades.forEach((c, i) => s.addShape(pres.shapes.RECTANGLE, { x: 5.45 + i * 0.7, y: 3.0, w: 0.7, h: 0.55, fill: { color: c }, line: { type: "none" } }));
  tint(s, 0.5, 4.1, 9, 0.8, S.accent6);
  tx(s, "A slider halfway up is neither HIGH nor LOW. The 74HC151 would flicker between them.", { x: 0.75, y: 4.1, w: 8.5, h: 0.8, fontSize: 14, valign: "middle" });
}

// ---------- 7. Pull-down ----------
{
  const s = content("Every button needs a pull-down resistor");
  // vertical circuit: 3V3 - button - node(I0) - 10k - GND
  const cx = 1.6;
  const lbl = (t, y, fill, tc) => { box(s, { x: cx - 0.7, y, w: 1.4, h: 0.45, fill: { color: fill } }); tx(s, t, { x: cx - 0.7, y, w: 1.4, h: 0.45, fontSize: 14, bold: true, align: "center", valign: "middle", color: tc || S.text2 }); };
  lbl("3V3", 1.2, S.accent6);
  line(s, cx, 1.65, 0, 0.3);
  lbl("Button", 1.95, S.background2);
  line(s, cx, 2.4, 0, 0.35);
  s.addShape(pres.shapes.OVAL, { x: cx - 0.09, y: 2.66, w: 0.18, h: 0.18, fill: { color: S.text2 }, line: { type: "none" } });
  line(s, cx + 0.09, 2.75, 0.9, 0, S.accent1, 2.5, true);
  tx(s, "to mux input I0", { x: cx + 1.05, y: 2.6, w: 1.6, h: 0.3, fontSize: 12, color: S.text2 });
  line(s, cx, 2.84, 0, 0.3);
  lbl("10k", 3.14, S.background2);
  line(s, cx, 3.59, 0, 0.3);
  lbl("GND", 3.89, S.text2, S.background1);
  tx(s, [
    { text: "Not pressed: ", options: { bold: true } },
    { text: "the resistor pulls the input down to GND. It reads LOW.", options: { breakLine: true } },
    { text: "Pressed: ", options: { bold: true } },
    { text: "the button connects the input to 3V3. It reads HIGH.", options: { breakLine: true } },
    { text: "Without the resistor, an unpressed input floats and reads random values." },
  ], { x: 4.6, y: 1.25, w: 4.9, h: 2.4, fontSize: 16, paraSpaceAfter: 10 });
  tint(s, 4.6, 3.8, 4.9, 1.1, S.accent6);
  tx(s, "Why not the ESP32's built-in pull-ups? The buttons connect to the mux, not to the ESP32, so they can't reach.", { x: 4.8, y: 3.8, w: 4.5, h: 1.1, fontSize: 14, valign: "middle" });
}

// ---------- 8. Parts ----------
{
  const s = content("Parts");
  const items = [["XIAO ESP32-C6", 1], ["Multiplexer board (74HC151)", 1], ["Momentary pushbutton", 8], ["10k resistor", 8], ["Slide potentiometer", 3], ["NeoPixel strip, 8 pixels", 1], ["Passive piezo buzzer", 1], ["Breadboard", 1], ["Jumper wires", "1 set"]];
  const rows = [[HDR("Item"), HDR("Qty")]].concat(items.map(([a, b]) => [{ text: a, options: { align: "left" } }, { text: String(b) }]));
  s.addTable(rows, { x: 0.5, y: 1.15, w: 4.9, colW: [3.9, 1.0], rowH: 0.36, fontSize: 14, fontFace: "Calibri", color: S.text1, align: "center", valign: "middle", border: { type: "solid", pt: 0.5, color: "D6D4E3" } });
  s.addImage({ path: POT_PHOTO, x: 5.9, y: 1.15, w: 3.6, h: 2.7, altText: "Slide potentiometer, side view" });
  tx(s, "Slide potentiometer", { x: 5.9, y: 3.9, w: 3.6, h: 0.3, fontSize: 12, color: S.accent5 });
  tx(s, "Use a passive piezo. An active buzzer plays only one pitch.", { x: 5.9, y: 4.3, w: 3.6, h: 0.6, fontSize: 14 });
}

// ---------- 9. Mux board wiring ----------
{
  const s = content("Wire the multiplexer board");
  const pins = [["5V0", "3V3  (not 5V)"], ["S0", "D3"], ["S1", "D4"], ["S2", "D5"], ["GND", "GND"], ["ENA", "leave unconnected"], ["OUT", "D6"]];
  const rows = [[HDR("Board pin (J2)"), HDR("XIAO pin")]].concat(pins.map(([a, b], i) => [{ text: a, options: { bold: true } }, { text: b, options: i === 0 ? { bold: true, color: S.accent4 } : {} }]));
  s.addTable(rows, { x: 0.5, y: 1.2, w: 4.6, colW: [2.0, 2.6], rowH: 0.4, fontSize: 14, fontFace: "Calibri", color: S.text1, align: "left", valign: "middle", border: { type: "solid", pt: 0.5, color: "D6D4E3" } });
  box(s, { x: 5.5, y: 1.2, w: 4.0, h: 1.9, fill: { color: S.accent4 } });
  tx(s, [
    { text: "Use 3V3, not 5V", options: { bold: true, fontSize: 20, breakLine: true } },
    { text: "The pin says 5V0, but 5V on OUT can damage the ESP32-C6. The chip works fine at 3.3 V." },
  ], { x: 5.75, y: 1.3, w: 3.5, h: 1.7, fontSize: 14, color: S.background1, valign: "middle", paraSpaceAfter: 6 });
  tint(s, 5.5, 3.35, 4.0, 1.25);
  tx(s, "ENA (enable) is held LOW by a 10k resistor on the board, which keeps the chip turned on.", { x: 5.7, y: 3.35, w: 3.6, h: 1.25, fontSize: 14, valign: "middle" });
}

// ---------- 10. Other wiring ----------
{
  const s = content("Wire the buttons, sliders, strip and piezo");
  const cards = [
    ["Buttons (×8)", "One side to 3V3, other side to I0 to I7. A 10k resistor from each input to GND."],
    ["Slide pots (×3)", "End pins to 3V3 and GND. Wiper to A0 (octave), A1 (color), A2 (brightness)."],
    ["NeoPixel strip", "5V to XIAO 5V, GND to GND, DIN to D7."],
    ["Piezo", "+ to D8, − to GND."],
  ];
  cards.forEach(([h, b], i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 1.2 + Math.floor(i / 2) * 1.85;
    tint(s, x, y, 4.4, 1.65);
    tx(s, h, { x: x + 0.25, y: y + 0.15, w: 3.9, h: 0.4, fontSize: 18, bold: true, color: S.text2 });
    tx(s, b, { x: x + 0.25, y: y + 0.6, w: 3.9, h: 0.95, fontSize: 14 });
  });
  s.addNotes("Finding the wiper: with a multimeter on ohms, the wiper's resistance to each end changes as you slide. The two end pins always read about 50k to each other.");
}

// ---------- 11. Build and test ----------
{
  const s = content("Build and test in two steps");
  circleNum(s, 1, 0.5, 1.3);
  tx(s, "Test the board with MuxTest", { x: 1.2, y: 1.3, w: 3.6, h: 0.5, fontSize: 20, bold: true, color: S.text2, valign: "middle" });
  tx(s, [
    { text: "Upload MuxTest.", options: { breakLine: true } },
    { text: "Open Serial Monitor at 115200.", options: { breakLine: true } },
    { text: "Press each button. Its channel should read HIGH." },
  ], { x: 1.2, y: 1.95, w: 3.6, h: 1.6, fontSize: 14, paraSpaceAfter: 6 });
  circleNum(s, 2, 5.2, 1.3);
  tx(s, "Play with MuxPiano", { x: 5.9, y: 1.3, w: 3.6, h: 0.5, fontSize: 20, bold: true, color: S.text2, valign: "middle" });
  tx(s, [
    { text: "Install the Adafruit NeoPixel library.", options: { breakLine: true } },
    { text: "Upload MuxPiano.", options: { breakLine: true } },
    { text: "Press a key. Move the sliders." },
  ], { x: 5.9, y: 1.95, w: 3.6, h: 1.6, fontSize: 14, paraSpaceAfter: 6 });
  tint(s, 0.5, 3.75, 9, 1.1, S.accent6);
  tx(s, [
    { text: "Board setting: ", options: { bold: true } },
    { text: "choose XIAO_ESP32C6 in the Arduino IDE. The code uses pin names like D3 and A0, which only work with that board selected." },
  ], { x: 0.75, y: 3.75, w: 8.5, h: 1.1, fontSize: 14, valign: "middle" });
}

// ---------- 12. Key code ----------
{
  const s = content("The code that runs the mux");
  const code = [
    "void selectChannel(int ch) {",
    "  digitalWrite(S0_PIN, bitRead(ch, 0));",
    "  digitalWrite(S1_PIN, bitRead(ch, 1));",
    "  digitalWrite(S2_PIN, bitRead(ch, 2));",
    "  delayMicroseconds(5);",
    "}",
    "",
    "for (int ch = 0; ch < 8; ch++) {",
    "  selectChannel(ch);",
    "  keyDown[ch] = digitalRead(MUX_OUT) == HIGH;",
    "}",
  ].join("\n");
  box(s, { x: 0.5, y: 1.2, w: 5.4, h: 3.6, fill: { color: S.text1 } });
  tx(s, code, { x: 0.7, y: 1.2, w: 5.1, h: 3.6, fontFace: "Courier New", fontSize: 12, color: "FFE3A3", valign: "middle" });
  tx(s, [
    { text: "The channel number is stored in binary.", options: { breakLine: true } },
    { text: "bitRead(ch, 0) ", options: { bold: true, fontFace: "Courier New" } },
    { text: "reads bit 0 of ch. S0 gets bit 0, S1 gets bit 1, S2 gets bit 2.", options: { breakLine: true } },
    { text: "The for loop ", options: { bold: true } },
    { text: "is the scan: it picks each channel and reads OUT." },
  ], { x: 6.2, y: 1.25, w: 3.3, h: 3.5, fontSize: 14, paraSpaceAfter: 10 });
}

// ---------- 13. Troubleshooting ----------
{
  const s = content("If something doesn't work");
  const t = [
    ["All keys light up, then slowly fade", "The 10k pull-downs' ground rail isn't connected to XIAO GND"],
    ["A channel flickers when not pressed", "Missing or loose 10k pull-down on that input"],
    ["A button never reads HIGH", "Check the button goes to 3V3 and to the right input"],
    ["The wrong key responds", "S0, S1, S2 wires swapped"],
    ["No sound, or one pitch only", "Piezo on D8? Is it passive, not active?"],
    ["Strip stays dark", "DIN on D7? 5V and GND connected? Brightness slider up?"],
  ];
  const rows = [[HDR("Problem"), HDR("Check")]].concat(t.map(([a, b]) => [{ text: a, options: { bold: true } }, { text: b }]));
  s.addTable(rows, { x: 0.5, y: 1.2, w: 9, colW: [3.8, 5.2], rowH: 0.47, fontSize: 14, fontFace: "Calibri", color: S.text1, align: "left", valign: "middle", border: { type: "solid", pt: 0.5, color: "D6D4E3" } });
  tx(s, "Use MuxTest to see exactly which channels read HIGH.", { x: 0.5, y: 4.75, w: 9, h: 0.35, fontSize: 14, italic: true, color: S.text2 });
}

// ---------- 14. Challenges ----------
{
  const s = pres.addSlide({ masterName: "DARK" });
  s.addText("Challenges", { placeholder: "title" });
  s.addText("Change the code, then explain what you changed", { placeholder: "body" });
  const ch = [
    "Change the 8 notes to a different scale",
    "Hold two keys to play them back and forth fast (an arpeggio)",
    "Give each key its own color",
    "Use SLOW_SCAN to teach a friend how the mux works",
  ];
  ch.forEach((t, i) => {
    const x = 0.5 + (i % 2) * 4.6, y = 2.9 + Math.floor(i / 2) * 1.1;
    circleNum(s, i + 1, x, y + 0.1);
    tx(s, t, { x: x + 0.7, y, w: 3.7, h: 0.75, fontSize: 16, color: S.background1, valign: "middle" });
  });
}

(async () => {
  await pres.writeFile({ fileName: OUT });
  console.log("Wrote " + OUT);
})();
