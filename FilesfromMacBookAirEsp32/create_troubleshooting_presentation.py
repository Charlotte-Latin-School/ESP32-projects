#!/usr/bin/env python3
"""
Generate a PowerPoint presentation:
"Troubleshooting Your Microcontroller in Arduino IDE 2"
Matches visual style of XIAO_ESP32C6_Arduino_IDE_Guide.pptx
Includes flowchart-style decision trees.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import math

# ── Color palette (matching the IDE guide) ──
DARK_TEAL_BG = RGBColor(0x1E, 0x3A, 0x45)
LIGHT_BG = RGBColor(0xEC, 0xF0, 0xF1)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEAL_ACCENT = RGBColor(0x17, 0xA2, 0xB8)
DARK_TEXT = RGBColor(0x2C, 0x3E, 0x50)
GRAY_TEXT = RGBColor(0x7F, 0x8C, 0x8D)
GREEN_ACCENT = RGBColor(0x27, 0xAE, 0x60)
ORANGE_ACCENT = RGBColor(0xE6, 0x7E, 0x22)
RED_ACCENT = RGBColor(0xE7, 0x4C, 0x3C)
CODE_BG = RGBColor(0x1A, 0x2B, 0x34)
CARD_BG = RGBColor(0xF8, 0xF9, 0xFA)
YELLOW_CALLOUT = RGBColor(0xFF, 0xF3, 0xCD)
LIGHT_GREEN_BG = RGBColor(0xD5, 0xF5, 0xE3)
LIGHT_RED_BG = RGBColor(0xFA, 0xDB, 0xDB)
DIAMOND_BG = RGBColor(0xFF, 0xE0, 0x82)      # Yellow for decision diamonds
LIGHT_TEAL_BG = RGBColor(0xD1, 0xEC, 0xF1)
BLUE_ACTION = RGBColor(0x29, 0x80, 0xB9)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)


# ═══════════════════════════════════════════
# Helper functions (same as IDE guide)
# ═══════════════════════════════════════════

def add_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_textbox(slide, left, top, width, height, text, font_size=18,
                font_color=DARK_TEXT, bold=False, italic=False,
                alignment=PP_ALIGN.LEFT, font_name="Calibri"):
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
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    return tf


def add_card(slide, left, top, width, height, fill_color=CARD_BG):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.fill.background()
    shape.shadow.inherit = False
    return shape


def add_teal_bar(slide, left, top, width, height):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = TEAL_ACCENT
    shape.line.fill.background()
    return shape


def add_code_block(slide, left, top, width, height, code_text):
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
    add_teal_bar(slide, Inches(0), Inches(0), SLIDE_W, Inches(0.06))


def add_bottom_accent_bar(slide):
    add_teal_bar(slide, Inches(0), Inches(7.44), SLIDE_W, Inches(0.06))


def add_key_idea_bar(slide, top, text, prefix="Key Idea:"):
    add_teal_bar(slide, Inches(0.8), top, Inches(0.06), Inches(0.6))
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
    card = add_card(slide, Inches(0.8), top, Inches(11.5), Inches(0.7),
                    fill_color=YELLOW_CALLOUT)
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), top, Inches(0.08), Inches(0.7)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = ORANGE_ACCENT
    shape.line.fill.background()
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


# ═══════════════════════════════════════════
# Flowchart helper functions
# ═══════════════════════════════════════════

def add_diamond(slide, left, top, width, height, text, fill_color=DIAMOND_BG,
                font_size=13, font_color=DARK_TEXT):
    """Add a diamond (decision) shape with text."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.DIAMOND, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = ORANGE_ACCENT
    shape.line.width = Pt(2)
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.15)
    tf.margin_right = Inches(0.15)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return shape


def add_action_box(slide, left, top, width, height, text,
                   fill_color=LIGHT_TEAL_BG, font_size=12,
                   font_color=DARK_TEXT, border_color=TEAL_ACCENT):
    """Add a rectangular action box."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    shape.line.color.rgb = border_color
    shape.line.width = Pt(1.5)
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.1)
    tf.margin_right = Inches(0.1)
    tf.margin_top = Inches(0.05)
    tf.margin_bottom = Inches(0.05)
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = font_color
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return shape


def add_yes_label(slide, left, top):
    """Add a green YES label."""
    add_textbox(slide, left, top, Inches(0.5), Inches(0.3),
                "YES", font_size=11, font_color=GREEN_ACCENT, bold=True,
                alignment=PP_ALIGN.CENTER)


def add_no_label(slide, left, top):
    """Add a red NO label."""
    add_textbox(slide, left, top, Inches(0.5), Inches(0.3),
                "NO", font_size=11, font_color=RED_ACCENT, bold=True,
                alignment=PP_ALIGN.CENTER)


def add_arrow_down(slide, left, top, height, color=TEAL_ACCENT):
    """Add a downward arrow line."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.DOWN_ARROW, left, top, Inches(0.15), height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_arrow_right(slide, left, top, width, color=RED_ACCENT):
    """Add a right arrow."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RIGHT_ARROW, left, top, width, Inches(0.15)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_success_box(slide, left, top, width, height, text):
    """Add a green success/proceed box."""
    return add_action_box(slide, left, top, width, height, text,
                          fill_color=LIGHT_GREEN_BG, border_color=GREEN_ACCENT)


def add_fix_box(slide, left, top, width, height, text):
    """Add a red/orange fix action box."""
    return add_action_box(slide, left, top, width, height, text,
                          fill_color=LIGHT_RED_BG, border_color=RED_ACCENT)


def add_start_box(slide, left, top, width, height, text):
    """Add a teal start/entry box."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = TEAL_ACCENT
    shape.line.fill.background()
    tf = shape.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.1)
    tf.margin_right = Inches(0.1)
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(14)
    p.font.color.rgb = WHITE
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    return shape


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 1: Title Slide                                       ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, DARK_TEAL_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.5), Inches(1.2), Inches(12.3), Inches(2.5),
            "Troubleshooting Your\nMicrocontroller",
            font_size=60, font_color=WHITE, bold=True,
            alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(0.5), Inches(3.6), Inches(12.3), Inches(0.8),
            "in Arduino IDE 2",
            font_size=42, font_color=TEAL_ACCENT, bold=True, italic=True,
            alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(0.5), Inches(4.6), Inches(12.3), Inches(0.6),
            "A Decision-Tree Guide for XIAO ESP32-C6\nfor Students & Teachers",
            font_size=22, font_color=TEAL_ACCENT,
            alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(0.5), Inches(5.8), Inches(12.3), Inches(0.5),
            "Charlotte Latin School",
            font_size=20, font_color=GRAY_TEXT,
            alignment=PP_ALIGN.CENTER)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 2: The Troubleshooting Mindset                       ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "The Troubleshooting Mindset",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "When something goes wrong, don't panic. Follow the decision tree step by step.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# 4 principles cards
