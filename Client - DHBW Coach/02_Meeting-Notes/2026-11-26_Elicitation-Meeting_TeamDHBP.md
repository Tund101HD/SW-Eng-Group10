# Elicitation meeting DHBW Coach – 26.11.2026

| | |
|---|---|
| Date | 26.11.2026, about 39 minutes |
| Participants | Team DHBWLingo (customer of DHBW Coach), TeamDHBP (requirements engineering team) |
| Basis | DHBW Coach Inception Document, question list of TeamDHBP |
| Source | Summary of an automatic transcript of the audio recording (recording agreed at the start). The transcript has many recognition errors; statements below are the gist, not quotes. |

## Results by topic

### Users and roles
- Three roles from the use-case diagram: **student**, **lecturer**, **administrator**. Every user also has an implicit base role (create account, basic functions); it is not in the diagram.
- **Administrators** manage courses and accounts, deactivate students and assign roles (who is a lecturer).
- **Lecturers** manage their own courses and upload content to them.
- **Students** learn in their courses and may upload their own solutions. Students creating their own courses was an idea, but is not part of the MVP.

### Courses and access
- The app is meant for all courses; Signals & Systems and Electrical Engineering are the examples for the MVP.
- Students only see their own courses (data protection).
- Course membership comes from the university data (student ID), ideally provided by the DHBW; importing the Rapla calendar was named as an alternative.
- Sign-in only with DHBW accounts; lecturers sign in the same way. Rights are assigned by the administration, automatically if possible.
- A student who is missing from a course can request to be added; the lecturer confirms. Students are added to courses through the administration, not by the lecturer.
- The app is a **voluntary learning aid**, not part of graded coursework or submissions.

### Learning path and content
- **One learning path per course**, divided into sections (e.g. Basics → AC → DC), each with path points and tasks.
- The lecturer uploads tasks and ideally slides; an AI generates the path from them. The generated path stays a **draft until the lecturer has reviewed and released it** (quality control by the lecturer).
- Lecturers can also create path points themselves and attach PDFs to a path point, but tasks are done in the app, not in a PDF.
- Tasks should be **playful** (game-like).
- If the lecturer changes a path point later, students can redo that point; the path is not blocked and progress is not lost (e.g. after a typo fix). Students are notified of changes.
- Tasks are repeatable and can be opened again; the path does not have to be done strictly in order.

### Tasks and answers
- Task types: **multiple choice** and **calculation**.
- Formula input in a syntax like Wolfram Alpha (e.g. `int(...)`). Answers are usually numbers or simple expressions; path tasks are introductory, harder **transfer tasks** come at the end of a section or path, plus a **small final test**.
- No partial points in the MVP; fixed points per task. No free-text tasks.
- A wrong answer can simply be repeated; **no daily limits**.
- **Hints** yes, and they can point to the lecturer's material ("see slide …"). Solutions come from the lecturer or the AI.

### Statistics
- Per student: correct and wrong answers, average number of attempts.
- Lecturer sees per task how often it was answered wrongly and the average time needed, **anonymously**. Lecturers see no data of individual students unless the student shares it.

### Points and leaderboard
- No money or material rewards, only an in-app leaderboard (agreed in an earlier interview).
- Points are based on an **estimated time** per task, derived from the exam points the lecturer gives (or estimated by the AI): full points within the optimal time, two slower time bands with fewer points, plus points for a correct answer on the first attempt.
- Only the **first attempt** counts; no points for repeating. Attempts needed in the first run count.
- **No streaks** in the MVP.
- **One leaderboard per course** (subject, e.g. Mathe 3, not class), with **real names**; participation is **voluntary** via a toggle in the settings. Non-participants are not ranked, so the ranking has no gaps.

### Forum, formula collections and comments
- Idea: a small forum per course where students share formula collections, tasks and questions; not anonymous; the lecturer is a member.
- Comments on formula collections are allowed. The lecturer can **voluntarily** mark a formula collection as checked.
- Questions on a task: as a comment visible **only to the lecturer**, not to all students. **No direct messages.**
- Comments can be deleted by the student and by the lecturer; comments on a task are removed when the task is corrected.

### App, notifications and operation
- **Mobile only** for the MVP, **Android and iOS**; extensible to further platforms later (as required by the lecturer of the course).
- Sign-in once. Home screen with the courses as cards → path of the course. Statistics page and account settings reachable. Wish: at most **4 clicks** to the own path.
- Notifications as **push and in-app** messages, **no emails**. Choosing which notifications to receive is desirable, not required for the MVP (the operating system can mute them).
- **Online only**, cloud-first; no offline mode or synchronisation in the MVP.
- Data storage and data protection were not discussed further ("implementation detail").

## Points to check (resolved)

All points below were settled in the SRS v1.1.

- **Student uploads:** students may upload solutions and share formula collections in the forum, but later "students cannot add learning materials, only the lecturer" was noted. The scope of student uploads should be stated clearly. *Resolved:* only lecturers upload course material (FR-CONT-001); students can attach files to forum posts (FR-FOR-004).
- **Course membership:** administration adds students, but the lecturer confirms requests for missing courses. Who decides in the end? *Resolved:* an administrator approves or rejects the request (FR-CRS-004, FR-ADM-011).
- **Release of path parts:** releasing parts of the path later in the semester was discussed but not decided (only one path per course). *Resolved:* one path per course; the lecturer can schedule the release of a section (FR-CONT-016).
- **Points rule:** the time bands and the deduction for wrong first attempts were sketched, not fixed. The customer later specified them in the requirements list v0.4 (TBD-09). *Resolved:* FR-PTS-004 ff.
