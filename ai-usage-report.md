# AI usage report — Assignment 4

**Student:** Mohammed Abo Alsaud  
**Student ID:** 202254380  
**Course:** SWE 363  
**Prepared:** 28 November 2026 (Asia/Riyadh)

## Tools and scope

ChatGPT with Codex assisted in this conversation. The exact selectable model name is not asserted. The assistant read the published Assignment 4 brief, inspected the attached Assignment 3 ZIP and helped implement the new version. No Claude, Copilot or other separate AI conversation is claimed for this Assignment 4 work. Earlier assignment work already involved AI and remains an inherited baseline; the supplied source and its original report are preserved in the private evidence materials. Add any other tools or conversations you actually use before submission.

The app itself does not call an AI service. AI integration here means development and presentation assistance, which the assignment permits.

## Usage log

| ID     | Tool/model                              | Date       | Purpose                                                         | Files affected                           | Changes and verification                                                                                                                                                                                     |
| ------ | --------------------------------------- | ---------- | --------------------------------------------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| C04    | ChatGPT/Codex, exact model not asserted | 2026-11-28 | Complete A4 from the attached A3 baseline and the linked rubric | HTML, CSS, JS, tests, docs, presentation | Assistant redesigned the page, added favorites, linked focus tasks, added presets/export and checked the result. Student review remains pending. Full current conversation export must be added to evidence. |
| A04-01 | ChatGPT/Codex                           | 2026-11-28 | Application changes                                             | index.html, guide.html, css/, js/        | Intermediate assistant output before student edits is preserved as source artifacts.                                                                                                                         |
| A04-02 | ChatGPT/Codex                           | 2026-11-28 | Regression testing and review                                   | tests/, tools/, docs/testing-report.md   | Assistant ran 31 logic tests and 28 browser checks, checked a live request and parsed an actual export.                                                                                                      |
| A04-03 | ChatGPT/Codex                           | 2026-11-28 | Documentation support                                           | README.md, docs/                         | Assistant drafted technical notes, user guide, rubric mapping and truthful review prompts.                                                                                                                   |
| A04-04 | ChatGPT/Codex                           | 2026-11-28 | Presentation support                                            | presentation/                            | AI helped with slides, script, captures and assembling the silent visual walkthrough. Mohammed chose to record his own voice. No AI voice or student recording has been generated.                           |

C04 continues the prior C01–C03 naming discussed in the inherited assignment conversation. This package does not claim to contain full exports of those earlier conversations. Include inherited logs if your instructor requires them for reused source, and describe any unavailable evidence honestly.

## Benefits and challenges

AI helped organize requirements, reuse working code and find regression cases. The isolated test harness made error behavior reviewable without changing a visitor’s real saved data. AI also helped align the presentation with actual features rather than claiming a backend that does not exist.

The first redesigned IronLog description accidentally removed the word “workout,” breaking a search expectation. A browser check found this and the description was corrected. The supplied Node test also still expected a 25-minute fallback while core.js already used 20. The assertion was corrected to the intended 20-minute value. These examples show why an AI-generated change still needs verification.

## Responsible use and factual limits

The assistant performed the checks listed in the testing report. Only Chromium and responsive frames were exercised here. A universal cross-browser result or Lighthouse score is not claimed. Task completion stays explicit, contact input is never sent, and the two project concepts are accurately labelled JavaScript demos. The project does not contain C# or Java server applications. Public publishing through this workspace returned a confirmed hosting restriction. The package includes GitHub Pages instructions and does not claim a live public deployment. Full conversation exports cannot be reconstructed from a summary, a shared link or an artifact manifest.

The student must review and adapt the work before claiming it as their submission. The following personal learning statements remain for Mohammed to complete truthfully:

- What I understood about deadline timers: [write after review]
- What I understood about combined filters and safe data: [write after review]
- My own change, affected files and verification: [write after making the change]
- AI advice I accepted, rejected or improved and why: [write your actual experience]
- Other AI tools or conversations I used: [list them, or state none after checking]

## Evidence archive

Submit `202254380-mohammedaboalsaud-assignment4-ai-evidence.zip` separately on Blackboard. Keep it outside the public GitHub repository. It contains `artifacts/` with the inherited baseline and assistant-produced source/presentation before student edits. The `conversations/` directory must also contain the complete, unedited actual current chat export. The supplied README inside that folder is only an instruction and does not substitute for a transcript. Update the evidence manifest after adding exports and your own modifications.

## Required declaration — student confirmation pending

**Name:** Mohammed Abo Alsaud  
**ID:** 202254380  
**Date prepared:** 28 November 2026  
**Confirmation status:** Pending the student’s review, complete conversation export and truthful confirmation. Replace this status with the actual confirmation date only after completing those steps.

The assignment requires the following declaration. Its presence below is the required wording for review, not an assertion that the pending evidence and personal understanding have already been confirmed:

> I declare that this report and the attached evidence document all of my AI use in this assignment, with complete and unedited conversations, and that I understand and can explain all the code I submitted. I understand that undeclared AI use or a false declaration will be treated as plagiarism according to KFUPM regulations.

The assistant cannot confirm this statement on the student’s behalf. Do not submit with an incomplete evidence archive or a declaration you cannot truthfully make.


## Repository folder repair

ChatGPT assisted with a further repair in conversation C04 after the GitHub upload flattened the project folders. The repair restores CSS, JavaScript, image, documentation, test, tool and presentation paths, recovers the renamed .gitignore/.nojekyll files, and adds the actual GitHub Pages address to README. Existing application and style file contents are preserved. The student reported personal color and font changes. This repair does not claim additional student understanding, a narrated video or complete conversation exports. The GitHub Actions repair workflow runs the real logic suite and asset audit before committing the file moves and explicitly requesting a Pages rebuild.
