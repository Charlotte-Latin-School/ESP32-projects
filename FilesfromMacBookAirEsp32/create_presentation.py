#!/usr/bin/env python3
"""
Generate a PowerPoint presentation:
"Getting Started with Arduino IDE 2 on XIAO ESP32-C6"
Matches the visual style of ESP32_Arduino_Setup_Guide.pptx
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# ── Color palette (matching original) ──
DARK_TEAL_BG = RGBColor(0x1E, 0x3A, 0x45)       # Dark teal slide background
LIGHT_BG = RGBColor(0xEC, 0xF0, 0xF1)            # Light gray slide background
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEAL_ACCENT = RGBColor(0x17, 0xA2, 0xB8)         # Teal accent / highlights
DARK_TEXT = RGBColor(0x2C, 0x3E, 0x50)            # Dark text on light bg
GRAY_TEXT = RGBColor(0x7F, 0x8C, 0x8D)            # Subtitle / secondary text
GREEN_ACCENT = RGBColor(0x27, 0xAE, 0x60)         # Green for "Key Idea" text
ORANGE_ACCENT = RGBColor(0xE6, 0x7E, 0x22)        # Orange for warnings
RED_ACCENT = RGBColor(0xE7, 0x4C, 0x3C)           # Red for errors/warnings
CODE_BG = RGBColor(0x1A, 0x2B, 0x34)              # Dark code block background
CARD_BG = RGBColor(0xF8, 0xF9, 0xFA)              # Card background
YELLOW_CALLOUT = RGBColor(0xFF, 0xF3, 0xCD)       # Yellow notice bg

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


def add_bg(slide, color):
    """Set solid background color for a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_textbox(slide, left, top, width, height, text, font_size=18,
                font_color=DARK_TEXT, bold=False, italic=False,
                alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    """Add a simple text box."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = bold
    p.font.italic = italic
    p.font.name = font_name
    p.alignment = alignment
    return txBox


def add_rich_textbox(slide, left, top, width, height):
    """Add a text box and return the text_frame for rich formatting."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    return tf


def add_card(slide, left, top, width, height, fill_color=CARD_BG):
    """Add a rounded rectangle card shape."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()  # No border
    shape.shadow.inherit = False
    return shape


def add_teal_bar(slide, left, top, width, height):
    """Add a teal accent bar."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = TEAL_ACCENT
    shape.line.fill.background()
    return shape


def add_code_block(slide, left, top, width, height, code_text):
    """Add a dark code block."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = CODE_BG
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.3)
    tf.margin_top = Inches(0.2)
    tf.margin_right = Inches(0.3)
    tf.margin_bottom = Inches(0.2)
    for i, line in enumerate(code_text.split('\n')):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = line
        p.font.size = Pt(14)
        p.font.color.rgb = WHITE
        p.font.name = "Consolas"
        p.space_before = Pt(2)
        p.space_after = Pt(2)
    return shape


def add_numbered_circle(slide, left, top, number, size=Inches(0.5),
                        color=TEAL_ACCENT):
    """Add a numbered circle (step indicator)."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.OVAL, left, top, size, size
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = False
    p = tf.paragraphs[0]
    p.text = str(number)
    p.font.size = Pt(20)
    p.font.color.rgb = WHITE
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return shape


def add_top_accent_bar(slide):
    """Add the thin teal bar at the very top of the slide."""
    add_teal_bar(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.06))


def add_bottom_accent_bar(slide):
    """Add the thin teal bar at the very bottom."""
    add_teal_bar(slide, Inches(0), Inches(7.44), SLIDE_W, Inches(0.06))


def add_key_idea_bar(slide, top, text, prefix="Key Idea:"):
    """Add a Key Idea callout with teal left bar."""
    # Left accent bar
    add_teal_bar(slide, Inches(0.8), top, Inches(0.06), Inches(0.6))
    # Text
    tf = add_rich_textbox(slide, Inches(1.0), top, Inches(11), Inches(0.6))
    p = tf.paragraphs[0]
    run1 = p.add_run()
    run1.text = prefix + " "
    run1.font.size = Pt(16)
    run1.font.color.rgb = TEAL_ACCENT
    run1.font.bold = True
    run1.font.name = "Calibri"
    run2 = p.add_run()
    run2.text = text
    run2.font.size = Pt(16)
    run2.font.color.rgb = DARK_TEXT
    run2.font.name = "Calibri"