principles = [
    ("Start Simple", "Always begin with a known-good\nprogram (Blink). Get that working\nbefore adding complexity."),
    ("Change One Thing at a Time", "If you change two things and it\nbreaks, you won't know which\nchange caused the problem."),
    ("Read the Error Messages", "The IDE tells you what went wrong.\nCopy the error message and search\nfor it -- AI tools can help!"),
    ("Follow the Decision Tree", "This presentation gives you a\nstep-by-step path from problem\nto solution. Trust the process."),
]

x_positions = [Inches(0.8), Inches(6.8)]
y_positions = [Inches(1.6), Inches(3.8)]

for idx, (title, desc) in enumerate(principles):
    col = idx % 2
    row = idx // 2
    x = x_positions[col]
    y = y_positions[row]
    w = Inches(5.5)
    h = Inches(1.8)

    add_card(slide, x, y, w, h)
    add_teal_bar(slide, x, y, Inches(0.06), h)
    add_numbered_circle(slide, x + Inches(0.2), y + Inches(0.15),
                        str(idx + 1), size=Inches(0.45))
    add_textbox(slide, x + Inches(0.8), y + Inches(0.15), w - Inches(1.0),
                Inches(0.4), title,
                font_size=20, font_color=DARK_TEAL_BG, bold=True)
    add_textbox(slide, x + Inches(0.3), y + Inches(0.65), w - Inches(0.5),
                Inches(1.0), desc,
                font_size=15, font_color=GRAY_TEXT)

add_key_idea_bar(slide, Inches(6.1),
                 "Debugging is a skill. Every error you fix makes you a better programmer.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 3: Master Decision Tree Overview                     ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.2), Inches(11), Inches(0.7),
            "Master Troubleshooting Flow",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(0.85), Inches(11), Inches(0.35),
            "Follow this path from top to bottom. Each step has a detailed slide later in this presentation.",
            font_size=16, font_color=GRAY_TEXT, italic=True)

# START
add_start_box(slide, Inches(4.8), Inches(1.3), Inches(3.5), Inches(0.5),
              "START: Load a Blink Sketch")
add_arrow_down(slide, Inches(6.5), Inches(1.8), Inches(0.3))

# Diamond 1 - Compile
add_diamond(slide, Inches(4.5), Inches(2.1), Inches(4.2), Inches(1.1),
            "Does the code\nCOMPILE?", font_size=14)
add_yes_label(slide, Inches(6.4), Inches(3.2))
add_arrow_down(slide, Inches(6.5), Inches(3.4), Inches(0.25), GREEN_ACCENT)

# NO branch right for compile
add_no_label(slide, Inches(8.7), Inches(2.35))
add_arrow_right(slide, Inches(9.0), Inches(2.6), Inches(1.0))
add_fix_box(slide, Inches(10.0), Inches(2.3), Inches(2.5), Inches(0.7),
            "See Slide 5:\nCompilation Errors")

# Diamond 2 - Upload
add_diamond(slide, Inches(4.5), Inches(3.6), Inches(4.2), Inches(1.1),
            "Does it\nUPLOAD?", font_size=14)
add_yes_label(slide, Inches(6.4), Inches(4.7))
add_arrow_down(slide, Inches(6.5), Inches(4.9), Inches(0.25), GREEN_ACCENT)

# NO branch right for upload
add_no_label(slide, Inches(8.7), Inches(3.85))
add_arrow_right(slide, Inches(9.0), Inches(4.1), Inches(1.0))
add_fix_box(slide, Inches(10.0), Inches(3.8), Inches(2.5), Inches(0.7),
            "See Slide 7:\nUpload Errors")

# Diamond 3 - LED blinks
add_diamond(slide, Inches(4.5), Inches(5.1), Inches(4.2), Inches(1.1),
            "Does the LED\nBLINK?", font_size=14)
add_yes_label(slide, Inches(6.4), Inches(6.2))

# NO branch right for LED
add_no_label(slide, Inches(8.7), Inches(5.35))
add_arrow_right(slide, Inches(9.0), Inches(5.6), Inches(1.0))
add_fix_box(slide, Inches(10.0), Inches(5.3), Inches(2.5), Inches(0.7),
            "See Slide 9:\nLED Hardware")

# Final success
add_success_box(slide, Inches(4.8), Inches(6.5), Inches(3.5), Inches(0.55),
                "SUCCESS! Change the blink\nduration to confirm (Slide 10)")

# Left side legend
add_card(slide, Inches(0.5), Inches(1.3), Inches(3.5), Inches(3.5))
add_textbox(slide, Inches(0.7), Inches(1.4), Inches(3), Inches(0.4),
            "Legend", font_size=18, font_color=DARK_TEAL_BG, bold=True)

# Legend items
legend_items = [
    (DIAMOND_BG, "Decision point\n(Yes / No question)"),
    (LIGHT_GREEN_BG, "Success!\n(Proceed to next step)"),
    (LIGHT_RED_BG, "Problem found\n(Fix needed)"),
    (TEAL_ACCENT, "Start / Action\n(Do this step)"),
]
for i, (color, label) in enumerate(legend_items):
    y = Inches(1.9) + Inches(i * 0.7)
    box = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.7), y, Inches(0.4), Inches(0.4)
    )
    box.fill.solid()
    box.fill.fore_color.rgb = color
    box.line.fill.background()
    add_textbox(slide, Inches(1.2), y - Inches(0.02), Inches(2.5), Inches(0.5),
                label, font_size=12, font_color=DARK_TEXT)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 4: Step 1 - Begin with Blink                        ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Step 1: Begin with Blink",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Always start troubleshooting with a simple Blink sketch. This tests your entire toolchain.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Left - the code
add_textbox(slide, Inches(0.8), Inches(1.5), Inches(6), Inches(0.4),
            "Use This Blink Code", font_size=20, font_color=TEAL_ACCENT, bold=True)

