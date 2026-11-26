---
name: rhyme-builder
description: Builds, rebuilds or updates the Suno Song Kit's rhyme dictionary from the CMU pronouncing dictionary, with a chosen size and the user's own slang words. Use when the user asks to build, rebuild, update, enlarge, shrink or refresh the rhyme list or rhyme dictionary, or to add a batch of words to it.
---

# Rebuild the rhyme dictionary

The kit's rhyme finder and syllable counter read `rhymes.txt`. The script in `scripts/build_rhymes.py` (next to this file) builds it fresh:
- sounds come from the CMU Pronouncing Dictionary (Python package `cmudict`)
- word order comes from `wordfreq`, most common words first, so a smaller list keeps the words people actually use
- the format matches what the kit already reads, so nothing in the page changes

## Steps

1. **Ask only what's missing:**
   - Size. Default 50000 (the most common words). `0` means every word with a pronunciation, about 86,000, which adds a lot of names and rare words. Since the page only loads the pieces it needs, a bigger list doesn't slow the page down.
   - Extra words (optional). Lines like `rizz = fizz`. The new word borrows the sound of the one real word after `=`. (The kit's My words box can also take a few words, like `lunacrux = moon a box`.) Extra words always go in, even past the size limit.

2. **Run it** in a shell (needs network access to the Python package index):
   ```
   pip install cmudict wordfreq
   python3 scripts/build_rhymes.py --size 50000 --split kitdict
   python3 scripts/build_rhymes.py --size 50000 --extra my_words.txt --split kitdict
   python3 scripts/build_rhymes.py --size 5000 --out rhymes.txt      (single small file, the plugin's starter list)
   ```
   Report the word count it prints and any skipped extra words (their sound-alike wasn't in the dictionary).

3. **Put it where it's needed:**
   - **The user's own kit:** build into a folder inside the working directory (files under /tmp can't be attached), then publish every file in `kitdict/words/` and `kitdict/rhymes/` to their Suno Song Kit artifact with the same folder names, in patch mode (same slug, base_version from the listing). The page and their songs stay as they are.
   - **The plugin's starter list (for the plugin's maker):** replace `skills/sunotoolkit/assets/rhymes.txt` with a 5,000-word single file, bump the version in `.claude-plugin/plugin.json` and the `ssk-version` tag in `assets/index.html`, then repackage.

## Notes

- Nothing here needs the user's songs or lyrics.
- If there's no shell or no network in this session, say so plainly and suggest the in-kit option instead: Rhymes tab, **My words**, which adds single words to the user's own copy without a rebuild.
- Spot-check a few words after building (for example `heart`, `fire`, `goddess`) by searching the file, and mention the result in one line.