def add_notice_bar(slide, top, text, prefix="Notice:"):
    """Add a yellow notice callout."""
    # Yellow background
    card = add_card(slide, Inches(0.8), top, Inches(11.5), Inches(0.7),
                    fill_color=YELLOW_CALLOUT)
    # Orange left bar
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), top, Inches(0.08), Inches(0.7)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = ORANGE_ACCENT
    shape.line.fill.background()
    # Text
    tf = add_rich_textbox(slide, Inches(1.1), top + Inches(0.05),
                          Inches(11), Inches(0.6))
    p = tf.paragraphs[0]
    run1 = p.add_run()
    run1.text = prefix + " "
    run1.font.size = Pt(15)
    run1.font.color.rgb = ORANGE_ACCENT
    run1.font.bold = True
    run1.font.name = "Calibri"
    run2 = p.add_run()
    run2.text = text
    run2.font.size = Pt(15)
    run2.font.color.rgb = DARK_TEXT
    run2.font.name = "Calibri"


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 1: Title Slide                                       ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank
add_bg(slide, DARK_TEAL_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

# Title
add_textbox(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(2.5),
            "Getting Started with\nArduino IDE 2 on ESP32",
            font_size=60, font_color=WHITE, bold=True,
            alignment=PP_ALIGN.CENTER)

# Subtitle "Beginners"
add_textbox(slide, Inches(0.5), Inches(3.8), Inches(12.3), Inches(0.8),
            "Beginners",
            font_size=48, font_color=TEAL_ACCENT, bold=True, italic=True,
            alignment=PP_ALIGN.CENTER)

# Description
add_textbox(slide, Inches(0.5), Inches(4.8), Inches(12.3), Inches(0.6),
            "A Step-by-Step Setup Guide for XIAO ESP32-C6\nusing the Arduino IDE 2",
            font_size=22, font_color=TEAL_ACCENT,
            alignment=PP_ALIGN.CENTER)

# School
add_textbox(slide, Inches(0.5), Inches(5.8), Inches(12.3), Inches(0.5),
            "Charlotte Latin School",
            font_size=20, font_color=GRAY_TEXT,
            alignment=PP_ALIGN.CENTER)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 2: Overview & Goals                                  ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Overview & Goals",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.1), Inches(11), Inches(0.5),
            "What You Will Do",
            font_size=24, font_color=DARK_TEXT, bold=True)

# 4 cards in a 2x2 grid
cards = [
    ("Download Arduino IDE 2", "Get the free all-in-one tool that\nedits, compiles, and uploads your code"),
    ("Install ESP32 Board Package", "Add support for the XIAO ESP32-C6\nboard to the Arduino IDE"),
    ("Connect & Upload Your First Sketch", "Plug in your board and make\nthe built-in LED blink"),
    ("Use Serial Monitor & Plotter", "Debug your code and visualize\nsensor data in real time"),
]

x_positions = [Inches(0.8), Inches(6.8)]
y_positions = [Inches(1.8), Inches(4.0)]

for idx, (title, desc) in enumerate(cards):
    col = idx % 2
    row = idx // 2
    x = x_positions[col]
    y = y_positions[row]
    w = Inches(5.5)
    h = Inches(1.8)

    add_card(slide, x, y, w, h)
    add_teal_bar(slide, x, y, Inches(0.06), h)

    add_textbox(slide, x + Inches(0.3), y + Inches(0.2), w - Inches(0.5),
                Inches(0.5), title,
                font_size=22, font_color=DARK_TEAL_BG, bold=True)
    add_textbox(slide, x + Inches(0.3), y + Inches(0.7), w - Inches(0.5),
                Inches(0.9), desc,
                font_size=16, font_color=GRAY_TEXT)

add_key_idea_bar(slide, Inches(6.3),
                 "The Arduino IDE writes your code, compiles it, and uploads it to the ESP32 board -- all in one app.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 3: ESP32 Hardware                                    ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "XIAO ESP32-C6 Hardware",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

# Main card
add_card(slide, Inches(0.8), Inches(1.4), Inches(11.5), Inches(4.5))
add_teal_bar(slide, Inches(0.8), Inches(1.4), Inches(0.06), Inches(4.5))

add_textbox(slide, Inches(1.2), Inches(1.5), Inches(5), Inches(0.5),
            "XIAO ESP32-C6", font_size=28, font_color=DARK_TEAL_BG, bold=True)
add_textbox(slide, Inches(1.2), Inches(2.0), Inches(5), Inches(0.4),
            "Our primary board", font_size=18, font_color=TEAL_ACCENT, bold=True)

specs_left = [
    "RISC-V dual-core processor",
    "WiFi 6 + Bluetooth 5.3",
    "Thread / Zigbee / Matter support",
    "Built-in orange LED (GPIO 15)",
    "USB-C connector",
    "No drivers needed (Mac or Windows)",
    "Ultra-compact form factor",
]

for i, spec in enumerate(specs_left):
    color = DARK_TEXT
    add_textbox(slide, Inches(1.2), Inches(2.5) + Inches(i * 0.38),
                Inches(5), Inches(0.35), spec,
                font_size=16, font_color=color)

# Right side - what you need
add_textbox(slide, Inches(7.0), Inches(1.5), Inches(5), Inches(0.5),
            "What You Need", font_size=28, font_color=DARK_TEAL_BG, bold=True)
add_textbox(slide, Inches(7.0), Inches(2.0), Inches(5), Inches(0.4),
            "Gather these before starting", font_size=18, font_color=TEAL_ACCENT, bold=True)

needs = [
    "1 x XIAO ESP32-C6 board",
    "1 x USB-C data cable (not charge-only!)",
    "A computer (Mac or Windows)",
    "Internet connection for downloads",
    "Arduino IDE 2 (we'll install it together)",
]

for i, need in enumerate(needs):
    color = RED_ACCENT if "not charge-only" in need else DARK_TEXT
    add_textbox(slide, Inches(7.0), Inches(2.5) + Inches(i * 0.38),
                Inches(5), Inches(0.35), need,
                font_size=16, font_color=color)

add_key_idea_bar(slide, Inches(6.2),
                 "The XIAO ESP32-C6 has a built-in LED on GPIO 15 for easy testing. Use a data-capable USB-C cable.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 4: Download & Install Arduino IDE 2                  ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Download & Install Arduino IDE 2",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "The Arduino IDE is a free, all-in-one tool that edits, compiles, and uploads your code.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Windows card
win_card = add_card(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(4.5))
# Windows header bar
shape = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.6), Inches(5.5), Inches(0.6)
)
shape.fill.solid()
shape.fill.fore_color.rgb = TEAL_ACCENT
shape.line.fill.background()
add_textbox(slide, Inches(1.0), Inches(1.65), Inches(5), Inches(0.5),
            "Windows", font_size=24, font_color=WHITE, bold=True)

