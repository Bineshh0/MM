"""
Styled PPTX generator for Marketing presentation.
Matches the dark theme aesthetic of the HTML version.
"""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Theme colors
BG_DARK = RGBColor(0x1a, 0x1a, 0x2e)
BG_MID = RGBColor(0x16, 0x21, 0x3e)
ACCENT_RED = RGBColor(0xe9, 0x45, 0x60)
ACCENT_CYAN = RGBColor(0x00, 0xff, 0xf5)
ACCENT_GOLD = RGBColor(0xff, 0xd7, 0x00)
TEXT_WHITE = RGBColor(0xee, 0xee, 0xee)
TEXT_GRAY = RGBColor(0x88, 0x88, 0x88)
BOX_BG = RGBColor(0x22, 0x25, 0x3a)
BOX_BORDER = ACCENT_CYAN

SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

def set_slide_bg(slide, color=BG_DARK):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_shape_bg(slide, left, top, width, height, fill_color=BOX_BG, border_color=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = fill_color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(2)
    else:
        shape.line.fill.background()
    shape.shadow.inherit = False
    return shape

def add_text_box(slide, left, top, width, height, text, font_size=18, color=TEXT_WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name='Segoe UI'):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txBox

def add_bullet_list(slide, left, top, width, height, items, font_size=16, color=TEXT_WHITE, highlight_color=ACCENT_RED):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_after = Pt(6)
        
        # Check if item has a highlight prefix (before the dash)
        if ' — ' in item:
            parts = item.split(' — ', 1)
            run1 = p.add_run()
            run1.text = '● ' + parts[0]
            run1.font.size = Pt(font_size)
            run1.font.color.rgb = highlight_color
            run1.font.bold = True
            run1.font.name = 'Segoe UI'
            run2 = p.add_run()
            run2.text = ' — ' + parts[1]
            run2.font.size = Pt(font_size)
            run2.font.color.rgb = color
            run2.font.name = 'Segoe UI'
        else:
            run = p.add_run()
            run.text = '● ' + item
            run.font.size = Pt(font_size)
            run.font.color.rgb = color
            run.font.name = 'Segoe UI'
    return txBox

def create_presentation():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT
    blank_layout = prs.slide_layouts[6]  # Blank layout

    # ========== SLIDE 1: TITLE ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide, RGBColor(0x0f, 0x34, 0x60))
    # Accent bar
    add_shape_bg(slide, Inches(0), Inches(3.2), SLIDE_WIDTH, Pt(4), ACCENT_RED)
    
    add_text_box(slide, Inches(1), Inches(1.5), Inches(11), Inches(1.5),
                 'Multimedia in Marketing\n& Advertising', 44, ACCENT_RED, True, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1), Inches(3.5), Inches(11), Inches(0.6),
                 'Case Study: Applications of Multimedia Systems', 22, ACCENT_CYAN, False, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1), Inches(5.5), Inches(11), Inches(0.8),
                 'Multimedia Computing (CSC319) · 5th Semester\nBinesh Bhatta · St. Xavier\'s College', 14, TEXT_GRAY, False, PP_ALIGN.CENTER)

    # ========== SLIDE 2: OUTLINE ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Presentation Outline', 36, ACCENT_CYAN, True)
    # Left box
    add_shape_bg(slide, Inches(0.5), Inches(1.3), Inches(5.8), Inches(5.5), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(0.8), Inches(1.5), Inches(5.2), Inches(0.5),
                 'Part A: Foundations', 24, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(0.8), Inches(2.2), Inches(5.2), Inches(4),
                    ['What is Multimedia Marketing?',
                     'The 5 Core Media Elements in Advertising',
                     'Why Multimedia Works — Cognitive Basis'], 18, TEXT_WHITE, ACCENT_CYAN)
    # Right box
    add_shape_bg(slide, Inches(7), Inches(1.3), Inches(5.8), Inches(5.5), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(7.3), Inches(1.5), Inches(5.2), Inches(0.5),
                 'Part B: Applications & Analysis', 24, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(7.3), Inches(2.2), Inches(5.2), Inches(4),
                    ['Digital Out-of-Home (DOOH) Advertising',
                     'Interactive & Web-Based Campaigns',
                     'AR/VR in Product Marketing',
                     'Case Study: Coca-Cola "Share a Coke"',
                     'SWOC Analysis'], 18, TEXT_WHITE, ACCENT_CYAN)

    # ========== SLIDE 3: WHAT IS MM MARKETING ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'What is Multimedia Marketing?', 36, ACCENT_CYAN, True)
    add_text_box(slide, Inches(0.5), Inches(1.2), Inches(12), Inches(0.9),
                 'Multimedia marketing is the strategic use of two or more media types — text, graphics, audio, video, and animation — to communicate a brand\'s message and influence consumer behaviour.', 18, TEXT_WHITE)
    
    add_shape_bg(slide, Inches(0.5), Inches(2.3), Inches(12.3), Inches(4.8), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(0.8), Inches(2.5), Inches(11.5), Inches(0.5),
                 'Key Characteristics (from Syllabus)', 24, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(0.8), Inches(3.2), Inches(11.5), Inches(3.5),
                    ['Computer-Controlled — Content is managed via digital systems (CMS, ad-servers)',
                     'Integrated — Multiple media elements combined into a single, cohesive experience',
                     'Digital Representation — All assets (images, audio, video) exist in digital form',
                     'Interactive — The audience can respond, click, share, or engage with the content'], 18, TEXT_WHITE, ACCENT_RED)

    # ========== SLIDE 4: 5 CORE ELEMENTS TABLE ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'The 5 Core Media Elements in Advertising', 36, ACCENT_CYAN, True)
    
    # Table
    rows, cols = 6, 3
    table_shape = slide.shapes.add_table(rows, cols, Inches(0.5), Inches(1.3), Inches(12.3), Inches(5.5))
    tbl = table_shape.table
    tbl.columns[0].width = Inches(2)
    tbl.columns[1].width = Inches(6.3)
    tbl.columns[2].width = Inches(4)
    
    headers = ['Medium', 'Role in Advertising', 'Example']
    data = [
        ['Text', 'Headlines, taglines, CTAs. Kinetic typography for motion.', 'Nike — "Just Do It"'],
        ['Graphics', 'Logos, product photography, infographics, vectors.', 'Apple\'s minimal product shots'],
        ['Audio', 'Jingles, SFX, voice-overs, background scores. MIDI.', 'Intel\'s 5-note sonic logo'],
        ['Video', 'Commercials, testimonials, demos, social reels.', 'YouTube pre-roll ads'],
        ['Animation', 'Motion graphics, explainers, 3D renders, GIFs.', 'Dropbox onboarding'],
    ]
    
    for i, h in enumerate(headers):
        cell = tbl.cell(0, i)
        cell.text = h
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(16)
            p.font.color.rgb = ACCENT_CYAN
            p.font.bold = True
            p.font.name = 'Segoe UI'
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(0x0f, 0x34, 0x60)
    
    for r, row_data in enumerate(data):
        for c, val in enumerate(row_data):
            cell = tbl.cell(r+1, c)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(14)
                p.font.name = 'Segoe UI'
                if c == 0:
                    p.font.color.rgb = ACCENT_CYAN
                    p.font.bold = True
                else:
                    p.font.color.rgb = TEXT_WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(0x1e, 0x20, 0x33)

    # ========== SLIDE 5: WHY IT WORKS ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Why Multimedia Works — The Cognitive Basis', 36, ACCENT_CYAN, True)
    
    # Stat boxes (left)
    add_shape_bg(slide, Inches(0.5), Inches(1.3), Inches(5.5), Inches(2.5), RGBColor(0x30, 0x15, 0x20), ACCENT_RED)
    add_text_box(slide, Inches(0.8), Inches(1.5), Inches(5), Inches(0.8), '65%', 48, ACCENT_RED, True, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(0.8), Inches(2.5), Inches(5), Inches(0.8),
                 'Retention with multimedia\nvs 10% with text alone', 14, TEXT_GRAY, False, PP_ALIGN.CENTER)

    add_shape_bg(slide, Inches(0.5), Inches(4.2), Inches(5.5), Inches(2.5), RGBColor(0x30, 0x15, 0x20), ACCENT_RED)
    add_text_box(slide, Inches(0.8), Inches(4.4), Inches(5), Inches(0.8), '1200%', 48, ACCENT_RED, True, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(0.8), Inches(5.4), Inches(5), Inches(0.8),
                 'More shares generated by video\nvs text + images', 14, TEXT_GRAY, False, PP_ALIGN.CENTER)

    # Dual Coding box (right)
    add_shape_bg(slide, Inches(6.5), Inches(1.3), Inches(6.3), Inches(5.4), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(6.8), Inches(1.5), Inches(5.7), Inches(0.5),
                 'Dual Coding Theory', 24, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(6.8), Inches(2.2), Inches(5.7), Inches(4),
                    ['Visual Channel — Processes images, animations, video',
                     'Verbal Channel — Processes narration, text, audio',
                     'When both channels activate simultaneously, retention improves significantly',
                     'Same principle as Mayer\'s CTML applied to advertising'], 16, TEXT_WHITE, ACCENT_RED)

    # ========== SLIDE 6: PIPELINE ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'The Multimedia Advertising Pipeline', 36, ACCENT_CYAN, True)
    add_text_box(slide, Inches(0.5), Inches(1.1), Inches(12), Inches(0.5),
                 'From concept to consumer — how multimedia flows through advertising systems.', 18, TEXT_WHITE)
    
    # Flow steps
    steps = [
        ('Capture', 'Camera · Mic', ACCENT_RED),
        ('Edit', 'Premiere · AE', RGBColor(0x0f, 0x34, 0x60)),
        ('Compress', 'JPEG · MPEG', RGBColor(0x53, 0x34, 0x83)),
        ('Distribute', 'CDN · Ads', RGBColor(0x0f, 0x34, 0x60)),
        ('Display', 'Screen · AR', ACCENT_RED),
    ]
    x_start = Inches(0.5)
    for i, (label, sub, color) in enumerate(steps):
        x = x_start + Inches(i * 2.6)
        add_shape_bg(slide, x, Inches(2.2), Inches(2.2), Inches(1.5), color)
        add_text_box(slide, x, Inches(2.4), Inches(2.2), Inches(0.6), label, 20, TEXT_WHITE, True, PP_ALIGN.CENTER)
        add_text_box(slide, x, Inches(3.0), Inches(2.2), Inches(0.5), sub, 13, TEXT_GRAY, False, PP_ALIGN.CENTER)
        if i < 4:
            add_text_box(slide, x + Inches(2.2), Inches(2.5), Inches(0.4), Inches(0.5), '→', 28, ACCENT_CYAN, True, PP_ALIGN.CENTER)

    # Syllabus link box
    add_shape_bg(slide, Inches(0.5), Inches(4.5), Inches(12.3), Inches(2.3), BOX_BG, ACCENT_GOLD)
    add_text_box(slide, Inches(0.8), Inches(4.7), Inches(11.7), Inches(0.4),
                 'Syllabus Link', 20, ACCENT_GOLD, True)
    add_text_box(slide, Inches(0.8), Inches(5.3), Inches(11.7), Inches(1.2),
                 'This pipeline maps directly to the course\'s Components of a Multimedia System:\nCapture Devices → Storage → Communication Networks → Computer Systems → Display Devices.', 16, TEXT_WHITE)

    # ========== SLIDE 7: DOOH ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Application 1: Digital Out-of-Home (DOOH)', 36, ACCENT_CYAN, True)
    add_text_box(slide, Inches(0.5), Inches(1.1), Inches(12), Inches(0.6),
                 'DOOH replaces static billboards with dynamic, network-connected digital screens.', 18, TEXT_WHITE)
    
    # Two boxes
    add_shape_bg(slide, Inches(0.5), Inches(1.9), Inches(5.8), Inches(3.5), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(0.8), Inches(2.1), Inches(5.2), Inches(0.4), 'How It Works', 22, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(0.8), Inches(2.7), Inches(5.2), Inches(2.5),
                    ['Centralized CMS pushes content remotely',
                     'Content rotates: video, animation, time-based',
                     'Sensors trigger context-aware ads (weather, traffic)'], 16, TEXT_WHITE, ACCENT_RED)

    add_shape_bg(slide, Inches(7), Inches(1.9), Inches(5.8), Inches(3.5), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(7.3), Inches(2.1), Inches(5.2), Inches(0.4), 'Real-World Examples', 22, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(7.3), Inches(2.7), Inches(5.2), Inches(2.5),
                    ['Times Square, NYC — 238 digital billboards',
                     'Piccadilly Circus — Curved LED with live data',
                     'Airport Signage — Ads based on destinations'], 16, TEXT_WHITE, ACCENT_RED)

    # Stat
    add_shape_bg(slide, Inches(3), Inches(5.7), Inches(7), Inches(1.3), RGBColor(0x30, 0x15, 0x20), ACCENT_RED)
    add_text_box(slide, Inches(3.3), Inches(5.8), Inches(6.4), Inches(0.5), '$26.2B', 36, ACCENT_RED, True, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(3.3), Inches(6.4), Inches(6.4), Inches(0.4),
                 'Global DOOH market projected by 2027', 13, TEXT_GRAY, False, PP_ALIGN.CENTER)

    # ========== SLIDE 8: INTERACTIVE ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Application 2: Interactive & Web-Based Campaigns', 34, ACCENT_CYAN, True)
    
    # Three columns
    cols_data = [
        ('Social Media', ['Instagram Reels & Stories', 'TikTok native ads', 'Carousel: image + text']),
        ('Web Experiences', ['Parallax scrolling pages', 'Embedded video backgrounds', 'Microinteractions on hover']),
        ('Gamification', ['"Advergames" — branded games', 'Spin-the-wheel discounts', 'Increases dwell time 3–5×']),
    ]
    for i, (title, items) in enumerate(cols_data):
        x = Inches(0.5 + i * 4.3)
        add_shape_bg(slide, x, Inches(1.3), Inches(3.9), Inches(5.5), BOX_BG, ACCENT_CYAN)
        add_text_box(slide, x + Inches(0.3), Inches(1.5), Inches(3.3), Inches(0.4), title, 22, ACCENT_GOLD, True)
        add_bullet_list(slide, x + Inches(0.3), Inches(2.2), Inches(3.3), Inches(3.5), items, 15, TEXT_WHITE, ACCENT_RED)

    # ========== SLIDE 9: AR/VR ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Application 3: AR & VR in Product Marketing', 36, ACCENT_CYAN, True)
    
    add_shape_bg(slide, Inches(0.5), Inches(1.3), Inches(5.8), Inches(4.2), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(0.8), Inches(1.5), Inches(5.2), Inches(0.4), 'Augmented Reality (AR)', 22, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(5.2), Inches(3),
                    ['Sephora Virtual Artist — Try-on makeup via camera + AI',
                     'IKEA Place — 3D furniture in your room via ARKit',
                     'Snapchat Lenses — Taco Bell: 224M views in 1 day'], 15, TEXT_WHITE, ACCENT_RED)

    add_shape_bg(slide, Inches(7), Inches(1.3), Inches(5.8), Inches(4.2), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(7.3), Inches(1.5), Inches(5.2), Inches(0.4), 'Virtual Reality (VR)', 22, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(7.3), Inches(2.1), Inches(5.2), Inches(3),
                    ['Audi VR Experience — Virtual test drives',
                     'Volvo Reality — VR app via Google Cardboard',
                     'Real Estate — 360° walkthroughs pre-construction'], 15, TEXT_WHITE, ACCENT_RED)

    add_shape_bg(slide, Inches(3), Inches(5.8), Inches(7), Inches(1.2), RGBColor(0x30, 0x15, 0x20), ACCENT_RED)
    add_text_box(slide, Inches(3.3), Inches(5.9), Inches(6.4), Inches(0.5), '$12.6B', 36, ACCENT_RED, True, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(3.3), Inches(6.4), Inches(6.4), Inches(0.4),
                 'AR/VR market in marketing & retail by 2025', 13, TEXT_GRAY, False, PP_ALIGN.CENTER)

    # ========== SLIDE 10: CASE STUDY ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Case Study: Coca-Cola "Share a Coke"', 36, ACCENT_CYAN, True)
    
    # Left - overview
    add_shape_bg(slide, Inches(0.5), Inches(1.2), Inches(7.5), Inches(2.2), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(0.8), Inches(1.3), Inches(7), Inches(0.4), 'Campaign Overview', 20, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(0.8), Inches(1.9), Inches(7), Inches(1.3),
                    ['Year: 2011 (Australia), expanded globally 2014',
                     'Concept: Replace logo with 250 popular names on bottles',
                     'Objective: Reconnect with millennials through personalization'], 14, TEXT_WHITE, ACCENT_RED)

    # MM elements table
    rows2, cols2 = 6, 2
    t2 = slide.shapes.add_table(rows2, cols2, Inches(0.5), Inches(3.7), Inches(7.5), Inches(3.3))
    tbl2 = t2.table
    tbl2.columns[0].width = Inches(2)
    tbl2.columns[1].width = Inches(5.5)
    mm_data = [
        ('Medium', 'Application'),
        ('Graphics', 'Personalized label design'),
        ('Video', 'TV commercials + YouTube series'),
        ('Audio', 'Jingle + voice-over narration'),
        ('Animation', 'Social media GIFs and motion graphics'),
        ('Interactivity', 'Online name-search tool + social sharing'),
    ]
    for r, (a, b) in enumerate(mm_data):
        for c, val in enumerate([a, b]):
            cell = tbl2.cell(r, c)
            cell.text = val
            for p in cell.text_frame.paragraphs:
                p.font.size = Pt(13)
                p.font.name = 'Segoe UI'
                if r == 0:
                    p.font.color.rgb = ACCENT_CYAN
                    p.font.bold = True
                elif c == 0:
                    p.font.color.rgb = ACCENT_CYAN
                    p.font.bold = True
                else:
                    p.font.color.rgb = TEXT_WHITE
            cell.fill.solid()
            cell.fill.fore_color.rgb = RGBColor(0x0f, 0x34, 0x60) if r == 0 else RGBColor(0x1e, 0x20, 0x33)

    # Right - stats
    stats = [
        ('+2.5%', 'Increase in total US sales'),
        ('500K+', 'Photos shared #ShareACoke'),
        ('25M+', 'New Facebook followers gained'),
    ]
    for i, (num, label) in enumerate(stats):
        y = Inches(1.2 + i * 2)
        add_shape_bg(slide, Inches(8.5), y, Inches(4.3), Inches(1.6), RGBColor(0x30, 0x15, 0x20), ACCENT_RED)
        add_text_box(slide, Inches(8.8), y + Inches(0.1), Inches(3.7), Inches(0.7), num, 36, ACCENT_RED, True, PP_ALIGN.CENTER)
        add_text_box(slide, Inches(8.8), y + Inches(0.9), Inches(3.7), Inches(0.5), label, 13, TEXT_GRAY, False, PP_ALIGN.CENTER)

    # ========== SLIDE 11: CHALLENGES ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Challenges — Infrastructure & Nepal Context', 34, ACCENT_CYAN, True)
    
    add_shape_bg(slide, Inches(0.5), Inches(1.3), Inches(5.8), Inches(5.5), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(0.8), Inches(1.5), Inches(5.2), Inches(0.4), 'Global Challenges', 22, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(0.8), Inches(2.1), Inches(5.2), Inches(4.2),
                    ['Bandwidth — Video ads need 5+ Mbps',
                     'Platform Fragmentation — Mobile, desktop, tablet, TV',
                     'Ad Fatigue — 65–80% of digital ads are skipped',
                     'Production Cost — 3D animation remains expensive'], 15, TEXT_WHITE, ACCENT_RED)

    add_shape_bg(slide, Inches(7), Inches(1.3), Inches(5.8), Inches(5.5), BOX_BG, ACCENT_RED)
    add_text_box(slide, Inches(7.3), Inches(1.5), Inches(5.2), Inches(0.4), 'Nepal-Specific Context', 22, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(7.3), Inches(2.1), Inches(5.2), Inches(4.2),
                    ['Internet: 55.8% penetration (2025)',
                     'Urban 65% vs Rural 22% connectivity',
                     'Speed: 20 Mbps avg vs 85 Mbps global',
                     '86% 4G mobile — ads must be mobile-first'], 15, TEXT_WHITE, ACCENT_RED)

    # ========== SLIDE 12: SWOC ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'SWOC Analysis — Multimedia in Marketing', 34, ACCENT_CYAN, True)
    
    swoc = [
        ('Strengths', RGBColor(0x00, 0xff, 0x88), ['Higher engagement than static', 'Multi-sensory recall', 'Shareable across platforms', 'Measurable (CTR, views)']),
        ('Weaknesses', ACCENT_RED, ['High production cost', 'Requires skilled workforce', 'Bandwidth-dependent', 'Platform-specific formatting']),
        ('Opportunities', ACCENT_GOLD, ['AI personalized ads', 'AR/VR experiences', '5G real-time streaming', 'Nepal mobile-first growth']),
        ('Challenges', TEXT_GRAY, ['Digital divide', 'Ad-blocker adoption', 'Privacy regulations', 'Content oversaturation']),
    ]
    border_colors = [RGBColor(0x00, 0xff, 0x88), ACCENT_RED, ACCENT_GOLD, TEXT_GRAY]
    
    for i, (title, color, items) in enumerate(swoc):
        col = i % 2
        row = i // 2
        x = Inches(0.5 + col * 6.5)
        y = Inches(1.2 + row * 3.1)
        add_shape_bg(slide, x, y, Inches(6), Inches(2.8), BOX_BG, border_colors[i])
        add_text_box(slide, x + Inches(0.3), y + Inches(0.2), Inches(5.4), Inches(0.4), title, 22, color, True)
        add_bullet_list(slide, x + Inches(0.3), y + Inches(0.8), Inches(5.4), Inches(1.8), items, 14, TEXT_WHITE, color)

    # ========== SLIDE 13: FUTURE TRENDS ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Future Trends', 36, ACCENT_CYAN, True)
    
    trends = [
        ('01 · AI-Driven Ads', 'Generative AI creates personalized video ads at scale. DCO assembles ad variants in real-time based on user data.'),
        ('02 · Holographic Displays', '3D volumetric projections without screens. Retail stores use holographic showcases. Mainstream by 2030.'),
        ('03 · Programmatic Audio', 'Dynamic ad insertion in podcasts and streaming. Ads assembled on-the-fly using TTS and contextual targeting.'),
    ]
    for i, (title, desc) in enumerate(trends):
        x = Inches(0.5 + i * 4.3)
        add_shape_bg(slide, x, Inches(1.2), Inches(3.9), Inches(4), BOX_BG, ACCENT_CYAN)
        add_text_box(slide, x + Inches(0.3), Inches(1.4), Inches(3.3), Inches(0.4), title, 20, ACCENT_GOLD, True)
        add_text_box(slide, x + Inches(0.3), Inches(2.1), Inches(3.3), Inches(2.8), desc, 15, TEXT_WHITE)

    # Market stat
    add_shape_bg(slide, Inches(0.5), Inches(5.5), Inches(12.3), Inches(1.5), BOX_BG, ACCENT_GOLD)
    add_text_box(slide, Inches(0.8), Inches(5.7), Inches(11.7), Inches(1),
                 'Global Market: Digital advertising projected to reach $786B by 2026, with multimedia formats (video + interactive) accounting for over 60% of total ad spend.', 16, TEXT_WHITE)

    # ========== SLIDE 14: SUMMARY ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide)
    add_text_box(slide, Inches(0.5), Inches(0.3), Inches(12), Inches(0.7),
                 'Summary', 36, ACCENT_CYAN, True)
    
    add_shape_bg(slide, Inches(0.5), Inches(1.2), Inches(12.3), Inches(4.5), BOX_BG, ACCENT_CYAN)
    add_text_box(slide, Inches(0.8), Inches(1.4), Inches(11.7), Inches(0.4), 'Key Takeaways', 22, ACCENT_GOLD, True)
    add_bullet_list(slide, Inches(0.8), Inches(2.0), Inches(11.7), Inches(3.5),
                    ['Multimedia marketing integrates text, graphics, audio, video, and animation for engaging brand experiences',
                     'Satisfies all 4 characteristics of a multimedia system: computer-controlled, integrated, digital, interactive',
                     'Dual Coding Theory explains 6.5× better retention with multi-sensory content',
                     'Applications: DOOH, Social Media, Web Experiences, AR/VR, Gamification',
                     'Nepal context: opportunity (mobile-first) + challenge (digital divide, bandwidth)',
                     'Future: AI personalization, immersive 3D, programmatic delivery'], 16, TEXT_WHITE, ACCENT_RED)

    add_shape_bg(slide, Inches(2), Inches(6), Inches(9), Inches(1), BOX_BG, ACCENT_RED)
    add_text_box(slide, Inches(2.3), Inches(6.1), Inches(8.4), Inches(0.7),
                 '"The medium is not just the message — it is the experience."', 20, TEXT_WHITE, True, PP_ALIGN.CENTER)


    # ========== SLIDE 16: THANK YOU ==========
    slide = prs.slides.add_slide(blank_layout)
    set_slide_bg(slide, RGBColor(0x0f, 0x34, 0x60))
    add_shape_bg(slide, Inches(0), Inches(3.2), SLIDE_WIDTH, Pt(4), ACCENT_RED)
    
    add_text_box(slide, Inches(1), Inches(2), Inches(11), Inches(1),
                 'Thank You!', 48, ACCENT_RED, True, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1), Inches(3.5), Inches(11), Inches(0.6),
                 'Questions & Discussion', 24, ACCENT_CYAN, False, PP_ALIGN.CENTER)
    add_text_box(slide, Inches(1), Inches(5), Inches(11), Inches(0.8),
                 'Multimedia Computing (CSC319)\nCase Study: Multimedia in Marketing & Advertising', 14, TEXT_GRAY, False, PP_ALIGN.CENTER)

    return prs

if __name__ == '__main__':
    prs = create_presentation()
    output = sys.argv[1] if len(sys.argv) > 1 else 'Multimedia_in_Marketing.pptx'
    prs.save(output)
    print(f'Successfully created: {output}')
