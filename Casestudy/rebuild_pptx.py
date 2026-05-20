"""
Rebuild Multimedia_in_Marketing presentation as 12 slides.
FIXED: Properly handles dark backgrounds (#1A1A2E) inside cSld element.
"""
import sys
sys.stdout.reconfigure(encoding='utf-8')

from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE
from copy import deepcopy
from pptx.oxml.ns import qn
from lxml import etree

SRC = 'Multimedia_in_Marketing_v4.pptx'
DST = 'Multimedia_in_Marketing_new.pptx'

# Colors — greyish semi-dark theme (comfortable viewing)
C_ACCENT = RGBColor(0xF0, 0x82, 0x6D)  # soft coral
C_CYAN   = RGBColor(0x7E, 0xC8, 0xE3)  # soft sky blue titles
C_WHITE  = RGBColor(0xFF, 0xFF, 0xFF)  # white body text
C_BOX    = RGBColor(0x50, 0x58, 0x70)  # lighter grey-blue box
C_STAT   = RGBColor(0x5A, 0x48, 0x58)  # muted mauve stat box
BG_COLOR = '404756'  # slate grey background
C_CITE  = RGBColor(0xA0, 0xA0, 0xB0)  # soft cite grey
FONT = 'Segoe UI'

def set_slide_bg(slide, color_hex=BG_COLOR):
    """Set solid background color on a slide inside cSld element."""
    cSld = slide.element.find(qn('p:cSld'))
    # Remove existing bg if any
    existing_bg = cSld.find(qn('p:bg'))
    if existing_bg is not None:
        cSld.remove(existing_bg)
    # Create bg element
    bg_xml = f'''<p:bg xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
                       xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
      <p:bgPr>
        <a:solidFill>
          <a:srgbClr val="{color_hex}"/>
        </a:solidFill>
        <a:effectLst/>
      </p:bgPr>
    </p:bg>'''
    bg_elem = etree.fromstring(bg_xml)
    cSld.insert(0, bg_elem)

def add_title(slide, text, left=457200, top=274320, width=10972800, height=640080):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.LEFT
    run = p.add_run(); run.text = text
    run.font.name = FONT; run.font.size = Pt(36); run.font.bold = True
    run.font.color.rgb = C_CYAN

def add_subtitle(slide, text, left, top, width=6400800, height=365760):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame; tf.word_wrap = True
    run = tf.paragraphs[0].add_run(); run.text = text
    run.font.name = FONT; run.font.size = Pt(22); run.font.bold = True
    run.font.color.rgb = C_WHITE

def add_body(slide, text, left, top, width, height, size=14, color=None):
    if color is None: color = C_WHITE
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame; tf.word_wrap = True
    for i, line in enumerate(text.strip().split('\n')):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        line = line.strip()
        if line.startswith('● '):
            parts = line[2:].split(' — ', 1)
            if len(parts) == 2:
                r1 = p.add_run(); r1.text = '● ' + parts[0]
                r1.font.name = FONT; r1.font.size = Pt(size)
                r1.font.bold = True; r1.font.color.rgb = C_ACCENT
                r2 = p.add_run(); r2.text = ' — ' + parts[1]
                r2.font.name = FONT; r2.font.size = Pt(size)
                r2.font.color.rgb = color
            else:
                r = p.add_run(); r.text = line
                r.font.name = FONT; r.font.size = Pt(size)
                r.font.color.rgb = color
        else:
            r = p.add_run(); r.text = line
            r.font.name = FONT; r.font.size = Pt(size)
            r.font.color.rgb = color

def add_rect(slide, left, top, width, height, fill=None):
    if fill is None: fill = C_BOX
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid(); shape.fill.fore_color.rgb = fill
    shape.line.fill.background()

def add_stat(slide, stat, desc, left, top, w=3931920, h=1280160, fill=None):
    if fill is None: fill = C_STAT
    add_rect(slide, left, top, w, h, fill)
    tb1 = slide.shapes.add_textbox(left+274320, top+91440, w-548640, 548640)
    tf1 = tb1.text_frame; tf1.word_wrap = True
    p1 = tf1.paragraphs[0]; p1.alignment = PP_ALIGN.CENTER
    r1 = p1.add_run(); r1.text = stat
    r1.font.name = FONT; r1.font.size = Pt(32); r1.font.bold = True
    r1.font.color.rgb = C_ACCENT
    tb2 = slide.shapes.add_textbox(left+274320, top+640080, w-548640, 457200)
    tf2 = tb2.text_frame; tf2.word_wrap = True
    p2 = tf2.paragraphs[0]; p2.alignment = PP_ALIGN.CENTER
    r2 = p2.add_run(); r2.text = desc
    r2.font.name = FONT; r2.font.size = Pt(14); r2.font.color.rgb = C_WHITE

