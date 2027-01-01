# Playbook: how the good ones were made (read this first, whatever model is running)

Written 31 Dec 2026 from the review records of fables 1-9. Follow it literally; do not re-invent steps.
Owner: Saurabh. Channel: Chhoti Kahani Badi Seekh (UC4MccbSTnyuvTi51BUdoCfg). Budget Rs 0.

## Owner's rules (latest wins)
- 31 Dec 2026: upload new videos as PRIVATE, then make them PUBLIC yourself. He reviews in the chat; do not wait.
  So: send every finished video in the chat BEFORE it goes public, and only publish what passed review.
- The FULL film comes first, its Short after it (the Short is the teaser). Link the Short to the film
  (Studio > Short > Related video) and name the film in the description.
- One publish a day per type, not a batch. Instagram: one Reel a day, account chhotikahani.badiseekh1 only.
- Audience "not made for kids" (his decision); so never write "kids", "bachchon", "for children" anywhere.
- Never touch Epic Bharat's channel or Instagram from this work. No payments. No passwords or keys.
- Use the PUBLIC repo's workflows (free minutes), not the private repo's.

## Which model of working gave the best results
Best Short so far: fable 9 (doves): no angle under 77, final scores 80-88. Why it worked:
1. A flock or a pair plus one clearly different leader. Text-only prompts hold such groups; one hero animal drifts.
2. A visible, physical turning point (birds lift the net) used as the hook AND the loop at the end.
3. Punch-ins on long shots, no shot over about 5 s in a Short, captions kept off faces.