win_steps = [
    "1.  Go to arduino.cc/en/software",
    "2.  Click the Windows installer (.exe)",
    "3.  Run the installer",
    "4.  Allow USB driver installation when prompted",
    "5.  Launch Arduino IDE 2 from Start Menu",
]
for i, step in enumerate(win_steps):
    add_textbox(slide, Inches(1.1), Inches(2.4) + Inches(i * 0.45),
                Inches(5), Inches(0.4), step,
                font_size=16, font_color=DARK_TEXT)

# macOS card
mac_card = add_card(slide, Inches(7.0), Inches(1.6), Inches(5.5), Inches(4.5))
shape = slide.shapes.add_shape(
    MSO_SHAPE.RECTANGLE, Inches(7.0), Inches(1.6), Inches(5.5), Inches(0.6)
)
shape.fill.solid()
shape.fill.fore_color.rgb = TEAL_ACCENT
shape.line.fill.background()
add_textbox(slide, Inches(7.2), Inches(1.65), Inches(5), Inches(0.5),
            "macOS", font_size=24, font_color=WHITE, bold=True)

mac_steps = [
    "1.  Go to arduino.cc/en/software",
    "2.  Click the macOS download (.dmg)",
    "3.  Open the .dmg file",
    "4.  Drag Arduino IDE to Applications",
    '5.  On first launch, click "Open Anyway"\n     if macOS shows a security warning',
]
for i, step in enumerate(mac_steps):
    add_textbox(slide, Inches(7.3), Inches(2.4) + Inches(i * 0.45),
                Inches(5), Inches(0.4), step,
                font_size=16, font_color=DARK_TEXT)

add_key_idea_bar(slide, Inches(6.5),
                 "Always download from the official site: arduino.cc/en/software. No Terminal or command line needed!")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 5: Install the ESP32 Board Package                   ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Install the ESP32 Board Package",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "The Arduino IDE needs to know about ESP32 boards. This is done through the Board Manager.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Step 1
add_numbered_circle(slide, Inches(0.8), Inches(1.6), "1")
add_textbox(slide, Inches(1.5), Inches(1.55), Inches(10), Inches(0.5),
            "Add the ESP32 Board URL",
            font_size=22, font_color=DARK_TEXT, bold=True)

tf = add_rich_textbox(slide, Inches(1.5), Inches(2.1), Inches(10), Inches(0.4))
p = tf.paragraphs[0]
run = p.add_run()
run.text = "Go to File > Preferences. In the \"Additional boards manager URLs\" field, paste this URL:"
run.font.size = Pt(16)
run.font.color.rgb = GRAY_TEXT
run.font.name = "Calibri"

add_code_block(slide, Inches(1.5), Inches(2.6), Inches(10.5), Inches(0.6),
               "https://raw.githubusercontent.com/espressif/arduino-esp32/gh-pages/package_esp32_index.json")

# Step 2
add_numbered_circle(slide, Inches(0.8), Inches(3.5), "2")
add_textbox(slide, Inches(1.5), Inches(3.45), Inches(10), Inches(0.5),
            "Open the Board Manager",
            font_size=22, font_color=DARK_TEXT, bold=True)

add_textbox(slide, Inches(1.5), Inches(4.0), Inches(10), Inches(0.4),
            "Click the Board Manager icon in the left sidebar (looks like a circuit board chip).",
            font_size=16, font_color=GRAY_TEXT)

# Step 3
add_numbered_circle(slide, Inches(0.8), Inches(4.6), "3")
add_textbox(slide, Inches(1.5), Inches(4.55), Inches(10), Inches(0.5),
            "Search for \"esp32\" and Install",
            font_size=22, font_color=DARK_TEXT, bold=True)

add_textbox(slide, Inches(1.5), Inches(5.1), Inches(10), Inches(0.8),
            'Search for "esp32" and find "esp32 by Espressif Systems." Click Install.\nThis downloads 200+ MB -- be patient and don\'t interrupt it!',
            font_size=16, font_color=GRAY_TEXT)

add_notice_bar(slide, Inches(6.2),
               "The ESP32 package is large (200+ MB). Ensure a stable internet connection and be patient during download.",
               prefix="Tip:")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 6: Selecting Your Board & Port                       ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Selecting Your Board & Port",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Before uploading code, the IDE must know which board you have and which USB port it is on.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Step 1
add_numbered_circle(slide, Inches(0.8), Inches(1.6), "1")
add_textbox(slide, Inches(1.5), Inches(1.55), Inches(10), Inches(0.5),
            "Plug In Your XIAO ESP32-C6",
            font_size=22, font_color=DARK_TEXT, bold=True)
add_textbox(slide, Inches(1.5), Inches(2.1), Inches(10), Inches(0.5),
            "Connect the board to your computer with a USB-C data cable. The board's power LED should light up.",
            font_size=16, font_color=GRAY_TEXT)

