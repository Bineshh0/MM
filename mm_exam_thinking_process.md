# MM Exam Prep - Claude Opus Instructions

**Context:** The user is preparing for a "Multimedia Computing" (CSC319) exam tomorrow. They need high-quality, exam-oriented notes generated as HTML files.

**Current State:**
- The syllabus has 8 Units.
- For **Units 1 to 5**, three files (`detailed_notes.html`, `concise_revision.html`, `important_questions.html`) have *already been created*.
- For **Units 6, 7, and 8**, *no files* have been created yet, and the provided PDFs are image-based (not easily text-parsable without visual OCR).

**Your Tasks (The AI):**

### Phase 1: Create the 4th "Study-Oriented" File for Units 1 to 5
For Units 1, 2, 3, 4, and 5, generate a **NEW** 4th file named `study_oriented_notes.html`.
- **Goal:** This file should be specifically designed to help the user score maximum marks.
- **Action:** Perform web searches to add extra depth, real-world examples, advanced explanations, and mnemonic devices that go beyond the basic syllabus.
- **Format:** HTML with a clean, modern, and easily readable CSS styling (similar to a premium study guide).

### Phase 2: Create All 4 Files for Units 6, 7, and 8 (From Scratch)
Since the PDFs for Units 6, 7, and 8 are image-based and text extraction failed, you will need to rely heavily on your extensive knowledge base and web search capabilities using the syllabus topics provided below.

For each of Unit 6, 7, and 8, generate **FOUR** separate HTML files:
1. `detailed_notes.html`: Comprehensive coverage of all syllabus topics with easy-to-understand explanations (ready to be written in a long exam answer).
2. `concise_revision.html`: A quick-glance, bullet-point summary for rapid last-minute revision.
3. `important_questions.html`: A list of predicted/important questions with answers, analyzing the past board questions provided below.
4. `study_oriented_notes.html`: An advanced, web-researched guide with extra depth, mnemonics, and tips to score maximum marks.

---

### Syllabus For Units 6, 7, and 8 (For Your Reference)

**Unit 6: User Interfaces (6 Hrs.)**
- Basic Design Issues: Architectural issues, information characteristics for presentation, presentation function, presentation design knowledge, effective human computer interaction.
- Video and Audio at the User Interface: Classification of software system software and application software, audio and video at the user interface.
- User-friendliness as the Primary Goal: Easy to learn Instruction, presentation, Dialogue boxes, additional design criteria, design specific criteria.

**Unit 7: Abstractions for Programming (2 Hrs.)**
- Abstraction Levels: Abstraction level at the programming of multimedia systems.
- Libraries: Introduction to libraries.
- System Software Data as Time capsules, data as Streams.
- Toolkits: Introduction to toolkits.
- Higher Programming Languages: Media as types, Media as files, Media as processes, programming language requirements, interprocess communication Mechanism, languages.
- Object-oriented approaches: Class, object, Inheritance, Polymorphism, application-specific metaphors as classes, application-generic Metaphors as classes, devices as classes, processing units as classes, Distribution of Media and CMOS, Media as classes, Communication-specific Metaphors as classes.

**Unit 8: Multimedia Application (8 Hrs.)**
- Media preparation and composition: Menu, voice support, scanner devices, recognition devices, tracking devices, motion based devices.
- Media integration and communication: Multimedia editors, Hypermedia/Hypertext editors, authoring tools, tele-services, interactive-services, Distributed services, Media Consumption.
- Media Entertainment: Virtual Reality, Interactive video, Interactive audio, Games.
- Telemedicine: Application of Telemedicine in Multimedia.
- E-learning: Application of e-Learning in Multimedia.
- Digital video editing and production system: Application of a Digital video editing and production system in Multimedia.
- Video conferencing: Application of Video conferencing in Multimedia.
- Video-on-demand: Application of Video-on-demand in Multimedia.

---

### Past Board Questions (For the `important_questions.html` files)

*Note: Please analyze these thoroughly for Units 6-8.*

**Unit 6 Important Question (From Board Exam Solved Paper):**
- *Discuss the User interface design. (5 marks)*
  *Key concepts expected:* Consistency, Simplicity, Feedback, User Control, Accessibility. Multimedia specific: media player controls, timeline visualization, thumbnail previews, responsive design, touch vs mouse interaction.

**Unit 7 Important Question (From Board Exam Solved Paper):**
- *Discuss the abstraction levels of the programming of multimedia system. (5 marks)*
  *Key concepts expected:* Hardware Level, Operating System Level, Library Level, Toolkit Level, Application Level, Authoring Level.

**Unit 8 Important Question (From Board Exam Solved Paper):**
- *Explain the applications of multimedia in telemedicine. (5 marks)*
  *Key concepts expected:* Video Conferencing, Medical Imaging, Remote Monitoring, Medical Education, Electronic Health Records. Benefits: remote access, reduced travel, faster diagnosis.

*Important Note to Claude:* The user also has Screenshots of Pre-Board exams located in `Solved_Questions/Pre_Boards`. Please instruct the user to upload these screenshots to you so you can extract any additional important questions for Units 6, 7, and 8 before generating the final `important_questions.html` files.

---

**Execution Rule:**
Generate the HTML files one by one, ensuring high aesthetic quality for the CSS. Make sure all notes are exam-oriented. Since you are Claude Opus with 200k context, feel free to generate comprehensive files, but pause and ask the user if you need to continue due to output length limits.
