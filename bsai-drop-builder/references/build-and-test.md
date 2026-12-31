# Videos, publishing and handing over

Building and testing are in week-engine.md; the checklist is in scorecard.md.

## Videos
Class demos and concept videos: compress as class-video.md, section 8 says. Any other video:
`ffmpeg -i in.mp4 -vf scale=1280:-2 -c:v libx264 -preset veryfast -crf 27 -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart out.mp4`
At most 32 MiB a file. A drop shows a dashed "video goes here" frame when its file is missing: list those in the reply.

## Publishing
A new artifact each time, titled `BSAI <Class> Drops — Draft N`, never overwriting one. Include index.html, the seven day files and every mp4. The draft number is an argument of `build.js` and shows only on index.html.

## Handing over to the LMS
Follow lms-rules.md. Send `Drops for LMS.zip`: the seven day files on top and the videos in `videos/<day>/`, without index.html. `scripts/lms_zip.py` makes it. The folder must be uploaded as it is, or the videos won't play. Only after `lms_check.py` passes and the videos have their voice.

**After the draft is approved**, final-drops.md makes a second set with the videos playing from Bunny, in a separate `Final Drops` folder. The draft and this zip keep their local videos and are never changed for it.