# Step 2
add_numbered_circle(slide, Inches(0.8), Inches(2.7), "2")
add_textbox(slide, Inches(1.5), Inches(2.65), Inches(10), Inches(0.5),
            "Use the Board/Port Dropdown",
            font_size=22, font_color=DARK_TEXT, bold=True)
add_textbox(slide, Inches(1.5), Inches(3.2), Inches(10), Inches(0.8),
            'Click the dropdown at the top of the IDE. It may say "Select Board and Port."\nThe IDE can auto-detect your board. If it shows "XIAO_ESP32C6" on a port, click it!',
            font_size=16, font_color=GRAY_TEXT)

# Step 3
add_numbered_circle(slide, Inches(0.8), Inches(4.1), "3")
add_textbox(slide, Inches(1.5), Inches(4.05), Inches(10), Inches(0.5),
            "Manual Selection (if auto-detect fails)",
            font_size=22, font_color=DARK_TEXT, bold=True)
add_textbox(slide, Inches(1.5), Inches(4.6), Inches(10), Inches(0.8),
            'Click "Select other board and port..." and search for "XIAO_ESP32C6".\nSelect it, then pick your port from the list on the right.',
            font_size=16, font_color=GRAY_TEXT)

# Port reference table
add_card(slide, Inches(0.8), Inches(5.4), Inches(11.5), Inches(0.8))
tf = add_rich_textbox(slide, Inches(1.1), Inches(5.45), Inches(11), Inches(0.7))
p = tf.paragraphs[0]
r = p.add_run()
r.text = "Port names:   "
r.font.size = Pt(15)
r.font.bold = True
r.font.color.rgb = DARK_TEXT
r.font.name = "Calibri"
r = p.add_run()
r.text = "Windows: COM3, COM4, etc.     macOS: /dev/cu.usbmodem14101     "
r.font.size = Pt(15)
r.font.color.rgb = GRAY_TEXT
r.font.name = "Calibri"

add_key_idea_bar(slide, Inches(6.5),
                 'If no port appears, try a different USB cable. "Charge-only" cables are the #1 beginner mistake!')


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 7: The Blink Code                                    ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Your First Sketch: Blink",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            'A "sketch" is the Arduino word for a program. Every sketch has setup() and loop().',
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Left side - code block
add_textbox(slide, Inches(0.8), Inches(1.5), Inches(6), Inches(0.5),
            "XIAO ESP32-C6 (Built-in LED)", font_size=20,
            font_color=TEAL_ACCENT, bold=True)

blink_code = """const int ledPin = 15;  // Built-in LED

void setup() {
  pinMode(ledPin, OUTPUT);
  Serial.begin(115200);
  Serial.println("ESP32-C6 Blink!");
}

void loop() {
  digitalWrite(ledPin, LOW);   // ON
  delay(300);
  digitalWrite(ledPin, HIGH);  // OFF
  delay(300);
}"""

add_code_block(slide, Inches(0.8), Inches(2.0), Inches(6.5), Inches(4.0),
               blink_code)

# Right side - explanation
add_textbox(slide, Inches(7.8), Inches(1.5), Inches(5), Inches(0.5),
            "How to Upload", font_size=22, font_color=DARK_TEAL_BG, bold=True)

steps_right = [
    ("1", "Open Arduino IDE 2"),
    ("2", "Paste the blink code into the editor"),
    ("3", "Select your board and port\n(top dropdown)"),
    ("4", 'Click the Upload button (arrow)\nor press Ctrl+U / Cmd+U'),
    ("5", "Watch the orange LED blink!"),
]

for i, (num, text) in enumerate(steps_right):
    y = Inches(2.1) + Inches(i * 0.75)
    add_numbered_circle(slide, Inches(7.8), y, num, size=Inches(0.4))
    add_textbox(slide, Inches(8.4), y - Inches(0.05), Inches(4.5),
                Inches(0.7), text, font_size=15, font_color=DARK_TEXT)

add_notice_bar(slide, Inches(6.3),
               "The ESP32-C6 LED is active-low. LOW = ON and HIGH = OFF -- the opposite of most boards!",
               prefix="Notice:")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 8: Understanding the Code                            ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Understanding the Code",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Every Arduino sketch has two main parts. Here is what each line does.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Cards for each concept
concepts = [
    ("const int ledPin = 15;",
     "Creates a variable to store the LED pin number. GPIO 15 is the built-in LED on the C6."),
    ("void setup() { }",
     "Runs ONCE when the board powers on. Use it to initialize pins and serial communication."),
    ("pinMode(ledPin, OUTPUT);",
     "Tells the board that pin 15 will be used as an output (to control the LED)."),
    ("Serial.begin(115200);",
     "Starts serial communication at 115200 baud so you can send messages to the Serial Monitor."),
    ("void loop() { }",
     "Runs FOREVER after setup() finishes. This is where your main program logic lives."),
    ("digitalWrite(ledPin, LOW);",
     "Sets pin 15 to LOW voltage. On the C6, LOW = LED ON (active-low wiring)."),
    ("delay(300);",
     "Pauses the program for 300 milliseconds (0.3 seconds). Change this number to change blink speed."),
]

