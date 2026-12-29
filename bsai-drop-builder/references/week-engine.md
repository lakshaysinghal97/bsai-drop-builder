# The week engine (engine/week): how every week is built now

One content file makes **one plain HTML page per day**, one drop, with its parts one after another inside it, that passes the LMS rules (lms-rules.md; rule 3 only in our own way): no JavaScript, one style block, one form, one "Complete the drop" button. A change to a screen type reaches every part that uses it. The pages in `assets/reference-build/` are older and use JavaScript: **study them, never ship them.**

```
cp -r <skill>/engine <skill>/scripts .
cp engine/week/content.example.js engine/week/content.js      # keep it beside art.js, then rewrite it for your theme
npm i jsdom; npm i -g prettier; pip install playwright pillow --break-system-packages
mkdir -p week                                                 # put the mp4s in week/ BEFORE building; a missing one shows a dashed frame
node engine/week/build.js engine/week/content.js week 1 "<Class name>" "BSAI <Class> Drops"
```
At the end of the content file, `DAYS` lists the parts (or levels) of each day, in order. It drives the tabs, the bar and "1 of 2". `weekend_map` holds the levels.

**What comes out:** `monday.html` to `sunday.html`, plus index.html for us. The engine joins the parts, words the buttons between them, moves the bar and the title, keeps answer names unique, and adds "Pick up where you left off" at the weekend. Every part and level must open with a `hero` screen: the checks use it to tell them apart. Saturday and Sunday pages use a wide layout on computers, so project videos are large. `PER_DROP=1` in front of the build command makes one file per part instead, only if the tech team asks for that (those files are too short for five checkpoints).

**Back** comes by itself: top left on every screen except the day's first. After going back, a weekday answer is shown but can't be changed; a weekend check and the homework choice can be tapped again. The build needs nothing from you.

**Checkpoints** come by themselves too, and the build prints where: `monday: checkpoints 1 on S1 "Why?" · 2 on S3 …`. How the places are chosen, and why it breaks the LMS team's rule: lms-rules.md, section 3. To move one by hand, put `cp:2`, `cp:3` or `cp:4` on a screen or a quiz card.

**Long prompts** keep their line breaks (write them in backticks). Over about 11 lines, the prompt scrolls inside its own box and says so.

**content.example.js is Draft 18 of the Social Media week: an example of quality and format, not of topics.** Replace its parts, examples and drawings (`art.js`, `art2.js`).

## Screen types (`t:`)
| Type | Use it to | Notes |
|---|---|---|
| hero | open a part or level | mascot line (up to 3 short lines) + reply |
| **video** | explain an idea, or show how it's done | `ar:1` = 4:5, for concept videos, the first choice for any concept; `wide:1` = full desktop screen, for every project video. A picture in `posters/<name>.jpg` becomes its cover |
| still | teach one idea | heading, one or two lines, one real visual |
| frames | walk through 2 to 4 examples | one picture and one line each |
| flip, story | show terms or hints as coloured cards | sparingly: a set of cards repeating what a video just said was cut |
| **quiz** | check understanding | 2 or 3 cards; `look:'stack'` or `'side'` for picture options; answers first, then the missed ones with a reason, then only those again |
| pick | one question with an answer for each option | used for "What do you see?" checks at the weekend |
| choose, spot, order | a choice where all are right, find it in a picture, put in order | each counts as a question |
| build | fill a prompt from choices | weekdays only, never in a weekend level |
| **copy** | hand over a prompt | `where` is its label ("Copy this prompt"); `parts:[{where,text}]` for two or three short things to copy; `[[words]]` show in blue; `back:1` adds "Watch the video again" |
| brief, input, celebrate, locked, map | weekend and homework | `input` takes a link |
| learned | the day summary | `idea`, 3 short `points`, `when` and `hook` for tomorrow (leave both out on Sunday) |

## Checks (all must pass)
```
python3 scripts/lms_check.py week                      # rules 1, 2 and 4 pass; five checkpoints, and how many are on Next buttons
python3 scripts/lint_week.py week <N> --ban "clip"     # lint clean
python3 scripts/play_week.py week 360 640 s            # then 412 760 and 1200 900; every line OK
python3 scripts/play_week.py week 1200 900 n --key     # keyboard only
python3 scripts/back_test.py week 412 760              # Back and forward on every screen; then 1200 900 --key
python3 scripts/checkpoint_test.py week 412 760 --jumps   # checkpoints after Back, and every weekend shortcut; then --wrong
```
`scorecard.py` runs them all. They play every day with JavaScript switched off, as the LMS will. A whole week takes a few minutes at each size, so pass page names (`monday saturday`) while you work. Then look at `strips/`.

## The zip for the tech team
```
python3 scripts/lms_zip.py week "Drops for LMS.zip"    # day files on top, videos in videos/<day>/, checks that every video is found
```

After adding a screen type to `build.js`, add it to the table here, teach `play_week.py` to play it, and check one page at 360 and 1200 wide, Back included.
