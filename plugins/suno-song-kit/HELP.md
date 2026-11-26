# Suno Song Kit (For 6.0): Help

Version 0.3.0
Created by Christopher Rowe, zombieradish@gmail.com

This guide covers everything in the kit: how to install it, what every tab does, a full walkthrough from idea to Suno, and what to do when something goes wrong.

---

## Contents

1. What the kit is
2. Installing and opening it
3. The first time you open it
4. The top bar
5. The tabs, one by one
   - 1 Write
   - 2 Plan length
   - 3 Style
   - 4 Exclude
   - 5 Tags
   - 6 Suggestor
   - 7 Check
   - 8 Versions and notes
   - Rhymes
   - My songs
6. A full walkthrough: idea to Suno
7. Suno rules the kit follows
8. The other commands in the plugin
9. Saving, devices and privacy
10. Updating the kit
11. Troubleshooting
12. Version history

---

## 1. What the kit is

The Suno Song Kit is a songwriting workbench for Suno v6 (models v6, v6-wild and v6-mini). It lives in your own Claude account as a private page, so only you can see it.

It does three jobs:
- **Write:** a notepad for lyrics and ideas, with a Claude chat beside it that can see your song.
- **Build:** the style box, Exclude list, section tags and Suno settings, in the formats Suno v6 reads best.
- **Check:** catches the things that make Suno go weird, plus lines that sound forced, cliched or AI-written.

When everything's ready, one button copies the whole package so you can paste it into Suno.

---

## 2. Installing and opening it

1. Install the plugin in Claude (open the `.plugin` file and press the install button).
2. In any chat, type **/sunotoolkit**. Depending on your app it may show up as **/suno-song-kit:sunotoolkit**. Either one works.
3. The first time, Claude makes your own copy of the kit and opens it. This takes a minute.
4. After that, /sunotoolkit just reopens your copy.

You can also bookmark the kit's link. It's a normal claude.ai page.

---

## 3. The first time you open it

- **Your rhyme dictionary gets built.** Claude builds a 50,000-word rhyme and syllable dictionary in your copy. If your Claude session can't run the build, the kit uses a smaller 5,000-word starter list. You can ask Claude to "build my rhyme dictionary" any time later.
- **Permission prompts.** The first time you save to your account, use the chat or use the Suggestor, Claude may ask if the page can do that. Say yes, or those parts won't work.
- **A sample song is loaded,** called "Porch Light (sample)," so you can try every tab before you write your own. Delete it from My songs whenever you like.

---

## 4. The top bar

- **Song picker:** switch between your songs. They're grouped by artist and album.
- **New song:** starts a blank song under the same artist and album, then takes you to My songs to name it.
- **Save:** saves the song to your Claude account. The note under the buttons tells you if anything is unsaved.
- **Copy all for Suno:** copies the style, Exclude list, settings and lyrics in one go, labeled and ready to paste into Suno's boxes.

The tab bar stays at the top while you scroll. The numbered tabs follow the order most songs get made in. Rhymes and My songs are tools you can open any time.

**Tip:** your work is also kept in your browser between saves, so a closed tab doesn't lose much. But only **Save** puts it in your account where every device can see it.

---

## 5. The tabs, one by one

### 1 Write

This is home base. The left side is a notepad with three pages. The right side is a chat with Claude.

**Lyric sheet**
- Write your lyrics here, with section tags in square brackets: `[Verse 1]`, `[Chorus]`, `[Bridge]`.
- The counter shows characters out of Suno's 5,000 limit.
- Everything else in the kit (Tags, Suggestor, Check, Plan length) reads this sheet.

