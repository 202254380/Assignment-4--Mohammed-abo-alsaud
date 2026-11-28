# Mohammed Abo Alsaud’s Portfolio — Assignment 4

**Mohammed Abo Alsaud · 202254380 · SWE 363**

A responsive personal portfolio with working browser demos, live GitHub repositories and a study workspace. Assignment 4 builds on the supplied Assignment 3 source, keeps its correct asset paths, and adds a repository shortlist and a task-to-timer connection.

**Live website:** [Open my portfolio](https://202254380.github.io/Assignment-4--Mohammed-abo-alsaud/)  
**Repository:** [View source](https://github.com/202254380/Assignment-4--Mohammed-abo-alsaud)  
**GitHub account:** [202254380](https://github.com/202254380)

## Run locally in two minutes

1. Download and **extract** the ZIP. Open the extracted project folder containing `index.html`.
2. Click File Explorer’s address bar, type `powershell` and press Enter. This opens a terminal in the correct folder on Windows.
3. Run:

```powershell
py -m http.server 8000
```

If `py` is unavailable, install Python 3 or use `python -m http.server 8000`. On macOS/Linux, use `python3 -m http.server 8000`.

4. Visit [http://localhost:8000](http://localhost:8000). Stop the server with Ctrl+C.

No npm install, framework, build step, API key, account or backend is required. A local HTTP server is recommended for consistent testing. Fresh GitHub data needs internet access. Keep `css/`, `js/` and `assets/` beside `index.html`.

## What you can do

| Feature                        | Try it                                                                                                       |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------ |
| Project explorer               | Combine search, technology, difficulty and sorting. Reset to see all three projects.                         |
| GitHub explorer                | Load public repositories, search, select a language and sort. Failures offer retry and labelled cached data. |
| Repository shortlist — new     | Save a repository, enable Saved only and reload. Favorites stay on this browser.                             |
| FocusList                      | Add categorized tasks, complete, filter and delete them.                                                     |
| Task-to-timer connection — new | Choose Focus on this beside a task, start a session, pause and reload. Completion stays an explicit action.  |
| Focus presets — new            | Choose 20, 35 or 50 minutes, or a custom 1–60 minute session.                                                |
| IronLog                        | Add an exercise. Three sets × eight reps × 20 kg gives 480 kg of training volume.                            |
| Workspace export — new         | Download tasks, workouts, favorite IDs and a paused timer snapshot as readable JSON.                         |
| Personal preferences           | Save an optional visitor name and choose a light or dark theme.                                              |
| Contact checks                 | Test helpful field errors and valid input. The form does not send messages.                                  |

Read the [user guide](guide.html) for instructions and recovery steps. IronLog and FocusList are JavaScript demos of C# and Java project ideas. This submission does not contain C# or Java backends. Data stays in the current browser, with an in-memory fallback if storage is blocked. Export is a readable record; importing and cloud sync are not implemented.

## Project structure

```text
202254380-mohammedaboalsaud-assignment4/
  index.html
  guide.html
  css/styles.css
  js/core.js
  js/script.js
  assets/images/
  docs/
  presentation/slides.pdf
  presentation/demo-video.mp4
  presentation/script.md
  presentation/recording-guide.md
  tests/
  tools/
```

`core.js` contains pure rules. `script.js` manages DOM events and state. The stylesheet uses shared theme variables and responsive breakpoints. The 31 KB portrait and small SVG previews need no image library. All dependencies are native browser APIs.

## Verification

Python 3.9 or later:

```sh
python tools/verify-submission.py
```

Node.js 18 or later, no packages:

```sh
node --test tests/core.test.cjs
```

With the local server running, open [browser checks](http://localhost:8000/tests/browser-tests.html). They use isolated temporary storage and mock API responses and do not modify your real saved data. See [testing report](docs/testing-report.md) for performed checks and limits. To validate the actual ZIP:

```sh
python tools/verify-submission.py --zip 202254380-mohammedaboalsaud-assignment4.zip
```

## Deploy and submit

Static hosting works from the project root. On GitHub Pages choose **main**, **/(root)**. For the separate hosted version, `python tools/build-site.py` copies only public application files into `dist/`. The source files remain usable without that generated directory.

The [submission checklist](docs/submission-checklist.md) explains GitHub upload, evidence and Blackboard. Do not flatten folders or upload the ZIP as the website. Keep actual private conversation exports outside the public repository.

## Presentation and AI disclosure

The package includes slides and a **six-minute silent visual walkthrough template**. Mohammed chose to record his own voice. Add your own reviewed narration or record a live demonstration, then replace `presentation/demo-video.mp4` with the final 5–7 minute video. The supplied visual template is not a completed spoken presentation.

ChatGPT assisted with implementation, review, testing, documentation, slides, script and assembling the silent walkthrough. Read the [AI usage report](docs/ai-usage-report.md). The declaration requires your actual review and confirmation. Add the complete, unedited conversation export to the separate AI evidence ZIP before submitting. No personal review answers or student voice recordings have been fabricated.

## More details

- [Technical documentation](docs/technical-documentation.md)
- [Rubric mapping](docs/rubric-map.md)
- [Student review guide](docs/student-review-guide.md)
- [Changes since Assignment 3](docs/changelog.md)
