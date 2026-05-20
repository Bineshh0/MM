import os
CSS = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Outfit:wght@400;700&display=swap');
:root{--primary:#0ea5e9;--secondary:#10b981;--dark:#0f172a;--light:#f8fafc;--text-dark:#1e293b;--text-light:#475569;--bg:#f1f5f9}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--text-dark);line-height:1.7}
header{background:linear-gradient(135deg,var(--dark),#0369a1);color:#fff;padding:3.5rem 2rem;text-align:center;position:relative;overflow:hidden}
header::after{content:'';position:absolute;top:-50%;left:-50%;width:200%;height:200%;background:radial-gradient(circle,rgba(255,255,255,.08) 10%,transparent 10%),radial-gradient(circle,rgba(255,255,255,.08) 10%,transparent 10%);background-size:30px 30px;background-position:0 0,15px 15px;opacity:.3}
h1{font-family:'Outfit',sans-serif;font-size:2.8rem;margin-bottom:.8rem;position:relative;z-index:1}
.subtitle{font-size:1.1rem;font-weight:300;opacity:.9;position:relative;z-index:1;max-width:600px;margin:0 auto}
.container{max-width:900px;margin:-2.5rem auto 3rem;padding:0 1.5rem;position:relative;z-index:2}
.nav-links{display:flex;justify-content:center;gap:1rem;margin-bottom:2.5rem;flex-wrap:wrap}
.nav-link{padding:.7rem 1.4rem;background:#fff;color:var(--dark);text-decoration:none;border-radius:8px;font-weight:600;box-shadow:0 4px 6px -1px rgba(0,0,0,.1);transition:all .2s;border:2px solid transparent}
.nav-link:hover{border-color:var(--primary);color:var(--primary)}
.nav-link.active{background:var(--primary);color:#fff;border-color:var(--primary)}
.unit-header{font-family:'Outfit',sans-serif;font-size:1.8rem;color:var(--dark);margin:2.5rem 0 1.2rem;border-bottom:3px solid var(--primary);padding-bottom:.4rem;display:inline-block}
.qc{background:#fff;border-radius:14px;padding:1.8rem;margin-bottom:1.2rem;box-shadow:0 8px 12px -3px rgba(0,0,0,.05);border-left:5px solid var(--secondary);transition:all .3s ease}
.qc:hover{transform:translateY(-4px);box-shadow:0 16px 20px -5px rgba(0,0,0,.1);border-left-width:8px}
.tag{display:inline-block;padding:.3rem .7rem;border-radius:9999px;font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.05em;margin-bottom:.8rem;background:var(--light);color:var(--primary);border:1px solid rgba(0,0,0,.05)}
.question{font-family:'Outfit',sans-serif;font-size:1.25rem;font-weight:700;color:var(--dark);margin-bottom:.8rem}
.answer{font-size:1rem;color:var(--text-light)}
.answer p{margin-bottom:.6rem}
.hl{background:rgba(16,185,129,.12);color:#047857;padding:.1rem .3rem;border-radius:4px;font-weight:600}
footer{text-align:center;padding:2rem;color:#94a3b8;font-size:.8rem;border-top:1px solid #e2e8f0;margin-top:2rem}"""

def q(unit, question, answer):
    return f'<div class="qc"><span class="tag">Unit {unit}</span><div class="question">{question}</div><div class="answer"><p>{answer}</p></div></div>'

questions = []
# U1
questions.append(('<h2 class="unit-header">Unit 1: Introduction to Multimedia</h2>', [
    q(1,"What is Multimedia?","Multimedia = computer-controlled integration of text, graphics, images, video, animation, and audio — where all information is represented, stored, transmitted, and processed digitally."),
    q(1,"What are the 4 domains of the Global Structure?","<span class='hl'>DSA-C</span>: Device Domain (hardware — GPU, sound card), System Domain (software — OS, database, communication), Application Domain (user tools — editors, players), Cross Domain (synchronization spanning all three)."),
    q(1,"What are Static vs Dynamic media?","Static (Discrete) = time-independent: text, images, graphics. Dynamic (Continuous) = time-dependent: audio, video, animation. A true multimedia system must combine BOTH."),
    q(1,"Name the 6 types of Medium.","Perception (human senses), Representation (encoding — ASCII, JPEG), Presentation (I/O devices — monitor, speaker), Storage (HDD, DVD), Transmission (WiFi, fiber), Information Exchange (combination of storage + transmission)."),
    q(1,"What are the 4 characteristics of a multimedia system?","<span class='hl'>CCDI</span>: Computer Controlled, Computer Integrated, Digitally Represented, Interactive (3 levels: select→modify→generate)."),
    q(1,"Name the 3 transmission modes for data streams.","Asynchronous (no time restriction — email), Synchronous (max delay defined — audio streaming), Isochronous (both min AND max delay — live video, strictest)."),
    q(1,"What is MSDLC?","Multimedia System Development Life Cycle — 5 stages: <span class='hl'>DSTAT</span>: Define → deSign → Tools selection → Author/Render → Test."),
    q(1,"What are the 5 components of a multimedia system?","<span class='hl'>CSCCD</span>: Capture devices (camera, mic), Storage devices (HDD, DVD), Communication networks (WiFi, internet), Computer systems (CPU/GPU), Display devices (monitor, speakers)."),
]))

# U2
questions.append(('<h2 class="unit-header">Unit 2: Sound/Audio System</h2>', [
    q(2,"What is Sampling Rate and Nyquist Theorem?","Sampling Rate = number of samples taken per second (Hz). Nyquist Theorem: sampling rate must be ≥ 2× the highest frequency. Human hearing = 20KHz, so CD quality = 44.1KHz."),
    q(2,"How do you calculate audio file size?","<span class='hl'>File Size = Sampling Rate × Bit Depth × Channels × Duration ÷ 8</span> (bytes). Example: 30sec, 44.1KHz, 8-bit, stereo = 44100 × 8 × 2 × 30 ÷ 8 = 2,646,000 bytes ≈ 2.52 MB."),
    q(2,"What is MIDI?","Musical Instrument Digital Interface — a protocol that transmits instructions (which note, how loud, how long), NOT actual sound. Like sheet music vs a recording. 16 channels, very small file size."),
    q(2,"Compare MIDI vs Digital Audio.","MIDI: instructions, tiny files, highly editable, can't capture voice. Digital Audio: actual recorded sound, large files (MB/min), limited editing, captures any sound. Formats: .mid vs .wav/.mp3."),
    q(2,"What are MIDI messages?","Channel messages: Note On/Off, Aftertouch, Control Change, Program Change, Pitch Bend. System messages: System Exclusive (SysEx), System Common, System Real-Time (clock sync)."),
    q(2,"What is PCM?","Pulse Code Modulation — standard method of digitizing audio. Three steps: Sampling (measure amplitude) → Quantization (assign discrete levels) → Encoding (convert to binary)."),
    q(2,"What are the 3 speech coding methods?","Signal Form Coding (direct digitization — high quality, high bandwidth), Source Coding (model vocal tract — low bandwidth), Recognition & Synthesis (recognize→text→re-synthesize — lowest bandwidth)."),
]))

# U3
questions.append(('<h2 class="unit-header">Unit 3: Image and Graphics</h2>', [
    q(3,"Compare Bitmap vs Vector images.","Bitmap (raster): grid of pixels, resolution-dependent, loses quality when scaled, large files, used for photos (JPEG, PNG). Vector: mathematical equations, infinitely scalable, small files, used for logos (SVG, AI)."),
    q(3,"What is Color Depth?","Number of bits per pixel. 1-bit = B/W, 8-bit = 256 colors, 24-bit = 16.7 million colors ('True Color'). Higher depth = more accurate colors but larger file size."),
    q(3,"How to calculate image file size?","<span class='hl'>File Size = Width × Height × Color Depth ÷ 8</span> (bytes). Example: 1024×768, 24-bit = 1024 × 768 × 24 ÷ 8 = 2,359,296 bytes ≈ 2.25 MB (uncompressed)."),
    q(3,"Name common image formats and their uses.","BMP (uncompressed, large), JPEG (lossy, photos), PNG (lossless + transparency, web), GIF (256 colors, animation), TIFF (high quality, printing), SVG (vector, logos, scalable)."),
    q(3,"What are the Image Recognition steps?","Acquire → Preprocess (noise removal) → Segment (separate objects) → Extract Features → Classify/Recognize. Real-world: Google Lens uses this pipeline."),
    q(3,"What is the Quality vs File Size tradeoff?","Higher resolution, more color depth, and less compression = better quality but larger files. Goal: find optimal balance. Web uses JPEG (lossy); medical imaging uses TIFF (lossless)."),
]))

# U4
questions.append(('<h2 class="unit-header">Unit 4: Video and Animation</h2>', [
    q(4,"What is the difference between Video and Animation?","Video: captured from real world (camera), real content, frames captured at fixed rate. Animation: created artificially (computer/drawing), uses persistence of vision (~1/16 sec), can be fully interactive."),
    q(4,"What are the 3 video standards?","NTSC (USA/Japan, 30fps, 720×480), PAL (Europe/Asia, 25fps, 720×576), SECAM (France/Russia, 25fps, 720×576)."),
    q(4,"What is Interlaced vs Progressive scanning?","Interlaced (i): each frame split into two fields (odd then even lines) — e.g., 1080i. Progressive (p): full frame displayed at once — e.g., 1080p. Progressive = better quality."),
    q(4,"What are the key steps in animation?","Input (create keyframes) → Composition (arrange layers) → In-Between/Tweening (generate intermediate frames) → Color changes (palettes, morphing)."),
    q(4,"Name the 5 methods of controlling animation.","<span class='hl'>FPCTK</span>: Full Explicit (frame by frame), Procedural (algorithms — particles), Constraint-based (rules — ragdoll), Tracking live action (motion capture), Kinematics & Dynamics (physics-based)."),
    q(4,"What are the 3 types of animation languages?","Linear List Notations (sequential events with timestamps), General Purpose Languages (C++ with graphics libraries), Graphical Languages (visual drag-and-drop — Flash timeline, Scratch)."),
]))

# U5
questions.append(('<h2 class="unit-header">Unit 5: Data Compression</h2>', [
    q(5,"What is the difference between Lossy and Lossless compression?","Lossless: exact original recoverable, lower ratio (2-3:1), used for text/medical (Huffman, RLE, LZW). Lossy: data permanently removed, higher ratio (10-100:1), used for photos/video (JPEG, MPEG, MP3)."),
    q(5,"Explain Huffman Coding.","Lossless algorithm assigning variable-length codes based on frequency — frequent characters get shorter codes. Steps: Count frequency → Create nodes → Merge 2 lowest → Build tree → Assign codes (left=0, right=1)."),
    q(5,"What is RLE (Run Length Encoding)?","Simplest compression: replaces consecutive repeated characters with char+count. Example: WWWWAAADEXXXXXX → W4A3D1E1X6. Best for uniform data; can INCREASE size for random data!"),
    q(5,"What are the steps of JPEG compression?","<span class='hl'>C-B-T-Q-Z-R-H</span>: Color space conversion (RGB→YCbCr) → Block splitting (8×8) → DCT → Quantization (LOSSY step!) → Zigzag scan → RLE → Huffman coding."),
    q(5,"What is MPEG and what are I, P, B frames?","MPEG = Moving Picture Experts Group — video/audio compression using spatial + temporal compression. I-frame (Intra — full, like JPEG), P-frame (Predicted — differences from previous), B-frame (Bidirectional — most compressed)."),
    q(5,"What is DCT in JPEG?","Discrete Cosine Transform converts spatial data to frequency data — separates smooth areas (low frequency) from edges/details (high frequency). Allows quantization to remove less-important high-frequency data."),
]))

# U6
questions.append(('<h2 class="unit-header">Unit 6: User Interfaces</h2>', [
    q(6,"What are the 5 basic UI design issues?","<span class='hl'>AIPPH</span>: Architectural issues (MVC pattern), Information characteristics, Presentation function, Presentation design knowledge, effective HCI."),
    q(6,"Name key HCI principles.","Consistency (same actions = same results), Simplicity, Feedback (progress bars), User Control (undo/back), Error Prevention (confirmations), Accessibility, Learnability, Efficiency (keyboard shortcuts)."),
    q(6,"What is Modal vs Modeless dialog?","Modal = blocks main window, MUST respond (save confirmation). Modeless = allows multitasking, MAY continue (find & replace). Rule: use modal only for critical decisions."),
    q(6,"What are Nielsen's response time guidelines?","0.1 seconds = feels instant, 1.0 second = noticeable but acceptable, 10 seconds = max attention span (needs progress indicator or user may abandon)."),
]))

# U7
questions.append(('<h2 class="unit-header">Unit 7: Abstractions for Programming</h2>', [
    q(7,"What are the 6 abstraction levels?","<span class='hl'>HOLT-AA</span> (bottom to top): Hardware → OS → Libraries → Toolkits → Applications → Authoring. Higher = more abstraction, more productivity; Lower = more control, more complexity."),
    q(7,"What is BMO vs CMO?","BMO (Basic Multimedia Object) = single, indivisible media element (a JPEG photo, an MP3 song). CMO (Compound Multimedia Object) = composition of multiple BMOs with temporal + spatial relationships (a PowerPoint slide with image+text+video)."),
    q(7,"What is Data as Time Capsules vs Streams?","Time Capsule = complete file stored entirely, random access (downloaded movie). Stream = sequential flow arriving continuously, can't skip ahead of live data (live cricket match on Hotstar)."),
    q(7,"What are the 4 OOP pillars in multimedia context?","<span class='hl'>A PIE</span>: Abstraction (Media base class hides complexity), Polymorphism (play() works differently for audio vs video), Inheritance (VideoClip inherits from Media), Encapsulation (internal codec hidden, expose play/pause)."),
]))

# U8
questions.append(('<h2 class="unit-header">Unit 8: Multimedia Applications</h2>', [
    q(8,"What are 5 applications of multimedia in telemedicine?","<span class='hl'>VIMME</span>: Video conferencing (remote consultation), Imaging (X-ray/MRI viewing), Monitoring (wearable sensors), Medical Education (VR surgical training), EHR (digital records with multimedia)."),
    q(8,"What is E-Learning and its multimedia components?","E-Learning uses multimedia for education. Components <span class='hl'>VIASG</span>: Video lectures, Interactive simulations, Animations, Assessment tools, Gamification. Examples: Khan Academy, Duolingo, Coursera."),
    q(8,"What is VR and how is it different from AR?","VR (Virtual Reality): fully virtual environment, headset blocks real world (Oculus Quest). AR (Augmented Reality): real world + digital overlay (Pokémon Go). MR (Mixed Reality): real + virtual interact (HoloLens)."),
    q(8,"What are the 4 types of VOD?","<span class='hl'>STAP</span>: SVOD — Subscription (Netflix), TVOD — Transactional/rental (iTunes), AVOD — Ad-supported free (YouTube), PVOD — Premium early release."),
    q(8,"What are the 4 types of authoring tools?","<span class='hl'>TCIS</span>: Timeline-based (Flash/Animate), Card/Page-based (HyperCard), Icon-based (Authorware, flowchart), Script-based (Director with Lingo)."),
]))

# BUILD HTML
body = ""
for header, qlist in questions:
    body += header + "\n" + "\n".join(qlist)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MM Viva: Simple Recurring Questions</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Outfit:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><h1>MM Viva: Simple Recurring Questions</h1><p class="subtitle">Fundamental questions examiners ask most — master these first.</p></header>
<div class="container">
<div class="nav-links">
<a href="mm_viva_simple.html" class="nav-link active">1. Simple Recurring</a>
<a href="mm_viva_advanced.html" class="nav-link">2. Advanced Syllabus</a>
<a href="mm_viva_out_of_box.html" class="nav-link">3. Out of the Box</a>
</div>
{body}
</div>
<footer>MM Viva — Simple Recurring Questions | Multimedia Computing (CSC319) | All 8 Units Covered</footer>
</body></html>"""

out_dir = os.path.dirname(__file__)
out = os.path.join(out_dir, "mm_viva_simple.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated: {out}")