for i, (code, desc) in enumerate(concepts):
    y = Inches(1.6) + Inches(i * 0.75)
    # Code portion
    add_card(slide, Inches(0.8), y, Inches(4.5), Inches(0.55), fill_color=CODE_BG)
    add_textbox(slide, Inches(1.0), y + Inches(0.05), Inches(4.2), Inches(0.45),
                code, font_size=13, font_color=WHITE, font_name="Consolas")
    # Description
    add_textbox(slide, Inches(5.6), y + Inches(0.05), Inches(7), Inches(0.5),
                desc, font_size=14, font_color=DARK_TEXT)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 9: Double Blink - Patterns with Loops                ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Double Blink: Patterns with Loops",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Introduces for loops and timing patterns -- 2 quick blinks + 3 slow blinks.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

add_textbox(slide, Inches(0.8), Inches(1.5), Inches(6.5), Inches(0.4),
            "doubleblink.ino (Pattern Blink)", font_size=20,
            font_color=TEAL_ACCENT, bold=True)

doubleblink_code = """const int ledPin = 15; // active LOW

void setup() {
  pinMode(ledPin, OUTPUT);
  digitalWrite(ledPin, HIGH); // OFF
}

void loop() {
  for (int i = 0; i < 2; i++) { // 2 quick
    digitalWrite(ledPin, LOW);   // ON
    delay(100);
    digitalWrite(ledPin, HIGH);  // OFF
    delay(100);
  }
  delay(400);
  for (int i = 0; i < 3; i++) { // 3 slow
    digitalWrite(ledPin, LOW);  delay(300);
    digitalWrite(ledPin, HIGH); delay(300);
  }
  delay(800);
}"""

add_code_block(slide, Inches(0.8), Inches(1.9), Inches(6.5), Inches(4.5),
               doubleblink_code)

# Right side explanation
add_textbox(slide, Inches(7.8), Inches(1.9), Inches(5), Inches(0.5),
            "New Concepts", font_size=22, font_color=DARK_TEAL_BG, bold=True)

new_concepts = [
    ("for loop", 'Repeats a block of code a set number\nof times. "i < 2" means repeat twice.'),
    ("Timing patterns", "Different delay() values create\nvisually distinct fast and slow blinks."),
    ("Code blocks { }", "Everything inside the curly braces\nis what gets repeated by the loop."),
]

for i, (title, desc) in enumerate(new_concepts):
    y = Inches(2.6) + Inches(i * 1.2)
    add_card(slide, Inches(7.8), y, Inches(4.8), Inches(1.0))
    add_teal_bar(slide, Inches(7.8), y, Inches(0.06), Inches(1.0))
    add_textbox(slide, Inches(8.1), y + Inches(0.05), Inches(4.4), Inches(0.35),
                title, font_size=17, font_color=TEAL_ACCENT, bold=True)
    add_textbox(slide, Inches(8.1), y + Inches(0.4), Inches(4.4), Inches(0.55),
                desc, font_size=14, font_color=GRAY_TEXT)

add_notice_bar(slide, Inches(6.7),
               "for loops create repeating patterns. 2 quick blinks + 3 slow blinks with pauses between groups.",
               prefix="New concepts:")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 10: Fade Blink - PWM & Analog Output                 ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Fade Blink: PWM & Analog Output",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Introduces analogWrite() for smooth LED fading -- a breathing effect.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

add_textbox(slide, Inches(0.8), Inches(1.5), Inches(6.5), Inches(0.4),
            "fadeblink.ino (Breathing Effect)", font_size=20,
            font_color=TEAL_ACCENT, bold=True)

fade_code = """const int ledPin = 15; // active LOW

void setup() {
  pinMode(ledPin, OUTPUT);
  Serial.begin(115200);
  Serial.println("ESP32-C6 Fade!");
}

void loop() {
  // Fade ON (255=off, 0=bright)
  for (int b = 255; b >= 0; b -= 5) {
    analogWrite(ledPin, b);
    delay(15);
  }
  // Fade OFF
  for (int b = 0; b <= 255; b += 5) {
    analogWrite(ledPin, b);
    delay(15);
  }
  delay(200);
}"""

add_code_block(slide, Inches(0.8), Inches(1.9), Inches(6.5), Inches(4.5),
               fade_code)

# Right side explanation
add_textbox(slide, Inches(7.8), Inches(1.9), Inches(5), Inches(0.5),
            "Key Concept: PWM", font_size=22, font_color=DARK_TEAL_BG, bold=True)

pwm_items = [
    ("analogWrite(pin, value)", "Sends a PWM signal (0-255)\ninstead of just ON or OFF."),
    ("PWM = Pulse Width Modulation", "Rapidly switches the pin on/off\nto simulate partial voltage."),
    ("Active-low LED", "255 = OFF, 0 = full brightness\nbecause the C6 LED is active-low."),
]

for i, (title, desc) in enumerate(pwm_items):
    y = Inches(2.6) + Inches(i * 1.2)
    add_card(slide, Inches(7.8), y, Inches(4.8), Inches(1.0))
    add_teal_bar(slide, Inches(7.8), y, Inches(0.06), Inches(1.0))
    add_textbox(slide, Inches(8.1), y + Inches(0.05), Inches(4.4), Inches(0.35),
                title, font_size=17, font_color=TEAL_ACCENT, bold=True)
    add_textbox(slide, Inches(8.1), y + Inches(0.4), Inches(4.4), Inches(0.55),
                desc, font_size=14, font_color=GRAY_TEXT)