def add_citation(slide, text, left=457200, top=6583680, width=11247120, height=274320):
    """Add small source citation text at the bottom of a slide."""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame; tf.word_wrap = True
    r = tf.paragraphs[0].add_run(); r.text = text
    r.font.name = FONT; r.font.size = Pt(8); r.font.color.rgb = C_CITE
    r.font.italic = True

def copy_slide_from(src_prs, src_idx, dst_prs, layout):
    """Copy a slide including its background."""
    src_slide = src_prs.slides[src_idx]
    new_slide = dst_prs.slides.add_slide(layout)
    # Remove default placeholders
    for sp in list(new_slide.shapes):
        sp._element.getparent().remove(sp._element)
    # Copy shapes
    for sp in src_slide.shapes:
        new_slide.shapes._spTree.append(deepcopy(sp._element))
    # Copy background from source cSld to dest cSld
    src_cSld = src_slide.element.find(qn('p:cSld'))
    src_bg = src_cSld.find(qn('p:bg')) if src_cSld is not None else None
    if src_bg is not None:
        dst_cSld = new_slide.element.find(qn('p:cSld'))
        old_bg = dst_cSld.find(qn('p:bg'))
        if old_bg is not None:
            dst_cSld.remove(old_bg)
        dst_cSld.insert(0, deepcopy(src_bg))
    return new_slide

def fix_text_colors(slide):
    """Force explicit colors on copied slides' text runs."""
    for s in slide.shapes:
        if not s.has_text_frame: continue
        for p in s.text_frame.paragraphs:
            for r in p.runs:
                if r.font.color is not None and r.font.color.rgb is not None:
                    c = r.font.color.rgb
                    # White/near-white → pure white
                    if c in (RGBColor(0xFF,0xFF,0xFF),
                             RGBColor(0xEE,0xEE,0xEE),
                             RGBColor(0xDD,0xDD,0xDD)):
                        r.font.color.rgb = C_WHITE
                    # Any cyan/teal variants → new title color
                    elif c in (RGBColor(0x00,0xFF,0xF5),
                               RGBColor(0x4D,0xD8,0xE0)):
                        r.font.color.rgb = C_CYAN
                    # Any old accent variants → new accent
                    elif c in (RGBColor(0xE9,0x45,0x60),
                               RGBColor(0xFF,0x5C,0x7A),
                               RGBColor(0xC0,0x2A,0x42)):
                        r.font.color.rgb = C_ACCENT
                elif r.font.color is None or r.font.color.type is None:
                    r.font.color.rgb = C_WHITE
                if r.font.name is None:
                    r.font.name = FONT

def new_slide_with_bg(dst_prs, layout, bg_color=BG_COLOR):
    """Create a new blank slide with light background."""
    slide = dst_prs.slides.add_slide(layout)
    set_slide_bg(slide, bg_color)
    return slide

def fix_shape_fills(slide):
    """Convert old shape fills to new theme."""
    old_fills = [
        RGBColor(0x22,0x25,0x3A), RGBColor(0x30,0x15,0x20),
        RGBColor(0x1A,0x1A,0x2E), RGBColor(0x16,0x21,0x3E),
        RGBColor(0xD0,0xD6,0xE0), RGBColor(0xBF,0xC8,0xD6),
        RGBColor(0x32,0x3A,0x5C), RGBColor(0x3D,0x28,0x38),
    ]
    for s in slide.shapes:
        if s.shape_type == MSO_SHAPE.ROUNDED_RECTANGLE or hasattr(s, 'fill'):
            try:
                if s.fill.type is not None and s.fill.fore_color.rgb in old_fills:
                    s.fill.solid()
                    s.fill.fore_color.rgb = C_BOX
            except: pass


# ══════════ BUILD ══════════
src = Presentation(SRC)
dst = Presentation(SRC)

# Remove ALL slides from dst
sldIdLst = dst.slides._sldIdLst
for sld in list(sldIdLst):
    rId = sld.get(qn('r:id'))
    dst.part.drop_rel(rId)
    sldIdLst.remove(sld)