blink_code = """const int ledPin = 15;  // C6 built-in LED

void setup() {
  pinMode(ledPin, OUTPUT);
  Serial.begin(115200);
  Serial.println("Blink Test!");
}

void loop() {
  digitalWrite(ledPin, LOW);   // ON
  delay(200);                  // <-- CHANGE THIS
  digitalWrite(ledPin, HIGH);  // OFF
  delay(200);                  // <-- AND THIS
}"""
add_code_block(slide, Inches(0.8), Inches(1.9), Inches(6.0), Inches(3.8), blink_code)

# Right - why Blink first
add_textbox(slide, Inches(7.5), Inches(1.5), Inches(5.3), Inches(0.4),
            "Why Blink First?", font_size=22, font_color=DARK_TEAL_BG, bold=True)

reasons = [
    ("Tests compilation", "If Blink compiles, your board\npackage is installed correctly."),
    ("Tests USB connection", "If Blink uploads, your cable\nand port are working."),
    ("Tests the LED hardware", "If the LED blinks, the board\nis running your code."),
    ("Proves it's YOUR code", "Changing the delay proves\nyou're running new code, not\na pre-loaded program."),
]

for i, (title, desc) in enumerate(reasons):
    y = Inches(2.1) + Inches(i * 1.0)
    add_card(slide, Inches(7.5), y, Inches(5.0), Inches(0.8))
    add_teal_bar(slide, Inches(7.5), y, Inches(0.06), Inches(0.8))
    add_textbox(slide, Inches(7.8), y + Inches(0.02), Inches(4.5), Inches(0.3),
                title, font_size=15, font_color=TEAL_ACCENT, bold=True)
    add_textbox(slide, Inches(7.8), y + Inches(0.3), Inches(4.5), Inches(0.45),
                desc, font_size=13, font_color=GRAY_TEXT)

add_notice_bar(slide, Inches(6.1),
               "Most microcontrollers come pre-loaded with a blink program. You MUST change the delay values to prove your new code is actually running!",
               prefix="Important:")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 5: Compilation Error Decision Tree                   ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.2), Inches(11), Inches(0.7),
            "Compilation Error Decision Tree",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(0.85), Inches(11), Inches(0.3),
            "The code won't compile. Follow this tree to find the fix.",
            font_size=16, font_color=GRAY_TEXT, italic=True)

# START
add_start_box(slide, Inches(4.5), Inches(1.2), Inches(4.3), Inches(0.45),
              "COMPILE FAILS -- Error in output panel")
add_arrow_down(slide, Inches(6.55), Inches(1.65), Inches(0.25))

# Diamond 1: Right board selected?
add_diamond(slide, Inches(4.2), Inches(1.9), Inches(4.8), Inches(1.0),
            "Is the correct board\nselected? (XIAO_ESP32C6)", font_size=13)

# YES path down
add_yes_label(slide, Inches(6.4), Inches(2.9))
add_arrow_down(slide, Inches(6.55), Inches(3.1), Inches(0.25), GREEN_ACCENT)

# NO path right
add_no_label(slide, Inches(9.0), Inches(2.1))
add_arrow_right(slide, Inches(9.3), Inches(2.35), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(2.1), Inches(2.7), Inches(0.6),
            "Change board in the\ntop dropdown menu")

# Diamond 2: Board package installed?
add_diamond(slide, Inches(4.2), Inches(3.3), Inches(4.8), Inches(1.0),
            "Is the ESP32 board\npackage installed?", font_size=13)

add_yes_label(slide, Inches(6.4), Inches(4.3))
add_arrow_down(slide, Inches(6.55), Inches(4.5), Inches(0.25), GREEN_ACCENT)

add_no_label(slide, Inches(9.0), Inches(3.55))
add_arrow_right(slide, Inches(9.3), Inches(3.75), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(3.5), Inches(2.7), Inches(0.6),
            "Install esp32 package\nvia Board Manager")

# Diamond 3: Syntax error?
add_diamond(slide, Inches(4.2), Inches(4.7), Inches(4.8), Inches(1.0),
            "Is it a syntax error?\n(missing ; or bracket)", font_size=13)

add_yes_label(slide, Inches(4.0), Inches(5.0))
# YES goes left
add_fix_box(slide, Inches(0.5), Inches(4.9), Inches(3.3), Inches(0.6),
            "Fix the code error.\nThe IDE highlights the\nproblem line in red.")

add_no_label(slide, Inches(9.0), Inches(4.95))
add_arrow_right(slide, Inches(9.3), Inches(5.15), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(4.9), Inches(2.7), Inches(0.6),
            "Copy the error message\nand search with AI")

# Success
add_arrow_down(slide, Inches(2.05), Inches(5.5), Inches(0.3), GREEN_ACCENT)
add_success_box(slide, Inches(0.8), Inches(5.85), Inches(2.8), Inches(0.45),
                "Code compiles! Proceed to Upload")

