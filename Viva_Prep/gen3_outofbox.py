import os
CSS = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Outfit:wght@400;700&display=swap');
:root{--primary:#7c3aed;--secondary:#06b6d4;--dark:#0f172a;--light:#f8fafc;--text-dark:#1e293b;--text-light:#475569;--bg:#f1f5f9}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--text-dark);line-height:1.7}
header{background:linear-gradient(135deg,var(--dark),var(--primary));color:#fff;padding:3.5rem 2rem;text-align:center;position:relative;overflow:hidden}
header::after{content:'';position:absolute;top:-50%;left:-50%;width:200%;height:200%;background:radial-gradient(circle,rgba(255,255,255,.08) 10%,transparent 10%),radial-gradient(circle,rgba(255,255,255,.08) 10%,transparent 10%);background-size:30px 30px;background-position:0 0,15px 15px;opacity:.3}
h1{font-family:'Outfit',sans-serif;font-size:2.8rem;margin-bottom:.8rem;position:relative;z-index:1}
.subtitle{font-size:1.1rem;font-weight:300;opacity:.9;position:relative;z-index:1;max-width:620px;margin:0 auto}
.container{max-width:900px;margin:-2.5rem auto 3rem;padding:0 1.5rem;position:relative;z-index:2}
.nav-links{display:flex;justify-content:center;gap:1rem;margin-bottom:2.5rem;flex-wrap:wrap}
.nav-link{padding:.7rem 1.4rem;background:#fff;color:var(--dark);text-decoration:none;border-radius:8px;font-weight:600;box-shadow:0 4px 6px -1px rgba(0,0,0,.1);transition:all .2s;border:2px solid transparent}
.nav-link:hover{border-color:var(--primary);color:var(--primary)}
.nav-link.active{background:var(--primary);color:#fff;border-color:var(--primary)}
.unit-header{font-family:'Outfit',sans-serif;font-size:1.8rem;color:var(--dark);margin:2.5rem 0 1.2rem;border-bottom:3px solid var(--primary);padding-bottom:.4rem;display:inline-block}
.qc{background:#fff;border-radius:14px;padding:1.8rem;margin-bottom:1.2rem;box-shadow:0 8px 12px -3px rgba(0,0,0,.05);border-left:5px solid var(--secondary);transition:all .3s ease}
.qc:hover{transform:translateY(-4px);box-shadow:0 16px 20px -5px rgba(0,0,0,.1);border-left-width:8px}
.tag{display:inline-block;padding:.3rem .7rem;border-radius:9999px;font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.05em;margin-bottom:.8rem;background:#fef3c7;color:#92400e;border:1px solid rgba(0,0,0,.05)}
.question{font-family:'Outfit',sans-serif;font-size:1.25rem;font-weight:700;color:var(--dark);margin-bottom:.8rem}
.answer{font-size:1rem;color:var(--text-light)}
.answer p{margin-bottom:.6rem}
.hl{background:rgba(6,182,212,.1);color:#0e7490;padding:.1rem .3rem;border-radius:4px;font-weight:600}
footer{text-align:center;padding:2rem;color:#94a3b8;font-size:.8rem;border-top:1px solid #e2e8f0;margin-top:2rem}"""

def q(u, question, answer):
    return f'<div class="qc"><span class="tag">🔥 Curveball</span><div class="question">{question}</div><div class="answer"><p>{answer}</p></div></div>'

questions = []

# U1
questions.append(('<h2 class="unit-header">Unit 1: Introduction</h2>', [
    q(1,"Is a PowerPoint presentation a multimedia system? Why or why not?","It depends! A static PowerPoint with just text and images = NOT truly multimedia (only discrete/static media — fails the CIC 'Combination' property requiring continuous media). BUT a PowerPoint with embedded video + audio + animations = YES, it qualifies because it now combines time-dependent (continuous) and time-independent (discrete) media under computer control."),
    q(1,"Why is synchronization the hardest challenge in multimedia?","Because it spans ALL three domains (hence Cross Domain). Audio and video must stay in sync within 80ms or humans notice lip-sync errors. But audio travels through the sound card (Device), gets scheduled by the OS (System), and rendered by the player (Application) — each adding unpredictable delay. Network jitter makes it even worse in distributed systems. No single component can solve it alone."),
    q(1,"If you could only have ONE type of medium, which would deliver the most information?","Video — because it inherently contains spatial information (images), temporal information (motion), and can carry embedded audio. A single video frame is an image; a sequence of frames with audio is the richest single medium. This is why YouTube replaced text-heavy websites for tutorials. However, video has the highest storage/bandwidth cost, which is why compression (Unit 5) exists."),
    q(1,"Is WhatsApp a multimedia system?","Yes! WhatsApp integrates text (chat), images (photo sharing), audio (voice messages, calls), video (video calls, video sharing), and even animation (GIFs, stickers). All computer-controlled, digitally represented, and interactive. It satisfies all 4 characteristics: CCDI. It's actually one of the best real-world examples of a complete multimedia system."),
]))

# U2
questions.append(('<h2 class="unit-header">Unit 2: Sound/Audio</h2>', [
    q(2,"Why are MIDI files so tiny compared to MP3 files?","A MIDI file for a 3-minute song might be 20KB. An MP3 of the same song = 3MB. That's 150× larger! Because MIDI stores only INSTRUCTIONS ('play note C4 at velocity 80 for 0.5 seconds') — like a recipe. MP3 stores the ACTUAL recorded sound wave — like a photograph of food. The recipe is always smaller than the photograph, but the recipe's result depends entirely on the 'chef' (synthesizer)."),
    q(2,"Can MIDI represent human speech? Why not?","No! MIDI can only trigger predefined instrument sounds from a synthesizer's sound bank. Human speech has infinite subtle variations in pitch, timing, emotion, and pronunciation that can't be captured as discrete note events. Speech requires waveform-based recording (PCM/digital audio). This is MIDI's fundamental limitation — it's designed for musical instruments, not arbitrary sounds."),
    q(2,"If 16-bit audio has 65,536 levels, why do professionals use 24-bit?","24-bit = 16.7 million levels. The extra headroom isn't about what listeners hear — it's about <span class='hl'>dynamic range during recording and mixing</span>. 16-bit gives ~96dB dynamic range; 24-bit gives ~144dB. During production, audio engineers apply effects, mix tracks, and amplify quiet sections — each operation can introduce rounding errors. More bits = less accumulated error. The final output is often still 16-bit, but recording in 24-bit preserves quality through the editing pipeline."),
]))

# U3
questions.append(('<h2 class="unit-header">Unit 3: Image & Graphics</h2>', [
    q(3,"When would you choose a Bitmap over a Vector, despite vector being 'better'?","Vector is NOT always better. Photographs MUST be bitmap because they contain millions of unique pixel colors that can't be described by mathematical equations. Try converting a photo to SVG — the file becomes LARGER and looks terrible. Vector excels for geometric shapes (logos, icons, typography) but fails for real-world captured imagery. Choose based on content, not format superiority."),
    q(3,"Why is GIF limited to 256 colors but still popular in 2024?","GIF uses an 8-bit color palette (2^8 = 256 colors) — terrible for photos but perfect for simple animations. It remains popular because: (1) universally supported by every browser/platform, (2) animations play automatically without user interaction, (3) small file sizes for simple graphics, (4) no plugin needed. WebP and APNG are technically superior but lack GIF's universal adoption."),
    q(3,"A medical hospital needs to store X-ray images. JPEG or TIFF? Why?","<span class='hl'>TIFF (lossless)</span> — absolutely never JPEG for medical imaging. JPEG's lossy compression removes subtle details that could be diagnostically critical — a faint tumor shadow or hairline fracture might disappear after quantization. Medical images require bit-for-bit accuracy. DICOM (the medical imaging standard) uses lossless compression. A misdiagnosis due to compression artifacts could cost a life."),
]))

# U4
questions.append(('<h2 class="unit-header">Unit 4: Video & Animation</h2>', [
    q(4,"Why do movies use 24fps but games target 60fps?","Movies at 24fps look smooth because each frame has natural <span class='hl'>motion blur</span> from the camera's shutter being open during exposure. Games render perfectly sharp frames with zero blur — so at 24fps, your brain notices distinct 'steps' between frames. Games need 60fps+ to compensate for the lack of motion blur. This is also why 'cinematic' 30fps game modes look choppy but 24fps movies look fine."),
    q(4,"Is a GIF an animation or a video? Defend your answer.","GIF is an <span class='hl'>animation</span>, not a video. Video = frames captured from real-world cameras. Animation = frames created artificially. GIF frames are typically computer-generated or drawn, not camera-captured. Also, GIF has no audio track (video typically includes audio), uses frame-based sequential display (not temporal compression like MPEG), and supports transparency. However, a GIF made from video clips blurs this line."),
    q(4,"Motion capture is 'tracking live action.' Isn't that just video then?","No! Motion capture (mocap) captures MOVEMENT DATA (joint positions, rotations), not visual imagery. The actor wears sensors/markers; cameras track marker positions — the output is coordinate data, not video frames. This data is then applied to a 3D digital character. Andy Serkis's body movements became Gollum's — but Gollum's appearance is entirely computer-generated. Mocap captures the 'how' of movement, not the 'what' of appearance."),
]))

# U5
questions.append(('<h2 class="unit-header">Unit 5: Compression</h2>', [
    q(5,"Can you compress random data? Why or why not?","No! This is a fundamental principle of information theory. Random data has maximum entropy — every bit carries unique information with no patterns or redundancy. Compression works by finding and eliminating redundancy. If data is truly random, no algorithm can compress it — any 'compressed' version would be the same size or larger. This is why encrypted data (designed to look random) cannot be meaningfully compressed."),
    q(5,"Why can't you compress a JPEG file further by zipping it?","JPEG has already removed all statistical redundancy through DCT + quantization + Huffman coding. ZIP uses similar entropy-based techniques (LZ77 + Huffman). Applying ZIP to JPEG finds almost no remaining redundancy — the resulting ZIP file is roughly the same size. However, you CAN ZIP a BMP file effectively because BMP is uncompressed and full of redundancy. Never compress already-compressed files!"),
    q(5,"If you JPEG-compress an image, then decompress it, then JPEG-compress it again — what happens?","Each compression cycle introduces MORE quality loss — this is called <span class='hl'>generation loss</span>. The first compression removes some high-frequency detail. The second compression treats the already-degraded image as 'original' and removes MORE detail. After 10+ cycles, visible artifacts (blockiness, color banding) become severe. This is why professionals always edit from RAW/lossless originals and only JPEG-export at the final step."),
    q(5,"MPEG uses B-frames for best compression. Why not make every frame a B-frame?","B-frames reference BOTH past and future frames — but they NEED I-frames and P-frames as reference points! Without I-frames, there's no 'starting point' — errors would accumulate infinitely with no way to resynchronize. Also, B-frames prevent random access — to display any frame, you'd need to decode from the last I-frame. This is why GOPs always start with an I-frame, and more I-frames = faster seeking but less compression."),
]))

# U6
questions.append(('<h2 class="unit-header">Unit 6: User Interfaces</h2>', [
    q(6,"Why do most media players use dark themes?","Not just aesthetics — it's functional design. (1) Dark backgrounds reduce eye strain during extended viewing sessions (less ambient light competing with video). (2) Dark UI makes the media content 'pop' — the video/image becomes the visual focus. (3) On OLED screens, dark pixels are literally OFF, saving battery. (4) Cinema theaters are dark for the same reason — maximize content contrast. This is why Netflix, Spotify, and Premiere Pro all default to dark themes."),
    q(6,"A user clicks 'Export Video' and nothing visible happens for 30 seconds. What went wrong in the UI design?","Violated the Feedback principle AND Nielsen's 10-second rule. After 0.1s of no response, users question if their click registered. After 10s, they assume the app crashed. Fix: (1) Immediately show a progress bar or spinning indicator. (2) Display estimated time remaining. (3) Allow cancellation. (4) Show what stage the export is in ('Encoding frame 1500/3000'). Even a simple 'Processing...' message prevents user anxiety."),
    q(6,"Should multimedia error messages use audio alerts? When yes, when no?","Yes for: urgent, time-critical alerts where the user might not be looking at the screen (e.g., video call disconnect, recording failure). No for: routine errors, confirmations, or situations where sound would be disruptive (library, office). Also consider accessibility — deaf users can't hear audio alerts, so always PAIR audio with visual feedback. Never rely on audio alone. The key principle: audio grabs attention; visual provides information."),
]))

# U7
questions.append(('<h2 class="unit-header">Unit 7: Abstractions</h2>', [
    q(7,"If higher abstraction = more productivity, why would anyone program at the hardware level?","Because higher abstraction = less control and worse performance. A video game engine needs to squeeze every millisecond from the GPU — using raw OpenGL/DirectX (library level) gives 10× better performance than a high-level toolkit. Real-time audio processing needs microsecond precision impossible through authoring tools. The rule: use the highest abstraction that meets your performance requirements. Netflix's UI uses high-level tools; their video encoder is written in low-level C."),
    q(7,"Can a BMO become part of multiple CMOs simultaneously?","Yes! That's one of the most powerful features. The same MP3 audio file (BMO) can be used in a PowerPoint presentation (CMO), a website (CMO), and a mobile app (CMO) simultaneously. Each CMO arranges the BMO differently — different spatial positioning, different temporal relationships with other BMOs. This reusability is exactly why the BMO/CMO model exists — create once, compose many times."),
    q(7,"Why is 'Media as Processes' the best approach for real-time multimedia?","Because different media have fundamentally different timing requirements. Audio needs small, frequent, ultra-low-latency processing. Video needs large, less frequent, compute-heavy processing. Running them as separate concurrent processes allows the OS scheduler to prioritize audio (which is more sensitive to delays than video — humans notice audio glitches before video drops). IPC mechanisms (shared memory, pipes) connect them while keeping them independent."),
]))

# U8
questions.append(('<h2 class="unit-header">Unit 8: Applications</h2>', [
    q(8,"Could telemedicine completely replace in-person doctor visits?","No — and understanding WHY shows deeper knowledge. Telemedicine cannot: (1) perform physical examination (palpation, auscultation), (2) conduct lab tests or imaging on-site, (3) handle emergencies requiring immediate intervention, (4) guarantee reliable connectivity in remote areas. It's best for: follow-ups, consultations, mental health, chronic disease monitoring, and triage. Telemedicine COMPLEMENTS traditional medicine; it doesn't replace it."),
    q(8,"Why did Zoom succeed over Skype during COVID-19, despite Skype existing for 17 years?","Multimedia UI design (Unit 6) in action! Zoom's advantages: (1) One-click join — no account needed (lower barrier), (2) Gallery view showing all participants equally (not Skype's speaker-focused view), (3) Virtual backgrounds (privacy), (4) Better compression for low-bandwidth situations, (5) Breakout rooms for education. Skype had the technology but Zoom had better UX design. This proves that in multimedia, user interface design matters as much as underlying technology."),
    q(8,"If you had to explain the ENTIRE Multimedia Computing course in one answer, what connects all 8 units?","The course follows the lifecycle of multimedia data: Unit 1 defines WHAT multimedia is. Units 2-4 cover the raw MEDIA types (audio, image, video). Unit 5 explains how to COMPRESS them for practical use. Unit 6 covers how to PRESENT them to users. Unit 7 covers how to PROGRAM systems that handle them. Unit 8 shows real-world APPLICATIONS. The thread connecting everything: capturing real-world information, digitizing it, compressing it, programming systems to process it, and delivering it through well-designed interfaces to end users."),
]))

# BUILD HTML
body = ""
for header, qlist in questions:
    body += header + "\n" + "\n".join(qlist)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MM Viva: Out of the Box Questions</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Outfit:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><h1>MM Viva: Out of the Box Questions</h1><p class="subtitle">Curveball questions examiners throw to test real understanding — not just memorization.</p></header>
<div class="container">
<div class="nav-links">
<a href="mm_viva_simple.html" class="nav-link">1. Simple Recurring</a>
<a href="mm_viva_advanced.html" class="nav-link">2. Advanced Syllabus</a>
<a href="mm_viva_out_of_box.html" class="nav-link active">3. Out of the Box</a>
</div>
{body}
</div>
<footer>MM Viva — Out of the Box Questions | Multimedia Computing (CSC319) | All 8 Units Covered</footer>
</body></html>"""

out = os.path.join(os.path.dirname(__file__), "mm_viva_out_of_box.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated: {out}")