blank = dst.slide_layouts[6]

# ═══ SLIDE 1: Title (copy from original 0) ═══
s = copy_slide_from(src, 0, dst, blank)
set_slide_bg(s)
fix_text_colors(s)
fix_shape_fills(s)
print('  ✓ Slide 1: Title')

# ═══ SLIDE 2: Outline (copy from original 1, modify) ═══
s = copy_slide_from(src, 1, dst, blank)
for sh in s.shapes:
    if not sh.has_text_frame: continue
    txt = sh.text_frame.text
    if 'What is Multimedia' in txt:
        tf = sh.text_frame
        for p in tf.paragraphs:
            for r in p.runs: r.text = ''
        r = tf.paragraphs[0].add_run(); r.text = '● What is Multimedia Marketing?'
        r.font.name = FONT; r.font.size = Pt(18); r.font.color.rgb = C_WHITE
        if len(tf.paragraphs) > 1:
            r = tf.paragraphs[1].add_run(); r.text = '● Why Multimedia Works — Cognitive Basis'
            r.font.name = FONT; r.font.size = Pt(18); r.font.color.rgb = C_WHITE
        if len(tf.paragraphs) > 2:
            r = tf.paragraphs[2].add_run(); r.text = '● Applications Overview'
            r.font.name = FONT; r.font.size = Pt(18); r.font.color.rgb = C_WHITE
    elif 'Digital Out-of-Home' in txt:
        tf = sh.text_frame
        for p in tf.paragraphs:
            for r in p.runs: r.text = ''
        r = tf.paragraphs[0].add_run(); r.text = '● International Case: Coca-Cola "Share a Coke"'
        r.font.name = FONT; r.font.size = Pt(18); r.font.color.rgb = C_WHITE
        if len(tf.paragraphs) > 1:
            r = tf.paragraphs[1].add_run(); r.text = '● National Case: Daraz Nepal "11.11"'
            r.font.name = FONT; r.font.size = Pt(18); r.font.color.rgb = C_WHITE
        if len(tf.paragraphs) > 2:
            r = tf.paragraphs[2].add_run(); r.text = '● Comparative Analysis & Challenges'
            r.font.name = FONT; r.font.size = Pt(18); r.font.color.rgb = C_WHITE
        for i in range(3, len(tf.paragraphs)):
            for r in tf.paragraphs[i].runs: r.text = ''
    elif 'Part B' in txt:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if 'Part B' in r.text: r.text = 'Part B: Case Studies & Analysis'
fix_text_colors(s)
fix_shape_fills(s)
set_slide_bg(s)
print('  ✓ Slide 2: Outline')

# ═══ SLIDE 3: What is MM Marketing (copy original 2) ═══
s = copy_slide_from(src, 2, dst, blank)
set_slide_bg(s)
fix_text_colors(s)
fix_shape_fills(s)
print('  ✓ Slide 3: What is Multimedia Marketing')

# ═══ SLIDE 4: Why MM Works — merged ═══
s4 = new_slide_with_bg(dst, blank)
add_title(s4, 'Why Multimedia Works — Cognitive & Elements')
add_rect(s4, 457200, 1097280, 5486400, 5303520)
add_subtitle(s4, 'The 5 Core Media Elements', 731520, 1188720, 5029200)
add_body(s4,
    '● Text — Headlines, CTAs, product descriptions\n'
    '● Graphics — Logos, infographics, brand imagery\n'
    '● Audio — Jingles, voiceovers, podcast ads\n'
    '● Video — Commercials, reels, live streams\n'
    '● Animation — Motion graphics, GIFs, 3D renders',
    731520, 1645920, 5029200, 4389120, 16)
add_rect(s4, 6217920, 1097280, 5486400, 2560320)
add_subtitle(s4, 'Dual Coding Theory', 6492240, 1188720, 5029200)
add_body(s4,
    '● Visual Channel — Images, video, animation\n'
    '● Verbal Channel — Text, narration, audio\n'
    '● Both channels → 6.5× better retention\n'
    '● Basis of Mayer\'s CTML in advertising',
    6492240, 1645920, 5029200, 1828800, 15)
