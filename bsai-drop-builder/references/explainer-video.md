# Making an explainer in the workspace

**Weekday and weekend concept videos follow class-video.md, sections 7 and 7b.** This file only covers a full-height (9:16) explainer, or a timing version when Grady's voice isn't there yet.

Scripts are in `scripts/explainer/`:
1. `lines.json`: one narration line per scene, about 12 scenes. Show the script in chat and get a yes before making audio.
2. `voice.py` (setup in its header): offline voice, then a transcript of each line. Compare every line: the model silently skips words it doesn't know. Fix the word list until nothing is skipped.
3. A storyboard page with `setT` and `render(t)`; `storyboard.example.js` writes one from the drawn art.
4. `mix.py`, then `render.py`. Look at one still per scene.
5. Save it as `week/<drop>.mp4` and rebuild.

The offline voice is for timing only and is never shown to the person as finished. Grady is the voice (class-video.md, section 5).

The workspace can't download from or upload to Higgsfield. Its own sandbox (`sandbox_exec`) can; the file then reaches the workspace through the person's computer (class-video.md, section 5).

## Rules
- One idea per scene, never several characters or attempts at once.
- Our own wording, mascot and pictures, even when a reel inspired the style.
- Fill the space: no black bars, and the button still visible on a laptop.
- It plays on tap.
- Never raise production cost or effort as a reason to do less.
