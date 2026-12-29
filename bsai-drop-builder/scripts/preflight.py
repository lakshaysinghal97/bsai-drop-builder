"""Run first, before planning: does this workspace have what the quality depends on?  python3 scripts/preflight.py
It prints what is missing and how to add it. The connector checks at the end are for Claude to do with its own tools."""
import shutil,subprocess,importlib.util as u
bad=0
def ok(name,good,fix):
    global bad;bad+=not good;print(('ok       ' if good else 'MISSING  ')+name+('' if good else '   -> '+fix))
for b,f in(('node','install Node.js'),('prettier','npm i -g prettier'),('ffmpeg','install ffmpeg'),('ffprobe','install ffmpeg')): ok(b,shutil.which(b) is not None,f)
r=subprocess.run(['node','-e',"require('jsdom')"],capture_output=True) if shutil.which('node') else None
ok('jsdom',bool(r) and r.returncode==0,'npm i jsdom (in the working folder)')
for m,p in(('playwright','playwright'),('PIL','pillow'),('cv2','opencv-python-headless'),('numpy','numpy'),('soundfile','soundfile')): ok(m,u.find_spec(m) is not None,f'pip install {p} --break-system-packages')
try:
    from playwright.sync_api import sync_playwright as P
    with P() as p: p.chromium.launch().close()
    ok('Chromium',True,'')
except Exception: ok('Chromium',False,'playwright install chromium')
fonts=subprocess.run(['fc-list'],capture_output=True,text=True).stdout if shutil.which('fc-list') else ''
ok('Inter font (all the videos use it)','Inter' in fonts,'npm i @fontsource/inter and copy its files to ~/.fonts, then fc-cache -f; without it the videos look different')
ok('FreeSerif font (Hindi text in pictures)','FreeSerif' in fonts,'install fonts-freefont-otf')
print(f'\n{bad} missing' if bad else '\nWorkspace ready')
print('''
Now check these with your own tools, and tell the person in one short message about any that fail:
1. Higgsfield is connected, and its balance covers the week (about 2 credits per video).
2. Grady is in list_voices, with the voice_id from class-video.md, section 5.
3. The Claude desktop app is linked and the folder with the class recording is connected.
4. You can start agents and create artifacts.
5. The class recording AND its transcript are there. Without the transcript the week comes out generic: ask for it.
6. Which Claude model is in use. Draft 17 was made with Claude Opus 5.6. A smaller model gives weaker planning and drawings: say so once.''')
