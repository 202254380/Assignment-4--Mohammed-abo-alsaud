# Technical documentation

Mohammed Abo Alsaud · 202254380 · SWE 363 · Assignment 4

## Scope and architecture

The application is a static HTML/CSS/JavaScript portfolio. It runs without a bundler, package installation or application server. A static host serves the files. GitHub’s public API is the only application network dependency.

| Layer        | File                                   | Responsibility                                                                                |
| ------------ | -------------------------------------- | --------------------------------------------------------------------------------------------- |
| Document     | `index.html`                           | Semantic sections, project articles, labelled controls and native dialogs                     |
| User help    | `guide.html`                           | Browser-readable instructions and recovery advice                                             |
| Presentation | `css/styles.css`                       | Theme tokens, responsive layout, visible focus, print and reduced motion rules                |
| Pure rules   | `js/core.js`                           | Filter pipelines, contact validation, timer normalization, safe repositories and favorite IDs |
| Application  | `js/script.js`                         | Events, safe DOM rendering, persistent state, API lifecycle and project demos                 |
| Verification | `tests/`, `tools/verify-submission.py` | Logic, integration and extracted-archive path checks                                          |

Both classic scripts use `defer`, so the document parses before initialization. Core rules expose the frozen `PortfolioCore` object. The application initializes independent features without waiting for the GitHub request. Code uses textContent and native DOM construction for untrusted text.

## Project controls

Projects carry explicit technology tags and difficulty levels. Search, technology and difficulty form one AND pipeline. Sorting operates on a filtered copy and does not mutate the model. Reordering existing articles preserves their button listeners. “Java” is a distinct tag from “JavaScript.” The UI saves normalized options and offers a reset and an explicit empty state.

## GitHub lifecycle

Endpoint: `https://api.github.com/users/202254380/repos?type=owner&sort=updated&per_page=100`.

The request uses an AbortController with an eight-second timeout and the GitHub JSON Accept header. Loading disables refresh, marks results busy and shows a status message. A successful reply must be an array. Records need integer IDs, names and HTTPS URLs on the exact `github.com` hostname without embedded credentials. Private records are excluded. Optional descriptions, languages and dates receive readable defaults. Nonempty data with no valid records fails validation.

Fresh saved copies last 15 minutes. A cache timestamp must be numeric, no more than one minute in the future and at most seven days old. A stale valid copy can recover from a failed request. Source labels distinguish Live GitHub response from Saved GitHub copy and show retrieval time. Refresh bypasses the fresh-cache shortcut. HTTP 403 and 429 get a request-limit message. Network, timeout, invalid JSON and schema failures show retry. Existing results stay visible during refresh. Results cover at most 100 repositories and are not a complete archive of a large account.

Search and language filtering run before sorting. Favorites are an additional intersection, so Saved only never bypasses a search. Favorite IDs are positive safe integers, deduplicated and capped at 1,000 when read. Button aria-pressed states, the count and the empty message update together. Re-rendering preserves the toggled button’s keyboard focus; removing the last visible favorite moves focus to Saved only. Favorites refer to IDs, so renaming a repository does not lose the favorite. IDs for deleted or inaccessible repositories may remain in the saved count but cannot produce a card until that repository appears again.

## Timer and task connection

The fresh default is 20 minutes. Presets offer 20, 35 and 50 minutes, with custom integers 1–60. A running session stores an absolute deadline. Remaining seconds equal `max(0, ceil((deadline - now) / 1000))`, which prevents interval throttling from accumulating drift. An interval updates only the display. Pausing captures the remaining seconds and clears the deadline. Reset preserves session length and completed count. Changing duration replaces the paused session. Running controls lock duration and task selection.

Reload normalization preserves valid running and expired deadlines. An expired saved session completes once, increments the count, sets remaining to zero, clears its deadline and saves that finished state. The next reload does not increment it again. Returning from a hidden tab rechecks the clock. Clock changes on the device can affect deadline timers. Closing the page provides no background alarm or notification.

FocusList and the timer share a selected task ID. A task’s Focus on this button closes the dialog, selects its ID and opens the workspace. The timer accepts only existing incomplete tasks. Deleting or completing that task resets selection to an open session. Expiration leaves the task incomplete and reveals Mark selected task complete. Only that explicit action changes the task’s done flag. This distinction records elapsed time without claiming that work has actually finished.

