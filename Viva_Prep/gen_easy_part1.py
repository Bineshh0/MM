import os
CSS = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',sans-serif;background:#0a0a1a;color:#c8cad0;line-height:1.8;padding:24px}
.wrap{max-width:920px;margin:auto}
.hero{text-align:center;padding:36px 20px;background:linear-gradient(135deg,#0ea5e9,#8b5cf6,#ec4899);border-radius:20px;margin-bottom:36px}
.hero h1{font-size:2em;color:#fff;font-weight:700} .hero p{color:rgba(255,255,255,0.85);margin-top:6px}
.unit{background:linear-gradient(135deg,#1e1b4b,#172554);border:1px solid #312e81;border-radius:18px;padding:28px;margin:28px 0}
.unit-title{font-size:1.4em;font-weight:700;color:#a78bfa;margin-bottom:18px;padding-bottom:10px;border-bottom:2px solid #312e81}
.topic{background:rgba(15,15,35,0.7);border:1px solid rgba(100,100,180,0.15);border-radius:14px;padding:18px 22px;margin:14px 0;transition:all .3s}
.topic:hover{border-color:rgba(139,92,246,0.4);transform:translateY(-1px)}
.topic-title{color:#fbbf24;font-weight:700;font-size:1.05em;margin-bottom:8px}
.analogy{background:rgba(16,185,129,0.1);border-left:3px solid #10b981;padding:10px 14px;border-radius:0 10px 10px 0;margin:10px 0;color:#6ee7b7;font-size:0.92em}
b{color:#34d399} em{color:#f472b6;font-style:normal}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:10px 0}
.vs-box{background:rgba(30,30,60,0.6);padding:12px;border-radius:10px;border:1px solid #2d2d4a}
.vs-box h4{color:#a78bfa;margin-bottom:6px;font-size:0.95em}
ul,ol{margin:8px 0 8px 20px} li{margin:4px 0}
.diagram{background:#12122a;border:2px dashed #6366f1;border-radius:12px;padding:16px;text-align:center;font-family:monospace;white-space:pre;margin:10px 0;color:#c4b5fd;font-size:0.9em}
.nav{text-align:center;margin-top:32px;padding:16px;background:rgba(20,20,40,0.6);border-radius:12px}
.nav a{color:#a78bfa;text-decoration:none;margin:0 12px;font-weight:600}
.formula{background:rgba(99,102,241,0.1);border:1px solid #6366f140;border-radius:10px;padding:12px 16px;margin:10px 0;font-family:monospace;color:#c4b5fd;font-size:0.9em}"""

def topic(title, content):
    return f'<div class="topic"><div class="topic-title">{title}</div>{content}</div>'
def analogy(text):
    return f'<div class="analogy">{text}</div>'
def vs(lt, l, rt, r):
    return f'<div class="vs"><div class="vs-box"><h4>{lt}</h4><p>{l}</p></div><div class="vs-box"><h4>{rt}</h4><p>{r}</p></div></div>'
def diagram(text):
    return f'<div class="diagram">{text}</div>'
def formula(text):
    return f'<div class="formula">{text}</div>'

units = []

# UNIT 1
u1 = '<div class="unit"><div class="unit-title">Unit 1: Introduction to Multimedia</div>'
u1 += topic("What IS Multimedia?",
    analogy("Netflix is the perfect example: text (subtitles), graphics (UI), video (content), audio (dialogue + soundtrack), animation (loading spinners). All computer-controlled, digital, interactive. THAT's multimedia.") +
    "<p><b>Multimedia</b> = computer-controlled integration of text, graphics, images, video, animation, and audio — digitally represented.</p>" +
    "<p><b>5 Elements — TVAGI:</b> Text, Video, Audio, Graphics, Images/Animation</p>" +
    vs("Static (Discrete)", "Time-independent: text, images, graphics. Same at any moment.", "Dynamic (Continuous)", "Time-dependent: audio, video, animation. Changes with time — needs playback timing.") +
    "<p><em>Key rule:</em> A TRUE multimedia system must combine BOTH static + dynamic media. Text + Image alone = NOT multimedia!</p>")
u1 += topic("Global Structure — DSA-C (4 Domains)",
    analogy("Think of a music concert: Device Domain = the instruments (guitar, drums). System Domain = the sound engineer's mixing board. Application Domain = the Spotify app recording it. Cross Domain = keeping all musicians in sync!") +
    diagram("┌─────────────────────────────────────┐\n│       C R O S S   D O M A I N       │\n│      (Synchronization spans all)     │\n│  ┌────────┐ ┌────────┐ ┌──────────┐ │\n│  │ DEVICE │ │ SYSTEM │ │   APP    │ │\n│  │ (HW)   │ │ (SW)   │ │ (Tools)  │ │\n│  └────────┘ └────────┘ └──────────┘ │\n└─────────────────────────────────────┘") +
    "<ul><li><b>Device</b> = WHAT (hardware: GPU, sound card, camera)</li>" +
    "<li><b>System</b> = HOW (software: OS, database, communication)</li>" +
    "<li><b>Application</b> = WHY (tools: editors, players, authoring)</li>" +
    "<li><b>Cross</b> = WHEN (synchronization — lip-sync needs ALL three domains)</li></ul>")
u1 += topic("6 Types of Medium — PRPSTI",
    analogy("Sending a letter: you PERCEIVE it with eyes (Perception), it's written in English (Representation), on paper (Presentation), kept in a drawer (Storage), sent via post (Transmission), the whole postal system is Information Exchange.") +
    "<ul><li><b>Perception</b> — How humans sense it (seeing, hearing)</li>" +
    "<li><b>Representation</b> — How it's encoded (ASCII, JPEG, PCM)</li>" +
    "<li><b>Presentation</b> — I/O devices (monitor, speaker, keyboard)</li>" +
    "<li><b>Storage</b> — Where it's saved (HDD, DVD, SSD)</li>" +
    "<li><b>Transmission</b> — How it's sent (WiFi, fiber optic)</li>" +
    "<li><b>Info Exchange</b> — Combination of storage + transmission</li></ul>")
u1 += topic("Properties (CIC) & Characteristics (CCDI)",
    "<p><b>3 Properties — CIC:</b></p><ul>" +
    "<li><b>C</b>ombination — must mix continuous + discrete media</li>" +
    "<li><b>I</b>ndependence — media streams managed separately</li>" +
    "<li><b>C</b>omputer-supported Integration — programmable, timed</li></ul>" +
    "<p><b>4 Characteristics — CCDI:</b></p><ul>" +
    "<li><b>C</b>omputer Controlled</li><li><b>C</b>omputer Integrated</li>" +
    "<li><b>D</b>igitally Represented</li><li><b>I</b>nteractive (3 levels: select → modify → generate)</li></ul>")
u1 += topic("Data Streams & MSDLC",
    "<p><b>3 Transmission Modes (increasing strictness):</b></p>" +
    "<ul><li><b>Asynchronous</b> — 'whenever it arrives' (email)</li>" +
    "<li><b>Synchronous</b> — 'not too late' (audio streaming)</li>" +
    "<li><b>Isochronous</b> — 'right on time, no jitter' (live video)</li></ul>" +
    "<p><b>MSDLC — 5 stages (DSTAT):</b></p>" +
    "<ol><li><b>D</b>efine the system (audience, goals)</li>" +
    "<li>de<b>S</b>ign (storyboards, navigation)</li>" +
    "<li><b>T</b>ools selection (Photoshop, Premiere)</li>" +
    "<li><b>A</b>uthor/Render (combine all assets)</li>" +
    "<li><b>T</b>est (user testing, debugging)</li></ol>")
u1 += '</div>'
units.append(u1)

# UNIT 2
u2 = '<div class="unit"><div class="unit-title">Unit 2: Sound/Audio System</div>'
u2 += topic("Sound Basics & Digital Conversion",
    analogy("Imagine taking 44,100 photographs of a wave every second — that's what sampling does. Each photo captures the wave's height (amplitude). More photos = smoother reproduction. Fewer photos = choppy approximation.") +
    "<p><b>Sound Properties — FAWP:</b> Frequency (Hz — pitch), Amplitude (dB — loudness), Wavelength (meters), Period (seconds per cycle)</p>" +
    "<p><b>Digitization = Sampling + Quantization:</b></p><ul>" +
    "<li><b>Sampling Rate:</b> How often we measure. CD = 44.1 KHz</li>" +
    "<li><b>Nyquist Theorem:</b> Rate must be ≥ 2× max frequency. Human = 20KHz → need ≥ 40KHz</li>" +
    "<li><b>Bit Depth:</b> How precisely. 8-bit = 256 levels, 16-bit = 65,536 levels</li></ul>" +
    formula("<b>📐 File Size = Sampling Rate × Bit Depth × Channels × Duration ÷ 8</b><br>Example: 30s, 44.1KHz, 16-bit, Stereo = 44100 × 16 × 2 × 30 ÷ 8 = <b>5,292,000 bytes ≈ 5.05 MB</b>"))
u2 += topic("MIDI — Instructions, Not Sound",
    analogy("MIDI = sheet music (tells you WHAT to play). Digital Audio = a recording (captures the actual SOUND). A MIDI file of a symphony might be 30KB. A recorded MP3 = 5MB. The recipe is always smaller than the cooked meal!") +
    "<p><b>MIDI</b> = Musical Instrument Digital Interface. Sends instructions: which note, how loud, how long. The synthesizer produces the actual sound.</p>" +
    "<ul><li><b>16 channels</b> — each can play different instrument</li>" +
    "<li><b>3 Ports:</b> IN (receive), OUT (send), THRU (pass-through for daisy-chaining)</li>" +
    "<li><b>Can't capture:</b> human speech, natural sounds — only musical instruments</li></ul>" +
    "<p><b>MIDI Messages:</b> Channel (Note On/Off, Program Change, Pitch Bend, Control Change, Aftertouch) + System (SysEx, Common, Real-Time)</p>" +
    "<p><b>SMPTE:</b> hrs:min:sec:frames — syncs MIDI with video (used in film scoring)</p>")
u2 += topic("PCM & Speech Coding",
    "<p><b>PCM (Pulse Code Modulation)</b> — standard digitization method:</p>" +
    diagram("Analog → [SAMPLING] → [QUANTIZATION] → [ENCODING] → Digital\n(continuous)  (discrete time)  (discrete values)  (binary)    (0s & 1s)") +
    "<p><b>3 Speech Coding Methods:</b></p>" +
    vs("Signal Form Coding", "Directly digitize waveform (PCM). High quality, high bandwidth. Phone landlines use 64 kbps.",
       "Source Coding", "Model vocal tract, send parameters only. Low quality, very low bandwidth. VoIP/WhatsApp calls.") +
    "<p><b>Recognition & Synthesis:</b> Recognize speech → transmit text → re-synthesize at receiver. Lowest bandwidth. Google Translate's voice feature uses this.</p>")
u2 += '</div>'
units.append(u2)

# UNIT 3
u3 = '<div class="unit"><div class="unit-title">Unit 3: Image & Graphics</div>'
u3 += topic("Bitmap vs Vector — The Fundamental Split",
    analogy("Bitmap = a mosaic made of tiny colored tiles. Zoom in and you see individual tiles (pixels). Vector = a mathematical blueprint. Zoom in forever and lines stay perfectly sharp because they're calculated, not drawn.") +
    vs("Bitmap (Raster)", "Grid of pixels. Resolution-dependent — gets pixelated when enlarged. Large files. Best for: photographs, complex images. Formats: JPEG, PNG, GIF, BMP, TIFF.",
       "Vector", "Mathematical equations (points, lines, curves). Infinitely scalable — never loses quality. Small files. Best for: logos, icons, illustrations. Formats: SVG, AI, EPS.") +
    formula("<b>📐 Image Size = Width × Height × Color Depth ÷ 8</b> (bytes)<br>" +
            "Example: 1024×768, 24-bit = 1024 × 768 × 24 ÷ 8 = <b>2,359,296 bytes ≈ 2.25 MB</b>") +
    "<p><b>Color Depth:</b> 1-bit = B/W, 8-bit = 256 colors, 24-bit = 16.7M 'True Color'</p>")
u3 += topic("Image Formats — Know Your Weapons",
    analogy("JPEG = a quick phone snapshot (small, good enough). PNG = a carefully edited photo with transparent background (web graphics). GIF = a flipbook animation (simple, looping). TIFF = a museum-quality print (perfect, huge).") +
    "<ul><li><b>BMP</b> — Big Memory Picture. Uncompressed, large files</li>" +
    "<li><b>JPEG</b> — Lossy compression. Best for photos. Small files</li>" +
    "<li><b>PNG</b> — Lossless + transparency. Best for web graphics</li>" +
    "<li><b>GIF</b> — 256 colors max. Supports animation!</li>" +
    "<li><b>TIFF</b> — High quality, large. Professional printing</li>" +
    "<li><b>SVG</b> — XML-based vector. Infinitely scalable for web</li></ul>")
u3 += topic("Image Processing: Synthesis, Analysis, Transmission",
    "<p><b>Synthesis</b> = CREATING images (3D rendering, ray tracing — Blender, Maya)</p>" +
    "<p><b>Analysis</b> = UNDERSTANDING images. Recognition steps:</p>" +
    "<ol><li>Acquire (camera/scanner)</li><li>Preprocess (noise removal)</li>" +
    "<li>Segment (separate objects from background)</li>" +
    "<li>Extract features (identify patterns)</li><li>Classify/Recognize</li></ol>" +
    analogy("Google Lens uses this exact pipeline: capture → preprocess → segment → extract features → match against database → identify the object.") +
    "<p><b>Transmission:</b> Progressive (low-res first, then refine) vs standard (top-to-bottom). Web uses progressive JPEG for better UX on slow connections.</p>")
u3 += '</div>'
units.append(u3)

# UNIT 4
u4 = '<div class="unit"><div class="unit-title">Unit 4: Video & Animation</div>'
u4 += topic("Video Fundamentals",
    analogy("Video = a flipbook made from real photographs taken by a camera. Animation = a flipbook where every page is drawn by hand or computer. Both exploit persistence of vision (~1/16 sec) to create the illusion of motion.") +
    "<p><b>Key concepts:</b></p><ul>" +
    "<li><b>Frame Rate:</b> 24fps (film), 25fps (PAL), 30fps (NTSC)</li>" +
    "<li><b>Interlaced (i):</b> odd lines then even lines (1080i) — flickery</li>" +
    "<li><b>Progressive (p):</b> full frame at once (1080p) — sharper</li></ul>" +
    "<p><b>Video Standards:</b></p><ul>" +
    "<li><b>NTSC</b> — USA/Japan, 30fps, 720×480</li>" +
    "<li><b>PAL</b> — Europe/Asia, 25fps, 720×576</li>" +
    "<li><b>SECAM</b> — France/Russia, 25fps, 720×576</li></ul>" +
    formula("<b>📐 Video Size = W × H × ColorDepth × FPS × Duration ÷ 8</b><br>" +
            "1 min at 640×480, 24-bit, 30fps = <b>1.24 GB</b> uncompressed! → MPEG essential"))
u4 += topic("Animation — Steps & Control Methods",
    "<p><b>Animation Steps — I CIB C:</b></p><ol>" +
    "<li><b>Input</b> — create keyframes (start/end positions)</li>" +
    "<li><b>Composition</b> — arrange layers, background, characters</li>" +
    "<li><b>In-Between (Tweening)</b> — generate intermediate frames (linear or spline interpolation)</li>" +
    "<li><b>Color</b> — apply palettes, gradients, morphing</li></ol>" +
    "<p><b>5 Control Methods — FPCTK:</b></p><ul>" +
    "<li><b>F</b>ull Explicit — animate every frame manually (traditional Disney)</li>" +
    "<li><b>P</b>rocedural — algorithms drive motion (particle systems: rain, fire)</li>" +
    "<li><b>C</b>onstraint-Based — define rules, system computes (ragdoll physics)</li>" +
    "<li><b>T</b>racking Live Action — motion capture (Gollum = Andy Serkis mocap)</li>" +
    "<li><b>K</b>inematics & Dynamics — Forward (joints→end) vs Inverse (end→joints)</li></ul>")
u4 += topic("Animation Languages & Video vs Animation",
    "<p><b>3 Types:</b> Linear List (sequential timestamps), General Purpose (C++ with libraries), Graphical (Flash timeline, Scratch)</p>" +
    vs("Video", "Captured from real world. Real people/places. Frames from camera. Limited interactivity. Larger files.",
       "Animation", "Created artificially. Fictional characters/worlds. Drawn/generated frames. Can be fully interactive. Potentially smaller (vector)."))
u4 += '</div>'
units.append(u4)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Multimedia Made Easy -- Part 1 (Units 1-4)</title><style>{CSS}</style></head>
<body><div class="wrap">
<div class="hero"><h1>Multimedia Made Easy -- Part 1</h1><p>Units 1-4 | Introduction, Audio, Images & Video</p></div>
{''.join(units)}
<div class="nav"><a href="mm_easy_guide_part2.html">Part 2: Units 5-8 --></a></div>
</div></body></html>"""

out = os.path.join(os.path.dirname(__file__), "mm_easy_guide_part1.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated: {out}")