add_key_idea_bar(slide, Inches(6.7),
                 "The three most common compile errors: wrong board selected, missing board package, and syntax mistakes in your code.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 6: Common Compilation Errors                         ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Common Compilation Errors",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

errors = [
    ('expected ";" before "}"',
     "You forgot a semicolon at the end of a line.",
     "Add ; at the end of the highlighted line."),
    ("'ledPin' was not declared in this scope",
     "Variable name is misspelled, or declared inside a different function.",
     "Check spelling. Make sure the variable is declared before it's used."),
    ("No such file or directory: <SomeLibrary.h>",
     "A required library is not installed.",
     "Open Library Manager (Ctrl+Shift+I) and install the missing library."),
    ("exit status 1 -- Compilation error",
     "Generic error. The real error is in the lines ABOVE this message.",
     "Scroll UP in the output panel to find the actual error description."),
    ("Board not found / FQBN error",
     "The board package is not installed or the wrong board is selected.",
     "Install the esp32 package via Board Manager. Select XIAO_ESP32C6."),
]

for i, (error, cause, fix) in enumerate(errors):
    y = Inches(1.2) + Inches(i * 1.15)
    add_card(slide, Inches(0.8), y, Inches(5.0), Inches(0.4), fill_color=CODE_BG)
    add_textbox(slide, Inches(1.0), y + Inches(0.02), Inches(4.7), Inches(0.35),
                error, font_size=13, font_color=WHITE, font_name="Consolas")

    tf = add_rich_textbox(slide, Inches(0.8), y + Inches(0.45), Inches(5.5), Inches(0.5))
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

    tf = add_rich_textbox(slide, Inches(6.8), y + Inches(0.45), Inches(5.8), Inches(0.5))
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

add_key_idea_bar(slide, Inches(6.8),
                 "Always scroll UP in the error output. The last line is generic -- the real error is above it.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 7: Upload Error Decision Tree                        ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.2), Inches(11), Inches(0.7),
            "Upload Error Decision Tree",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(0.85), Inches(11), Inches(0.3),
            "The code compiles but won't upload to the board. Follow this tree.",
            font_size=16, font_color=GRAY_TEXT, italic=True)

# START
add_start_box(slide, Inches(4.5), Inches(1.2), Inches(4.3), Inches(0.45),
              'UPLOAD FAILS -- "No device found"')
add_arrow_down(slide, Inches(6.55), Inches(1.65), Inches(0.25))

# Diamond 1: USB plugged in?
add_diamond(slide, Inches(4.2), Inches(1.9), Inches(4.8), Inches(1.0),
            "Is the USB cable\nphysically plugged in?", font_size=13)

add_yes_label(slide, Inches(6.4), Inches(2.9))
add_arrow_down(slide, Inches(6.55), Inches(3.1), Inches(0.25), GREEN_ACCENT)

add_no_label(slide, Inches(9.0), Inches(2.1))
add_arrow_right(slide, Inches(9.3), Inches(2.35), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(2.1), Inches(2.7), Inches(0.6),
            "Plug in the USB-C cable.\nCheck both ends!")

# Diamond 2: Port visible?
add_diamond(slide, Inches(4.2), Inches(3.3), Inches(4.8), Inches(1.0),
            "Do you see a port\nin the IDE dropdown?", font_size=13)

add_yes_label(slide, Inches(6.4), Inches(4.3))
add_arrow_down(slide, Inches(6.55), Inches(4.5), Inches(0.25), GREEN_ACCENT)

add_no_label(slide, Inches(9.0), Inches(3.55))
add_arrow_right(slide, Inches(9.3), Inches(3.75), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(3.3), Inches(2.7), Inches(0.9),
            "Try a DIFFERENT cable!\nCharge-only cables\ndon't have data wires.")

# Diamond 3: Correct port selected?
add_diamond(slide, Inches(4.2), Inches(4.7), Inches(4.8), Inches(1.0),
            "Is the correct port\nselected?", font_size=13)

add_yes_label(slide, Inches(6.4), Inches(5.7))
add_arrow_down(slide, Inches(6.55), Inches(5.9), Inches(0.25), GREEN_ACCENT)

add_no_label(slide, Inches(9.0), Inches(4.95))
add_arrow_right(slide, Inches(9.3), Inches(5.15), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(4.9), Inches(2.7), Inches(0.6),
            "Select the correct port.\nUnplug/replug to see\nwhich one appears.")

# Final action box
add_action_box(slide, Inches(4.5), Inches(6.15), Inches(4.3), Inches(0.55),
               "Still failing? Try Boot Mode:\nHold BOOT > Press RESET > Release BOOT > Upload",
               fill_color=YELLOW_CALLOUT, border_color=ORANGE_ACCENT, font_size=12)

# Left side - cable tip
add_card(slide, Inches(0.3), Inches(1.3), Inches(3.5), Inches(2.8))
add_teal_bar(slide, Inches(0.3), Inches(1.3), Inches(0.06), Inches(2.8))
add_textbox(slide, Inches(0.6), Inches(1.4), Inches(3.0), Inches(0.4),
            "USB Cable Test", font_size=18, font_color=DARK_TEAL_BG, bold=True)
add_textbox(slide, Inches(0.6), Inches(1.8), Inches(3.0), Inches(2.0),
            "The #1 upload problem is\na charge-only USB cable.\n\nHow to tell:\n- Plug in the board\n- If power LED lights but\n  NO port appears, the\n  cable has no data wires\n- Try another cable!",
            font_size=13, font_color=DARK_TEXT)

add_key_idea_bar(slide, Inches(6.9),
                 "90% of upload failures are caused by: wrong cable, wrong port, or Serial Monitor holding the port open.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 8: Common Upload Errors                              ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Common Upload Errors & Fixes",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

upload_errors = [
    ('"No device found on port"',
     "Board isn't connected, or using a charge-only USB cable.",
     "Try a different USB-C cable. Check that the power LED on the board lights up."),
    ('"Failed to connect to ESP32"',
     "Board is stuck or not entering bootloader mode.",
     "Hold BOOT button, press RESET, release BOOT, then click Upload immediately."),
    ('"Port is busy" or "Access denied"',
     "Serial Monitor or another program is using the port.",
     "Close the Serial Monitor (Ctrl+Shift+M) before uploading."),
    ('"No port selected"',
     "You haven't chosen a port in the board/port dropdown.",
     "Click the dropdown at the top of the IDE and select your board + port."),
    ("Upload timeout / no response",
     "Driver issue, wrong board selected, or defective cable.",
     "Verify XIAO_ESP32C6 is selected. Try a different USB port on your computer. Reboot if needed."),
]

for i, (error, cause, fix) in enumerate(upload_errors):
    y = Inches(1.15) + Inches(i * 1.15)
    add_card(slide, Inches(0.8), y, Inches(5.0), Inches(0.4), fill_color=CODE_BG)
    add_textbox(slide, Inches(1.0), y + Inches(0.02), Inches(4.7), Inches(0.35),
                error, font_size=13, font_color=WHITE, font_name="Consolas")

    tf = add_rich_textbox(slide, Inches(0.8), y + Inches(0.45), Inches(5.5), Inches(0.5))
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

    tf = add_rich_textbox(slide, Inches(6.8), y + Inches(0.45), Inches(5.8), Inches(0.5))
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

add_notice_bar(slide, Inches(6.8),
               "Boot Mode rescue: Hold BOOT > Press RESET > Release BOOT > Click Upload in the IDE. This forces the board into programming mode.",
               prefix="Pro Tip:")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 9: LED Hardware Decision Tree                        ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.2), Inches(11), Inches(0.7),
            "LED Not Working Decision Tree",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(0.85), Inches(11), Inches(0.3),
            "Code compiled and uploaded, but the LED doesn't blink. Follow this tree.",
            font_size=16, font_color=GRAY_TEXT, italic=True)

# START
add_start_box(slide, Inches(4.5), Inches(1.2), Inches(4.3), Inches(0.45),
              "LED DOES NOT BLINK after upload")
add_arrow_down(slide, Inches(6.55), Inches(1.65), Inches(0.25))

