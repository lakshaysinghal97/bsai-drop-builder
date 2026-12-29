# LMS rules (from the tech team, Dec 28, 2026): every drop must pass

A drop that breaks these can't be uploaded, however good it is. The week engine follows them by itself; `scripts/lms_check.py <week>` proves it. If you write or edit a page by hand, read this first.

## 1. No JavaScript at all
- No `<script>`, no `onclick` or any other event attribute, no `javascript:` link.
- No `<iframe>`, `<object>`, `<embed>`, `<base>` or `<meta http-equiv>`.
- Interaction comes from HTML and CSS only: `<label>` with a hidden checkbox or radio, `:checked`, `:has()`, `:hover`, `:focus-visible`, `<details>`.
- If someone asks for a script, a library or tracking inside a drop, say no and explain: this rule is mandatory.

## 2. Clean, self-contained HTML
- One file, all CSS in one `<style>` in the head, classes only. No inline `style=""`.
- Nothing from outside: no CDN, web fonts, `<link>`, `@import`, `url()` or remote pictures. System fonts, inline SVG, CSS gradients.
- `<!DOCTYPE html>`, `lang="en"`, `<title>`, `<header>`, `<main>`, `<section>`, headings h1 to h3 in order.
- Contrast at least 4.5:1, tap targets at least 48px, no sideways scrolling, right at 375px and 1280px wide.
- Motion is subtle and off under `prefers-reduced-motion: reduce`.
- Tidy: consistent indentation, no unused CSS, no dead markup.
- Videos are files beside the page. Where they will be hosted is **undecided**: ask. `VIDEO_BASE=https://...` when building points every video at the final address.

## 3. Exactly five checkpoints: PARKED
The tech team wants exactly five elements with `data-checkpoint` "1" to "5", in the order the learner meets them. 1 to 4 may only sit on something that collects an answer (the `<fieldset>` around a radio or checkbox group, a `<select>`, an `<input>` or a `<textarea>`), 1 must be visible on opening, and 5 is the submit button. Each needs a `name` and a real value.
**The person said to ignore this for now**, because it would need four real answers in every drop, and the drops were just cut down to at most three questions a day. Don't add questions to satisfy it. At the start of each week ask in one line whether it's settled. Only the button carries a checkpoint (5) today. The checklist shows this rule as "not checked"; never call it passed.

## 4. One "Complete the drop" button
- **One file holds a whole day.** The person asked for this on Dec 28, 2026: one HTML per day, tapping through its drops, not one long scrolling page and not one file per drop. So there are seven files, and the button comes once, at the end of the day's summary.
- Exactly one button: `<button type="submit" data-checkpoint="5">Complete the drop</button>`, with exactly those words.
- It is the last thing inside the page's only `<form>`, which has no attributes at all. It shows only on the last screen.
- **This replaces "Next drop →", "See what you learned today →", "Back to your roadmap →" and "Done for today ✓"** as the way out of the file. Inside the file, "Next drop", "Next level" and "See what you learned today" are `<label>` steps between drops. The LMS decides which day opens next.
- Steps inside a drop use `<label>` buttons ("Continue", "Next"), never a second `<button>`.

## What this means for design
| No longer possible in a drop | Do this |
|---|---|
| A Copy button | Show the prompt in a box that selects as a whole, with "Press and hold, then tap Copy." on phones and "Click the text to select it, then copy it." on computers |
| Remembering progress, streaks, the learner's name, one drop knowing about another | Nothing is remembered: closing the page starts the day again. Saturday and Sunday open with "Pick up where you left off", which jumps to any level, because learners switch to other apps there. Weekdays have no such link, so nobody skips straight to the quiz |
| Stopping a video when the learner moves on | Its sound can carry on. Put the button under the video and word it as what comes after watching |
| Moving on by itself after a video or an answer | A labelled button |
| Checking what was typed beyond a simple pattern | `pattern` on the field and one line of help |
| Drag and drop, sliders with live numbers | Tap to choose, tap in order |

## Traps already solved in the engine (keep them solved)
- Pressing Enter in a form can send it from the first screen: the control that opens the last screen is `required`.
- A pop-up's close button must sit right after its option in the page, or the keyboard can't reach it.
- Removing unused CSS must keep rules for `[open]`, `:has()` and the outer `.drop` wrapper.
- A formatter adds line breaks inside prompts: don't use `white-space: pre-line`, or they show.
- `index.html` (our review page with tabs) does use JavaScript. It's only for us: **never send it to the tech team.**

## Handing over
Make the zip with `scripts/lms_zip.py`: the seven day files on top, the videos in `videos/<day>/`, without `index.html`. Tell the team to keep the folder as it is. Say which videos still have no voice or are missing, that rule 3 is parked, and what wasn't tried on a real phone (copying a prompt by press-and-hold above all).
