import os
CSS = """@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Outfit:wght@400;700&display=swap');
:root{--primary:#e11d48;--secondary:#f59e0b;--dark:#0f172a;--light:#f8fafc;--text-dark:#1e293b;--text-light:#475569;--bg:#f1f5f9}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:'Inter',sans-serif;background:var(--bg);color:var(--text-dark);line-height:1.7}
header{background:linear-gradient(135deg,var(--dark),var(--primary));color:#fff;padding:3.5rem 2rem;text-align:center;position:relative;overflow:hidden}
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
.hl{background:rgba(245,158,11,.12);color:#b45309;padding:.1rem .3rem;border-radius:4px;font-weight:600}
footer{text-align:center;padding:2rem;color:#94a3b8;font-size:.8rem;border-top:1px solid #e2e8f0;margin-top:2rem}"""

def q(u, question, answer):
    return f'<div class="qc"><span class="tag">Unit {u}</span><div class="question">{question}</div><div class="answer"><p>{answer}</p></div></div>'

questions = []

# U1
questions.append(('<h2 class="unit-header">Unit 1: Introduction</h2>', [
    q(1,"Explain the Cross Domain with a real example.","The Cross Domain handles synchronization — the aspect that spans Device, System, and Application domains simultaneously. Example: lip-sync in a video call requires audio timing at the Device level (sound card), OS scheduling at the System level, and playback logic at the Application level. No single domain can handle it alone, hence 'cross domain.'"),
    q(1,"Why must a true multimedia system combine BOTH static and dynamic media?","The CIC property (Combination) requires at least one continuous (time-dependent) and one discrete (time-independent) medium. Text + Image alone = NOT multimedia (both static). Text + Audio = multimedia. This is because the key challenge of multimedia — synchronization — only arises when time-dependent media are involved."),
    q(1,"Explain Asynchronous vs Synchronous vs Isochronous with increasing strictness.","Asynchronous: no timing constraint, data arrives whenever (email). Synchronous: maximum delay defined but some jitter tolerated (audio streaming). Isochronous: BOTH minimum AND maximum delay strictly bounded, zero jitter (live video conferencing). Isochronous is the strictest because even arriving too EARLY is a problem."),
    q(1,"What is the difference between Strongly Periodic and Weakly Periodic data streams?","Strongly Periodic: constant time intervals between packets, zero jitter (uncompressed PCM audio). Weakly Periodic: roughly periodic but intervals vary slightly (compressed audio where packet sizes differ). A-periodic: completely irregular gaps (web browsing, interactive input)."),
]))

# U2
questions.append(('<h2 class="unit-header">Unit 2: Sound/Audio</h2>', [
    q(2,"If CD quality is 44.1KHz, why not exactly 40KHz as Nyquist suggests?","Nyquist says ≥ 2× max frequency (20KHz). The extra 4.1KHz provides a <span class='hl'>guard band</span> — a safety margin to account for imperfect anti-aliasing filters. Real filters can't cut off at exactly 20KHz; they need a transition band. 44.1KHz also divides evenly for both NTSC and PAL video standards."),
    q(2,"Explain the 3 MIDI port types: IN, OUT, THRU.","MIDI IN: receives MIDI data from another device. MIDI OUT: sends MIDI data generated by this device. MIDI THRU: passes through an exact copy of data received at MIDI IN — allows daisy-chaining multiple devices without processing delay. THRU is unique to MIDI and enables chain connections."),
    q(2,"What happens if quantization uses too few bits?","Low bit depth (e.g., 4-bit = only 16 levels) causes <span class='hl'>quantization noise/error</span> — the difference between the actual analog value and the nearest available digital level. This manifests as audible distortion, hissing, or a 'grainy' sound. That's why CD uses 16-bit (65,536 levels) for near-perfect reproduction."),
    q(2,"Compare Signal Form Coding vs Source Coding for speech.","Signal Form Coding (e.g., PCM): directly digitizes the waveform — high quality but high bandwidth (64 kbps for telephony). Source Coding (e.g., vocoders): models the human vocal tract mathematically and transmits only parameters — low bandwidth (2-4 kbps) but robotic quality. Used in VoIP like WhatsApp calls."),
    q(2,"What is SMPTE and why is it important?","SMPTE (Society of Motion Picture & TV Engineers) provides a timecode format: hours:minutes:seconds:frames. It synchronizes MIDI music with video/film. A film composer uses SMPTE to ensure the orchestra's MIDI sequence plays in perfect sync with specific frames of the movie scene."),
]))