# Diamond 1: Using built-in LED?
add_diamond(slide, Inches(4.2), Inches(1.9), Inches(4.8), Inches(1.0),
            "Are you using the C6\nbuilt-in LED (GPIO 15)?", font_size=13)

add_yes_label(slide, Inches(6.4), Inches(2.9))
add_arrow_down(slide, Inches(6.55), Inches(3.1), Inches(0.25), GREEN_ACCENT)

add_no_label(slide, Inches(9.0), Inches(2.1))
add_arrow_right(slide, Inches(9.3), Inches(2.35), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(1.9), Inches(2.7), Inches(0.8),
            "External LED?\nCheck: resistor < 500 ohm,\nlong leg to pin,\nshort leg to GND")

# Diamond 2: Active-low correct?
add_diamond(slide, Inches(4.2), Inches(3.3), Inches(4.8), Inches(1.0),
            "Is LOW = ON in your code?\n(active-low wiring)", font_size=13)

add_yes_label(slide, Inches(6.4), Inches(4.3))
add_arrow_down(slide, Inches(6.55), Inches(4.5), Inches(0.25), GREEN_ACCENT)

add_no_label(slide, Inches(9.0), Inches(3.55))
add_arrow_right(slide, Inches(9.3), Inches(3.75), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(3.5), Inches(2.7), Inches(0.6),
            "Swap HIGH and LOW\nin your digitalWrite()\ncalls")

# Diamond 3: Correct pin number?
add_diamond(slide, Inches(4.2), Inches(4.7), Inches(4.8), Inches(1.0),
            "Is ledPin set to 15?\n(const int ledPin = 15;)", font_size=13)

add_yes_label(slide, Inches(6.4), Inches(5.7))
add_arrow_down(slide, Inches(6.55), Inches(5.9), Inches(0.25), GREEN_ACCENT)

add_no_label(slide, Inches(9.0), Inches(4.95))
add_arrow_right(slide, Inches(9.3), Inches(5.15), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(4.9), Inches(2.7), Inches(0.6),
            "Change to:\nconst int ledPin = 15;")

# Final action
add_action_box(slide, Inches(4.3), Inches(6.15), Inches(4.6), Inches(0.55),
               "Still not working? The board may be damaged.\nTry a different C6 board to confirm.",
               fill_color=YELLOW_CALLOUT, border_color=ORANGE_ACCENT, font_size=12)

# Left side - external LED reference
add_card(slide, Inches(0.3), Inches(1.3), Inches(3.5), Inches(3.5))
add_teal_bar(slide, Inches(0.3), Inches(1.3), Inches(0.06), Inches(3.5))
add_textbox(slide, Inches(0.6), Inches(1.4), Inches(3.0), Inches(0.4),
            "External LED Wiring", font_size=18, font_color=DARK_TEAL_BG, bold=True)
add_textbox(slide, Inches(0.6), Inches(1.8), Inches(3.0), Inches(2.8),
            "If using an external LED:\n\n1. Use a resistor (150-470 ohm)\n   Resistors > 500 ohm = too dim\n   No resistor = burned out LED!\n\n2. Long leg (anode) = positive\n   Goes to GPIO pin\n\n3. Short leg (cathode) = ground\n   Goes to GND pin\n\n4. Check polarity -- LEDs only\n   work in one direction!",
            font_size=12, font_color=DARK_TEXT)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 10: Verify Your Blink Actually Works                 ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Verify: Is It Really YOUR Code?",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Many boards come pre-programmed with a blink sketch. You must confirm your code is running.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Decision tree
add_start_box(slide, Inches(4.5), Inches(1.6), Inches(4.3), Inches(0.45),
              "LED is blinking. Is it YOUR code?")
add_arrow_down(slide, Inches(6.55), Inches(2.05), Inches(0.3))

# Step: Change delay
add_action_box(slide, Inches(4.0), Inches(2.35), Inches(5.2), Inches(0.5),
               'Change delay(200) to delay(1000) and re-upload',
               fill_color=LIGHT_TEAL_BG, border_color=TEAL_ACCENT, font_size=14)
add_arrow_down(slide, Inches(6.55), Inches(2.85), Inches(0.3))

# Diamond: Did blink speed change?
add_diamond(slide, Inches(4.2), Inches(3.15), Inches(4.8), Inches(1.1),
            "Did the blink speed\nCHANGE?", font_size=15)

# YES
add_yes_label(slide, Inches(4.0), Inches(3.45))
add_success_box(slide, Inches(0.5), Inches(3.3), Inches(3.3), Inches(0.65),
                "SUCCESS!\nYour toolchain is working.\nYou're ready to build!")

# NO
add_no_label(slide, Inches(9.0), Inches(3.4))
add_arrow_right(slide, Inches(9.3), Inches(3.65), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(3.3), Inches(2.7), Inches(0.8),
            "You are NOT programming\nthe board. The LED is running\nfrom pre-loaded code.\nStart over from Step 1.")

# Bottom explanation
add_card(slide, Inches(0.8), Inches(4.6), Inches(11.5), Inches(2.0))

add_textbox(slide, Inches(1.1), Inches(4.7), Inches(11), Inches(0.4),
            "Why This Step Matters", font_size=22, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(1.1), Inches(5.1), Inches(5), Inches(1.3),
            "A blinking LED does NOT prove your code\nis running. The board may have come with\na blink program pre-loaded from the factory.\n\nIf you don't change the timing and verify,\nyou might think everything works -- but\nyour upload may have silently failed.",
            font_size=15, font_color=DARK_TEXT)

add_textbox(slide, Inches(6.5), Inches(5.1), Inches(5.5), Inches(1.3),
            "What to check if the speed didn't change:\n\n- Was the upload actually successful?\n  (Check the output panel for errors)\n- Is the Serial Monitor holding the port?\n  (Close it before uploading)\n- Is the correct board/port selected?\n- Is the USB cable a data cable?",
            font_size=14, font_color=GRAY_TEXT)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 11: Serial Monitor Troubleshooting                   ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.2), Inches(11), Inches(0.7),
            "Serial Monitor Troubleshooting",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(0.85), Inches(11), Inches(0.3),
            "The Serial Monitor shows garbled text, nothing at all, or won't open.",
            font_size=16, font_color=GRAY_TEXT, italic=True)

# Decision tree
add_start_box(slide, Inches(4.5), Inches(1.2), Inches(4.3), Inches(0.45),
              "Serial Monitor Problem")
add_arrow_down(slide, Inches(6.55), Inches(1.65), Inches(0.25))