## Script
- Real plot beats only; every action has a reason; if the king warns and then joins in, say why.
- 14-18 Hindi words per 8 s clip (2.6 words a second). One idea per line. Dialogue beats narration.
- SHORTS, before any clip is made (owner's yes, 1 Jan 2027): write all THREE hooks in the script: (1) picture hook: what
  is seen in the first 3 seconds, (2) spoken hook: the first line said, (3) text hook: the words on screen. All three
  point at the same event. If one is missing, the script is not ready for review.
- SHORTS: the finished video is 55 seconds or less, hook and ending included. Measure the mp4 with ffprobe; if it is
  longer, cut lines. Films are not affected.
- Cheap first: have the SCRIPT and the PROMPTS reviewed by two cold reviewers before spending any clip.
  On the first film they found 10 script faults and 11 prompt faults for free.

## Prompts (one isolated 8 s clip; the model remembers nothing)
- Same character words in every prompt, copied, never paraphrased. Say "pure snow-white, white head and white body".
- ONE action per clip. Two actions = one of them is lost.
- Name the light in every prompt and keep it per location. Name the place with the same words each time.
- Nets and ropes: never near trees, never "carrying/hanging": it becomes a rope bridge or a noose. Say "bare open
  ground, no trees" and "net lying flat on top of their backs like a blanket".
- Colour changes (blue jackal): "solid ... all over including face, muzzle, chest and belly".
- A character hanging by the mouth: Extend a clip where he already does it.
- One hero animal: make scene 2 first, take a clean full-body frame as reference for the others (waits about 2x).
  Or describe the look tightly ("cute cartoon ... big round expressive eyes"), check two clips, then go on.
- Never use a reference frame without the character in it.
- Ends with: natural ambient sounds only, no speech/narration/music/text/subtitles/logo/watermark. "No people" unless needed.
- Avoid film look-alikes: lions "realistic-proportioned Asiatic lion"; no named studios or styles.

## Queue
- One job at a time; 100 a day; resets 05:30 IST. Night (23:00-10:00) is fast, 13:00-23:00 is slow (30-60 min).
- tools/queue_runner.js in the generator tab keeps it busy without anyone watching. Look at every clip before use.
- Close the "Upgrade your videos" pop-up if it covers the button. If any human check appears: stop, tell the owner.

## Edit
- Films: tools/film.py (per-line voices with exact word timings; captions, ducking, title, end card are automatic;
  cut.json only for trims, zooms and split shots). Shorts: shorts/fable9/assemble.py is the pattern.
- Cold open on the strongest shot with a question. No title card before it.
- Trim the first 0.3-1 s of clips; cut before any morph; break shots over 5 s (Short) or 8 s (film) with a punch-in.
- "He is free" must be said over a picture where he IS free. Check each line against its picture.
- Sound in its own pass, never in the picture encode. -15 LUFS, peak <= -2 dBFS, no digital silence, hook not silent.
- Captions: Poppins, letter spacing 0. Shorts: MarginV 520 or higher; bottom 25% and right edge belong to YouTube.

## Review (always independent agents that did not make it)
Story with sound off; consistency; captions and audio (measured); hook and pacing; fidelity + policy + packaging.
Pass 75 for Shorts, 80 for films. Fix, then re-review only the failed angles, at most 3 rounds; then either publish
with the leftovers written down in REVIEW.md, or regenerate the clip. Never call something passed that was not re-checked.
Typical failures: the hero changes look between clips; hook does not show the event; one shot too long; caption late
after a pause; caption on a face; picture contradicts the line.

## Packaging
- Title: Hindi question + Roman search phrase, under 100 characters; #shorts only on Shorts. Max 5 hashtags.
- Description: teaser, seekh, Hindi + Roman story name, source credit, "AI-assisted animation and narration."
- Instagram caption: line 1 "<Hindi naam> की कहानी | <Roman> Ki Kahani", 4 hashtags with a real #.
- Make different films LOOK different (place, light, structure, hook type): YouTube's rules name templated AI content.

## Upload
See RUNBOOK in the private repo (shorts/RUNBOOK.md) "Uploading ... built-in browser": Studio takes a file fetched
inside the page from this public repo. Works, thumbnail included.

**Colour words leak between characters (31 Dec, film fable9 clip 15).** "iridescent grey doves" gave the white king a green neck too. Leave special colour words off the crowd, and spell out every body part of the hero ("white head, plain white neck and white body").
**Never show the thing the story says is out of reach being touched (fable 10).** Two reviewers failed the Short because the hook showed the fox holding the grapes. Cut before contact, or use a shot that misses.
**Chrome can put the generator tab to sleep and change its tab id (31 Dec 03:36).** The job on the site keeps running. Open a new tab on the generator, set `window.Q=JSON.parse(localStorage.getItem('ckq'))`, eval tools/queue_runner.js, check `Q.info()`, close the sleeping tab.
**Studio upload:** find the "Upload videos" item by textContent (offsetParent is null while the pane is hidden), and click each text box with a real click (computer tool, by ref) before execCommand('insertText'); without the click the title and description stay empty.
**When the model insists on a trait, adopt it (film fable9).** Three clips in a row gave the white king a green neck, even after "plain white neck". Cheaper and more consistent: write the trait into every prompt instead of fighting it.
**Keep the generator tab awake:** Chrome slept it twice in 25 minutes. After loading the runner, make one real click on the page, then run in it: `A=new AudioContext();o=A.createOscillator();g=A.createGain();o.frequency.value=30;g.gain.value=0.002;o.connect(g).connect(A.destination);o.start();A.resume()` (inaudible). Best fix is the owner adding theresanaiforthat.com under Chrome Settings > Performance > "Always keep these sites active".
**Each film needs its own shape (script review of film fable7).** Not "...कैसे/क्यों?" as every hook, not "एक ... रहता था" as every opening, not "friends side by side, camera pulls back" as every ending, no repeated count of three. Show the climax happening (last two steps), do not report it. If the middle says one thing five times, give the hero a doubt and a choice.
**Do not show one body part sinking out of sight (film fable9 clip 04).** "Only the top of a turban visible, sinking" gave a giant turban sliding into the ground. Show the whole person hiding, from behind.
**Film hook length:** at most about 11 words and one pause; the recorded mp3 should be under 6.5 s (it includes 0.8 s of silence). Two of the first four hooks came out over 8 s and had to be recorded again.
**Voice job stuck in "in_progress" over 3 minutes:** cancel it and dispatch again (normal is about 1 minute).
**Slow clips were partly our own fault (31 Dec).** The site pauses status updates in a hidden tab, so clips that finished early were only noticed at the next check; every logged "finish" matched a check. Waits logged between 03:22 and 10:00 are upper limits, not queue times. queue_runner.js now keeps the page "visible". Sign that it is broken again: finish times in Q.log always equal to the time you looked.
**Net or rope around flying birds:** "bundled under a net" gives a hanging cargo ball. What works: view from high above, "one very wide brown rope net covers all nine birds, lying flat on top of their backs like a blanket".
**A white character beside grey ones turns grey in close shots.** Say "pure white dove with a snow-white head", call the other one "dark grey", and place them left and right.
**Pilot film review, round 1 (31 Dec): story 74, consistency 70, hook 70, fidelity 85, policy 84, packaging 84.** What failed:
- The edit cut off the key action. A clip often performs its action late (net falls at 4.0 s, rope snaps at 6.9 s). Before choosing t0/t1, watch the WHOLE clip and find the second where the action happens; the shot must contain it, close to the word that names it.
- The same shot was used three times, and its birds hang still. For any flying or running shot write "wings beating without stopping during the whole video" and "from the first moment ...", and never reuse the hook's shot in the story without a second view.
- A character who speaks needs a face that can speak in the picture (not one with a rope in its mouth): split the scene.
**The generator puts faint nonsense SPEECH into most clips although the prompt says "no speech" (found 31 Dec by the audio reviewer, confirmed by transcription: English, Chinese, Hindi-like babble).** Never use a clip's own sound unless `python3 tools/voicecheck.py clip.mp4` gives 1% or less. film.py now checks this itself and uses the clean "beds" clip from cut.json instead. Shorts' assemble.py must mute such clips too.
**Owner's rule, 31 Dec: no generated clip sound at all.** He heard "a call centre, people talking in English" in the pilot. film.py now uses only narration, our own drone and our own breeze; it never touches clip audio. Shorts: mute every clip the same way (tools/remix_short_sound.py).
**YouTube features (31 Dec, all enabled at 18:12 after the owner verified phone and ID):** custom thumbnails and a Short's Related video now work. Thumbnail: DataTransfer into `ytcp-thumbnail-uploader input[type=file]` on the edit page, then Save (the Composio thumbnail tool often hits a shared quota). Related video: do NOT open the edit page by its address, because Studio then runs as Epic Bharat and the picker is empty. Open studio.youtube.com/channel/UC4MccbSTnyuvTi51BUdoCfg/videos/short, click the Short, check the rabbit picture in the corner, click `ytcp-shorts-content-links-picker ytcp-text-dropdown-trigger`, pick the film, Save. Do this for every Short once its film is public.
**Studio description box:** its hashtag autocomplete changed "#moralstories" at the very end into "#moralstoriesforkids". End the text with a space and a line break, click elsewhere, and read the last line back before saving. Wait for "Changes saved".
**Studio in bulk (31 Dec):** from the channel's Shorts list, helper functions in the page (upload, fill title and description, audience, tags, three Next, Private, Save) took about 35 s a Short; texts come from `tools/reupload.json`. After typing the tags press a real Return. Change visibility for several at once: tick rows > Edit > Visibility > Update videos.

**Working rules (owner, 31 Dec 21:29: use https://github.com/multica-ai/andrej-karpathy-skills in everything we do; it is his skill `karpathy-guidelines`, load it for any code).** Applied here:
1. Think first: say the assumption before acting; if a step goes beyond what he approved, stop and ask (example: the goat.8936195 business account).
2. Simplest thing that works: no new tool or script when an existing one does the job.
3. Surgical: change only the clip, line or file that is wrong; never touch a finished film to tidy it.
4. Goal first: write the pass test before starting, then check it. Clip: right animal, right action, right place, no stray parts. Film: three reviewers at 80 or more, 0% speech in the background, captions in time. Upload: Public, right title, thumbnail, link opens the film. Post: right account, there exactly once, link opens.

## Look v2: what better AI films do that ours did not (31 Dec, studied from three posts the owner sent)
Studied: "The Last Stone" by david_j_design (AI artist, captions name Higgsfield + Kling; 41 s, 21 shots, about 2 s each), a Hanuman story by yatharth.vani (31 s, one courtyard), a comedy by magicalaifun (42 s, twist ending, 249K views with the plainest look). Learn the craft only: never copy their characters, stories, sets or shots.
Ours for comparison: pigeon film, 168 s, 28 detected cuts, about 6 s a shot; king's colour changes from shot to shot; mostly mid shots with the birds in a row.
Rules for every film from fable7 on:
1. PICTURES FIRST. Before any scene clip, fix one clean reference per character (full body + face) and one per place. Attach them to EVERY clip as references (the generator takes up to 6, "the same hare as in <Image 1>"). Waits are about 2x: accepted.
2. ONE place, ONE light, 3-4 colours per film. Write the palette in story.json and repeat it word for word.
3. Shot plan before prompts: each beat = wide, then face, then detail (hand, paw, eye, object). Never two shots of the same size in a row. Average shot 2-3 s in Shorts, 3-4 s in films: one 8 s clip gives two or three shots.
4. Faces act: every character shot names ONE feeling and how it shows (ears drop, eyes widen). No line-ups facing the camera.
5. Something physical changes across the film and returns at the end (stones thrown become a house). Story must work with the sound off.
6. Final grade: one colour look over all clips, soft grain, same contrast.
7. Hook: a question with a twist. The plainest video of the three had by far the most views.
TEST: fable7 (hare and tortoise). Tonight's text-only clips are drafts and the source for the reference pictures; then make the first 6 scenes again with references and compare side by side (independent reviewers: consistency, faces, story with sound off). Adopt only if clearly better.
Paid tools are NOT needed for the test. Kling's free plan excludes commercial use and has a watermark; Higgsfield's free plan has no monthly credits. Do not use either for the channel. No payments.
8. REALISTIC from fable7 on (owner, 31 Dec 22:48): real animals, live-action camera look, not cartoon. Real Indian species keep their look between clips. Feelings through body language (ears, neck, pace), voices as narration over the picture, no clothes, no human poses. fable10 finishes in its old look.
9. Say which side each animal stands on and which way it faces; one action; never list what must not look cartoon. Sleeping = crouched, chin on paws, never flat on the side (looks dead).
10. A hero looking steeply up loses the pupils (blank white eyes) in most clips: film it from behind or from slightly above, or let it look sideways.

## Audience (owner's decision, 1 Jan 2027 05:35; overrides every older "not made for kids" line)
The stories are meant for children AND adults. YouTube calls that mixed audience, which must be set "Yes, it's made for kids". All 11 public videos switched and checked. Every new upload: VIDEO_MADE_FOR_KIDS_MFK. Effects: no comments, no notification bell, no personalised ads, no end screens or cards, and NO Related video on Shorts (Studio: 'disabled on videos made for children'; the old values stay stored but viewers do not see them). Instead: the film's address as first line of the Short's description. Words like बच्चों are allowed again when true.

## Ideas taken from pedrambuilds/youtube-agent-skill (read 1 Jan, not installed, not run)
1. Retention: once a video has enough views for a retention graph, note the seconds where viewers leave, read what was said and shown there, write the cause here, and change the next script.
2. Outliers: compare a video with the usual views of its OWN channel, not with others. Use it to pick the next fables from Hindi story channels; borrow the topic's shape, never words or pictures.

## Reference pictures: when they hurt (1 Jan)
A tortoise clip with one reference starts as an exact copy of the reference frame: every shot is the same side walk (R7_05, 15, 16). Use references only when the shot is close to the reference's angle and pose, or to keep two animals together. For another angle, slope or an extreme close-up write the look in words only: the look stays the same and it is twice as fast.
Queue: add items only while Q.cur is set (a clip is being made), else the runner may drop the new one.

## From the channel TheVibeFounder | Bharat (105 of 114 Shorts read, descriptions only, 1 Jan)
- Re-made Shorts on the same subject can beat the first: "3M brand in 30 days" 45K, later remake 294K. So remake our best stories with a new opening instead of only new stories.
- Numbers and a named person or object in the title do best there (robot "780g" 456K, "744B on a laptop" 307K).
- HyperFrames (Apache 2.0, HTML to video) for title cards or explainers; not needed for the animal films.