add_stat(s4, '65%', 'Retention with multimedia\nvs 10% with text alone', 6217920, 3931920, 2651760, 1463040)
add_stat(s4, '1200%', 'More shares from video\nvs text + images', 9144000, 3931920, 2651760, 1463040)
add_rect(s4, 6217920, 5669280, 5486400, 731520, C_STAT)
add_body(s4, 'Multi-sensory content activates both cognitive channels, making multimedia ads significantly more memorable.',
    6492240, 5760720, 5029200, 548640, 13)
add_citation(s4, 'Sources: Medina, Brain Rules (2014); Mayer, Multimedia Learning (2009); Brightcove Video Marketing Report (2018)')
print('  ✓ Slide 4: Why Multimedia Works')

# ═══ SLIDE 5: Applications Overview ═══
s5 = new_slide_with_bg(dst, blank)
add_title(s5, 'Applications of Multimedia in Marketing')
add_rect(s5, 457200, 1097280, 3657600, 5303520)
add_subtitle(s5, 'Digital Out-of-Home', 640080, 1188720, 3291840)
add_body(s5, '● Dynamic digital billboards\n● Context-aware ads (weather, time)\n● Times Square: 238 screens\n● $26.2B global market by 2027',
    640080, 1645920, 3291840, 4389120, 15)
add_rect(s5, 4297680, 1097280, 3657600, 5303520)
add_subtitle(s5, 'Interactive & Web', 4480560, 1188720, 3291840)
add_body(s5, '● Instagram Reels & TikTok ads\n● Parallax web experiences\n● Gamification ("advergames")\n● Dwell time increases 3–5×',
    4480560, 1645920, 3291840, 4389120, 15)
add_rect(s5, 8138160, 1097280, 3657600, 5303520)
add_subtitle(s5, 'AR & VR Marketing', 8321040, 1188720, 3291840)
add_body(s5, '● IKEA Place: 3D furniture in room\n● Sephora: Virtual makeup try-on\n● VR test drives (Audi, Volvo)\n● $12.6B market by 2025',
    8321040, 1645920, 3291840, 4389120, 15)
add_citation(s5, 'Sources: Grand View Research DOOH Report (2023); Times Square Alliance; Statista AR/VR Market (2023); IKEA, Sephora press releases')
print('  ✓ Slide 5: Applications Overview')

# ═══ SLIDE 6: Coca-Cola Overview ═══
s6 = new_slide_with_bg(dst, blank)
add_title(s6, 'International Case: Coca-Cola "Share a Coke"')
add_rect(s6, 457200, 1097280, 6858000, 2468880)
add_subtitle(s6, 'Campaign Overview', 731520, 1188720, 6400800)
add_body(s6,
    '● Launched in Australia (2011), expanded globally by 2014\n'
    '● Replaced Coca-Cola logo with 250 popular first names\n'
    '● Objective: Reconnect with millennials via personalization\n'
    '● Physical bottles + digital campaigns + social media',
    731520, 1645920, 6400800, 1737360, 16)
add_rect(s6, 457200, 3840480, 6858000, 2560320)
add_subtitle(s6, 'Multimedia Elements Used', 731520, 3931920, 6400800)
add_body(s6,
    '● Text — Personalized names on bottles\n'
    '● Graphics — Custom labels, social media graphics\n'
    '● Video — TV ads, YouTube, user-generated content\n'
    '● Interactive — ShareACoke.com custom bottles\n'
    '● Social Media — #ShareACoke on all platforms',
    731520, 4389120, 6400800, 1828800, 15)
add_stat(s6, '+2.5%', 'Increase in US sales\nafter decade of decline', 7772400, 1097280, 3931920, 1463040)
add_stat(s6, '500K+', 'Photos shared with\n#ShareACoke hashtag', 7772400, 2743200, 3931920, 1463040)
add_stat(s6, '25M+', 'New Facebook followers\ngained during campaign', 7772400, 4389120, 3931920, 1463040)
add_citation(s6, 'Sources: WSJ "Coca-Cola Sales Rise" (2014); Coca-Cola Company Annual Report (2014); Ogilvy Case Study')
print('  ✓ Slide 6: Coca-Cola Overview')

