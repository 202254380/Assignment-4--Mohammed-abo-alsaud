# Six-minute presentation script

Mohammed Abo Alsaud · 202254380 · SWE 363

**AI-assisted draft. Review and personalize the motivation and learning statements before recording.** The timing below matches the silent visual walkthrough. Speak naturally, leave short pauses and stay within 5–7 minutes. The screenshots show actual preview interactions, not a continuous screen recording.

## 0:00–0:40 — Everyday ideas. Working software.

Hello, I am Mohammed Abo Alsaud, student ID 202254380. This is my final portfolio for SWE 363. The goal is to bring my projects into one clear website that people can actually use. My interests in software and working out shaped the project ideas. The application combines a portfolio with a task manager, a workout logger and a study workspace. I built on the Assignment 3 baseline, with AI assistance that I explain in the documentation.

## 0:40–1:35 — Projects you can try

The Projects section helps a visitor find and try my work. Search, technology, difficulty and sorting work together. For example, searching for workout and selecting C sharp finds IronLog. Reset brings back the full list. FocusList lets me add a task, choose its category and track completion. Open and Done filters help me find what still needs attention. IronLog records exercises and calculates totals. Three sets of eight repetitions at twenty kilograms gives four hundred and eighty kilograms of training volume. Both demos save their data in this browser. The labels explain that these are JavaScript demonstrations of C sharp and Java ideas. They do not claim to include those backends.

## 1:35–2:20 — A personal repository shortlist

The next section retrieves my public repositories from the GitHub API. I can search by name or description, choose a language and sort by update date, stars or name. Assignment 4 adds a personal shortlist. Save repository stores its ID on this browser, and Saved only shows matching favorites. It still respects search and language filters. The source label tells the visitor whether the response is live or a saved copy. If the request fails, the app explains the problem, offers retry and uses a valid cached copy when one exists. No API key or GitHub login is required.

## 2:20–3:15 — One task, one focus session

The study workspace connects FocusList to the timer. After adding a task, I can choose Focus on this. The workspace selects that task and offers twenty, thirty five or fifty minutes. I can also enter a custom whole number from one to sixty. Starting locks the duration and task selection. Pausing preserves the remaining time, and resuming continues the same session. The timer stores an absolute finish time instead of subtracting one for every interval tick. That keeps it accurate when the tab slows down or the page reloads. When time runs out, it offers an explicit task-completion button. Elapsed time does not prove that I finished the task, so the app leaves that decision to me.

## 3:15–3:50 — Clear feedback and local data

The contact form demonstrates clear validation. Empty fields show useful messages, and a valid name, email, message and confirmation pass the checks. The page clearly explains that nothing is sent or saved. The theme switch supports light and dark views. Optional visitor names stay on the device. Export workspace downloads a JSON record of tasks, workouts, favorite IDs and a paused timer snapshot. It excludes contact input. Import and cross-device sync remain future work.

## 3:50–4:35 — A small, inspectable architecture

The architecture stays simple. HTML provides semantic sections, labelled forms and native dialogs. CSS uses shared variables for both themes and media queries for smaller screens. Core dot JS holds pure functions for filtering, validation and timer calculations. Script dot JS connects those rules to browser events, storage and the document. External and user-provided strings use text content rather than HTML injection. The storage wrapper falls back to memory if browser storage is blocked. The application needs no framework or package installation, which makes the source straightforward to run, inspect and maintain.

## 4:35–5:20 — Reliability and responsible AI use

Testing exposed real mistakes. A new project description initially broke the workout search, and an older timer assertion still expected twenty five minutes. The corrected version passed thirty one logic tests and twenty eight browser checks. Responsive frames covered widths from three hundred and twenty to fourteen hundred and forty pixels. Separate manual checks exercised a live GitHub request, the download and reload recovery. These checks used Chromium. They do not prove every browser or physical phone works. ChatGPT helped with implementation, debugging, documentation and these presentation materials. The AI report identifies that help and leaves personal review statements for me to complete truthfully.

## 5:20–6:00 — A portfolio I can keep improving

The result is a portfolio with useful working tools and clear explanations of their limits. The repository shortlist helps a visitor keep track of interesting work, and the task-to-timer connection makes the study tools feel like one application. The main design lesson is to connect features around a real user action and verify the result. Future improvements include a contact backend, optional synchronized data and wider browser testing. The source, tests and guides provide a foundation for those changes. Thank you for watching.
