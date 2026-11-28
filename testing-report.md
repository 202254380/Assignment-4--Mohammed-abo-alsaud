# Testing report

Assignment 4 · verification date 28 November 2026 (Asia/Riyadh)

## Performed checks

| Check                      | Result                                  | Scope                                                                                                                  |
| -------------------------- | --------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| Node pure-rule suite       | 31 passed, 0 failed                     | Combined filters, contact boundaries, deadline normalization, API schema/URLs/errors/timeout and favorite sanitization |
| Browser integration suite  | 28 passed, 0 failed                     | Actual app HTML/CSS/JS in isolated Chromium frames with mock API/storage                                               |
| Responsive frame checks    | Passed at 320, 390, 768 and 1440 pixels | No horizontal overflow, real portrait loaded and stylesheet applied                                                    |
| Live GitHub refresh        | Passed                                  | Public account 202254380 returned four repositories during the observed run; this count changes over time              |
| Manual task bridge         | Passed                                  | Added a Study task, chose Focus on this, selected 20 minutes and started                                               |
| Real reload recovery       | Passed                                  | A running session resumed at 19:55 after reloading                                                                     |
| Manual native dialog close | Passed                                  | Escape closed IronLog and returned to the page                                                                         |
| Manual workout calculation | Passed                                  | 3 sets × 8 reps × 20 kg produced 480 kg and 3 total sets                                                               |
| Manual favorite shortlist  | Passed                                  | Saved a real repository and Saved only showed 1 of 4                                                                   |
| Manual contact checks      | Passed                                  | Blank input showed field errors; valid demo input with confirmation passed and reported that nothing was sent          |
| Manual dark theme          | Passed                                  | Readable page, saved theme and correct next-action button label                                                        |
| Actual export download     | Passed                                  | Parsed JSON had tasks, workouts, favorites and a paused timer snapshot without contact fields                          |

The integration harness uses isolated iframes, temporary storage and explicit mock API replies. These are fixture checks, not live API outage simulations at GitHub. They do not change a visitor’s actual saved data. The live request check above was separate.

## Issues discovered and resolved

The redesigned IronLog description initially omitted the word “workout,” so the combined-search test failed. Adding an accurate description restored the intended search behavior. A pre-existing Node assertion still expected a 25-minute fallback even though the supplied core already used 20. The assertion now matches the intended 20-minute requirement. Test results above describe the corrected version.

## Final package checks

The release process runs Python asset/document/label auditing on the project and on the actual ZIP after extracting it. It also checks PDF page count and video duration. See `release-checks.txt` in the evidence artifacts for the exact final output. Counts and media details should be read from that output rather than inferred from this prose.

## Deployment status

Creating the hosting project succeeded, but setting public access returned `sites_publish_disabled`: publishing to the public internet is not enabled for this workspace. No successful public deployment is claimed. GitHub Pages setup remains a required student step unless GitHub access is connected for the assistant. A browser check of the same app under a repository-style subdirectory succeeded, including CSS, JavaScript, the portrait and the user-guide link.

## Limits

Chromium is the browser actually exercised here. Real Firefox, Safari, Edge and physical mobile devices have not been exercised in this environment. Layout frames test widths rather than mobile operating systems or touch hardware. A screen-reader session and an independent external accessibility audit were not performed. No Lighthouse score, measured network load time or universal compatibility result is claimed. API availability and hosting reachability may change.

## Short reviewer retest

Run `node --test tests/core.test.cjs`, serve the project root, then open `tests/browser-tests.html`. Use the live page to test a real API refresh, two project dialogs, the task bridge, a reload, form errors and a theme toggle. For another browser or phone, record the actual browser/device/date and any issues in your own review notes.