# ═══ SLIDE 7: Coca-Cola Breakdown ═══
s7 = new_slide_with_bg(dst, blank)
add_title(s7, 'Coca-Cola — Strategy Breakdown')
add_rect(s7, 457200, 1097280, 5486400, 3200400)
add_subtitle(s7, 'Media Integration Strategy', 731520, 1188720, 5029200)
add_body(s7,
    '● Physical → Digital — Bottles drove online sharing\n'
    '● UGC Loop — Consumers became content creators\n'
    '● Cross-Platform — TV, web, social, point-of-sale\n'
    '● Personalization — Data-driven name selection\n'
    '● Emotional Hook — Personal identity = brand love',
    731520, 1645920, 5029200, 2560320, 15)
add_rect(s7, 457200, 4571520, 5486400, 1828800)
add_subtitle(s7, 'Key Lessons', 731520, 4663000, 5029200)
add_body(s7,
    '● Multimedia bridges physical and digital marketing\n'
    '● User-generated content amplifies reach 10×\n'
    '● Personalization creates emotional brand connection',
    731520, 5120640, 5029200, 1097280, 15)
add_rect(s7, 6217920, 1097280, 5486400, 3200400)
add_subtitle(s7, 'Global Impact', 6492240, 1188720, 5029200)
add_body(s7,
    '● 80+ countries adopted the campaign\n'
    '● 150M+ personalized bottles sold\n'
    '● Most awarded campaign at Cannes Lions 2012\n'
    '● Reversed decade-long decline in consumption\n'
    '● Textbook multimedia marketing integration',
    6492240, 1645920, 5029200, 2560320, 15)
add_stat(s7, '80+', 'Countries ran\nthe campaign', 6217920, 4571520, 2651760, 1828800)
add_stat(s7, '150M+', 'Personalized\nbottles sold', 9144000, 4571520, 2651760, 1828800)
add_citation(s7, 'Sources: Cannes Lions Archive (2012); Marketing Week "Share a Coke" analysis; Coca-Cola Journey blog')
print('  ✓ Slide 7: Coca-Cola Breakdown')

# ═══ SLIDE 8: Daraz Nepal Overview ═══
s8 = new_slide_with_bg(dst, blank)
add_title(s8, 'National Case: Daraz Nepal "11.11" Campaign')
add_rect(s8, 457200, 1097280, 6858000, 2468880)
add_subtitle(s8, 'Campaign Overview', 731520, 1188720, 6400800)
add_body(s8,
    '● Daraz: Nepal\'s largest e-commerce (Alibaba Group)\n'
    '● 11.11 "Mega Sale" launched in Nepal in 2018\n'
    '● Objective: Drive mass adoption of online shopping\n'
    '● Multi-channel multimedia blitz across all platforms',
    731520, 1645920, 6400800, 1737360, 16)
add_rect(s8, 457200, 3840480, 6858000, 2560320)
add_subtitle(s8, 'Multimedia Elements Used', 731520, 3931920, 6400800)
add_body(s8,
    '● Video — TV ads, YouTube pre-rolls, TikTok content\n'
    '● Social Media — FB, IG, TikTok with influencers\n'
    '● Audio — Radio ads, app notification sounds\n'
    '● Interactive — Countdown timers, spin-the-wheel\n'
    '● Graphics — Banners, SMS blasts, email campaigns',
    731520, 4389120, 6400800, 1828800, 15)
add_stat(s8, '80×', 'Sales vs average day\nduring 11.11 campaign', 7772400, 1097280, 3931920, 1463040)
add_stat(s8, '10M+', 'App downloads in Nepal\n(mobile-first strategy)', 7772400, 2743200, 3931920, 1463040)
add_stat(s8, '86%', 'Users access via mobile\n(4G penetration Nepal)', 7772400, 4389120, 3931920, 1463040)
add_citation(s8, 'Sources: Daraz Group Annual Report (2023); Nepal Telecommunications Authority MIS Report (2023); Google Play Store data')
print('  ✓ Slide 8: Daraz Nepal Overview')

# ═══ SLIDE 9: Daraz Nepal Breakdown ═══
s9 = new_slide_with_bg(dst, blank)
add_title(s9, 'Daraz Nepal — Strategy Breakdown')
add_rect(s9, 457200, 1097280, 5486400, 3200400)
add_subtitle(s9, 'Multimedia Integration', 731520, 1188720, 5029200)
add_body(s9,
    '● Influencer Marketing — Nepali creators like\n'
    '  Sanjay Koirala, Shree Krishna Shrestha\n'
    '● Mobile-First — App optimized for low bandwidth\n'
    '● Push Notifications — Personalized deal alerts\n'
    '● eSewa Co-Campaign — "Rs 1 maa iPhone"',
    731520, 1645920, 5029200, 2560320, 15)