**Heart of the song**
This is the most important page in the kit. Fill it in before you write. Claude reads it every time, and it's what keeps lyrics from sounding generic.
- **This is the song for when...** Finish the sentence. If you can't, the song doesn't have a clear point yet.
- **What people will say about themselves when they post it.** The feeling someone "wears" when they share it ("I'm done being nice about it").
- **Title or hook phrase.** 2 to 6 words. The Feel check looks for it in your chorus.
- **The 15 seconds people will clip.** Usually the chorus or a post-chorus chant.
- **One place, person or time tied to the song.** Somewhere real.
- **What you see, hear, smell and touch there.** Write for 6 minutes without fixing anything. These real details go in your verses.
- **Accent, dialect or slang.** Leave it blank for plain everyday words. Fill it in for things like "light Appalachian, words like holler and reckon" or "current Atlanta slang."
- **Each section's job.** One line each: "V1 = how it broke. Chorus = the answer. Bridge = she won't heal."

**Notes**
Loose ideas, titles, lines you might use. Notes never go to Suno.

**Ask Claude (the chat)**
- Claude can see your lyric sheet, notes, Heart of the song, style box, Exclude list and the artist profile.
- **It won't change your words unless you ask it to.**
- Under each answer: **Add to notes**, **Add to lyric sheet** or **Copy**.
- Starter buttons appear when the chat is empty, like "Ask me questions to fill in the Heart of the song" and "Walk me through the 6-minute details exercise."
- Press Enter to send, Shift+Enter for a new line. **Clear chat** wipes the chat for this song.
- Each message uses your normal Claude usage, the same as a regular chat.

### 2 Plan length

See how long the song will run before you spend credits.
- The **tempo bar** (BPM, beats per bar, beat type, feel, target length) shows up on this tab and on Check.
- **Start from a genre layout:** 58 layouts, from modern pop to bluegrass to deathcore. Tick "Also set the usual BPM, meter and feel" to fill the tempo bar too.
- **Use the sections in my lyrics:** builds the plan from your lyric sheet. Sections with no words get typical lengths (drops 16 bars, intros and outros 8, breaks 4).
- Change any section's bars, add sections or remove them. The total, the time each section starts and a color strip update as you go.
- The big number is the estimated length, with how far you are from your target.
- **Odd meters:** for 7/8, set beats to 7 and the beat to "eighth note."
- **Half-time feel** (trap, dubstep) makes a 140 BPM song feel like 70, so the words have more room.

BPM is a hint to Suno, so real songs land a little off. Use the plan to decide how many sections fit, then set Suno's Duration to match.

### 3 Style

**Style box**
- Write the style as plain sentences in this order: **genre, voice, beat, players, arc, mix, mood.** No labels.
- Hard limit **900 characters**, spaces included. The counter turns red if you go over.
- No artist names, no parentheses, and no "no drums." Things you don't want go in Exclude.
- **Check it against my tags** jumps to the Check tab.

**Fusion maker** (click to open)
Builds a style box for you.
1. Pick a **lead genre** (owns the beat and mix) and a **second genre** (adds color), or set the second to None.
2. **Build a band:** each row is an instrument and its job, like "walks in the verses" or "takes the drops." About 150 instruments in 10 groups, or choose Other and type your own. Add or remove rows.
3. Fill in the voice (or tick Instrumental), BPM, key, feel, arc, mix and mood. They all start filled in.
4. **Use as my style box** copies it into the style box. **Add its Exclude list** adds matching Exclude items.

The Fusion maker has its own BPM box, so it never changes your song's tempo.

**Suno settings**
- **Presets:** Precision (most songs), Exploration, Long song or cover, Loop or background track, and Free plan sketch.
- **Fields:** Model, Variety, Style Influence, Weirdness, Max Mode, Duration, Vocal Gender and Instrumental.
- **Hints show up when they matter.** For example, if your plan runs over 2 minutes and Max Mode is off, or if Variety is above 0 (which lets Suno rewrite your style).
- Keep **Variety at 0** to keep your style exactly as written. Max Mode costs more credits.

### 4 Exclude

