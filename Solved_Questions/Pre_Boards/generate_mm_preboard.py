"""
Multimedia Computing (CSC319) Pre-Board Answer Sheet Generator
Generates a comprehensive, exam-ready HTML file covering all unique questions
from the 2023 and 2024 Pre-Board examinations.
"""

import os

html_parts = []

# ============================================================
# PART 0: HTML HEAD + CSS
# ============================================================
html_parts.append(r"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Multimedia Computing (CSC319) Pre-Board Answers</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap');
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Inter', sans-serif; background: #0a0a1a; color: #d1d5db; line-height: 1.8; padding: 30px; }
        .wrap { max-width: 900px; margin: auto; }
        h1 { text-align: center; font-size: 1.8em; padding: 24px; background: linear-gradient(135deg, #e74c8b, #8b5cf6); color: #fff; border-radius: 16px; margin-bottom: 5px; box-shadow: 0 4px 15px rgba(139,92,246,0.3); }
        .subtitle { text-align: center; color: #9ca3af; margin-bottom: 30px; font-style: italic; }
        .group-hdr { text-align: center; font-size: 1.4em; color: #c084fc; margin: 35px 0 15px; padding: 12px; border: 2px solid #c084fc; border-radius: 12px; background: rgba(192, 132, 252, 0.05); }
        .year-tag { display: inline-block; background: linear-gradient(135deg, #f97316, #ea580c); color: #fff; padding: 3px 10px; border-radius: 12px; font-size: .75em; margin-left: 8px; vertical-align: middle; }
        .q-card { background: #111827; border: 1px solid #1f2937; border-radius: 14px; padding: 26px; margin: 22px 0; transition: all 0.3s ease; box-shadow: 0 4px 6px rgba(0,0,0,0.3); }
        .q-card:hover { border-color: #8b5cf6; transform: translateY(-2px); box-shadow: 0 6px 12px rgba(139,92,246,0.1); }
        .q-num { display: inline-block; background: linear-gradient(135deg, #7c3aed, #8b5cf6); color: #fff; font-weight: 700; padding: 4px 14px; border-radius: 20px; font-size: .85em; margin-bottom: 8px; }
        .marks { display: inline-block; background: #6366f1; color: #fff; padding: 3px 10px; border-radius: 12px; font-size: .8em; margin-left: 8px; }
        .q-title { color: #facc15; font-size: 1.15em; font-weight: 700; margin: 8px 0 16px; line-height: 1.4; border-bottom: 1px solid #374151; padding-bottom: 10px;}
        h4 { color: #c084fc; margin: 20px 0 10px; font-size: 1.05em; border-left: 3px solid #8b5cf6; padding-left: 10px; }
        p { margin: 10px 0; text-align: justify; }
        b { color: #e9d5ff; border-bottom: 1px dashed #7c3aed; }
        em { color: #818cf8; font-style: normal; }
        ul, ol { margin: 10px 0 10px 25px; }
        li { margin: 6px 0; }
        .def { background: linear-gradient(135deg, #1e1b4b, #0f0a2e); padding: 16px 20px; border-radius: 10px; margin: 15px 0; border-left: 4px solid #c084fc; font-size: 0.95em;}
        .formula { text-align: center; margin: 16px auto; padding: 16px; background: #1e1b4b; border: 1px dashed #818cf8; border-radius: 10px; font-size: 1.1em; color: #c8b6ff; font-family: 'Courier New', monospace; }
        .tip { background: rgba(59, 130, 246, 0.1); border-left: 4px solid #3b82f6; padding: 12px 16px; border-radius: 0 10px 10px 0; margin: 15px 0; color: #93c5fd; font-size: .95em; }
        table { width: 100%; border-collapse: collapse; margin: 16px 0; border-radius: 10px; overflow: hidden; box-shadow: 0 4px 6px rgba(0,0,0,0.2); }
        th { background: linear-gradient(135deg, #4c1d95, #6d28d9); color: #fff; padding: 12px; font-size: .95em; text-align: left; }
        td { padding: 10px 12px; border: 1px solid #374151; background: #1f2937; font-size: .95em; }
        tr:nth-child(even) td { background: #111827; }
        .solve { background: #1e293b; border: 1px solid #334155; padding: 18px; border-radius: 10px; margin: 15px 0; }
        .result { background: rgba(139, 92, 246, 0.1); border: 1px solid #8b5cf6; padding: 12px 16px; border-radius: 8px; margin: 15px 0; color: #c084fc; font-weight: 600; text-align: center; }
        pre { background: #0f172a; padding: 16px; border-radius: 8px; overflow-x: auto; font-family: 'Courier New', monospace; color: #e2e8f0; font-size: 0.9em; margin: 12px 0; border: 1px solid #334155; }
        .diagram { background: #0f172a; padding: 20px; border-radius: 10px; margin: 15px 0; border: 1px solid #334155; text-align: center; }
        .diagram pre { text-align: left; display: inline-block; border: none; margin: 0; }
    </style>
</head>
<body>
<div class="wrap">
    <h1>🎬 Multimedia Computing Pre-Board Answers</h1>
    <p class="subtitle">Compiled from 2023 & 2024 Pre-Board Examinations (CSC 319)</p>
""")

# ============================================================
# SECTION A: LONG ANSWER QUESTIONS
# ============================================================
html_parts.append("""
    <div class="group-hdr">📋 SECTION A — Long Answer Questions (2 × 10 = 20)</div>
""")

# ============================================================
# Q1 (2023): Data Compression Steps + Arithmetic + RLE
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q1</span><span class="marks">10 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Explain the major steps of data compression. Also describe Arithmetic encoding and Run length encoding technique with example.</div>

        <h4>A. Major Steps of Data Compression</h4>
        <div class="def">
            <b>Data Compression</b> is the process of encoding information using fewer bits than the original unencoded representation. It reduces storage space requirements and transmission bandwidth. The process generally follows these major steps:
        </div>

        <div class="solve">
            <ol>
                <li><b>Analysis of Input Data:</b> The source data (text, image, audio, video) is analyzed to identify patterns, redundancies, and statistical properties. This analysis determines which compression technique will be most effective.
                    <br>- <em>Statistical analysis:</em> Calculating frequency of symbols/characters.
                    <br>- <em>Redundancy identification:</em> Finding spatial, temporal, or psycho-visual redundancies.
                </li>
                <li><b>Transformation (Optional):</b> For some techniques (especially lossy), the data is transformed into a more compressible domain.
                    <br>- Example: Discrete Cosine Transform (DCT) in JPEG converts spatial pixel data into frequency coefficients.
                </li>
                <li><b>Quantization (Lossy only):</b> In lossy compression, transformed data is quantized — many similar values are mapped to a single representative value. This is where actual data loss occurs, controlled by a quality factor.
                </li>
                <li><b>Encoding:</b> The final step where the data (or quantized data) is encoded using a coding scheme to produce a compressed bitstream.
                    <br>- <em>Entropy Coding:</em> Huffman coding, Arithmetic coding (lossless).
                    <br>- <em>Source Coding:</em> Run-Length Encoding, Dictionary-based (LZW).
                </li>
                <li><b>Output Compressed Data:</b> The encoded bitstream is stored or transmitted. A header/metadata is usually attached containing information required for decoding (e.g., code tables, image dimensions).
                </li>
            </ol>
        </div>

        <h4>B. Arithmetic Encoding</h4>
        <div class="def">
            <b>Arithmetic coding</b> is an entropy-based lossless compression technique that encodes an entire message/string into a single floating-point number between 0.0 and 1.0. Unlike Huffman coding which assigns a fixed code to each symbol, arithmetic coding assigns a single fractional number to the entire input sequence, achieving compression rates very close to the theoretical entropy limit.
        </div>

        <div class="solve">
            <p><b>How It Works (Step-by-Step):</b></p>
            <ol>
                <li><b>Determine symbol probabilities:</b> Calculate the probability of each symbol appearing in the message.</li>
                <li><b>Assign initial ranges:</b> Divide the interval [0, 1) into sub-intervals proportional to each symbol's probability.</li>
                <li><b>Iteratively narrow the range:</b> For each symbol in the message, select the corresponding sub-interval and subdivide it again according to the same probability distribution.</li>
                <li><b>Output any number:</b> After processing all symbols, any floating-point number within the final sub-interval represents the entire encoded message.</li>
            </ol>

            <p><b>Example:</b> Encode the string "BAC" where P(A)=0.4, P(B)=0.3, P(C)=0.3</p>
            <p>Initial ranges: A=[0.0, 0.4), B=[0.4, 0.7), C=[0.7, 1.0)</p>

            <table>
                <tr><th>Step</th><th>Symbol</th><th>Low</th><th>High</th><th>Range</th></tr>
                <tr><td>Start</td><td>—</td><td>0.0</td><td>1.0</td><td>1.0</td></tr>
                <tr><td>1 (B)</td><td>B</td><td>0.4</td><td>0.7</td><td>0.3</td></tr>
                <tr><td>2 (A)</td><td>A</td><td>0.4</td><td>0.52</td><td>0.12</td></tr>
                <tr><td>3 (C)</td><td>C</td><td>0.484</td><td>0.52</td><td>0.036</td></tr>
            </table>

            <p><b>Calculation for Step 2 (encoding 'A' within B's range [0.4, 0.7)):</b></p>
            <p>New Low = 0.4 + (0.3 × 0.0) = 0.4</p>
            <p>New High = 0.4 + (0.3 × 0.4) = 0.52</p>

            <p><b>Calculation for Step 3 (encoding 'C' within [0.4, 0.52)):</b></p>
            <p>Range = 0.52 - 0.4 = 0.12</p>
            <p>New Low = 0.4 + (0.12 × 0.7) = 0.484</p>
            <p>New High = 0.4 + (0.12 × 1.0) = 0.52</p>
        </div>
        <div class="result">Encoded value: Any number in [0.484, 0.52), e.g., <b>0.5</b> represents "BAC"</div>

        <h4>C. Run-Length Encoding (RLE)</h4>
        <div class="def">
            <b>Run-Length Encoding (RLE)</b> is one of the simplest and oldest forms of lossless data compression. It replaces consecutive occurrences of the same data value (called a "run") with a single data value and a count of how many times it appears consecutively.
        </div>

        <div class="solve">
            <p><b>How It Works:</b></p>
            <ol>
                <li>Scan the input data sequentially from left to right.</li>
                <li>Identify consecutive repeating characters/values (a "run").</li>
                <li>Replace each run with: (Character, Count) pair.</li>
            </ol>

            <p><b>Example:</b></p>
            <p>Original data: <code>AAABBBCCDDDDDDEEEE</code></p>
            <p>RLE Compressed: <code>A3B3C2D6E4</code></p>
            <p>Original size: 18 characters → Compressed size: 10 characters</p>

            <p><b>Best Case:</b> Data with long runs (e.g., bitmap images with large uniform areas).</p>
            <p><b>Worst Case:</b> Data with no repetition (e.g., "ABCDEFG" → "A1B1C1D1E1F1G1" — actually increases size).</p>

            <div class="tip">RLE is extensively used in fax transmission, BMP image compression, and as a step within more complex compression schemes like JPEG (applied after zigzag scanning of quantized DCT coefficients).</div>
        </div>
    </div>
""")

# ============================================================
# Q2 (2023): Image Synthesis, Analysis, Transmission + Color Models
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q2</span><span class="marks">10 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Write about image synthesis, analysis and transmission. List out the various color models and describe them in brief.</div>

        <h4>A. Image Synthesis</h4>
        <div class="solve">
            <p><b>Image synthesis</b> refers to the process of creating or generating images using computers. It involves constructing visual representations from mathematical models and data rather than capturing them from the real world.</p>
            <ul>
                <li><b>Ray Tracing:</b> Simulates light rays from the camera through each pixel, computing intersections with objects for photorealistic rendering.</li>
                <li><b>Radiosity:</b> Energy-based approach that calculates diffuse inter-reflections of light between surfaces for realistic global illumination.</li>
                <li><b>Rasterization:</b> Converts 3D geometric primitives (polygons) into 2D screen pixels, used in real-time graphics (games, CAD).</li>
                <li><b>Applications:</b> Video games, medical visualization, architectural walkthroughs, movie VFX, scientific simulation.</li>
            </ul>
        </div>

        <h4>B. Image Analysis</h4>
        <div class="solve">
            <p><b>Image analysis</b> is the extraction of meaningful information from images using computational techniques. It is the reverse of synthesis — starting from an image and extracting data/features.</p>
            <ul>
                <li><b>Image Segmentation:</b> Dividing an image into meaningful regions based on color, texture, or edges.</li>
                <li><b>Feature Extraction:</b> Detecting edges, corners, textures, shapes, and patterns within images.</li>
                <li><b>Object Recognition:</b> Identifying and classifying objects within images (e.g., face recognition, OCR).</li>
                <li><b>Image Recognition Steps:</b>
                    <br>1. <em>Preprocessing:</em> Noise removal, contrast enhancement, filtering.
                    <br>2. <em>Segmentation:</em> Isolating regions of interest.
                    <br>3. <em>Feature Extraction:</em> Computing descriptors (shape, color histogram, texture).
                    <br>4. <em>Classification:</em> Matching against known patterns or using machine learning models.
                </li>
            </ul>
        </div>

        <h4>C. Image Transmission</h4>
        <div class="solve">
            <p><b>Image transmission</b> involves sending digital images from one location to another over a communication network.</p>
            <ul>
                <li><b>Key Challenges:</b> Bandwidth limitations, transmission delay, data loss/corruption, resolution trade-offs.</li>
                <li><b>Progressive Transmission:</b> Sending a low-resolution version first, then progressively refining it (e.g., progressive JPEG, interlaced PNG).</li>
                <li><b>Compression:</b> Essential for efficient transmission; uses lossy (JPEG) or lossless (PNG) techniques to reduce data size before sending.</li>
                <li><b>Error Handling:</b> Error detection codes (checksums), retransmission protocols, and error-resilient coding help maintain image quality over noisy channels.</li>
            </ul>
        </div>

        <h4>D. Color Models</h4>
        <div class="solve">
            <p>A <b>color model</b> is a mathematical system for representing colors as tuples of numbers (e.g., triplets). The major color models are:</p>

            <table>
                <tr><th>Color Model</th><th>Components</th><th>Usage</th></tr>
                <tr>
                    <td><b>RGB</b></td>
                    <td>Red, Green, Blue (additive primary colors)</td>
                    <td>Display screens/monitors, TV, cameras. Colors are created by adding light. (0,0,0)=Black, (255,255,255)=White.</td>
                </tr>
                <tr>
                    <td><b>CMYK</b></td>
                    <td>Cyan, Magenta, Yellow, Key/Black (subtractive)</td>
                    <td>Printing industry. Colors are created by subtracting light absorbed by inks on white paper.</td>
                </tr>
                <tr>
                    <td><b>HSV / HSB</b></td>
                    <td>Hue, Saturation, Value/Brightness</td>
                    <td>Color pickers in graphics software. More intuitive for human color perception than RGB.</td>
                </tr>
                <tr>
                    <td><b>YUV / YCbCr</b></td>
                    <td>Y=Luminance (brightness), U/Cb and V/Cr = Chrominance (color info)</td>
                    <td>Video systems (PAL, NTSC), JPEG/MPEG compression. Separates brightness from color, enabling chroma subsampling.</td>
                </tr>
                <tr>
                    <td><b>CIE XYZ</b></td>
                    <td>X, Y, Z tristimulus values</td>
                    <td>Device-independent reference standard. All visible colors can be expressed in this model.</td>
                </tr>
            </table>
        </div>
    </div>
""")

# ============================================================
# Q3 (2023): Abstraction levels with block diagram
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q3</span><span class="marks">10 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Explain the abstraction levels of the programming use in multimedia system with block diagram.</div>

        <h4>Abstraction Levels in Multimedia Programming</h4>
        <div class="def">
            Programming multimedia systems involves multiple layers of abstraction, each providing a higher-level interface that hides the complexity of the layer below. These levels range from low-level hardware interaction to high-level authoring environments that require no programming skills.
        </div>

        <div class="diagram">
<pre>
┌─────────────────────────────────────────────────────┐
│          Level 6: AUTHORING TOOLS                   │
│    (Macromedia Director, Adobe Premiere, Flash)      │
├─────────────────────────────────────────────────────┤
│          Level 5: TOOLKITS                          │
│    (Qt Multimedia, Java Media Framework, SDL)        │
├─────────────────────────────────────────────────────┤
│          Level 4: HIGHER PROGRAMMING LANGUAGES      │
│    (Java, C++, Python with OOP approaches)           │
├─────────────────────────────────────────────────────┤
│          Level 3: LIBRARIES                         │
│    (OpenGL, DirectX, FFmpeg, OpenCV)                 │
├─────────────────────────────────────────────────────┤
│          Level 2: SYSTEM SOFTWARE / OS              │
│    (Device Drivers, Media Subsystems, APIs)          │
├─────────────────────────────────────────────────────┤
│          Level 1: HARDWARE                          │
│    (GPU, Sound Card, Display, Capture Devices)       │
└─────────────────────────────────────────────────────┘
         ↑ Increasing Abstraction (Ease of Use)
         ↓ Increasing Control (Performance)
</pre>
        </div>

        <div class="solve">
            <ol>
                <li><b>Hardware Level (Level 1):</b>
                    <br>The lowest level dealing directly with physical multimedia devices — graphics cards (GPU), sound cards, video capture hardware, display monitors, speakers, and input devices. Programming at this level means writing firmware or accessing hardware registers directly. It offers maximum performance but is extremely complex and non-portable.
                </li>
                <li><b>System Software / Operating System Level (Level 2):</b>
                    <br>The OS provides device drivers and low-level APIs that abstract hardware details. It manages multimedia resources, device I/O, memory allocation, and scheduling.
                    <br>- <em>Data as Time Capsules:</em> Media data is treated as discrete, time-stamped units (frames, samples) stored and retrieved as needed.
                    <br>- <em>Data as Streams:</em> Continuous media (audio/video) is handled as real-time data streams with timing and synchronization requirements.
                </li>
                <li><b>Libraries Level (Level 3):</b>
                    <br>Pre-written collections of functions/routines that provide specific multimedia capabilities. Examples include:
                    <br>- <em>OpenGL / DirectX:</em> Graphics rendering libraries.
                    <br>- <em>FFmpeg:</em> Audio/video encoding and decoding.
                    <br>- <em>OpenCV:</em> Computer vision and image processing.
                    <br>Libraries save development time but still require significant programming knowledge.
                </li>
                <li><b>Higher Programming Languages (Level 4):</b>
                    <br>General-purpose languages enhanced with multimedia capabilities:
                    <br>- <em>Media as Types:</em> Multimedia data is defined as native data types (image, audio, video objects).
                    <br>- <em>Media as Files:</em> Media treated as file objects with read/write operations.
                    <br>- <em>Media as Processes:</em> Media handled as concurrent running processes requiring inter-process communication (IPC).
                    <br>- <b>Object-Oriented Approaches:</b> Classes represent media objects, devices, and processing units with inheritance, polymorphism, and encapsulation.
                </li>
                <li><b>Toolkits Level (Level 5):</b>
                    <br>Pre-built component frameworks that combine libraries and provide higher-level building blocks for multimedia applications. They offer drag-and-drop widgets, media players, timeline editors, and UI components. Examples: Qt Multimedia, Java Media Framework (JMF), Simple DirectMedia Layer (SDL).
                </li>
                <li><b>Authoring Tools Level (Level 6):</b>
                    <br>The highest abstraction level. These are complete visual environments that allow non-programmers to create multimedia content through graphical interfaces with minimal or no coding. Examples: Adobe Premiere (video editing), Macromedia Director (interactive multimedia), Flash (web animations), PowerPoint (presentations).
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q4 (2024): Global Structure + Types of Medium
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q4</span><span class="marks">10 marks</span><span class="year-tag">2024</span>
        <div class="q-title">Explain the global structure of multimedia system. What are the different types of medium? Explain. (5+5=10)</div>

        <h4>A. Global Structure of Multimedia System</h4>
        <div class="def">
            The global structure of a multimedia system describes its overall architecture organized into three main <b>domains</b> that span the entire ecosystem from device hardware to end-user applications.
        </div>

        <div class="diagram">
<pre>
    ┌─────────────────────────────────────────────┐
    │           APPLICATION DOMAIN                │
    │  (Multimedia Applications, Authoring,       │
    │   Presentations, E-learning, Games)         │
    ├─────────────────────────────────────────────┤
    │             SYSTEM DOMAIN                   │
    │  (Operating System, File Systems,           │
    │   Network Protocols, Databases,             │
    │   Compression/Decompression Engines)        │
    ├─────────────────────────────────────────────┤
    │             DEVICE DOMAIN                   │
    │  (Hardware: GPU, Sound Card, Camera,        │
    │   Microphone, Display, Speakers, Storage)   │
    └─────────────────────────────────────────────┘
      ←── Cross-Domain Interactions ──→
</pre>
        </div>

        <div class="solve">
            <ol>
                <li><b>Device Domain:</b> Encompasses all the physical hardware components used for capturing, processing, storing, and presenting multimedia data. This includes input devices (cameras, microphones, scanners), output devices (monitors, speakers, printers), storage devices (HDDs, SSDs, optical discs), and processing units (CPU, GPU, DSP chips).</li>
                <li><b>System Domain:</b> Comprises the software infrastructure that bridges the hardware and applications. This includes the operating system (managing device drivers, memory, scheduling), file systems (for media storage formats), networking protocols (for media streaming/transmission), database management systems (for media cataloging), and compression/decompression engines (codecs).</li>
                <li><b>Application Domain:</b> The top layer containing all end-user multimedia applications — media players, editors, authoring systems, video conferencing, e-learning platforms, games, virtual reality applications, and web browsers with multimedia support.</li>
                <li><b>Cross-Domain Interactions:</b> The three domains are not isolated; they interact continuously. For example, a video conferencing application (application domain) uses codecs and network protocols (system domain) to transmit captured video from a webcam (device domain).</li>
            </ol>
        </div>

        <h4>B. Different Types of Medium</h4>
        <div class="solve">
            <p>A <b>medium</b> is any means through which information is conveyed. In multimedia systems, mediums are classified into the following types:</p>

            <table>
                <tr><th>Medium Type</th><th>Description</th><th>Examples</th></tr>
                <tr>
                    <td><b>Perception Medium</b></td>
                    <td>The medium through which humans perceive information using their senses (how we <em>experience</em> data).</td>
                    <td>Seeing (visual), hearing (auditory), touching (tactile)</td>
                </tr>
                <tr>
                    <td><b>Representation Medium</b></td>
                    <td>Defines how information is internally encoded and represented digitally within the computer system.</td>
                    <td>ASCII/Unicode (text), JPEG/PNG (images), MP3/WAV (audio), MPEG (video)</td>
                </tr>
                <tr>
                    <td><b>Presentation Medium</b></td>
                    <td>The physical tools/devices used to input information into or output information from the computer (the I/O interface).</td>
                    <td>Input: Keyboard, mouse, microphone, camera. Output: Monitor, speaker, printer</td>
                </tr>
                <tr>
                    <td><b>Storage Medium</b></td>
                    <td>The physical material or device on which digital data is persistently stored.</td>
                    <td>Hard disk, SSD, CD/DVD, USB drive, magnetic tape, cloud storage</td>
                </tr>
                <tr>
                    <td><b>Transmission Medium</b></td>
                    <td>The physical pathway or channel used to carry data between different locations or systems.</td>
                    <td>Copper cable, optical fiber, radio waves (Wi-Fi), satellite links</td>
                </tr>
                <tr>
                    <td><b>Information Exchange Medium</b></td>
                    <td>The carriers used for exchanging information between different systems or parties, combining storage and transmission.</td>
                    <td>Network packets, email, removable drives, file transfer protocols</td>
                </tr>
            </table>
        </div>
    </div>
""")

# ============================================================
# Q5 (2024): Huffman Tree + Encode "OUTSET"
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q5</span><span class="marks">10 marks</span><span class="year-tag">2024</span>
        <div class="q-title">Given the following set of characters and their frequencies, construct a Huffman tree, generate the Huffman codes, and encode the string "OUTSET". Also explain each steps.</div>

        <h4>Given Data</h4>
        <table>
            <tr><th>Character</th><th>Frequency</th></tr>
            <tr><td>A</td><td>10</td></tr>
            <tr><td>E</td><td>15</td></tr>
            <tr><td>I</td><td>12</td></tr>
            <tr><td>O</td><td>3</td></tr>
            <tr><td>U</td><td>4</td></tr>
            <tr><td>S</td><td>13</td></tr>
            <tr><td>T</td><td>1</td></tr>
        </table>

        <h4>Step 1: Sort by Frequency (Ascending)</h4>
        <div class="solve">
            <p>T(1), O(3), U(4), A(10), I(12), S(13), E(15)</p>
        </div>

        <h4>Step 2: Build the Huffman Tree (Bottom-Up)</h4>
        <div class="solve">
            <p>We repeatedly combine the two nodes with the <b>lowest frequency</b> into a new parent node whose frequency is their sum.</p>

            <p><b>Iteration 1:</b> Combine T(1) + O(3) = <em>TO</em>(4)</p>
            <p>Queue: U(4), TO(4), A(10), I(12), S(13), E(15)</p>

            <p><b>Iteration 2:</b> Combine U(4) + TO(4) = <em>UTO</em>(8)</p>
            <p>Queue: UTO(8), A(10), I(12), S(13), E(15)</p>

            <p><b>Iteration 3:</b> Combine UTO(8) + A(10) = <em>UTOA</em>(18)</p>
            <p>Queue: I(12), S(13), E(15), UTOA(18)</p>

            <p><b>Iteration 4:</b> Combine I(12) + S(13) = <em>IS</em>(25)</p>
            <p>Queue: E(15), UTOA(18), IS(25)</p>

            <p><b>Iteration 5:</b> Combine E(15) + UTOA(18) = <em>EUTOA</em>(33)</p>
            <p>Queue: IS(25), EUTOA(33)</p>

            <p><b>Iteration 6:</b> Combine IS(25) + EUTOA(33) = <em>Root</em>(58)</p>
        </div>

        <h4>Step 3: Huffman Tree Diagram</h4>
        <div class="diagram">
<pre>
                   [Root: 58]
                  /          \
              [IS: 25]     [EUTOA: 33]
              /    \        /       \
          I(12)  S(13)   E(15)   [UTOA: 18]
                                  /       \
                              [UTO: 8]   A(10)
                               /    \
                            U(4)  [TO: 4]
                                   /   \
                                T(1)  O(3)

    Convention: Left branch = 0, Right branch = 1
</pre>
        </div>

        <h4>Step 4: Generate Huffman Codes (Traverse from Root)</h4>
        <div class="solve">
            <p>Assigning <b>0</b> for left branch and <b>1</b> for right branch:</p>
            <table>
                <tr><th>Character</th><th>Frequency</th><th>Huffman Code</th><th>Code Length</th></tr>
                <tr><td><b>I</b></td><td>12</td><td><b>00</b></td><td>2 bits</td></tr>
                <tr><td><b>S</b></td><td>13</td><td><b>01</b></td><td>2 bits</td></tr>
                <tr><td><b>E</b></td><td>15</td><td><b>10</b></td><td>2 bits</td></tr>
                <tr><td><b>A</b></td><td>10</td><td><b>111</b></td><td>3 bits</td></tr>
                <tr><td><b>U</b></td><td>4</td><td><b>1100</b></td><td>4 bits</td></tr>
                <tr><td><b>T</b></td><td>1</td><td><b>11010</b></td><td>5 bits</td></tr>
                <tr><td><b>O</b></td><td>3</td><td><b>11011</b></td><td>5 bits</td></tr>
            </table>

            <div class="tip"><b>Observation:</b> Characters with higher frequency get shorter codes (E, S, I → 2 bits), while rarer characters get longer codes (T, O → 5 bits). This is the fundamental principle behind Huffman's optimal prefix coding.</div>
        </div>

        <h4>Step 5: Encode the String "OUTSET"</h4>
        <div class="solve">
            <table>
                <tr><th>Character</th><th>Code</th></tr>
                <tr><td>O</td><td>11011</td></tr>
                <tr><td>U</td><td>1100</td></tr>
                <tr><td>T</td><td>11010</td></tr>
                <tr><td>S</td><td>01</td></tr>
                <tr><td>E</td><td>10</td></tr>
                <tr><td>T</td><td>11010</td></tr>
            </table>
        </div>
        <div class="result">
            Encoded "OUTSET" = <b>11011 1100 11010 01 10 11010</b><br>
            = <b>110111100110100110 11010</b> (23 bits total)<br><br>
            Without compression (3 bits per symbol for 7 unique chars): 6 × 3 = 18 bits<br>
            With Huffman (variable): 5+4+5+2+2+5 = 23 bits<br>
            <em>(For this short string, Huffman may not compress well, but for large data with skewed frequencies, the savings are substantial.)</em>
        </div>
    </div>
""")

# ============================================================
# Q6 (2024): General Design Issues + Multimedia UI Criteria
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q6</span><span class="marks">10 marks</span><span class="year-tag">2024</span>
        <div class="q-title">What are the general design issues in user interface? Discuss the design criteria for multimedia user interface with example. (5+5=10)</div>

        <h4>A. General Design Issues in User Interface</h4>
        <div class="solve">
            <p>Designing an effective user interface for any system — and especially multimedia systems — involves addressing these fundamental design issues:</p>

            <ol>
                <li><b>Architectural Issues:</b>
                    <br>The logical structure and organization of the interface. Should it use menus, command lines, or direct manipulation? How should information be hierarchically organized? What is the navigation flow between different screens/states?
                </li>
                <li><b>Information Characteristics for Presentation:</b>
                    <br>Deciding <em>what</em> information to present and <em>how</em> to present it. This involves choosing between text, graphics, audio, video, or animation to convey specific information most effectively. Key considerations:
                    <br>- <em>Information density:</em> Avoid cluttering the screen.
                    <br>- <em>Relevance:</em> Show only what the user needs at any given time.
                    <br>- <em>Modality:</em> Select the most appropriate media type for the content.
                </li>
                <li><b>Presentation Function:</b>
                    <br>The mapping between the data/content and its visual/auditory representation on screen. This includes layout design, typography, color schemes, icon design, and how multiple media elements are coordinated and synchronized in time and space.
                </li>
                <li><b>Presentation Design Knowledge:</b>
                    <br>Applying established design principles and human factors knowledge:
                    <br>- <em>Consistency:</em> Similar actions should produce similar results.
                    <br>- <em>Feedback:</em> Users should receive clear feedback for every action.
                    <br>- <em>Error prevention:</em> Design should minimize user errors.
                    <br>- <em>Aesthetic integrity:</em> Clean, visually pleasing interface.
                </li>
                <li><b>Effective Human-Computer Interaction (HCI):</b>
                    <br>Ensuring the interface is intuitive, efficient, and satisfying. Users should accomplish their tasks with minimum effort and confusion. The interface should be accessible to users with varying skill levels and abilities.
                </li>
            </ol>
        </div>

        <h4>B. Design Criteria for Multimedia User Interface (with Examples)</h4>
        <div class="solve">
            <ol>
                <li><b>User-Friendliness (Easy to Learn):</b>
                    <br>The interface should be intuitive enough for first-time users.
                    <br><em>Example:</em> A video player app (like VLC) uses universally understood icons — ▶ for play, ⏸ for pause, ⏹ for stop — requiring no training.
                </li>
                <li><b>Instruction & Help:</b>
                    <br>Clear on-screen instructions, tooltips, and help documentation should be readily available.
                    <br><em>Example:</em> Adobe Photoshop provides contextual tooltips when hovering over tools and an integrated help system.
                </li>
                <li><b>Presentation Quality:</b>
                    <br>Media elements (images, video, audio) must be displayed with appropriate quality, synchronization, and timing.
                    <br><em>Example:</em> YouTube's adaptive streaming adjusts video quality based on network bandwidth to ensure smooth playback.
                </li>
                <li><b>Dialogue Boxes:</b>
                    <br>Interactive dialogue boxes should be clear, concise, and provide meaningful options. They should not overwhelm users with too many choices.
                    <br><em>Example:</em> An export dialog in a video editor offering presets like "YouTube 1080p", "Instagram Story", etc.
                </li>
                <li><b>Additional Design Criteria:</b>
                    <br>- <em>Responsiveness:</em> Interface must respond promptly to user actions.
                    <br>- <em>Consistency:</em> Uniform use of colors, fonts, and layouts across the application.
                    <br>- <em>Customizability:</em> Allow users to personalize the interface (themes, layouts).
                    <br><em>Example:</em> Spotify allows users to customize playlists, switch between light/dark modes, and rearrange library views.
                </li>
                <li><b>Design-Specific Criteria for Multimedia:</b>
                    <br>- <em>Media Synchronization:</em> Audio and video must be perfectly synchronized (lip sync).
                    <br>- <em>Temporal Control:</em> Users need timeline-based controls (seek bar, scrubbing, frame-by-frame navigation).
                    <br>- <em>Multi-modal Interaction:</em> Supporting touch, voice, gesture, and traditional input methods.
                    <br><em>Example:</em> A multimedia e-learning platform combining synchronized video lectures, interactive quizzes, and downloadable notes — all coordinated through a single timeline interface.
                </li>
            </ol>
        </div>
    </div>
""")


# ============================================================
# SECTION B: SHORT ANSWER QUESTIONS
# ============================================================
html_parts.append("""
    <div class="group-hdr">📋 SECTION B — Short Answer Questions (8 × 5 = 40)</div>
""")

# ============================================================
# Q7: Stages in multimedia application development
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q7</span><span class="marks">5 marks</span><span class="year-tag">2023</span>
        <div class="q-title">What are the different stages in multimedia application development? Explain.</div>

        <div class="solve">
            <p>Developing a multimedia application follows a structured lifecycle with the following key stages:</p>
            <ol>
                <li><b>Concept & Planning:</b>
                    <br>Define the project scope, target audience, objectives, and overall concept. Create a project plan with timelines, budget, and resource allocation. Determine what media types (text, images, audio, video, animation) will be used.
                </li>
                <li><b>Design & Storyboarding:</b>
                    <br>Create the detailed design of the application, including UI/UX wireframes, navigation flow diagrams, and storyboards. Storyboards outline each screen/scene sequentially, specifying the media elements, interactions, and transitions for each.
                </li>
                <li><b>Content Creation & Media Production:</b>
                    <br>Produce or acquire all media assets — writing text content, creating graphics/illustrations, recording audio/voiceovers, shooting video footage, and designing animations. Each media element is created to the required specifications (resolution, format, duration).
                </li>
                <li><b>Authoring & Integration:</b>
                    <br>Assemble all media elements into a cohesive application using authoring tools (e.g., Adobe Animate, Unity) or programming languages. This involves integrating media, adding interactivity (buttons, navigation, forms), synchronizing audio/video, and implementing the application logic.
                </li>
                <li><b>Testing & Quality Assurance:</b>
                    <br>Rigorously test the application for functionality (all links/buttons work), compatibility (different devices/browsers), performance (loading times, media playback smoothness), usability, and media quality. Debug and fix identified issues.
                </li>
                <li><b>Distribution & Delivery:</b>
                    <br>Deploy the completed application to its intended platform — web server, app store, CD/DVD, or kiosk. This includes packaging, publishing, and making the application available to end users.
                </li>
                <li><b>Maintenance & Updates:</b>
                    <br>Post-release support including bug fixes, content updates, performance optimization, and adding new features based on user feedback.
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q8: Dithering Technique
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q8</span><span class="marks">5 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Explain the Dithering technique in detail.</div>

        <div class="def">
            <b>Dithering</b> is a technique used in computer graphics to create the illusion of color depth and smooth tonal transitions in images that have a limited color palette. It intentionally applies a pattern of noise or error distribution to the pixels, simulating colors that are unavailable in the restricted palette.
        </div>

        <div class="solve">
            <p><b>Why Dithering is Needed:</b></p>
            <p>When an image with millions of colors (24-bit, 16.7M colors) needs to be displayed on a device or format that supports only a limited number of colors (e.g., 256 colors for GIF), directly reducing colors causes visible color banding — harsh, unnatural transitions between color regions. Dithering mitigates this problem.</p>

            <p><b>How It Works:</b></p>
            <p>Dithering arranges pixels of available colors in specific patterns so that the human eye perceives intermediate colors that don't actually exist in the palette. From a distance, the mixture of adjacent colored pixels blends together visually.</p>

            <p><b>Types of Dithering:</b></p>
            <ol>
                <li><b>Ordered Dithering (Pattern Dithering):</b>
                    <br>Uses a fixed matrix (e.g., Bayer matrix) as a threshold map. Each pixel's value is compared against the corresponding matrix value to decide whether to round up or down to the nearest available color.
                    <br><em>Pros:</em> Fast, deterministic, no error propagation.
                    <br><em>Cons:</em> Can produce visible repeating patterns.
                </li>
                <li><b>Error Diffusion Dithering (Floyd-Steinberg):</b>
                    <br>The quantization error for each pixel is distributed ("diffused") to neighboring unprocessed pixels.
                    <br>The Floyd-Steinberg algorithm distributes the error as:
                    <br>→ 7/16 to the right neighbor
                    <br>→ 3/16 to the bottom-left
                    <br>→ 5/16 to directly below
                    <br>→ 1/16 to the bottom-right.
                    <br><em>Pros:</em> Produces high-quality, natural-looking results.
                    <br><em>Cons:</em> Slower (sequential processing required).
                </li>
                <li><b>Random Dithering:</b>
                    <br>Adds random noise to each pixel before quantization.
                    <br><em>Pros:</em> Very simple to implement.
                    <br><em>Cons:</em> Produces grainy, noisy results — lowest quality of all methods.
                </li>
            </ol>

            <p><b>Applications:</b> GIF image creation, printing (halftoning), displaying images on limited-color displays, audio dithering (reducing bit depth in digital audio).</p>
        </div>
    </div>
""")

# ============================================================
# Q9: JPEG Compression Process
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q9</span><span class="marks">5 marks</span><span class="year-tag">2023 & 2024</span>
        <div class="q-title">Explain the steps of JPEG compression process in detail. / What is quantization in JPEG compression, and how does it contribute to compression?</div>

        <h4>Steps of JPEG Compression</h4>
        <div class="solve">
            <ol>
                <li><b>Color Space Conversion (RGB → YCbCr):</b>
                    <br>The image is converted from RGB color space to YCbCr, where Y = luminance (brightness) and Cb, Cr = chrominance (color). This separation is critical because the human eye is more sensitive to brightness than color, allowing more aggressive compression of chrominance components.
                </li>
                <li><b>Chroma Subsampling:</b>
                    <br>The chrominance channels (Cb, Cr) are downsampled (typically 4:2:0 — reducing color resolution by half in both dimensions), since the eye doesn't notice color detail loss as easily. This alone reduces data by ~50%.
                </li>
                <li><b>Block Splitting:</b>
                    <br>Each channel is divided into non-overlapping 8×8 pixel blocks. Each block is processed independently through the remaining steps.
                </li>
                <li><b>Discrete Cosine Transform (DCT):</b>
                    <br>Each 8×8 block is transformed from the spatial domain to the frequency domain using the 2D DCT formula. This produces an 8×8 matrix of frequency coefficients:
                    <br>- The DC coefficient (top-left, position [0,0]) represents the average intensity of the block.
                    <br>- AC coefficients represent progressively higher spatial frequencies away from the DC corner.
                    <br>- Most natural image energy concentrates in the low-frequency (upper-left) coefficients.
                </li>
                <li><b>Quantization (Lossy Step):</b>
                    <br>Each DCT coefficient is divided by a corresponding value from a quantization matrix and rounded to the nearest integer. Higher-frequency coefficients are divided by larger values, driving many of them to zero. This is the <em>primary source of data loss</em> and compression in JPEG.
                    <br>- Higher quality factor → smaller quantization values → less loss → larger file.
                    <br>- Lower quality factor → larger quantization values → more loss → smaller file.
                </li>
                <li><b>Zigzag Scanning:</b>
                    <br>The 8×8 quantized matrix is read in a zigzag order (from top-left to bottom-right) to arrange coefficients from low frequency to high frequency. This groups the many trailing zeros (high-frequency coefficients zeroed by quantization) together for efficient encoding.
                </li>
                <li><b>Entropy Coding (RLE + Huffman):</b>
                    <br>- <em>Run-Length Encoding (RLE):</em> The zigzag sequence of zeros and non-zero values is encoded as (skip, value) pairs where "skip" is the number of consecutive zeros.
                    <br>- <em>Huffman Coding:</em> The RLE symbols are further compressed using variable-length Huffman codes, assigning shorter codes to more frequent symbols.
                </li>
            </ol>
        </div>

        <div class="tip"><b>Quantization's Contribution:</b> Quantization is the ONLY lossy step in JPEG. It exploits the human visual system's insensitivity to high-frequency detail by aggressively reducing precision of high-frequency DCT coefficients. Without quantization, JPEG would achieve almost no compression (DCT alone doesn't reduce data — it just reorganizes it).</div>
    </div>
""")

# ============================================================
# Q10: MIDI Messages
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q10</span><span class="marks">5 marks</span><span class="year-tag">2023 & 2024</span>
        <div class="q-title">Explain different types of MIDI message with example.</div>

        <div class="def">
            <b>MIDI (Musical Instrument Digital Interface)</b> is a protocol for communication between electronic musical instruments, computers, and audio devices. MIDI messages are digital instructions that describe <em>what notes</em> to play, how loud, for how long, etc., rather than carrying actual audio waveforms. They are extremely compact (typically 1-3 bytes each).
        </div>

        <div class="solve">
            <p>MIDI messages are broadly classified into two categories:</p>

            <p><b>1. Channel Messages</b> (sent to specific MIDI channels, 1-16):</p>
            <ul>
                <li><b>Note On:</b> Triggers a note to start playing.
                    <br><em>Format:</em> [Status byte | Note Number (0-127) | Velocity (0-127)]
                    <br><em>Example:</em> Note On, Channel 1, Note 60 (Middle C), Velocity 100 — plays Middle C at a moderately loud volume.
                </li>
                <li><b>Note Off:</b> Stops a currently playing note.
                    <br><em>Example:</em> Note Off, Channel 1, Note 60, Velocity 0 — stops Middle C.
                </li>
                <li><b>Program Change:</b> Changes the instrument/sound (patch) on a channel.
                    <br><em>Example:</em> Program Change, Channel 1, Program 1 — switches channel 1 to play Piano.
                </li>
                <li><b>Control Change (CC):</b> Modifies controller parameters like volume, pan, sustain pedal, modulation.
                    <br><em>Example:</em> CC, Channel 1, Controller 7 (Volume), Value 90 — sets channel volume to ~70%.
                </li>
                <li><b>Pitch Bend:</b> Smoothly bends the pitch of all notes on a channel up or down.
                    <br><em>Example:</em> Pitch Bend, Channel 1, Value 16383 — bends pitch up by the maximum amount.
                </li>
                <li><b>Aftertouch (Pressure):</b>
                    <br>- <em>Channel Pressure:</em> Overall pressure applied to any key on the channel.
                    <br>- <em>Polyphonic Key Pressure:</em> Pressure applied to each individual key separately.
                </li>
            </ul>

            <p><b>2. System Messages</b> (not channel-specific):</p>
            <ul>
                <li><b>System Exclusive (SysEx):</b> Manufacturer-specific data for custom device configuration (e.g., downloading a synth patch from computer to a keyboard).</li>
                <li><b>System Real-Time:</b> Timing/synchronization messages for keeping MIDI devices in sync.
                    <br>- <em>Timing Clock:</em> Sent 24 times per quarter note for tempo synchronization.
                    <br>- <em>Start, Stop, Continue:</em> Control playback of sequencers.
                </li>
                <li><b>System Common:</b> Song Position Pointer, Song Select, Tune Request — general utility messages.</li>
            </ul>
        </div>
    </div>
""")

# ============================================================
# Q11: Computer Video Formats
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q11</span><span class="marks">5 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Describe different types of computer video format.</div>

        <div class="solve">
            <p>Computer video formats are defined by their <b>container format</b> (how data is packaged/stored) and <b>codec</b> (how data is compressed/decompressed). The major formats include:</p>

            <table>
                <tr><th>Format</th><th>Full Name / Codec</th><th>Description</th></tr>
                <tr>
                    <td><b>AVI</b></td>
                    <td>Audio Video Interleave (Microsoft)</td>
                    <td>One of the earliest video container formats. Stores audio and video data interleaved in the file. Supports various codecs. Produces large file sizes due to minimal compression in its basic form. Widely compatible but outdated.</td>
                </tr>
                <tr>
                    <td><b>MP4</b></td>
                    <td>MPEG-4 Part 14</td>
                    <td>The most widely used format today. Container for H.264/H.265 video and AAC audio codecs. Excellent compression ratio with high quality. Used for web streaming, mobile devices, and broadcasting.</td>
                </tr>
                <tr>
                    <td><b>MOV</b></td>
                    <td>Apple QuickTime Movie</td>
                    <td>Developed by Apple. High-quality container supporting multiple audio/video tracks, subtitles, and metadata. Commonly used in professional video editing and Mac ecosystem.</td>
                </tr>
                <tr>
                    <td><b>WMV</b></td>
                    <td>Windows Media Video</td>
                    <td>Microsoft's proprietary video format. Good compression with acceptable quality. Primarily used in Windows applications and streaming via Windows Media Player.</td>
                </tr>
                <tr>
                    <td><b>FLV / SWF</b></td>
                    <td>Flash Video (Adobe)</td>
                    <td>Was the dominant format for web video streaming (YouTube originally used FLV). Now largely deprecated since Flash was discontinued in 2020.</td>
                </tr>
                <tr>
                    <td><b>MKV</b></td>
                    <td>Matroska Video</td>
                    <td>Open-source container supporting virtually any codec. Supports multiple audio tracks, subtitles, chapters, and metadata. Popular for high-definition content but less supported on mobile devices.</td>
                </tr>
                <tr>
                    <td><b>MPEG / MPG</b></td>
                    <td>Moving Picture Experts Group</td>
                    <td>Family of standards — MPEG-1 (VCD quality), MPEG-2 (DVD/broadcast TV), MPEG-4 (modern compression). Defines both compression algorithms and container formats.</td>
                </tr>
                <tr>
                    <td><b>WebM</b></td>
                    <td>Web Media (Google)</td>
                    <td>Developed by Google for efficient web video. Uses VP8/VP9 video codecs and Vorbis/Opus audio. Open and royalty-free, optimized for HTML5 web browsers.</td>
                </tr>
            </table>
        </div>
    </div>
""")

# ============================================================
# Q12: Methods of Controlling Animation + Animation Software
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q12</span><span class="marks">5 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Explain the methods of controlling animation and also describe about the animation software.</div>

        <h4>Methods of Controlling Animation</h4>
        <div class="solve">
            <ol>
                <li><b>Full Explicit Control:</b>
                    <br>The animator manually specifies every detail of every frame — position, orientation, shape, and properties of each object at each time step. This provides maximum artistic control but is extremely labor-intensive and time-consuming.
                    <br><em>Used in:</em> Traditional hand-drawn animation, pixel art animation.
                </li>
                <li><b>Procedural Control:</b>
                    <br>Animation is driven by algorithms, rules, and mathematical functions rather than manual frame-by-frame specification. The animator writes procedures/scripts that compute object positions and properties automatically over time.
                    <br><em>Examples:</em> Particle systems (fire, smoke, rain), flocking behavior, procedural growth of plants.
                </li>
                <li><b>Constraint-Based Systems:</b>
                    <br>The animator defines physical or logical constraints (relationships) between objects, and the system automatically computes motions that satisfy those constraints. For example, constraining a character's feet to stay on the ground while the body moves.
                    <br><em>Examples:</em> Inverse kinematics (IK) for character limb movement, physics-based cloth simulation.
                </li>
                <li><b>Tracking Live Action (Motion Capture):</b>
                    <br>Real-world motion is recorded using sensors/cameras attached to performers, and this data is mapped onto digital 3D characters. This produces highly realistic, natural movements.
                    <br><em>Examples:</em> Character animation in movies (Avatar, Lord of the Rings), sports games.
                </li>
                <li><b>Kinematics and Dynamics:</b>
                    <br>- <em>Kinematics:</em> Controlling motion based on position, velocity, and acceleration without considering forces (forward and inverse kinematics for robotic/character arm movements).
                    <br>- <em>Dynamics:</em> Motion is controlled by simulating physical forces (gravity, friction, collisions, springs). Objects move according to Newton's laws an d physical simulation.
                </li>
            </ol>
        </div>

        <h4>Animation Software</h4>
        <div class="solve">
            <ul>
                <li><b>Adobe Animate (formerly Flash):</b> 2D vector animation for web, ads, and interactive content.</li>
                <li><b>Blender:</b> Free, open-source 3D modeling and animation with full physics simulation and video editing.</li>
                <li><b>Autodesk Maya:</b> Industry-standard 3D animation for films and games, featuring rigging, dynamics, and rendering.</li>
                <li><b>Adobe After Effects:</b> Motion graphics and visual effects compositing for post-production.</li>
                <li><b>Toon Boom Harmony:</b> Professional 2D animation software used by major studios (Disney, Warner Bros).</li>
            </ul>
        </div>
    </div>
""")

# ============================================================
# Q13: Media as type, media as file, media as process
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q13</span><span class="marks">5 marks</span><span class="year-tag">2023</span>
        <div class="q-title">How can you define media as type, media as file and media as process in higher programming languages?</div>

        <div class="solve">
            <p>In higher programming languages, multimedia data can be conceptualized and handled at three progressive abstraction levels:</p>

            <ol>
                <li><b>Media as Types:</b>
                    <br>Multimedia data elements are treated as first-class data types in the programming language. Just as integers, strings, and arrays are fundamental types, media types like <code>Image</code>, <code>Audio</code>, <code>Video</code>, and <code>Animation</code> are defined as native or custom data types with their own properties and operations.
                    <br><b>Characteristics:</b>
                    <ul>
                        <li>Type checking ensures correct usage (you can't accidentally add an image to an audio stream).</li>
                        <li>Operations are defined on types: <code>image.resize()</code>, <code>audio.setVolume()</code>.</li>
                        <li>Encapsulates format-specific details internally.</li>
                    </ul>
                    <br><em>Example:</em> <code>Image img = new Image("photo.jpg");</code> defines <code>img</code> as an Image type with methods like <code>img.crop()</code>, <code>img.rotate()</code>.
                </li>

                <li><b>Media as Files:</b>
                    <br>Multimedia data is treated as file objects stored on secondary storage. The programming language provides file I/O operations to read, write, and manipulate media files. Media is persistent — it exists beyond program execution.
                    <br><b>Characteristics:</b>
                    <ul>
                        <li>Standard file operations: open, read, write, close, seek.</li>
                        <li>Support for various media file formats (JPEG, MP3, MP4).</li>
                        <li>File metadata access (size, creation date, format info).</li>
                    </ul>
                    <br><em>Example:</em> <code>File audioFile = File.open("song.mp3", "rb");</code> — opens an MP3 file for reading.
                </li>

                <li><b>Media as Processes:</b>
                    <br>Continuous media (audio/video streams) are treated as concurrent, running processes or threads that execute over time. This is essential for real-time media because audio/video playback, recording, and streaming are inherently time-dependent and require parallel execution alongside other application logic.
                    <br><b>Characteristics:</b>
                    <ul>
                        <li>Media playback runs as a separate process/thread.</li>
                        <li>Requires inter-process communication (IPC): signals, shared memory, message passing.</li>
                        <li>Synchronization mechanisms coordinate multiple media processes (e.g., syncing audio with video).</li>
                    </ul>
                    <br><em>Example:</em> A video player spawns a <code>VideoDecoderProcess</code> and an <code>AudioDecoderProcess</code> that run concurrently, synchronized through shared timestamps and IPC signals.
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q14: Basic Design Issues in User Interface
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q14</span><span class="marks">5 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Discuss the basic design issues in user interface of multimedia system.</div>

        <div class="solve">
            <p>Designing user interfaces for multimedia systems presents unique challenges beyond those of traditional text-based systems. The key design issues include:</p>

            <ol>
                <li><b>Architectural Issues:</b>
                    <br>The structural foundation of the interface — how the system is logically organized and how users navigate through it. Multimedia interfaces must support non-linear navigation (users jumping between video chapters, hyperlinks, interactive hotspots) unlike the linear flow of traditional applications. The architecture must define clear relationships between media elements, navigation paths, and interaction points.
                </li>

                <li><b>Information Characteristics for Presentation:</b>
                    <br>Multimedia systems handle multiple media types simultaneously. The designer must determine which medium (text, image, audio, video, animation) is most effective for conveying specific information. Overloading users with too many simultaneous media streams (e.g., background music + voiceover + animation + text) creates cognitive overload. Design must balance richness with clarity.
                </li>

                <li><b>Presentation Function:</b>
                    <br>How media content is mapped to the screen/output. This involves spatial layout (where elements appear), temporal layout (when elements appear and how long they persist), and the visual design system (colors, typography, iconography). Media synchronization — ensuring audio, video, and animations play in perfect coordination — is a critical presentation function unique to multimedia.
                </li>

                <li><b>Effective Human-Computer Interaction:</b>
                    <br>The interface must provide responsive, intuitive controls for multimedia operations: play, pause, seek, volume control, zoom, pan. Feedback for user actions must be immediate and appropriate — visual or auditory confirmation. The design must accommodate diverse user skill levels, from novice to expert, and support accessibility (keyboard navigation, screen readers, closed captions).
                </li>

                <li><b>User-Friendliness as Primary Goal:</b>
                    <br>The ultimate measure of a multimedia interface is how easily users can accomplish their goals. This means easy-to-learn controls, clear labeling, consistent behavior, minimal training requirements, and forgiving error handling (undo/redo). Dialogue boxes should use plain language, and default settings should serve the majority of users without requiring configuration.
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q15: Applications of Multimedia in Entertainment
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q15</span><span class="marks">5 marks</span><span class="year-tag">2023</span>
        <div class="q-title">Explain the applications of multimedia in media entertainment such as interactive TV and video on demand.</div>

        <div class="solve">
            <p>Multimedia has revolutionized the entertainment industry by combining multiple media types with interactivity. Key applications include:</p>

            <ol>
                <li><b>Interactive TV (iTV):</b>
                    <br>Interactive television integrates traditional broadcast content with interactive features, allowing viewers to actively participate rather than passively watch.
                    <br><b>Features:</b>
                    <ul>
                        <li><em>Electronic Program Guide (EPG):</em> Visual, searchable schedules with descriptions and recommendations.</li>
                        <li><em>Audience Voting/Polling:</em> Live participation in shows (e.g., talent competitions, reality TV).</li>
                        <li><em>Information Overlay:</em> On-screen statistics during sports broadcasts, stock tickers during news.</li>
                        <li><em>Interactive Advertising:</em> Viewers click on ads for more info or immediate purchases (T-commerce).</li>
                        <li><em>Multi-angle viewing:</em> Viewers choose camera angles during live events.</li>
                    </ul>
                </li>

                <li><b>Video on Demand (VoD):</b>
                    <br>A system that allows users to select and watch video content whenever they choose, rather than following a fixed broadcast schedule.
                    <br><b>Features:</b>
                    <ul>
                        <li><em>Content Library:</em> Vast catalog of movies, series, documentaries accessible anytime.</li>
                        <li><em>VCR-like Controls:</em> Play, pause, rewind, fast-forward, seek — full temporal control over content.</li>
                        <li><em>Adaptive Streaming:</em> Automatically adjusts video quality based on network bandwidth (e.g., Netflix DASH protocol).</li>
                        <li><em>Personalized Recommendations:</em> AI-driven suggestion engines based on viewing history and preferences.</li>
                    </ul>
                    <br><b>Types of VoD:</b>
                    <ul>
                        <li><em>SVOD (Subscription):</em> Monthly fee for unlimited access (Netflix, Disney+).</li>
                        <li><em>TVOD (Transactional):</em> Pay per title (iTunes rentals, Amazon Prime rentals).</li>
                        <li><em>AVOD (Advertising-based):</em> Free content supported by ads (YouTube).</li>
                    </ul>
                </li>

                <li><b>Other Entertainment Applications:</b>
                    <ul>
                        <li><em>Video Games:</em> Combine real-time 3D graphics, audio, music, narrative, and user interactivity.</li>
                        <li><em>Virtual Reality (VR):</em> Immersive 360° multimedia experiences for gaming, tourism, and art.</li>
                        <li><em>Interactive Audio:</em> Music streaming with dynamic playlists, karaoke systems, DJ software.</li>
                    </ul>
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q16 (2024): Multimedia system characteristics for case studies
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q16</span><span class="marks">5 marks</span><span class="year-tag">2024</span>
        <div class="q-title">Consider the following two cases. For each, describe any two key characteristics of the multimedia system that are used.
        <br>Case 1: An online learning platform that uses video lessons and interactive Multiple Choice Questions.
        <br>Case 2: A video streaming app that offers high-definition video, background music, and customizable subtitles.</div>

        <div class="solve">
            <p><b>Case 1: Online Learning Platform (Video Lessons + Interactive MCQs)</b></p>
            <ol>
                <li><b>Integration (of Media Types):</b>
                    <br>This system integrates multiple, distinct media types — video (lessons), text (questions and explanations), and interactive elements (clickable MCQ options with feedback). These media are combined coherently within a single interface. The system must handle the seamless combination of continuous media (video) with discrete media (text-based quizzes), representing a core characteristic of multimedia systems.
                </li>
                <li><b>Interactivity (Computer-Controlled & Interactive Interface):</b>
                    <br>The platform is not a passive experience — users interact with MCQs (selecting answers, receiving immediate feedback), control video playback (play/pause/seek), and navigate between lessons. The system responds to user inputs in real-time, adapting content presentation based on user actions (e.g., showing correct answers, advancing to next topic). This interactive, computer-controlled behavior is a defining characteristic of multimedia systems.
                </li>
            </ol>

            <p><b>Case 2: Video Streaming App (HD Video + Background Music + Subtitles)</b></p>
            <ol>
                <li><b>Digital Representation:</b>
                    <br>All media elements — video (encoded in H.264/H.265), audio/background music (AAC/MP3), and subtitles (SRT/WebVTT text) — are represented digitally, enabling computer processing, transmission over networks, and rendering on various devices. The digital nature allows adaptive bitrate streaming, compression, and format conversion.
                </li>
                <li><b>Independence & Synchronization of Media:</b>
                    <br>The three media streams (video, background music, subtitles) are independent entities that can be individually customized — users can toggle subtitles on/off, change subtitle language/size, and adjust audio volume independently. Yet, these independent streams must be precisely <em>synchronized</em> — subtitles must match the spoken content timing, and the background music must align with the video scenes. This independence with temporal co-ordination is a fundamental multimedia system characteristic.
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q17 (2024): Challenges in multimedia data transmission
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q17</span><span class="marks">5 marks</span><span class="year-tag">2024</span>
        <div class="q-title">Explain major challenges faced in the transmission of multimedia data over networks. Discuss how these challenges impact the quality of multimedia content and the user experience. (2.5+2.5)</div>

        <h4>A. Major Challenges in Multimedia Data Transmission</h4>
        <div class="solve">
            <ol>
                <li><b>High Bandwidth Requirements:</b>
                    <br>Multimedia data (especially uncompressed video and audio) requires enormous bandwidth. A single HD video stream (1080p, 30fps, uncompressed) requires ~1.5 Gbps. Even compressed, HD video streaming needs 5-25 Mbps. Networks must provide sufficient and sustained bandwidth to handle these data volumes.
                </li>
                <li><b>Latency (Delay):</b>
                    <br>The time taken for data to travel from source to destination. Multimedia applications like video conferencing and live streaming are extremely sensitive to latency. Delays exceeding 150ms make real-time conversations noticeably awkward.
                </li>
                <li><b>Jitter (Delay Variation):</b>
                    <br>Inconsistency in packet arrival times due to varying network conditions. Even if average delay is acceptable, high jitter causes packets to arrive out of order or with irregular timing, disrupting smooth playback of continuous media.
                </li>
                <li><b>Packet Loss:</b>
                    <br>Data packets can be dropped due to network congestion, buffer overflows, or transmission errors. Unlike text data where retransmission is acceptable, multimedia real-time streams cannot wait for retransmission without causing visible/audible interruptions.
                </li>
                <li><b>Synchronization Across Media:</b>
                    <br>When transmitting multiple streams (audio + video + subtitles) from the same source, maintaining their temporal relationship across the network is challenging. Streams may take different paths with different delays, causing desynchronization.
                </li>
            </ol>
        </div>

        <h4>B. Impact on Quality & User Experience</h4>
        <div class="solve">
            <ul>
                <li><b>Bandwidth limitations</b> force aggressive compression, leading to visible artifacts (blocky video, blurry images), reduced resolution, and audible audio degradation.</li>
                <li><b>High latency</b> makes real-time interaction impossible — video calls become frustrating, live game streaming becomes unplayable, and interactive applications feel unresponsive.</li>
                <li><b>Jitter</b> causes video stuttering/freezing and audio glitches (pops, stutters), even when average bandwidth is sufficient. This results in a choppy, unpleasant viewing experience.</li>
                <li><b>Packet loss</b> manifests as visual corruption (macroblocking, green frames in video), audio dropouts, and subtitles missing segments. Severe packet loss can make content entirely unwatchable.</li>
                <li><b>Desynchronization</b> causes lip-sync issues (audio not matching video), subtitles appearing at wrong times, and animation-sound misalignment — breaking immersion and comprehension.</li>
            </ul>
        </div>
    </div>
""")

# ============================================================
# Q18 (2024): Computer-based Animation + Key Steps
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q18</span><span class="marks">5 marks</span><span class="year-tag">2024</span>
        <div class="q-title">Define computer based animation. What are the key steps in animation? Explain. (1+4)</div>

        <div class="def">
            <b>Computer-Based Animation</b> is the process of creating moving images (the illusion of motion) using computer hardware and software. Instead of manually drawing each frame as in traditional animation, the computer generates intermediate frames, applies transformations, and renders movement based on defined parameters, keyframes, and algorithms.
        </div>

        <div class="solve">
            <p><b>Key Steps in Computer Animation:</b></p>
            <ol>
                <li><b>Input Process (Storyboarding & Modeling):</b>
                    <br>Define the story, scenes, and characters. Create or import the objects/characters that will be animated. For 3D animation, this involves creating 3D models using polygons, surfaces, and textures. For 2D, this involves drawing sprites and assets. A storyboard is created to plan each scene's visual flow.
                </li>
                <li><b>Composition Stage (Scene Setup):</b>
                    <br>Arrange the created objects within a virtual scene or stage. Set up the virtual camera position and angle, define lighting sources, configure backgrounds, and establish the spatial relationships between all elements. This stage determines what the viewer sees.
                </li>
                <li><b>Keyframing & In-Between Process (Tweening):</b>
                    <br>The animator defines <b>keyframes</b> — the most important frames that capture the start and end positions/states of each movement. The computer then automatically generates the <b>in-between frames</b> (tweening) to create smooth transitions.
                    <br>- <em>Linear interpolation:</em> Even spacing between keyframes.
                    <br>- <em>Ease-in/ease-out:</em> Accelerating and decelerating motion for natural movement.
                </li>
                <li><b>Changing Colors & Transformations:</b>
                    <br>Apply dynamic visual changes over time — color transitions, fading, transparency changes, morphing of shapes. Geometric transformations like translation (moving), rotation (spinning), scaling (resizing), and shearing are applied to objects across frames.
                </li>
                <li><b>Rendering & Output:</b>
                    <br>Each frame is rendered — computing the final pixel values considering lighting, shadowing, textures, reflections, and transparency. The rendered frames are compiled into a video file at a target frame rate (24, 30, or 60 fps) for playback.
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q19 (2024): OOP in Multimedia
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q19</span><span class="marks">5 marks</span><span class="year-tag">2024</span>
        <div class="q-title">How can Object-Oriented Programming (OOP) principles be applied to the development of a multimedia application? Explain.</div>

        <div class="solve">
            <p>Object-Oriented Programming (OOP) provides a natural and powerful paradigm for developing multimedia applications because multimedia systems inherently consist of distinct objects (images, audio clips, video streams) with defined properties and behaviors.</p>

            <ol>
                <li><b>Classes & Objects:</b>
                    <br>Each multimedia entity is modeled as a <em>class</em> with attributes and methods. Instances of these classes are the actual media objects used in the application.
                    <br><em>Example:</em> A <code>VideoClip</code> class has attributes like <code>duration</code>, <code>resolution</code>, <code>frameRate</code> and methods like <code>play()</code>, <code>pause()</code>, <code>seek()</code>, <code>export()</code>.
                </li>
                <li><b>Inheritance:</b>
                    <br>Common properties and behaviors are defined in a base class, and specialized media types inherit from it, extending or overriding specific functionality.
                    <br><em>Example:</em> A base <code>MediaObject</code> class defines common attributes (<code>filename</code>, <code>size</code>, <code>format</code>). <code>AudioClip</code>, <code>ImageFile</code>, and <code>VideoClip</code> inherit from it, each adding specific attributes (<code>AudioClip</code> adds <code>sampleRate</code>, <code>channels</code>; <code>VideoClip</code> adds <code>resolution</code>, <code>frameRate</code>).
                </li>
                <li><b>Polymorphism:</b>
                    <br>Different media objects respond to the same method call in their own specific way.
                    <br><em>Example:</em> Calling <code>render()</code> on an <code>ImageFile</code> displays it on screen, calling <code>render()</code> on an <code>AudioClip</code> plays it through speakers, and calling <code>render()</code> on a <code>VideoClip</code> plays both visual and audio components — same interface, different implementations.
                </li>
                <li><b>Encapsulation:</b>
                    <br>Each media object hides its internal complexity (codec details, buffer management, format parsing) behind clean, simple interfaces. Users of the object don't need to know how JPEG decoding works internally — they just call <code>image.display()</code>.
                </li>
                <li><b>Application-Specific Metaphors as Classes:</b>
                    <br>- <em>Devices as Classes:</em> Hardware like <code>Camera</code>, <code>Microphone</code>, <code>Speaker</code> are modeled as classes with device-specific methods.
                    <br>- <em>Processing Units as Classes:</em> <code>Compressor</code>, <code>Filter</code>, <code>Encoder</code>, <code>Decoder</code> classes encapsulate media processing algorithms.
                    <br>- <em>Media as Classes:</em> <code>CMO (Compound Multimedia Object)</code> combines multiple basic media objects, and <code>BMO (Basic Multimedia Object)</code> represents single media elements.
                </li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# Q20 (2024): Multimedia Object — CMO and BMO
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q20</span><span class="marks">5 marks</span><span class="year-tag">2024</span>
        <div class="q-title">What is multimedia object? Explain Compound Multimedia Object (CMO) and Basic Multimedia Objects (BMOs). (1+4)</div>

        <div class="def">
            A <b>Multimedia Object</b> is any discrete unit of multimedia content that can be individually identified, stored, processed, and presented. It encapsulates a piece of media data along with its properties (format, duration, resolution) and the operations that can be performed on it (play, edit, transform).
        </div>

        <div class="solve">
            <p><b>1. Basic Multimedia Object (BMO):</b></p>
            <p>A BMO is a fundamental, atomic multimedia element that represents a single type of media and cannot be decomposed into simpler multimedia objects. It is the building block of all multimedia content.</p>
            <ul>
                <li><b>Types of BMOs:</b>
                    <br>- <em>Text Object:</em> A block of textual content (paragraph, heading, caption).
                    <br>- <em>Image Object:</em> A single digital image (photograph, icon, drawing).
                    <br>- <em>Audio Object:</em> A single audio clip (music track, voiceover, sound effect).
                    <br>- <em>Video Object:</em> A single video clip without integrated audio.
                    <br>- <em>Animation Object:</em> A single animated sequence.
                </li>
                <li><b>Characteristics:</b> Each BMO has intrinsic properties — format (JPEG, WAV, MP4), size, duration (for temporal media), resolution (for visual media), and encoding parameters.</li>
            </ul>

            <p><b>2. Compound Multimedia Object (CMO):</b></p>
            <p>A CMO is a composite multimedia entity formed by combining two or more BMOs (and/or other CMOs) along with defined spatial and temporal relationships between them. It represents a structured, synchronized multimedia presentation or document.</p>
            <ul>
                <li><b>Composition:</b> A CMO bundles multiple BMOs together with:
                    <br>- <em>Spatial layout:</em> Where each BMO appears on screen relative to others.
                    <br>- <em>Temporal synchronization:</em> When each BMO starts, ends, and how they overlap in time.
                    <br>- <em>Interaction logic:</em> How user actions on one element affect others.
                </li>
                <li><b>Example:</b> A multimedia presentation slide is a CMO containing — a title text BMO (top), an image BMO (center), background music audio BMO (playing throughout), and an explanatory video BMO (bottom). All are spatially arranged and temporally coordinated.</li>
                <li><b>Hierarchy:</b> CMOs can be nested — a CMO can contain other CMOs, creating a tree-like hierarchy of multimedia content. For example, a multimedia textbook (CMO) contains chapters (CMOs), each containing pages (CMOs) with text, images, and videos (BMOs).</li>
            </ul>
        </div>
    </div>
""")

# ============================================================
# Q21 (2024): RLE Numerical Problem
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q21</span><span class="marks">5 marks</span><span class="year-tag">2024</span>
        <div class="q-title">How Run Length Encoding (RLE) compress data? Given original data, WWWAAADEXXXXXXX, what is its compressed data using RLE? Explain each steps. (2+3)</div>

        <h4>A. How RLE Compresses Data</h4>
        <div class="def">
            <b>Run-Length Encoding (RLE)</b> works by scanning data sequentially and replacing each consecutive run (sequence of identical values) with just two pieces of information: the <b>character value</b> and the <b>count</b> of consecutive repetitions. This eliminates redundancy from repeated data, achieving compression proportional to the length of runs.
        </div>

        <h4>B. RLE Compression of "WWWAAADEXXXXXXX"</h4>
        <div class="solve">
            <p><b>Original Data:</b> <code>W W W A A A D E X X X X X X X</code></p>
            <p><b>Total characters:</b> 15</p>

            <p><b>Step-by-Step Encoding:</b></p>
            <table>
                <tr><th>Step</th><th>Characters Scanned</th><th>Character</th><th>Run Length</th><th>Encoded Output</th></tr>
                <tr><td>1</td><td>W W W</td><td>W</td><td>3</td><td><b>W3</b></td></tr>
                <tr><td>2</td><td>A A A</td><td>A</td><td>3</td><td><b>A3</b></td></tr>
                <tr><td>3</td><td>D</td><td>D</td><td>1</td><td><b>D1</b></td></tr>
                <tr><td>4</td><td>E</td><td>E</td><td>1</td><td><b>E1</b></td></tr>
                <tr><td>5</td><td>X X X X X X X</td><td>X</td><td>7</td><td><b>X7</b></td></tr>
            </table>
        </div>

        <div class="result">
            <b>Compressed Data: W3A3D1E1X7</b><br><br>
            Original size: 15 characters<br>
            Compressed size: 10 characters (5 pairs × 2 chars each)<br>
            <b>Compression Ratio: 15/10 = 1.5 (33.3% space saved)</b>
        </div>
    </div>
""")

# ============================================================
# Q22 (2024): Telemedicine Multimedia Tool
# ============================================================
html_parts.append(r"""
    <div class="q-card">
        <span class="q-num">Q22</span><span class="marks">5 marks</span><span class="year-tag">2024</span>
        <div class="q-title">Describe any one example of a multimedia tool that can be used in telemedicine. Explain briefly how this tool helps in improving the effectiveness in patient interactions. (2.5+2.5)</div>

        <h4>Example: Video Conferencing System for Telemedicine</h4>
        <div class="def">
            A <b>Telemedicine Video Conferencing System</b> (such as Zoom for Healthcare, Doxy.me, or Cisco Webex for Healthcare) is a specialized multimedia tool that enables real-time, face-to-face consultations between patients and healthcare providers over the internet, integrating multiple media types to replicate the experience of an in-person visit.
        </div>

        <div class="solve">
            <p><b>Description of the Tool:</b></p>
            <p>A telemedicine video conferencing system combines several multimedia components:</p>
            <ul>
                <li><b>Real-time Video:</b> High-definition video streaming of both patient and doctor, enabling visual examination — observing skin conditions, swelling, physical movements, and facial expressions.</li>
                <li><b>Real-time Audio:</b> Clear, synchronized audio communication for describing symptoms, discussing diagnoses, and explaining treatment plans.</li>
                <li><b>Screen/File Sharing:</b> Doctors can share diagnostic images (X-rays, MRI scans, lab reports) on screen and annotate them during the consultation.</li>
                <li><b>Text Chat:</b> Supplementary text messaging for sharing prescription details, follow-up instructions, or links to resources.</li>
                <li><b>Recording:</b> Sessions can be recorded (with consent) for medical records and future reference.</li>
            </ul>

            <p><b>How It Improves Patient Interactions:</b></p>
            <ol>
                <li><b>Accessibility & Reach:</b> Patients in remote, rural, or underserved areas can access specialist doctors without traveling long distances, reducing time and cost. Elderly or mobility-impaired patients can consult from home.</li>
                <li><b>Visual Diagnosis:</b> Unlike phone consultations, video enables doctors to visually assess the patient — observing body language, skin appearance, wound healing, and range of motion — substantially improving diagnostic accuracy.</li>
                <li><b>Real-time Shared Decision Making:</b> Doctors can pull up X-rays, lab results, or medication information on-screen during the call, walking the patient through their diagnosis visually. This improves patient understanding and engagement.</li>
                <li><b>Reduced Wait Times:</b> Patients spend less time in waiting rooms; follow-up consultations can be conducted more quickly, improving overall healthcare efficiency.</li>
                <li><b>Continuity of Care:</b> Recorded sessions and shared notes ensure continuity between multiple healthcare providers and follow-up visits.</li>
            </ol>
        </div>
    </div>
""")

# ============================================================
# FOOTER + CLOSE
# ============================================================
html_parts.append("""
    <div style="text-align:center; margin-top:40px; padding:20px; color:#4b5563; border-top: 1px solid #1f2937;">
        <p>🎬 Multimedia Computing (CSC319) Pre-Board Solved Exam</p>
        <p style="font-size:0.85em;">Compiled from 2023 & 2024 Pre-Board Papers | 5th Semester</p>
        <p style="font-size:0.75em; margin-top:8px;">Generated using Python automation</p>
    </div>

</div>
</body>
</html>
""")

# ============================================================
# WRITE THE FILE
# ============================================================
output_dir = r"c:\Users\V16\.gemini\antigravity\scratch\5th sem\MM\Solved_Questions\Pre_Boards"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "MM_PreBoard_Answers.html")

with open(output_path, "w", encoding="utf-8") as f:
    f.write("".join(html_parts))

print(f"Goal Reached: Pre-Board answer sheet generated successfully!")
print(f"File created at: {output_path}")
print(f"Total questions answered: 22 (covering all unique questions from 2023 & 2024)")
print(f"Size: {len(''.join(html_parts)):,} bytes")