add_notice_bar(slide, Inches(6.7),
               "analogWrite() uses PWM for smooth dimming. 255 = OFF and 0 = full brightness because the LED is active-low.",
               prefix="Key concept:")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 11: Using the Serial Monitor                         ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Using the Serial Monitor",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "The Serial Monitor lets you send messages between your board and your computer -- like a chat window for debugging.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Left side - code
add_textbox(slide, Inches(0.8), Inches(1.5), Inches(6.5), Inches(0.4),
            "serial_demo.ino", font_size=20,
            font_color=TEAL_ACCENT, bold=True)

serial_code = """void setup() {
  Serial.begin(115200);
  Serial.println("Type something!");
}

void loop() {
  if (Serial.available() > 0) {
    String input = Serial.readStringUntil('\\n');
    Serial.print("You typed: ");
    Serial.println(input);
  }
}"""

add_code_block(slide, Inches(0.8), Inches(1.9), Inches(6.5), Inches(3.2),
               serial_code)

# Right side - how to use
add_textbox(slide, Inches(7.8), Inches(1.5), Inches(5), Inches(0.5),
            "How to Open It", font_size=22, font_color=DARK_TEAL_BG, bold=True)

serial_steps = [
    ("1", "Upload the sketch to your board"),
    ("2", "Click the magnifying glass icon\n(top-right) or press Ctrl+Shift+M"),
    ("3", "Set baud rate to 115200\n(must match Serial.begin!)"),
    ("4", "Type a message and press Send"),
    ("5", 'See your board echo it back with\n"You typed: ..."'),
]

for i, (num, text) in enumerate(serial_steps):
    y = Inches(2.1) + Inches(i * 0.75)
    add_numbered_circle(slide, Inches(7.8), y, num, size=Inches(0.4))
    add_textbox(slide, Inches(8.4), y - Inches(0.05), Inches(4.5),
                Inches(0.7), text, font_size=14, font_color=DARK_TEXT)

add_key_idea_bar(slide, Inches(5.5),
                 "The Serial Monitor is your #1 debugging tool. Use Serial.println() to see what your code is doing.")

add_notice_bar(slide, Inches(6.3),
               "Baud rate mismatch = garbled text! Always make sure Serial Monitor matches Serial.begin().",
               prefix="Common mistake:")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 12: Serial Monitor Tips & Tricks                     ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Serial Monitor Tips & Tricks",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

# Print functions card
add_card(slide, Inches(0.8), Inches(1.3), Inches(5.5), Inches(3.0))
add_teal_bar(slide, Inches(0.8), Inches(1.3), Inches(0.06), Inches(3.0))
add_textbox(slide, Inches(1.1), Inches(1.4), Inches(5), Inches(0.4),
            "Print Functions", font_size=20, font_color=DARK_TEAL_BG, bold=True)

prints = [
    ('Serial.print("Hi")', "Prints without newline"),
    ('Serial.println("Hi")', "Prints with newline"),
    ("Serial.print(42)", "Prints a number"),
    ("Serial.println(3.14, 2)", "Prints float, 2 decimals"),
]
for i, (code, desc) in enumerate(prints):
    y = Inches(1.9) + Inches(i * 0.5)
    add_textbox(slide, Inches(1.2), y, Inches(2.8), Inches(0.35),
                code, font_size=13, font_color=TEAL_ACCENT, font_name="Consolas")
    add_textbox(slide, Inches(3.8), y, Inches(2.3), Inches(0.35),
                desc, font_size=13, font_color=GRAY_TEXT)

# Line endings card
add_card(slide, Inches(7.0), Inches(1.3), Inches(5.5), Inches(3.0))
add_teal_bar(slide, Inches(7.0), Inches(1.3), Inches(0.06), Inches(3.0))
add_textbox(slide, Inches(7.3), Inches(1.4), Inches(5), Inches(0.4),
            "Line Ending Options", font_size=20, font_color=DARK_TEAL_BG, bold=True)

endings = [
    ("No Line Ending", "Sends only your text"),
    ("Newline (NL)", "Adds \\n -- most common"),
    ("Carriage Return", "Adds \\r -- legacy use"),
    ("Both NL & CR", "Adds \\r\\n -- safe default"),
]
for i, (opt, desc) in enumerate(endings):
    y = Inches(1.9) + Inches(i * 0.5)
    add_textbox(slide, Inches(7.3), y, Inches(2.5), Inches(0.35),
                opt, font_size=14, font_color=DARK_TEXT, bold=True)
    add_textbox(slide, Inches(9.8), y, Inches(2.5), Inches(0.35),
                desc, font_size=13, font_color=GRAY_TEXT)

# Sensor reading example
add_textbox(slide, Inches(0.8), Inches(4.6), Inches(11), Inches(0.4),
            "Bonus: Print Sensor Readings", font_size=20, font_color=DARK_TEAL_BG, bold=True)

sensor_code = """void loop() {
  int sensorVal = analogRead(A0);
  Serial.print("Sensor: ");
  Serial.println(sensorVal);   // Prints: "Sensor: 512"
  delay(100);
}"""

add_code_block(slide, Inches(0.8), Inches(5.0), Inches(11.5), Inches(1.5),
               sensor_code)