# U3
questions.append(('<h2 class="unit-header">Unit 3: Image & Graphics</h2>', [
    q(3,"Why does JPEG use lossy compression but PNG uses lossless?","JPEG targets photographs where small quality losses are imperceptible to human eyes — achieving 10:1+ compression. PNG targets graphics with sharp edges, text, and transparency where even tiny losses create visible artifacts. Each format is optimized for its use case: JPEG for continuous-tone photos, PNG for discrete-tone graphics."),
    q(3,"Explain Image Synthesis vs Image Analysis.","Image Synthesis = CREATING images from scratch using computers (3D rendering, ray tracing, texture mapping — tools like Blender, OpenGL). Image Analysis = UNDERSTANDING existing images by extracting meaning (edge detection, segmentation, object recognition — used in Google Lens, medical imaging, self-driving cars)."),
    q(3,"What is Progressive Transmission for images?","Instead of loading an image top-to-bottom, progressive transmission sends a low-resolution version of the ENTIRE image first, then progressively adds detail in subsequent passes. This gives users immediate visual feedback on slow connections. Progressive JPEG and interlaced PNG use this technique."),
    q(3,"Calculate: How much storage for a 4K (3840×2160), 24-bit uncompressed image?","File Size = 3840 × 2160 × 24 ÷ 8 = 3840 × 2160 × 3 = <span class='hl'>24,883,200 bytes ≈ 23.73 MB</span> for a single uncompressed frame. This shows why compression (JPEG) is essential — a compressed 4K photo is typically 5-10 MB."),
]))

# U4
questions.append(('<h2 class="unit-header">Unit 4: Video & Animation</h2>', [
    q(4,"Calculate: How much storage for 1 minute of uncompressed video at 640×480, 24-bit, 30fps?","Size = 640 × 480 × 24 × 30 × 60 ÷ 8 = <span class='hl'>1,327,104,000 bytes ≈ 1.24 GB</span> for just ONE minute! A 2-hour movie uncompressed = ~150 GB. This is why MPEG compression (reducing to 4-8 GB for DVD) is absolutely essential."),
    q(4,"Explain Forward Kinematics vs Inverse Kinematics in animation.","Forward Kinematics: you specify joint angles and the system calculates where the end point (hand/foot) ends up. Like moving each joint of a robot arm one by one. Inverse Kinematics: you specify WHERE the end point should be and the system calculates all joint angles automatically. Much more intuitive for animators — just drag the character's hand to a position."),
    q(4,"What is Persistence of Vision and why is it critical for animation?","The human eye retains an image for approximately 1/16th of a second after it disappears. When frames change faster than this (24+ fps), the brain perceives smooth continuous motion instead of individual images. Without this biological phenomenon, neither video nor animation would work."),
    q(4,"Compare Procedural Control vs Constraint-Based animation.","Procedural: movement defined by algorithms/code — good for particle systems (rain, fire, explosions) where each particle follows physics rules. Constraint-Based: define RULES/CONSTRAINTS (joints can't bend past 180°, foot stays on ground) and the system computes valid motion automatically — good for ragdoll physics and character rigs."),
]))