- **Tick boxes** for the 20 most common problems: music box or toy bells, a man's or woman's voice sneaking in, vocals buried in reverb, auto-tune, yodeling, harsh noise, trap hi-hats, and more. Each one adds a set of plain items. Untick to remove them.
- **Add your own** items. Any "no" you type gets dropped, since Exclude only needs the item.
- The counter shows about 1,000 characters (Suno's form limit, not official).
- **Warnings** show when you exclude something your style box or tags ask for. Suno gets mixed signals.

### 5 Tags

**Energy map**
- One slider per section, from 1 (near silent) to 5 (everything at once). It starts with a guess based on the section names.
- The bar chart shows the shape of the song.
- **Warnings:** everything at the same level, a chorus that doesn't lift above its verse, a bridge as big as the chorus, the last chorus not being the peak, or nothing quiet after the first chorus.
- **Put these energy levels into the tag picks below** fills in each section's Energy pick.

**Section tags**
- One card per section, showing its first line.
- Pick a **voice** (belted, whispered, rapped, deadpan...), an **energy** level, **instruments** (type or pick from the list) and **anything else.**
- The preview shows the finished tag, like `[Verse 1: sung low and close, sparse, acoustic guitar]`. It warns you if a tag asks for an instrument your style box doesn't mention.
- **Add these tags to my lyrics** rewrites only the `[section]` lines. **Your words never change.** **Undo** puts it back, and the kit saves a version first anyway.

### 6 Suggestor

For when you're stuck.

1. **Pick the scope:**
   - **Whole song**
   - **One section:** click a section on the left.
   - **Pick lines:** click a section to zoom in, then click the lines you want help with. **Back to the whole song** zooms out.
2. **What kind of help:**
   - **A fresh idea** (anything goes)
   - **Story pass:** every section does its job and moves the story forward
   - **Image pass:** real details and fresh comparisons
   - **Word pass:** cliches, AI-sounding words, filler, plain talk
   - **Sound pass:** stresses, syllables, line lengths
   - **Rhyme pass:** fresher rhymes without bending the meaning. Do this one last.

   When revising, go in that order: story, images, words, sound, rhyme.
3. **What you're looking for** (optional): "angrier," "a twist at the end," "more internal rhyme." Leave it blank and Claude makes the call.
4. Press **Suggest.** The suggestion shows on the right. **Words and tags that changed are in red.** A "why" line explains the change.
5. **Refresh suggestion** gives a completely different take, not a small edit.
6. **Use this suggestion** puts it on your lyric sheet. Nothing changes until you click it. **Undo** reverses it, and the kit saves a version first.

If you edit your lyrics after getting a suggestion, the kit asks you to suggest again, so it never pastes over the wrong lines.

### 7 Check

Three checks, top to bottom.

**Style, tags and Exclude**
Catches the things that confuse Suno:
- A style box over 900 characters, or with labels, parentheses, "no X" negatives, or artist references
- Feeling words that give Suno nothing to play ("epic," "emotional")
- **Clashes:** the style says "dry vocal" but a tag asks for reverb, a female voice vs. a male tag, soft vs. screaming, and similar pairs
- Instruments your tags ask for that the style never mentions
- Tags so long Suno might sing them
- The same thing in both your Exclude list and your style or tags
- Instrumental ticked while your tags ask for singing

**Feel check**
Checks meaning, flow and feeling. Rhyme comes last.
- The Heart of the song premise is missing
- Cliche openers ("Here I am"), worn-out phrases ("break my heart," "set me free") and worn rhyme pairs (fire/desire)
- AI-sounding words (neon, ember, tapestry, "echoes of," "stars align")
- Vague words (things, everything) and generic words (sad, good, smile)
- Lines that tell the feeling instead of showing it ("I feel so lost")
- Three or more "like" comparisons stacked in one section
- Old-timey words (thee, 'tis) unless your Heart of the song asks for them
- "I do believe" filler, and backwards word order bent for a rhyme ("the night so cold")
- "Yeah yeah" padding in verses
- Every line in a verse starting the same way, or all the same length
- Verse 2 repeating verse 1
- The hook missing from the chorus's first or last line, or a chorus that's too long
- Timing: first chorus after about 1:00, nothing new after the second chorus, the chorus showing up too many times, or a song over 4:15

**Things only you can judge:** a tick list for the hum test, a quotable caption line, the clip working alone, making sense to a stranger, reading it out loud, comparisons that earn their place, and verses that sound like talking.

**Lyric check (the red pen)**
- Every sung line gets a syllable count. Red means Suno will probably rush it at this tempo.
- Notes for: too many words, ending on a weak word ("the," "of"), "-er" endings that get swallowed, directions in parentheses (parentheses get sung), count-ins like "1, 2, 3," and spelled-out letters.
- Rhyme letters (A, B, C...) show each section's rhyme pattern. A letter with * is a near rhyme.
- Section lengths in bars and time, plus a total.
- The side panel shows the right syllable range for verse and chorus lines at your tempo.

### 8 Versions and notes

**Versions**
- **Save a version** any time, and give it a name like "before the bridge rewrite."
- The kit also saves one by itself right before the Suggestor, the tag helper or a restore changes your lyrics.
- **View** shows an old version with words that differ from now in red, plus the old style or Exclude if they changed.
- **Restore** brings it back. Your current version gets saved first, so nothing is lost.
- The kit keeps the last 20. Automatic ones get dropped first.

**Suno run notes**
After each Suno generation, write what happened and what you'll change, then mark it **It worked**, **Close** or **It missed**. This becomes the song's history, so you can see what fixed what.

### Rhymes

- Type a word to get:
  - **Perfect rhymes:** same vowel and ending sound
  - **Two-syllable rhymes:** the last two vowel sounds match. Great for rap and big hooks.
  - **Three-syllable rhymes:** the last three vowel sounds match. The hardest-hitting kind. These only show up for longer words that have them.
  - **Near rhymes:** same vowel, different ending. Fresher and less predictable.
- Every group is split into **1, 2, 3 and 4+ syllable** piles, with the most common words first.
- Click any word to look up its rhymes.
- A word not in the dictionary gets "same spelling at the end" guesses instead.

**My words**
Slang, names and made-up words aren't in any dictionary. Add one with a word it sounds like:
- *rizz* sounds like *his*
- *lunacrux* sounds like *moon a box* (the sound-alike can be several words)

The rhyme finder and syllable counts then know it. My words save to your account and work on every song. Click a word in the list to remove it.

### My songs

**This song**
- **Artist or band, album or project, song title.** Changing the artist or album moves the song.
- **Save**, **Make a copy** (copies everything except the chat), and **Delete this song** (click twice to confirm).

**Artist profile**
One per artist: how they sing and talk, what they write about, images they keep coming back to, what they'd never use, their signature move, and their rhyme habits. The chat and the Suggestor read it on every song by that artist, so a whole album sounds like one person. Press **Save profile** after editing.

**All songs**
Everything grouped by artist, then album. Search by title, artist or album. Click a song to open it.

---

## 6. A full walkthrough: idea to Suno

1. **New song.** Name it, and set the artist and album on My songs. Fill in the artist profile if it's a new artist.
2. **Heart of the song.** Fill in every box you can. Use the chat's "Ask me questions to fill in the Heart of the song" if you're stuck.
3. **Plan length.** Pick a genre layout close to what you want and set your target length.
4. **Write.** Draft the lyrics on the lyric sheet. Ask the chat for help when you need it. It won't touch your words unless you ask.
5. **Style.** Write the style box, or build one with the Fusion maker. Pick a settings preset.
6. **Exclude.** Tick anything you've had trouble with before.
7. **Tags.** Set the energy map, push it into the tag picks, choose voices and instruments, then add the tags.
8. **Check.** Fix the style and tag clashes first, then the Feel check, then the red pen. Go through the "only you can judge" list.
9. **Suggestor** (optional). Run passes on weak spots: story, then images, words, sound, rhyme.
10. **Save a version,** then **Copy all for Suno** and paste each part into Suno.
11. **Listen.** Write what happened in **Suno run notes.** Change one or two things at a time (style, Exclude, tags or settings), and use Suno's section and lyric edits instead of regenerating the whole song.

---

## 7. Suno rules the kit follows

- **Square brackets are directions.** `[Chorus: belted, full band]`
- **Parentheses get sung.** Only use them for sung backing vocals or ad-libs: `(yeah)`
- **Style box:** plain sentences, genre first, 900 characters max, no artist names, no negatives.
- **Exclude:** plain items, no "no."
- **Variety 0** keeps your style exactly as written.
- **Max Mode** for songs over about 2 minutes, covers, or when consistency matters. It costs more credits.
- **Lyrics box:** 5,000 characters.
- Tags and styles tip the odds. They don't force anything. Suno is still guessing.

---

## 8. The other commands in the plugin

- **/sunotoolkit:** opens, updates or resets your kit.
- **Songwriter (suno-songwriter):** ask Claude in any chat to build a style, Exclude list, tags or settings for a song, or to fix a song that went wrong. It follows the same rules as the kit, and only writes lyrics when you ask.
- **Rhyme builder (rhyme-builder):** ask Claude to "build my rhyme dictionary," "rebuild the rhyme list," or "add these words to my rhyme dictionary." It can build any size, and add a list of slang lines like `rizz = his`.

---

## 9. Saving, devices and privacy

- Songs, artist profiles and My words save to **your** Claude account. They show up on any device where you're signed in.
- Your kit is **private** to you unless you share it from the page's Share menu.
- Nobody else, including the plugin's creator, can see your songs.
- The chat and the Suggestor run on your normal Claude usage.

---

## 10. Updating the kit

When a new plugin version comes out:
1. Install the new plugin.
2. Type **/sunotoolkit.** Claude sees your copy is older and offers to update it.
3. Say yes. Your songs, profiles and words are safe, because they're stored in your account, not in the page.

To start over completely, delete the kit from your artifacts and run /sunotoolkit again. Your saved songs come back when you open the new copy.

---

## 11. Troubleshooting

**The chat or Suggestor says it only works inside Claude.**
Open the kit from claude.ai or the Claude app, not from a downloaded file.

**"Couldn't reach your account. Saved in this browser for now."**
You're signed out, offline, or you said no to the permission prompt. Your work is safe in this browser. Sign in and press Save again.

**Rhymes are thin, or common words are missing.**
You're probably on the 5,000-word starter list. Ask Claude to "build my rhyme dictionary."

**"Couldn't load the word list."**
The dictionary files are missing from your copy. Ask Claude to "build my rhyme dictionary," or run /sunotoolkit and accept the update.

**A man's voice took the chorus (or the wrong voice showed up).**
On Exclude, tick "A man's voice sneaking in." In Style, set Vocal Gender. Say the voice clearly in the style's voice sentence.

**Toy bells or a music box keep showing up.**
Tick "Music box or toy bells" on Exclude. Words like "doll-like," "twinkling" or "icy arpeggio" in your style can pull bells in. Name the real instrument instead ("dark analog synth arpeggio").

**Suno sang my directions.**
They're probably in parentheses. Move them into [square brackets]. The red pen flags these.

**The song keeps coming out too long or too short.**
Check Plan length, then set Duration in Suno to match. Cut verse lines before cutting chorus repeats.

**Suno flattened my odd meter into 4/4.**
Describe the groove in words in the style ("lopsided 7/8 groove counted 2+2+3"), raise Weirdness to about 55-65%, or try v6-wild.

**I accepted a suggestion and want my old lyrics back.**
Press Undo right away, or go to Versions and notes and restore "Before a Suggestor change."

---

## 12. Version history

- **0.3.0:** this help guide, version and credit added to the kit, plugin and readme.
- **0.2.0:** rhyme dictionary built on install and loaded in small pieces, rhymes grouped by syllable count, three-syllable rhymes, My words, the rhyme builder, and the songwriter skill.
- **0.1.0:** first plugin release of the Suno Song Kit (For 6.0).

---

Suno Song Kit (For 6.0), version 0.3.0
Created by Christopher Rowe, zombieradish@gmail.com