# Diamond 1: See garbled text?
add_diamond(slide, Inches(4.2), Inches(1.9), Inches(4.8), Inches(1.0),
            "Do you see garbled /\nrandom characters?", font_size=13)

add_yes_label(slide, Inches(9.0), Inches(2.1))
add_arrow_right(slide, Inches(9.3), Inches(2.35), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(2.0), Inches(2.7), Inches(0.7),
            "BAUD RATE mismatch!\nMatch Serial Monitor to\nSerial.begin() value")

add_no_label(slide, Inches(6.4), Inches(2.9))
add_arrow_down(slide, Inches(6.55), Inches(3.1), Inches(0.25))

# Diamond 2: See nothing?
add_diamond(slide, Inches(4.2), Inches(3.3), Inches(4.8), Inches(1.0),
            "Do you see NO output\nat all (blank)?", font_size=13)

add_yes_label(slide, Inches(9.0), Inches(3.55))
add_arrow_right(slide, Inches(9.3), Inches(3.75), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(3.3), Inches(2.7), Inches(0.8),
            "Check:\n1. Serial.begin() in setup()?\n2. Correct port selected?\n3. Press RESET on board")

add_no_label(slide, Inches(6.4), Inches(4.3))
add_arrow_down(slide, Inches(6.55), Inches(4.5), Inches(0.25))

# Diamond 3: Can't open Monitor?
add_diamond(slide, Inches(4.2), Inches(4.7), Inches(4.8), Inches(1.0),
            "Can't open the\nSerial Monitor?", font_size=13)

add_yes_label(slide, Inches(9.0), Inches(4.95))
add_arrow_right(slide, Inches(9.3), Inches(5.15), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(4.7), Inches(2.7), Inches(0.8),
            "Port is busy. Close\nSerial Plotter or any\nother serial program.")

# Left side quick reference
add_card(slide, Inches(0.3), Inches(1.3), Inches(3.5), Inches(3.0))
add_teal_bar(slide, Inches(0.3), Inches(1.3), Inches(0.06), Inches(3.0))
add_textbox(slide, Inches(0.6), Inches(1.4), Inches(3.0), Inches(0.4),
            "Quick Checklist", font_size=18, font_color=DARK_TEAL_BG, bold=True)
add_textbox(slide, Inches(0.6), Inches(1.8), Inches(3.0), Inches(2.3),
            "1. Is Serial.begin(115200)\n   in your setup()?\n\n2. Does the Monitor dropdown\n   say 115200 baud?\n\n3. Did you close the Monitor\n   BEFORE uploading?\n\n4. Is the correct port selected?\n\n5. Did you try pressing RESET\n   on the board?",
            font_size=13, font_color=DARK_TEXT)