# U5
questions.append(('<h2 class="unit-header">Unit 5: Data Compression</h2>', [
    q(5,"Walk through Huffman coding for the string 'AABBBCCCC'.","Frequencies: A=2, B=3, C=4. Step 1: Merge A(2)+B(3)=AB(5). Step 2: Merge AB(5)+C(4)=ROOT(9). Assign codes: C=0, A=10, B=11. Encoded: 10 10 11 11 11 0 0 0 0 = 18 bits. Without Huffman: 9 chars × 2 bits = 18 bits. Savings increase dramatically with larger, more skewed datasets."),
    q(5,"Why is Quantization the key lossy step in JPEG?","Quantization divides DCT coefficients by a quantization matrix. High-frequency coefficients (fine details) are divided by LARGE numbers → rounded to zero. These zeros are PERMANENTLY lost — they can never be recovered. This is where JPEG discards data humans can't easily perceive. Higher quality setting = smaller divisors = fewer zeros = larger file."),
    q(5,"Why does JPEG convert RGB to YCbCr before compression?","Human eyes are much more sensitive to brightness (luminance/Y) changes than color (chrominance/Cb,Cr) changes. By separating them, JPEG can <span class='hl'>subsample chrominance</span> aggressively (e.g., 4:2:0 = half resolution for color) while preserving full luminance detail. This alone gives ~50% compression with minimal visible quality loss."),
    q(5,"Explain the GOP (Group of Pictures) pattern in MPEG.","A typical GOP: I B B P B B P B B I. The I-frame is a full image (reference point). P-frames store differences from the previous I/P frame. B-frames store differences from BOTH previous AND next frames — most compressed. GOP length affects seeking speed (more I-frames = faster seeking but larger files) and compression efficiency (fewer I-frames = better compression)."),
    q(5,"What is Arithmetic Coding and how is it different from Huffman?","Arithmetic Coding encodes the ENTIRE message as a single floating-point number between 0 and 1, instead of assigning codes to individual symbols. It's more efficient than Huffman for small alphabets or highly skewed probabilities because it doesn't require integer-bit codes. Used in JPEG 2000 and H.264 (CABAC)."),
]))

# U6
questions.append(('<h2 class="unit-header">Unit 6: User Interfaces</h2>', [
    q(6,"Explain the MVC architecture and why it matters for multimedia apps.","Model = data (media files, playlists). View = UI display (buttons, timeline, waveform). Controller = logic (play, pause, process events). Separation matters because the SAME backend engine can power different UIs — VLC has the same core on Windows, Mac, Linux, and Android. Only the View changes per platform."),
    q(6,"What are the Gestalt Principles and how do they apply to multimedia UI?","Proximity: grouped controls (play/pause/stop together) are understood as related. Similarity: all tabs look the same style. Closure: a loading circle with a gap is still perceived as a circle. Continuity: a horizontal timeline is naturally read left-to-right (past to future). These are subconscious visual perception principles that guide good UI design."),
    q(6,"List multimedia-specific UI features with examples.","Timeline (video editor with clips), Waveform display (Audacity audio visualization), Thumbnail strip (YouTube scrubber shows previews on hover), Drag & Drop (files to playlist), Preview panel (Instagram filter preview before posting), Multi-track editor (Premiere Pro layers for video + audio + effects)."),
    q(6,"What is the difference between System Software and Application Software in multimedia?","System Software: OS, device drivers, codecs, APIs — the infrastructure that makes multimedia POSSIBLE (DirectX, CoreAudio, FFmpeg). Application Software: end-user tools that USE that infrastructure — media players (VLC), editors (Premiere Pro), communication tools (Zoom). System SW is invisible; Application SW is what users interact with."),
]))