add_rect(s9, 457200, 4571520, 5486400, 1828800)
add_subtitle(s9, 'Nepal Context Adaptation', 731520, 4663000, 5029200)
add_body(s9,
    '● Nepali-language content for wider reach\n'
    '● Lightweight media for 20 Mbps avg speed\n'
    '● Cash-on-delivery trust via multimedia demos',
    731520, 5120640, 5029200, 1097280, 15)
add_rect(s9, 6217920, 1097280, 5486400, 3200400)
add_subtitle(s9, 'Impact & Results', 6492240, 1188720, 5029200)
add_body(s9,
    '● Transformed online shopping culture in Nepal\n'
    '● Enabled 50,000+ SMEs to sell online\n'
    '● Brand recognition across urban & rural Nepal\n'
    '● 11.11 = recognized annual shopping event\n'
    '● Proved multimedia viability in developing markets',
    6492240, 1645920, 5029200, 2560320, 15)
add_rect(s9, 6217920, 4571520, 5486400, 1828800)
add_subtitle(s9, 'Key Lessons', 6492240, 4663000, 5029200)
add_body(s9,
    '● Adapt multimedia to local infrastructure\n'
    '● Influencers amplify credibility locally\n'
    '● Mobile-first is essential for Nepal\'s market',
    6492240, 5120640, 5029200, 1097280, 15)
add_citation(s9, 'Sources: Daraz Nepal press releases; Speedtest Global Index Nepal (2023); IIDE Digital Marketing Case Study')
print('  ✓ Slide 9: Daraz Nepal Breakdown')

# ═══ SLIDE 10: Comparative Analysis ═══
s10 = new_slide_with_bg(dst, blank)
add_title(s10, 'Comparative Analysis — Coca-Cola vs Daraz Nepal')
add_rect(s10, 457200, 1097280, 5486400, 5303520)
add_subtitle(s10, 'Coca-Cola "Share a Coke"', 731520, 1188720, 5029200)
add_body(s10,
    '● Scope — Global (80+ countries)\n'
    '● Budget — Multi-million dollar production\n'
    '● Primary Media — Video, print, social, UGC\n'
    '● Strategy — Personalization + emotional appeal\n'
    '● Target — Millennials, global audience\n'
    '● Result — Reversed declining sales\n'
    '● Innovation — Physical-to-digital bridge',
    731520, 1645920, 5029200, 3657600, 16)
add_rect(s10, 6217920, 1097280, 5486400, 5303520)
add_subtitle(s10, 'Daraz Nepal "11.11"', 6492240, 1188720, 5029200)
add_body(s10,
    '● Scope — National (Nepal-focused)\n'
    '● Budget — Moderate, influencer-driven\n'
    '● Primary Media — Mobile, social, video, app\n'
    '● Strategy — Event-based urgency + deals\n'
    '● Target — Nepali online shoppers, youth\n'
    '● Result — 80× sales, e-commerce culture shift\n'
    '● Innovation — Mobile-first for low bandwidth',
    6492240, 1645920, 5029200, 3657600, 16)
add_rect(s10, 457200, 5486400, 11247120, 914400, C_STAT)
add_body(s10,
    'Common insight: Both succeeded by integrating multiple media types into a cohesive, audience-specific experience — multimedia marketing works at any scale.',
    731520, 5577840, 10698480, 640080, 15, C_WHITE)
print('  ✓ Slide 10: Comparative Analysis')

# ═══ SLIDE 11: Challenges (copy from original 10) ═══
s = copy_slide_from(src, 10, dst, blank)
set_slide_bg(s)
fix_text_colors(s)
fix_shape_fills(s)
print('  ✓ Slide 11: Challenges')

# ═══ SLIDE 12: Thank You (copy from original 14) ═══
s = copy_slide_from(src, 11, dst, blank)
set_slide_bg(s)
fix_text_colors(s)
fix_shape_fills(s)
print('  ✓ Slide 12: Thank You')

# ── Save ──
dst.save(DST)
print(f'\n✅ Saved: {DST} ({len(dst.slides)} slides)')
for i, slide in enumerate(dst.slides):
    for s in slide.shapes:
        if s.has_text_frame and len(s.text_frame.text.strip()) > 5:
            print(f'   Slide {i+1}: {s.text_frame.text.strip()[:65]}')
            break