add_key_idea_bar(slide, Inches(6.1),
                 "Garbled text = baud rate mismatch. Blank output = missing Serial.begin() or wrong port. Always check these first.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 12: Library Troubleshooting                          ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Library Troubleshooting",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Your code uses a library but compilation fails, or the library doesn't work as expected.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Decision flow
add_start_box(slide, Inches(1.5), Inches(1.6), Inches(3.0), Inches(0.45),
              "Library Error in Compilation")
add_arrow_down(slide, Inches(2.9), Inches(2.05), Inches(0.3))

# Diamond 1
add_diamond(slide, Inches(1.2), Inches(2.35), Inches(3.5), Inches(0.9),
            "Is the library\ninstalled?", font_size=13)

add_no_label(slide, Inches(4.7), Inches(2.55))
add_arrow_right(slide, Inches(5.0), Inches(2.75), Inches(0.6))
add_fix_box(slide, Inches(5.6), Inches(2.5), Inches(2.5), Inches(0.55),
            "Install it via Library\nManager (Ctrl+Shift+I)")

add_yes_label(slide, Inches(2.7), Inches(3.25))
add_arrow_down(slide, Inches(2.9), Inches(3.45), Inches(0.3))

# Diamond 2
add_diamond(slide, Inches(1.2), Inches(3.7), Inches(3.5), Inches(0.9),
            "Did you install\nall dependencies?", font_size=13)

add_no_label(slide, Inches(4.7), Inches(3.9))
add_arrow_right(slide, Inches(5.0), Inches(4.1), Inches(0.6))
add_fix_box(slide, Inches(5.6), Inches(3.85), Inches(2.5), Inches(0.55),
            'Reinstall and choose\n"Install All" for deps')

add_yes_label(slide, Inches(2.7), Inches(4.6))
add_arrow_down(slide, Inches(2.9), Inches(4.8), Inches(0.3))

# Diamond 3
add_diamond(slide, Inches(1.2), Inches(5.05), Inches(3.5), Inches(0.9),
            "Is #include correct\nin your sketch?", font_size=13)

add_no_label(slide, Inches(4.7), Inches(5.25))
add_arrow_right(slide, Inches(5.0), Inches(5.45), Inches(0.6))
add_fix_box(slide, Inches(5.6), Inches(5.2), Inches(2.5), Inches(0.55),
            "Add #include <Lib.h>\nat the top of sketch")

add_yes_label(slide, Inches(2.7), Inches(5.95))
add_arrow_down(slide, Inches(2.9), Inches(6.15), Inches(0.25))
add_action_box(slide, Inches(1.2), Inches(6.4), Inches(3.5), Inches(0.45),
               "Try updating the library or\nchecking board compatibility",
               fill_color=YELLOW_CALLOUT, border_color=ORANGE_ACCENT, font_size=12)

# Right side - tips
add_card(slide, Inches(8.5), Inches(1.6), Inches(4.3), Inches(5.2))
add_teal_bar(slide, Inches(8.5), Inches(1.6), Inches(0.06), Inches(5.2))
add_textbox(slide, Inches(8.8), Inches(1.7), Inches(3.8), Inches(0.4),
            "Library Tips", font_size=22, font_color=DARK_TEAL_BG, bold=True)

tips = [
    "Use Library Manager whenever\npossible (not .zip install)",
    'Always click "Install All" when\nasked about dependencies',
    "Check File > Examples after\ninstalling to test the library",
    "If a library conflicts with\nanother, try removing one",
    "Some libraries only work with\nspecific boards. Check the\nlibrary's documentation.",
    "Don't modify installed libraries\ndirectly -- updates overwrite\nyour changes",
]
for i, tip in enumerate(tips):
    y = Inches(2.2) + Inches(i * 0.7)
    add_textbox(slide, Inches(8.8), y, Inches(3.8), Inches(0.65),
                tip, font_size=12, font_color=DARK_TEXT)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 13: WiFi & Network Troubleshooting                   ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "WiFi & Network Troubleshooting",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "The ESP32-C6 supports WiFi 6. Here's how to troubleshoot connection issues.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Decision tree
add_start_box(slide, Inches(4.5), Inches(1.5), Inches(4.3), Inches(0.45),
              "WiFi Won't Connect")
add_arrow_down(slide, Inches(6.55), Inches(1.95), Inches(0.25))

add_diamond(slide, Inches(4.2), Inches(2.2), Inches(4.8), Inches(1.0),
            "Is the SSID (network name)\nspelled exactly right?", font_size=13)

add_no_label(slide, Inches(9.0), Inches(2.45))
add_arrow_right(slide, Inches(9.3), Inches(2.65), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(2.4), Inches(2.7), Inches(0.6),
            "Fix the SSID string.\nIt's case-sensitive!")

add_yes_label(slide, Inches(6.4), Inches(3.2))
add_arrow_down(slide, Inches(6.55), Inches(3.4), Inches(0.25), GREEN_ACCENT)

add_diamond(slide, Inches(4.2), Inches(3.6), Inches(4.8), Inches(1.0),
            "Is the password\ncorrect?", font_size=13)

add_no_label(slide, Inches(9.0), Inches(3.85))
add_arrow_right(slide, Inches(9.3), Inches(4.05), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(3.8), Inches(2.7), Inches(0.6),
            "Fix the password.\nCheck for spaces or\nspecial characters.")

add_yes_label(slide, Inches(6.4), Inches(4.6))
add_arrow_down(slide, Inches(6.55), Inches(4.8), Inches(0.25), GREEN_ACCENT)

add_diamond(slide, Inches(4.2), Inches(5.0), Inches(4.8), Inches(1.0),
            "Is it a 2.4 GHz network?\n(not 5 GHz only)", font_size=13)

add_no_label(slide, Inches(9.0), Inches(5.25))
add_arrow_right(slide, Inches(9.3), Inches(5.45), Inches(0.8))
add_fix_box(slide, Inches(10.1), Inches(5.2), Inches(2.7), Inches(0.6),
            "Use a 2.4 GHz network.\nESP32 can't connect\nto 5 GHz only networks.")

add_yes_label(slide, Inches(6.4), Inches(6.0))
add_arrow_down(slide, Inches(6.55), Inches(6.2), Inches(0.2), GREEN_ACCENT)

add_action_box(slide, Inches(4.3), Inches(6.4), Inches(4.6), Inches(0.5),
               "Check: school/corporate networks may\nblock IoT devices. Ask your IT admin.",
               fill_color=YELLOW_CALLOUT, border_color=ORANGE_ACCENT, font_size=12)

# Left tips
add_card(slide, Inches(0.3), Inches(1.5), Inches(3.5), Inches(3.0))
add_teal_bar(slide, Inches(0.3), Inches(1.5), Inches(0.06), Inches(3.0))
add_textbox(slide, Inches(0.6), Inches(1.6), Inches(3.0), Inches(0.4),
            "WiFi Debug Code", font_size=18, font_color=DARK_TEAL_BG, bold=True)

wifi_code = """#include <WiFi.h>
WiFi.begin(ssid, pass);
while (WiFi.status()
  != WL_CONNECTED) {
  delay(500);
  Serial.print(".");
}
Serial.println(
  WiFi.localIP());"""

add_code_block(slide, Inches(0.4), Inches(2.1), Inches(3.3), Inches(2.3),
               wifi_code)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 14: Power & Hardware Issues                          ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Power & Hardware Issues",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

issues = [
    ("Board doesn't power on at all",
     "- Try a different USB cable and USB port\n- Check for visible damage on the board\n- Try a different computer\n- The board may be defective"),
    ("Board resets randomly during operation",
     "- Not enough power (USB port can't supply enough current)\n- Code has an infinite loop or stack overflow\n- Try a powered USB hub\n- Add a delay() in tight loops"),
    ("Pins don't work as expected",
     "- Check the pinout diagram for your board\n- Some pins have special functions (strapping pins)\n- GPIO 15 is the LED -- don't use it for other things\n- Make sure pinMode() is set correctly"),
    ("Breadboard connections are flaky",
     "- Push wires firmly into the breadboard\n- Use shorter jumper wires when possible\n- Check that the breadboard rail connections aren't broken\n- Wiggle wires to test for loose connections"),
]

for i, (title, tips) in enumerate(issues):
    y = Inches(1.2) + Inches(i * 1.45)
    add_card(slide, Inches(0.8), y, Inches(11.5), Inches(1.25))

    bar_color = RED_ACCENT if i < 2 else ORANGE_ACCENT
    shape = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, Inches(0.8), y, Inches(0.08), Inches(1.25)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = bar_color
    shape.line.fill.background()

    add_textbox(slide, Inches(1.1), y + Inches(0.05), Inches(4), Inches(0.35),
                title, font_size=17, font_color=DARK_TEAL_BG, bold=True)
    add_textbox(slide, Inches(1.1), y + Inches(0.4), Inches(10.8), Inches(0.8),
                tips, font_size=13, font_color=DARK_TEXT)

add_key_idea_bar(slide, Inches(7.0),
                 "When in doubt, go back to Blink. If Blink works, the board and cable are fine -- the issue is in your project code.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 15: Quick Troubleshooting Cheat Sheet                ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "Quick Troubleshooting Cheat Sheet",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "Print this slide and keep it next to your workspace.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Table header
add_card(slide, Inches(0.8), Inches(1.6), Inches(11.5), Inches(0.5),
         fill_color=TEAL_ACCENT)
add_textbox(slide, Inches(1.0), Inches(1.63), Inches(3.0), Inches(0.4),
            "Symptom", font_size=16, font_color=WHITE, bold=True)
add_textbox(slide, Inches(4.2), Inches(1.63), Inches(4.0), Inches(0.4),
            "Most Likely Cause", font_size=16, font_color=WHITE, bold=True)
add_textbox(slide, Inches(8.8), Inches(1.63), Inches(3.5), Inches(0.4),
            "Quick Fix", font_size=16, font_color=WHITE, bold=True)

cheat_items = [
    ("Won't compile", "Wrong board or missing package", "Check board selection; install esp32 package"),
    ("Syntax error", "Missing ; or { } or typo", "Read the error line number; fix the typo"),
    ("Won't upload", "Wrong cable or port", "Try different cable; check port dropdown"),
    ("LED doesn't blink", "HIGH/LOW reversed (active-low)", "Use LOW for ON, HIGH for OFF"),
    ("Garbled Serial Monitor", "Baud rate mismatch", "Match Monitor to Serial.begin() value"),
    ("Blank Serial Monitor", "Missing Serial.begin()", "Add Serial.begin(115200) in setup()"),
    ("Can't open Serial Monitor", "Port busy / Plotter open", "Close Serial Plotter first"),
    ("WiFi won't connect", "Wrong SSID/password or 5GHz", "Check credentials; use 2.4GHz network"),
    ("Random resets", "Power issue or tight loop", "Use powered USB hub; add delay()"),
    ("Library not found", "Not installed or missing deps", "Install via Library Manager + Install All"),
]

for i, (symptom, cause, fix) in enumerate(cheat_items):
    y = Inches(2.2) + Inches(i * 0.48)
    bg = CARD_BG if i % 2 == 0 else WHITE
    add_card(slide, Inches(0.8), y, Inches(11.5), Inches(0.45), fill_color=bg)
    add_textbox(slide, Inches(1.0), y + Inches(0.03), Inches(3.0), Inches(0.35),
                symptom, font_size=13, font_color=RED_ACCENT, bold=True,
                font_name="Consolas")
    add_textbox(slide, Inches(4.2), y + Inches(0.03), Inches(4.0), Inches(0.35),
                cause, font_size=13, font_color=DARK_TEXT)
    add_textbox(slide, Inches(8.8), y + Inches(0.03), Inches(3.5), Inches(0.35),
                fix, font_size=13, font_color=GREEN_ACCENT, bold=True)


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 16: When to Ask for Help                             ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, LIGHT_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.8), Inches(0.3), Inches(11), Inches(0.8),
            "When to Ask for Help",
            font_size=44, font_color=DARK_TEAL_BG, bold=True)