# U7
questions.append(('<h2 class="unit-header">Unit 7: Abstractions</h2>', [
    q(7,"Explain the difference between Libraries and Toolkits.","Library = YOU call it. A collection of reusable functions you invoke when needed (OpenGL for graphics, FFmpeg for video). Toolkit = IT calls you. A framework that provides the structure and calls YOUR code at appropriate times (Qt, JavaFX — you write event handlers, the toolkit calls them). This is called 'Inversion of Control.'"),
    q(7,"What are the 3 ways programming languages handle media?","Media as Types: language has built-in media types like 'Image' or 'Sound' (higher-level languages). Media as Files: media treated as ordinary files read/written through file I/O (most common). Media as Processes: each media stream is a separate concurrent process communicating via IPC (best for real-time multimedia — audio decoder + video renderer running simultaneously)."),
    q(7,"Explain IPC mechanisms used in multimedia systems.","Shared Memory: common memory region — video frames shared between capture and display (fastest). Message Passing: send/receive discrete messages — UI sends 'play' command to media engine. Pipes: one-way data channel — audio output piped to streaming encoder. Sockets: network communication — video streaming between client and server."),
    q(7,"How do application-specific vs application-generic metaphors work as classes?","Application-specific: classes unique to one application — e.g., a 'MedicalScan' class in a telemedicine app. Application-generic: reusable classes across many applications — e.g., 'MediaPlayer', 'AudioMixer', 'VideoRenderer'. The goal of OOP is to maximize generic classes so code can be reused across different multimedia applications."),
]))

# U8
questions.append(('<h2 class="unit-header">Unit 8: Applications</h2>', [
    q(8,"How does Netflix use multimedia technology end-to-end?","Content encoded in H.264/H.265 (Unit 5 compression). Own CDN 'Open Connect' places servers in ISPs (Unit 1 transmission). Adaptive Bitrate Streaming auto-adjusts quality 480p→4K based on speed. DRM via Widevine/FairPlay prevents piracy. Recommendation engine uses machine learning. This integrates Units 1, 5, 6, 7, and 8 concepts."),
    q(8,"Compare all 4 VOD types with real examples.","SVOD (Subscription): pay monthly, unlimited — Netflix, Disney+. TVOD (Transactional): pay per rental/purchase — iTunes movie rental. AVOD (Ad-supported): free with ads — YouTube free tier. PVOD (Premium): pay extra for early access — new movies released digitally before theater."),
    q(8,"Explain NLE and why it replaced linear editing.","Non-Linear Editing (NLE): any frame can be accessed instantly (random access) — like editing a Word document. Linear Editing: old tape-based method requiring sequential rewind/fast-forward. NLE revolutionized video production because you can cut, rearrange, and add effects at any point without re-recording. All modern editors (Premiere, DaVinci Resolve, Final Cut) use NLE."),
    q(8,"Why is multimedia critical for telemedicine in Nepal specifically?","Nepal's mountainous terrain makes physical access to specialists extremely difficult for rural populations. Telemedicine bridges this geographic gap: video conferencing connects remote health posts with Kathmandu hospitals, teleradiology sends X-rays digitally for expert interpretation, and mHealth apps deliver health information to remote communities via smartphones."),
]))

# BUILD HTML
body = ""
for header, qlist in questions:
    body += header + "\n" + "\n".join(qlist)

html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>MM Viva: Advanced Syllabus Questions</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Outfit:wght@400;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header><h1>MM Viva: Advanced Syllabus Questions</h1><p class="subtitle">Deeper questions within your syllabus — for when the examiner pushes further.</p></header>
<div class="container">
<div class="nav-links">
<a href="mm_viva_simple.html" class="nav-link">1. Simple Recurring</a>
<a href="mm_viva_advanced.html" class="nav-link active">2. Advanced Syllabus</a>
<a href="mm_viva_out_of_box.html" class="nav-link">3. Out of the Box</a>
</div>
{body}
</div>
<footer>MM Viva — Advanced Syllabus Questions | Multimedia Computing (CSC319) | All 8 Units Covered</footer>
</body></html>"""

out = os.path.join(os.path.dirname(__file__), "mm_viva_advanced.html")
with open(out, "w", encoding="utf-8") as f:
    f.write(html)
print(f"Generated: {out}")
