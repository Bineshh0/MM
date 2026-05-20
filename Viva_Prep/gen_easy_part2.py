import os
CSS = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',sans-serif;background:#0a0a1a;color:#c8cad0;line-height:1.8;padding:24px}
.wrap{max-width:920px;margin:auto}
.hero{text-align:center;padding:36px 20px;background:linear-gradient(135deg,#6366f1,#0ea5e9,#10b981);border-radius:20px;margin-bottom:36px}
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
.formula{background:rgba(99,102,241,0.1);border:1px solid #6366f140;border-radius:10px;padding:12px 16px;margin:10px 0;font-family:monospace;color:#c4b5fd;font-size:0.9em}
.nav{text-align:center;margin-top:32px;padding:16px;background:rgba(20,20,40,0.6);border-radius:12px}
.nav a{color:#a78bfa;text-decoration:none;margin:0 12px;font-weight:600}"""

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

# UNIT 5
u5 = '<div class="unit"><div class="unit-title">Unit 5: Data Compression</div>'
u5 += topic("Why Compress? The Numbers Don't Lie",
    analogy("Imagine shipping a car across the country. You COULD ship it fully assembled (uncompressed) — expensive, takes a whole truck. OR you could disassemble it, pack the parts efficiently (lossless), or even leave out the spare tire and floor mats (lossy) to fit it in a smaller box. That's compression!") +
    formula("1 min uncompressed CD audio ≈ 10 MB<br>1 min uncompressed video (640×480) ≈ 1.3 GB<br>2-hour movie uncompressed ≈ 156 GB → With MPEG → 4-8 GB (DVD)<br><br><b>Compression Ratio = Original Size ÷ Compressed Size</b>") +
    vs("Lossless", "Exact original recoverable. Ratio 2-3:1. For: text, medical, executables. Algorithms: Huffman, RLE, LZW. Formats: PNG, ZIP, FLAC.",
       "Lossy", "Data permanently removed. Ratio 10-100:1. For: photos, music, video. Algorithms: JPEG, MPEG, MP3. Acceptable because human perception has limits."))
u5 += topic("Huffman Coding — The Tree Builder",
    analogy("Imagine a postal code system: NYC (very common) gets a short code '10'. A tiny village gets a long code '82749'. Frequent destinations = short codes. Rare destinations = long codes. That's Huffman — frequent characters get shorter binary codes.") +
    "<p><b>Steps — FCMBA:</b></p><ol>" +
    "<li><b>F</b>requency count — count each character</li>" +
    "<li><b>C</b>reate leaf nodes — one per character</li>" +
    "<li><b>M</b>erge 2 lowest — combine into parent (sum frequencies)</li>" +
    "<li><b>B</b>uild tree — repeat until one root remains</li>" +
    "<li><b>A</b>ssign codes — Left = 0, Right = 1, read root→leaf</li></ol>" +
    formula("Example: A=10, E=15, S=13, I=12 → E gets 2-bit code (frequent)<br>T=1, O=3 → T gets 5-bit code (rare) → <b>overall file shrinks 20-90%</b>"))
u5 += topic("RLE & Arithmetic Coding",
    "<p><b>RLE (Run Length Encoding)</b> — simplest compression:</p>" +
    analogy("Instead of saying 'white white white white black black', say 'white×4, black×2'. Replace runs with char+count.") +
    formula("WWWWAAADEXXXXXX → W4A3D1E1X6<br>15 chars → 10 chars = ratio 1.5:1<br><br>⚠️ Can INCREASE size! 'ABCDE' → 'A1B1C1D1E1' = 10 chars!<br>Best for: simple graphics with large uniform areas") +
    "<p><b>Arithmetic Coding:</b> Encodes entire message as ONE floating-point number between 0 and 1. More efficient than Huffman for small alphabets. Used in JPEG 2000, H.264.</p>")
u5 += topic("JPEG Compression — The 7-Step Pipeline",
    analogy("JPEG is like a professional photo editor: first converts color space (like switching to a better lighting), splits into tiles, transforms each tile to find what's important vs what's not, throws away the unimportant stuff, then packs everything tightly.") +
    diagram("Image → [Color] → [Blocks] → [DCT] → [Quantize] → [Zigzag] → [RLE] → [Huffman] → Compressed\n          RGB→YCbCr  8×8 split  freq domain  LOSSY STEP!  reorder    compress   final pack") +
    "<ol><li><b>Color Space:</b> RGB → YCbCr (humans see brightness > color → compress color more)</li>" +
    "<li><b>Block Split:</b> Divide into 8×8 pixel blocks</li>" +
    "<li><b>DCT:</b> Discrete Cosine Transform — spatial → frequency data</li>" +
    "<li><b>Quantization:</b> <em>THE lossy step!</em> Divide by matrix → high-freq details → zeros</li>" +
    "<li><b>Zigzag Scan:</b> Read 8×8 in zigzag order (groups zeros at end)</li>" +
    "<li><b>RLE:</b> Compress the long runs of zeros</li>" +
    "<li><b>Huffman:</b> Variable-length coding for final compression</li></ol>" +
    "<p><em>Remember: C-B-T-Q-Z-R-H — 'Cute Boys Transform Quickly, Zigzagging, Running, Huffing'</em></p>")
u5 += topic("MPEG — Video Compression with I, P, B Frames",
    analogy("In a TV news broadcast, the background (studio) barely changes between frames — why store the same desk 30 times per second? MPEG stores it ONCE (I-frame), then only stores what CHANGED (P/B-frames). Like saying 'same as before, except the anchor moved her hand.'") +
    "<ul><li><b>I-frame (Intra):</b> Complete frame, like JPEG. Self-contained. Least compressed, largest.</li>" +
    "<li><b>P-frame (Predicted):</b> Stores only DIFFERENCES from previous I/P frame. Medium compression.</li>" +
    "<li><b>B-frame (Bidirectional):</b> Differences from BOTH previous AND next frames. Most compressed!</li></ul>" +
    diagram("Typical GOP: I B B P B B P B B I\n             |_________________________|\n                      One GOP") +
    "<p><b>MPEG versions:</b> MPEG-1 (VCD), MPEG-2 (DVD/Blu-ray), MPEG-4 (streaming), H.264 (YouTube/Netflix), H.265 (4K streaming — 50% better than H.264)</p>")
u5 += '</div>'
units.append(u5)

# UNIT 6
u6 = '<div class="unit"><div class="unit-title">Unit 6: User Interfaces</div>'
u6 += topic("UI Design Issues — AIPPH",
    analogy("Designing a media player UI is like designing a car dashboard: Architecture (where to put controls), Information (what the driver needs to see), Presentation (how to display speed — analog dial vs digital), Design Knowledge (color conventions: red = stop), and HCI (can the driver use it without looking away from the road?).") +
    "<ul><li><b>A</b>rchitectural Issues — MVC pattern (Model=data, View=UI, Controller=logic). Same engine, different UI per platform (VLC on Windows vs Android).</li>" +
    "<li><b>I</b>nformation Characteristics — what data to present and how</li>" +
    "<li><b>P</b>resentation Function — visual rendering of information</li>" +
    "<li><b>P</b>resentation Design Knowledge — conventions (▶=play), Gestalt principles</li>" +
    "<li>Effective <b>H</b>CI — user-centered, accessible, responsive</li></ul>")
u6 += topic("HCI Golden Rules & Nielsen's Times",
    "<p><b>8 HCI Principles — CSFU EALE:</b></p><ul>" +
    "<li><b>C</b>onsistency — same action = same result everywhere</li>" +
    "<li><b>S</b>implicity — minimum steps for tasks</li>" +
    "<li><b>F</b>eedback — progress bars, spinners, confirmations</li>" +
    "<li><b>U</b>ser Control — undo, back, skip buttons</li>" +
    "<li><b>E</b>rror Prevention — 'Save before closing?' dialogs</li>" +
    "<li><b>A</b>ccessibility — captions, alt-text, screen readers</li>" +
    "<li><b>L</b>earnability — tutorials, intuitive icons</li>" +
    "<li><b>E</b>fficiency — keyboard shortcuts for experts</li></ul>" +
    "<p><b>Nielsen's Response Times:</b></p><ul>" +
    "<li><b>0.1s</b> = feels instant (direct manipulation)</li>" +
    "<li><b>1.0s</b> = noticeable but user stays in flow</li>" +
    "<li><b>10s</b> = max attention span → needs progress indicator</li></ul>" +
    analogy("Google found 0.5s delay = 20% traffic drop. Amazon: every 100ms latency = 1% sales loss. Speed IS the feature."))
u6 += topic("Dialogs, Multimedia UI & Gestalt",
    vs("Modal Dialog", "Blocks main window. MUST respond before continuing. Use for: critical decisions ('Delete permanently?')",
       "Modeless Dialog", "Allows multitasking. Can continue working while dialog is open. Example: Find & Replace.") +
    "<p><b>Multimedia-Specific UI Features:</b> Timeline (video editor), Waveform display (Audacity), Thumbnail strip (YouTube scrubber), Drag & Drop, Preview panel, Multi-track editor.</p>" +
    "<p><b>Gestalt Principles:</b> Proximity (grouped controls = related), Similarity (same style = same category), Closure (brain fills gaps), Continuity (eye follows smooth paths like timelines).</p>")
u6 += '</div>'
units.append(u6)

# UNIT 7
u7 = '<div class="unit"><div class="unit-title">Unit 7: Abstractions for Programming</div>'
u7 += topic("6 Abstraction Levels — HOLT-AA",
    analogy("Building a house: Hardware = making bricks from clay. OS = buying pre-made bricks. Library = buying pre-built walls. Toolkit = buying a house kit with instructions. Application = buying a finished house. Authoring = hiring a decorator for a finished house.") +
    diagram("┌──────────────────────────────────┐\n│ 6. AUTHORING (No code needed)   │ ← PowerPoint\n├──────────────────────────────────┤\n│ 5. APPLICATION (End-user apps)  │ ← VLC, Premiere\n├──────────────────────────────────┤\n│ 4. TOOLKIT (GUI + Framework)    │ ← Qt, JavaFX\n├──────────────────────────────────┤\n│ 3. LIBRARY (Reusable functions) │ ← OpenGL, FFmpeg\n├──────────────────────────────────┤\n│ 2. OS (System APIs)             │ ← DirectX, CoreAudio\n├──────────────────────────────────┤\n│ 1. HARDWARE (Direct access)     │ ← GPU, Sound Card\n└──────────────────────────────────┘\n  ↑ More control    ↓ More productivity") +
    "<p><em>Key distinction:</em> Library = YOU call it (OpenGL). Toolkit = IT calls you (Qt framework — 'Inversion of Control').</p>")
u7 += topic("OOP in Multimedia & BMO vs CMO",
    "<p><b>4 OOP Pillars — A PIE:</b></p><ul>" +
    "<li><b>A</b>bstraction — Media base class hides complexity</li>" +
    "<li><b>P</b>olymorphism — play() works differently for Audio vs Video</li>" +
    "<li><b>I</b>nheritance — VideoClip inherits from Media class</li>" +
    "<li><b>E</b>ncapsulation — internal codec hidden, expose play/pause</li></ul>" +
    vs("BMO (Basic)", "Single, indivisible media element. A JPEG photo, an MP3 song. Standalone — no relationships.",
       "CMO (Compound)", "Composition of multiple BMOs. A PowerPoint slide with image+text+video. Has temporal + spatial relationships between BMOs.") +
    analogy("A YouTube video page is a CMO: video player (BMO) + audio track (BMO) + title text (BMO) + thumbnail (BMO) + comments (BMO) — all arranged spatially and some synchronized temporally."))
u7 += topic("Data Models & IPC",
    vs("Time Capsule", "Complete file stored entirely. Random access — skip anywhere. Like a downloaded movie on iTunes.",
       "Stream", "Sequential flow arriving continuously. Can't skip ahead of live data. Like watching live cricket on Hotstar.") +
    "<p><b>Media in Programming Languages:</b> Media as Types (built-in 'Image' type), Media as Files (read/write via file I/O), Media as Processes (separate concurrent processes — best for real-time).</p>" +
    "<p><b>IPC Mechanisms:</b></p><ul>" +
    "<li><b>Shared Memory</b> — video frames shared between capture & display (fastest)</li>" +
    "<li><b>Message Passing</b> — UI sends 'play' command to media engine</li>" +
    "<li><b>Pipes</b> — one-way data channel (audio → streaming encoder)</li>" +
    "<li><b>Sockets</b> — network communication (client ↔ server streaming)</li></ul>")
u7 += '</div>'
units.append(u7)

# UNIT 8
u8 = '<div class="unit"><div class="unit-title">Unit 8: Multimedia Applications</div>'
u8 += topic("Telemedicine — VIMME",
    analogy("A doctor in Kathmandu examining a patient in Jumla via video call, viewing their X-ray on screen, monitoring their heart rate from a wearable sensor — that's telemedicine combining video, imaging, and data in real-time.") +
    "<ul><li><b>V</b>ideo Conferencing — remote consultations (Zoom Health, Teladoc)</li>" +
    "<li><b>I</b>maging — remote X-ray, MRI, CT scan viewing (teleradiology)</li>" +
    "<li><b>M</b>onitoring — wearable sensors transmit vitals (heart rate, BP, SpO2)</li>" +
    "<li><b>M</b>edical Education — live surgical streams, VR simulation training</li>" +
    "<li><b>E</b>HR — digital records with multimedia attachments (images, audio notes)</li></ul>" +
    "<p><em>Nepal context:</em> Mountainous terrain makes specialist access difficult. Nepal Telehealth connects rural health posts with urban hospitals via video.</p>")
u8 += topic("E-Learning, VR & Video Conferencing",
    "<p><b>E-Learning — VIASG:</b> Video lectures, Interactive simulations, Animations, Assessment tools, Gamification. Examples: Khan Academy, Duolingo, Coursera.</p>" +
    "<p><b>VR Applications — GAME-T:</b></p><ul>" +
    "<li><b>G</b>aming (Oculus Quest), <b>A</b>rchitecture (virtual walkthroughs), <b>M</b>edical (surgical simulators), <b>E</b>ducation (virtual field trips), <b>T</b>raining (military/flight simulators)</li></ul>" +
    vs("VR (Virtual Reality)", "Fully virtual environment. Headset blocks real world. Complete immersion. Oculus Quest, HTC Vive.",
       "AR (Augmented Reality)", "Real world + digital overlay. Phone camera or transparent display. Partial immersion. Pokémon Go, Google Lens.") +
    "<p><b>Video Conferencing — BEHLS:</b> Business, Education, Healthcare, Legal, Social. COVID-19: Zoom went from 10M to 300M daily users!</p>")
u8 += topic("VOD, Digital Video & Authoring Tools",
    "<p><b>4 VOD Types — STAP:</b></p><ul>" +
    "<li><b>S</b>VOD — Subscription (Netflix, Disney+)</li>" +
    "<li><b>T</b>VOD — Transactional/rental (iTunes movie rental)</li>" +
    "<li><b>A</b>VOD — Ad-supported free (YouTube free tier)</li>" +
    "<li><b>P</b>VOD — Premium early release</li></ul>" +
    analogy("Netflix's tech stack: AWS for backend, own CDN 'Open Connect', Adaptive Bitrate Streaming (auto-adjusts 480p→4K), H.264/H.265 codecs, DRM via Widevine/FairPlay. This is Units 1+5+6+7+8 all combined!") +
    "<p><b>Production Workflow — PPP-D:</b> Pre-production → Production → Post-production → Distribution. NLE (Non-Linear Editing) = random access editing (Premiere, DaVinci).</p>" +
    "<p><b>4 Authoring Tools — TCIS:</b> Timeline (Flash), Card/Page (HyperCard), Icon/Flowchart (Authorware), Script (Director with Lingo).</p>")
u8 += '</div>'
units.append(u8)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Multimedia Made Easy -- Part 2 (Units 5-8)</title><style>{CSS}</style></head>
<body><div class="wrap">
<div class="hero"><h1>Multimedia Made Easy -- Part 2</h1><p>Units 5-8 | Compression, UI, Programming & Applications</p></div>
{''.join(units)}
<div class="nav"><a href="mm_easy_guide_part1.html"><-- Part 1: Units 1-4</a></div>
</div></body></html>"""

out = os.path.join(os.path.dirname(__file__), "mm_easy_guide_part2.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated: {out}")