add_textbox(slide, Inches(0.8), Inches(1.0), Inches(11), Inches(0.4),
            "You've followed the decision trees and still have a problem. Here's what to do next.",
            font_size=18, font_color=GRAY_TEXT, italic=True)

# Three columns
cols = [
    ("Ask AI", "Copy the exact error message\nand paste it into ChatGPT,\nClaude, or another AI tool.\n\nInclude:\n- The error message\n- Your board name\n- What you already tried\n\nAI is great at decoding\ncryptic error messages!",
     TEAL_ACCENT),
    ("Ask a Classmate", "Pair debugging is powerful.\nExplain your problem out loud\nto a classmate -- often you'll\nfigure it out while explaining!\n\nThis is called\n'rubber duck debugging.'\n\nTwo sets of eyes catch\nmore mistakes than one.",
     GREEN_ACCENT),
    ("Ask Your Teacher", "Before asking, be ready with:\n\n1. What you're trying to do\n2. What error you're getting\n3. What you've already tried\n   from the decision tree\n\nThis shows initiative and\nhelps the teacher help\nyou faster.",
     BLUE_ACTION),
]

for i, (title, desc, color) in enumerate(cols):
    x = Inches(0.8) + Inches(i * 4.1)
    add_card(slide, x, Inches(1.6), Inches(3.8), Inches(4.7))

    bar = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, x, Inches(1.6), Inches(3.8), Inches(0.55)
    )
    bar.fill.solid()
    bar.fill.fore_color.rgb = color
    bar.line.fill.background()

    add_textbox(slide, x + Inches(0.1), Inches(1.63), Inches(3.6), Inches(0.5),
                title, font_size=22, font_color=WHITE, bold=True,
                alignment=PP_ALIGN.CENTER)
    add_textbox(slide, x + Inches(0.2), Inches(2.3), Inches(3.4), Inches(3.8),
                desc, font_size=14, font_color=DARK_TEXT)

add_key_idea_bar(slide, Inches(6.7),
                 "Debugging is learning. Every problem you solve yourself makes you a stronger programmer.")


# ╔══════════════════════════════════════════════════════════════╗
# ║  SLIDE 17: Closing Slide                                    ║
# ╚══════════════════════════════════════════════════════════════╝
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, DARK_TEAL_BG)
add_top_accent_bar(slide)
add_bottom_accent_bar(slide)

add_textbox(slide, Inches(0.5), Inches(1.5), Inches(12.3), Inches(1.5),
            "Troubleshooting is a Superpower",
            font_size=56, font_color=WHITE, bold=True,
            alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(0.5), Inches(3.2), Inches(12.3), Inches(1.5),
            "Start with Blink. Follow the decision trees.\nChange one thing at a time. Read the error messages.\nYou've got this.",
            font_size=24, font_color=GRAY_TEXT,
            alignment=PP_ALIGN.CENTER)

# Summary boxes
summary_items = ["Compile", "Upload", "LED Blink", "Verify", "Debug"]
total_w = len(summary_items) * Inches(2.0) + (len(summary_items) - 1) * Inches(0.3)
start_x = (Inches(13.333) - total_w) / 2

for i, item in enumerate(summary_items):
    x = start_x + i * (Inches(2.0) + Inches(0.3))
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(5.0), Inches(2.0), Inches(0.6)
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = TEAL_ACCENT
    shape.line.fill.background()
    tf = shape.text_frame
    p = tf.paragraphs[0]
    p.text = item
    p.font.size = Pt(18)
    p.font.color.rgb = WHITE
    p.font.bold = True
    p.font.name = "Calibri"
    p.alignment = PP_ALIGN.CENTER
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE

    # Arrow between items (except last)
    if i < len(summary_items) - 1:
        ax = x + Inches(2.0)
        add_textbox(slide, ax, Inches(5.0), Inches(0.3), Inches(0.6),
                    ">", font_size=24, font_color=GRAY_TEXT, bold=True,
                    alignment=PP_ALIGN.CENTER)

# Resources
res_bar = add_card(slide, Inches(2.5), Inches(6.2), Inches(8.3), Inches(0.6),
                   fill_color=TEAL_ACCENT)
add_textbox(slide, Inches(2.5), Inches(6.23), Inches(8.3), Inches(0.5),
            "arduino.cc   |   wiki.seeedstudio.com   |   docs.arduino.cc",
            font_size=18, font_color=WHITE, alignment=PP_ALIGN.CENTER)


# ── Save ──
output_path = "/Users/tomdubick/Documents/esp32-projects/Troubleshooting_Arduino_IDE_Guide.pptx"
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
