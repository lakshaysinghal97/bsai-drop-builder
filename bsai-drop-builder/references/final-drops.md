# Final drops: the approved week with its Bunny videos

The last step, only after the person approves the full draft. They upload the videos to Bunny. You find each video's link, put it in the right place in **copies** of the drops, and hand over seven HTML files that work on their own.

**Done means:** every video and every download button in every drop has a working web link, the files are in a `Final Drops` folder and in the chat, and the table in step 7 is in the reply.

## Rules for every run
1. **Never change the draft or the LMS zip.** They always keep their local videos and files. Bunny links go only into copies, in a separate `Final Drops` folder beside the draft.
2. **Only read in Bunny.** Don't upload, rename, move or delete anything there, or change a setting.
3. **If you don't know, ask.** Which collection, which draft, which video: never guess, and never reuse a link from another week. Put your questions in one message, and carry on with the days that don't depend on the answer.
4. **Raise a problem when you find it**: what is wrong, which day or video, what you suggest. Don't fix it silently.
5. **Change nothing but the video tags and download buttons.** The engine has already placed the five checkpoints: don't move, add or remove any, even on Next buttons (lms-rules.md, section 3).

## Step 1: Take the approved draft
Use the seven day files of the approved draft: its `week/` folder, its unpacked LMS zip, or files the person gives you. If two drafts could be meant, ask. Copy them into a working folder, `in/`, then run:

`python3 -I scripts/final_drops.py list in`

It prints each day's videos in the order they are shown, and its download buttons. A video shown twice ("Watch the video again") counts once. If a day has a dashed "Video goes here" frame, stop and say which.

## Step 2: Find the collection in Bunny
Three ways, in this order:
1. **Claude in Chrome**, with the person's own Bunny sign-in.
2. **Claude's built-in browser**, if there is no Claude in Chrome. It needs its own Bunny sign-in, which the person does themselves. Never ask for a password, code or API key.
3. **Links pasted by the person**, if you have neither or they prefer it. Send them the list of file names from step 1 and ask for the direct play link of each.

In the browser, open Bunny's dashboard, then Stream, then the library and its collections. If you don't know which library, ask for the link to the collection. The collection's name starts with `AIIA Drops`, then the session, such as `AIIA Drops - Content Creation`. Ignore small differences in capitals, dashes and numbering, and look through every page of the list.
- Exactly one clear match: open it and tell the person its full name.
- None, several, or a session name worded differently: show the closest names and ask.
- Empty or missing: ask them to upload the videos, in the words given in SKILL.md.

List every title in it, down to the end, and compare the number with the count Bunny shows.

## Step 3: Match by file name
The videos keep their file names in Bunny, so `c_mon1` or `c_mon1.mp4` in Bunny is `c_mon1.mp4` in the drop. The file name decides the place, not the order in Bunny's list.

**Ask first if** a video in a drop has no match in Bunny, a video in Bunny fits no drop, two have the same name, or a name was changed and you would have to guess. If everything matches, carry on.

## Step 4: Copy the links
Open each video and copy its **Direct play URL** (`https://player.mediadelivery.net/play/LIBRARY/VIDEO-ID`). If the clipboard can't be read, take the same ID from the **Embed template** box on that page. Read the title and the link together. Never type an ID from memory.

**Download buttons.** The LMS removes files packed inside a page, and a final drop travels without its folder, so each button needs a web link. Ask the person to put the files on Google Drive, shared as "Anyone with the link, Viewer", and to send one link per file. An Excel file must stay an Excel file: a link to a Google Sheet opens an editor and is refused. The script turns the share link into one that downloads. Tell them that deleting or re-uploading the file later breaks the button.

Save it all as `links.json`:

```json
{
  "videos": {"c_mon1.mp4": "https://player.mediadelivery.net/play/LIBRARY/VIDEO-ID"},
  "files": {"saturday/orders.xlsx": "https://drive.google.com/file/d/FILE-ID/view"}
}
```

## Step 5: Put them in
`python3 -I scripts/final_drops.py embed in "Final Drops" links.json`

It stops and writes nothing if a link is missing, repeated, or belongs to no drop. Use `--reuse` only if the person confirms that one Bunny video is meant for two file names. It writes the video code the tech team approved: a plain `<video>` with four MP4 sizes and `playlist.m3u8`, no iframe and no script. The size, label and **the drop's own cover picture** stay; Bunny's automatic picture is used only where a drop has none.

## Step 6: Check
- `python3 scripts/lms_check.py "Final Drops"`: must pass as the draft did. It accepts the Bunny address for videos and covers, and no other.
- In step 5's output, every day says `rest unchanged: True` and `left behind: none`.
- Don't run `scorecard.py` here: it reads local video files, and the draft has already been through it.
- **Play every video** from the finished pages in a real browser, and compare its length with Bunny's. Claude's file preview blocks videos from other sites, so it proves nothing. Playing through any of the five links counts. The MP4 links are switched off in this library and the person knows: don't raise it, and don't change it.
- A video still `Queued` or `Encoding` in Bunny will play when it finishes, with no change to the drop. Say so.
- Click every download button while signed out, if you can.
- Never report something as working if you couldn't test it. Write "Not tested", and ask the person to open one page and press play.

## Step 7: Hand over
Save the seven files, with their names unchanged, in `Final Drops` beside the draft, and send them in the chat. Save them to Google Drive only if asked.

**Every reply that hands over final drops has this table**, one row per day in day order, including any day that couldn't be finished:

| Drop | Videos, in order | Videos play | Checkpoints |
|---|---|---|---|
| Monday | c_mon1, c_mon2 | Yes | All 5 |
| Saturday | dots_sat, s_sat1 | s_sat1 not tested | All 5 |

- **Videos, in order:** as the script printed them, each once. "None" if there are none.
- **Videos play:** "Yes" only if every one was played. Otherwise "No" or "Not tested", with the names.
- **Checkpoints:** "All 5", or exactly which are there.

Under it, list the download buttons and whether each was tested, then anything still open. The rows above are only an example.

**If a video changes later:** the person uploads the new one to Bunny. It gets a new link, even with the same file name, so run steps 3 to 7 again for that day.