## Browser storage

| Key                   | Contents                                               |
| --------------------- | ------------------------------------------------------ |
| `theme`               | `light` or `dark`                                      |
| `visitorName`         | Optional trimmed name, at most 30 characters           |
| `a3-project-controls` | Validated combined project preferences                 |
| `a3-github-cache`     | Normalized repositories and a numeric retrieval time   |
| `a3-focus-timer`      | Minutes, remaining, running, deadline, completed count |
| `a4-favorites`        | Validated repository IDs                               |
| `a4-focus-task`       | Selected task ID as a string                           |
| `ironlog-workouts`    | Validated exercise records                             |
| `focuslist-tasks`     | Validated task records                                 |

Assignment 3 keys remain intentionally compatible. Same-origin A3 data can continue working, while a different host starts with independent data. Storage access is guarded. Writes also enter a memory Map, so blocked storage still permits use in the current tab and displays a clear notice. Lists, JSON, preferences and timers validate before use. Multiple simultaneous tabs do not synchronize their in-memory lists; use one tab for editing. The application does not provide encryption or accounts. Avoid using browser storage for sensitive information.

Export workspace creates a versioned JSON Blob with an ISO timestamp, current tasks, workouts, favorites and a paused timer snapshot. It does not pause the real timer. A temporary download URL is revoked after use. The export excludes visitor names, contact input and fetched repository descriptions. There is no import action, preventing accidental overwrite while keeping the record readable.

## Project demos and contact rules

IronLog accepts exercise names of 1–40 trimmed characters, integer sets 1–20, integer reps 1–100 and a weight of 0–1,000 kg in 0.5 kg steps. Volume equals sets × reps × weight. Totals recalculate from the list on render. FocusList accepts task text 1–80 characters, a defined category and a boolean completion flag. Each record has an ID. Both demos persist valid records and treat user strings as text.

The contact demo accepts trimmed names 2–60 characters, a basic email pattern up to 254 characters, messages 10–1,000 characters and an explicitly checked confirmation. Blur/input events update field errors. Submit checks all fields, focuses the first invalid control and announces results. The regex is a practical client-side format check, not proof that an email exists. Successful input resets the form. The application does not transmit or persist contact messages. A production contact backend would need server-side validation, abuse controls and a delivery service.

## Accessibility and compatibility

The page has one h1, logical section headings, a skip link, visible focus rings and native form labels. Project demos use real buttons and native HTML dialogs with Escape and close controls. The opener receives focus on close. Status messages announce results without announcing every timer tick. Theme button labels identify their next action. Controls expose pressed and invalid states. Project images include alt text and dimensions. Reduced-motion preferences disable smooth scrolling and transitions. The layout changes at 1,050, 760 and 540 pixels, without hiding the content needed to finish a task.

Modern Chrome/Edge, Firefox and Safari support the APIs used, including dialog, Fetch, AbortController, Blob and localStorage. Observed browser testing covers Chromium at four viewport widths. Actual Firefox, Safari and physical phone testing remain student checks. No unperformed cross-browser or assistive-technology certification is claimed.

## Performance and deployment

System fonts avoid font requests. The portrait is 480 × 640 and about 31 KB. SVG previews are small, project images load lazily and the hero has explicit dimensions and high fetch priority. Deferred scripts avoid parser blocking. Search input uses a short debounce and API caching reduces repeat requests. No analytics, video autoplay or third-party UI dependencies load in the app. Presentation media is a submission artifact and does not load on the website.

Relative links such as `css/styles.css`, `js/core.js` and `assets/images/profile.jpg` work both at a host root and below a GitHub repository path. `tools/build-site.py` prepares `dist/` with only public app files. GitHub Pages can serve the source root directly. `.nojekyll` avoids an unnecessary Jekyll build. The verification tool audits the actual submission ZIP after extraction. Hosting identity belongs only to the hosting checkout and is excluded from the portable source ZIP.

## Tradeoffs and future work

The buildless architecture suits a small student portfolio and makes every layer easy to inspect. Local data works without an account but cannot sync across devices. Export has no import. GitHub request limits remain external. Native dialogs target modern browsers. Future work could add a real contact service, optional authenticated sync and an import flow with validation and a preview. These features are proposals, not implemented behavior.