add_key_idea_bar(slide, Inches(6.8),
                 "Close the Serial Monitor before uploading a new sketch. It holds the port and will block the upload.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 13: Using the Serial Plotter                         ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Using the Serial Plotter",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "The Serial Plotter turns your numbers into a real-time graph. Open it via Tools > Serial Plotter.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Single variable
add_textbox(slide, Inches(0.8), Inches(1.5), Inches(5.5), Inches(0.4),
            "Single Variable", font_size=20, font_color=TEAL_ACCENT, bold=True)

single_code = """void loop() {
  int val = analogRead(A0);
  Serial.println(val);
  delay(50);
}"""
add_code_block(slide, Inches(0.8), Inches(1.9), Inches(5.5), Inches(1.5),
               single_code)

# Multiple variables
add_textbox(slide, Inches(7.0), Inches(1.5), Inches(5.5), Inches(0.4),
            "Multiple Variables (with Labels)", font_size=20,
            font_color=TEAL_ACCENT, bold=True)

multi_code = """void loop() {
  Serial.print("Temp:");
  Serial.print(tempVal);
  Serial.print(" Humidity:");
  Serial.println(humVal);
  delay(50);
}"""
add_code_block(slide, Inches(7.0), Inches(1.9), Inches(5.5), Inches(1.5),
               multi_code)

# Rules
add_textbox(slide, Inches(0.8), Inches(3.8), Inches(11), Inches(0.5),
            "Rules for Clean Plotting", font_size=22, font_color=DARK_TEAL_BG, bold=True)

rules = [
    ("Same number of values on every line", "Inconsistent counts corrupt the graph."),
    ("Only send numeric values", "Text messages like \"Ready!\" will break the plotter."),
    ("Add a delay (10-100 ms)", "Controls update speed and prevents flooding."),
    ("Use Label:value format for named series", "Creates a legend with colored traces."),
]

for i, (rule, why) in enumerate(rules):
    y = Inches(4.3) + Inches(i * 0.5)
    add_textbox(slide, Inches(1.0), y, Inches(5), Inches(0.4),
                rule, font_size=15, font_color=DARK_TEXT, bold=True)
    add_textbox(slide, Inches(6.5), y, Inches(6), Inches(0.4),
                why, font_size=14, font_color=GRAY_TEXT)

add_key_idea_bar(slide, Inches(6.5),
                 "Serial Monitor and Serial Plotter cannot run at the same time. Close one before opening the other.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 14: Installing Libraries                              ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Installing Libraries",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Libraries are pre-written code that adds new features -- sensor drivers, displays, WiFi tools, and more.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Step 1
add_numbered_circle(slide, Inches(0.8), Inches(1.7), "1")
add_textbox(slide, Inches(1.5), Inches(1.65), Inches(10), Inches(0.5),
            "Open the Library Manager",
            font_size=22, font_color=DARK_TEXT, bold=True)
add_textbox(slide, Inches(1.5), Inches(2.2), Inches(10), Inches(0.4),
            "Click the books icon in the left sidebar, or press Ctrl+Shift+I (Cmd+Shift+I on Mac).",
            font_size=16, font_color=GRAY_TEXT)

# Step 2
add_numbered_circle(slide, Inches(0.8), Inches(2.8), "2")
add_textbox(slide, Inches(1.5), Inches(2.75), Inches(10), Inches(0.5),
            "Search and Install",
            font_size=22, font_color=DARK_TEXT, bold=True)
add_textbox(slide, Inches(1.5), Inches(3.3), Inches(10), Inches(0.4),
            'Type the library name in the search bar (e.g., "Adafruit NeoPixel"). Click Install.',
            font_size=16, font_color=GRAY_TEXT)

# Step 3
add_numbered_circle(slide, Inches(0.8), Inches(3.9), "3")
add_textbox(slide, Inches(1.5), Inches(3.85), Inches(10), Inches(0.5),
            'When asked about dependencies, choose "Install All"',
            font_size=22, font_color=DARK_TEXT, bold=True)
add_textbox(slide, Inches(1.5), Inches(4.4), Inches(10), Inches(0.4),
            "Some libraries need other libraries to work. Always install all dependencies.",
            font_size=16, font_color=GRAY_TEXT)

# Step 4
add_numbered_circle(slide, Inches(0.8), Inches(5.0), "4")
add_textbox(slide, Inches(1.5), Inches(4.95), Inches(10), Inches(0.5),
            "Use it in your sketch",
            font_size=22, font_color=DARK_TEXT, bold=True)

add_code_block(slide, Inches(1.5), Inches(5.5), Inches(5), Inches(0.5),
               '#include <Adafruit_NeoPixel.h>')

add_key_idea_bar(slide, Inches(6.5),
                 "After installing, check File > Examples for sample code that shows you how to use the library.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 15: Troubleshooting Common Errors                     ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Troubleshooting Common Errors",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

errors = [
    ('"No device found on port"',
     "Board not plugged in, wrong USB cable (power-only), or board needs manual boot mode.",
     "Try a different USB-C cable. Hold BOOT, press RESET, release BOOT, then upload immediately."),
    ('"LED not blinking" (C6)',
     "The C6 LED is active-low. If you used HIGH for ON, it's backwards.",
     "Use digitalWrite(ledPin, LOW) to turn ON, and HIGH to turn OFF."),
    ('"Compilation error"',
     "ESP32 board package not installed, or wrong board selected in the IDE.",
     "Install the esp32 package via Board Manager. Check that XIAO_ESP32C6 is selected."),
    ('"Garbled text in Serial Monitor"',
     "Baud rate mismatch between your code and the Serial Monitor.",
     "Make sure Serial.begin(115200) matches the dropdown set to 115200."),
    ('"Port in use" or upload fails',
     "Serial Monitor is holding the port open.",
     "Close the Serial Monitor before uploading. The IDE should handle this, but close it manually if needed."),
]

for i, (error, cause, fix) in enumerate(errors):
    y = Inches(1.2) + Inches(i * 1.15)
    # Error name in code-style box
    add_card(slide, Inches(0.8), y, Inches(5.5), Inches(0.4), fill_color=CODE_BG)
    add_textbox(slide, Inches(1.0), y + Inches(0.02), Inches(5.2), Inches(0.35),
                error, font_size=14, font_color=WHITE, font_name="Consolas")
    # Red "Cause" label
    tf = add_rich_textbox(slide, Inches(0.8), y + Inches(0.45), Inches(5.5), Inches(0.4))
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = "Cause: "
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = RED_ACCENT
    r.font.name = "Calibri"
    r = p.add_run()
    r.text = cause
    r.font.size = Pt(13)
    r.font.color.rgb = DARK_TEXT
    r.font.name = "Calibri"
    # Green "Fix" label
    tf = add_rich_textbox(slide, Inches(6.8), y + Inches(0.45), Inches(5.8), Inches(0.4))
    p = tf.paragraphs[0]
    r = p.add_run()
    r.text = "Fix: "
    r.font.size = Pt(13)
    r.font.bold = True
    r.font.color.rgb = GREEN_ACCENT
    r.font.name = "Calibri"
    r = p.add_run()
    r.text = fix
    r.font.size = Pt(13)
    r.font.color.rgb = DARK_TEXT
    r.font.name = "Calibri"


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 16: Quick Reference Card                              ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Quick Reference Card",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Keep this handy while you work. All the shortcuts and key actions in one place.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Reference table
ref_items = [
    ("Verify / Compile", "Checkmark button", "Ctrl+R  /  Cmd+R"),
    ("Upload to Board", "Arrow button", "Ctrl+U  /  Cmd+U"),
    ("Serial Monitor", "Magnifying glass icon", "Ctrl+Shift+M  /  Cmd+Shift+M"),
    ("Serial Plotter", "Tools > Serial Plotter", "Ctrl+Shift+L  /  Cmd+Shift+L"),
    ("Library Manager", "Books icon (left sidebar)", "Ctrl+Shift+I  /  Cmd+Shift+I"),
    ("Board Manager", "Chip icon (left sidebar)", "--"),
    ("Preferences", "File > Preferences", "Ctrl+Comma  /  Cmd+Comma"),
]

# Header
add_card(slide, Inches(0.8), Inches(1.6), Inches(11.5), Inches(0.5),
         fill_color=TEAL_ACCENT)
add_textbox(slide, Inches(1.0), Inches(1.63), Inches(3.5), Inches(0.4),
            "Action", font_size=16, font_color=WHITE, bold=True)
add_textbox(slide, Inches(4.5), Inches(1.63), Inches(3.5), Inches(0.4),
            "How To", font_size=16, font_color=WHITE, bold=True)
add_textbox(slide, Inches(8.5), Inches(1.63), Inches(3.5), Inches(0.4),
            "Keyboard Shortcut", font_size=16, font_color=WHITE, bold=True)

for i, (action, how, shortcut) in enumerate(ref_items):
    y = Inches(2.2) + Inches(i * 0.55)
    bg_color = CARD_BG if i % 2 == 0 else WHITE
    add_card(slide, Inches(0.8), y, Inches(11.5), Inches(0.5), fill_color=bg_color)
    add_textbox(slide, Inches(1.0), y + Inches(0.03), Inches(3.5), Inches(0.4),
                action, font_size=15, font_color=DARK_TEXT, bold=True)
    add_textbox(slide, Inches(4.5), y + Inches(0.03), Inches(3.5), Inches(0.4),
                how, font_size=14, font_color=GRAY_TEXT)
    add_textbox(slide, Inches(8.5), y + Inches(0.03), Inches(3.5), Inches(0.4),
                shortcut, font_size=14, font_color=TEAL_ACCENT, font_name="Consolas")

add_key_idea_bar(slide, Inches(6.5),
                 "Ctrl+U (Upload) and Ctrl+Shift+M (Serial Monitor) are the two shortcuts you'll use the most.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 17: You're Ready to Code!                             ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, DARK_TEAL_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.5), Inches(2.0), Inches(12.3), Inches(1.5),
            "You're Ready to Code!",
            font_size=64, font_color=WHITE, bold=True,
            alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(0.5), Inches(3.8), Inches(12.3), Inches(1.0),
            "You've completed: Blink, Double Blink, Fade Blink,\nand Serial Monitor.\nNow go build something amazing.",
            font_size=22, font_color=GRAY_TEXT,
            alignment=PP_ALIGN.CENTER)

# Resource bar
res_bar = add_card(slide, Inches(2.5), Inches(5.5), Inches(8.3), Inches(0.6),
                   fill_color=TEAL_ACCENT)
add_textbox(slide, Inches(2.5), Inches(5.53), Inches(8.3), Inches(0.5),
            "arduino.cc   |   wiki.seeedstudio.com   |   docs.arduino.cc",
            font_size=18, font_color=WHITE, alignment=PP_ALIGN.CENTER)


# ── Save ──
output_path = "/Users/tomdubick/Documents/esp32-projects/XIAO_ESP32C6_Arduino_IDE_Guide.pptx"
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
