"""Real shots from the Social Media week (Bingo, the talking monkey). Copy the pattern, not the content."""
P='source parts/'                       # short pieces cut from the recording, e.g. ffmpeg -ss 7295 -t 460 -i class.mp4 -c copy L4.mp4
L1,L1a,L4,L5=P+'L1.mp4',P+'L1a.mp4',P+'L4.mp4',P+'L5.mp4'
CROP=(1398,882,818)
def F(*k): return [(0,)+k[0],(1,)+k[-1]]  # still camera, or a straight move between two views
FILM=F((545,160,336))
STEP={1:('Step 1 of 7',3),4:('Step 4 of 7',1)}
LV={1:[
 # context first: what they are making, which step this is, why it matters. The finished result is on screen.
 (L4,434.2,442.5,FILM,"You're going to make a short AI film for YouTube. And every film needs a star.",[]),
 (L1,498,501,F((479,214,454)),"So, step one. Let's create your animated character, the one who will play the main part.",[]),
 (L1,501,505,[(0,479,214,454),(1,520,214,400)],"This is Bingo, the talking monkey we made in class. Yours can be anyone you like.",[]),
 (L1a,101.6,104,[(0,0,85,560),(1,0,85,460)],"Open ChatGPT, and click here to start a new chat.",[(101.6,104,76,190,30)]),
 (L1,11,36,[(0,345,300,440),(.45,345,300,440),(.75,590,300,440),(1,640,300,440)],"First, tell ChatGPT what you want. Act as a cartoon expert. Create an image of a cartoon character.",[])],
4:[
 (L4,434.2,443,FILM,"Step four of your YouTube film. You have your characters and your script. Now let's bring them to life, so your character moves and talks. We'll use Google Flow.",[]),
 (L4,84,88.8,F((450,330,520)),"Click New project.",[(84,88.8,703,686,44)]),
 # a new screen: show all of it, say what it is, then point to the exact box they will use
 (L4,91.7,94.8,[(0,300,30,786),(.3,300,30,786),(.62,330,150,600),(1,330,150,600)],"This is your new project. It's empty for now. Your video will show up here, in the middle.",[(93.6,94.8,631,440,120)]),
 (L4,93.2,95,[(0,612,40,786),(.12,612,40,786),(.4,950,390,448),(1,950,390,448)],"And see this box on the right? This is where you tell Flow what to make. Your script goes in here.",[(93.9,95,1195,722,62)]),
 # only now leave for the other app, showing the tab being clicked
 (L4,97.4,102.6,[(0,40,20,786),(.28,40,20,786),(.5,330,330,500),(1,330,330,500)],"So let's get the script. Go back to ChatGPT, and click the copy button below it.",[(98,99.4,345,70,34),(100.3,102.4,355,642,24)]),
 (L4,102.9,108.2,[(0,612,20,786),(.22,612,20,786),(.42,950,390,448),(1,950,390,448)],"Now come back to Flow. Click inside that same box, and paste your script.",[(104.4,105.9,1195,722,62)]),
 # end on the result, with its own sound
 (L4,434,443.6,FILM,None,[],[(0,"“Hey buddies! I'm Bingo!”"),(.22,"“Meet my jungle gang!”"),(.66,"“Together, we're one big, wild, happy family!”")])]}
