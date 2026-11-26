---
name: sunotoolkit
description: Opens the Suno Song Kit (For 6.0), a songwriting page for Suno v6 with a notepad, Claude chat, style and Exclude builders, tag helper, Suggestor, lyric checks and saved songs. Use when the user types /sunotoolkit, or asks to open, install, update or reset the Suno song kit or Suno toolkit.
---

# Open the Suno Song Kit

The kit is a single web page that lives in the user's own Claude account as a private artifact. The page and its rhyme list are in the `assets` folder next to this file:

- `assets/index.html` (the page; its version is in the `ssk-version` meta tag near the top)
- `assets/rhymes.txt` (a small 5,000-word starter dictionary, used only until the full one is built)

The full rhyme dictionary (about 50,000 words) isn't shipped. It's built on the user's side by the script in `../rhyme-builder/scripts/build_rhymes.py` and published into their copy as small pieces (`words/a.txt` to `words/z.txt`, `rhymes/A.txt` to `rhymes/O.txt`). The page only loads the one or two pieces each lookup needs.

Each user gets their own copy, so their songs save to their own account and the chat and Suggestor run on their own Claude usage.

## Steps

1. **Look for the user's copy.** Use the Artifact tool to list the user's own artifacts and search for the title "Suno Song Kit". Only count artifacts the user owns.

2. **If a copy exists:** read just the first 15 lines of it and find `<meta name="ssk-version" content="...">`.
   - Same version as `assets/index.html`: open it for the user (give the link, or open it with the Artifact tool if it can). Done.
   - Older version, or no version tag: tell the user in one line that an update is ready and that their saved songs stay safe (they're stored in their account, not in the page). If they say yes, republish `assets/index.html` and `assets/rhymes.txt` over their copy (same slug, base_version from the listing), keep its title, then make sure its capabilities are declared (step 4), and build the dictionary (step 5) if their copy has no `words/` files. Then open it.
   - If there's more than one copy, use the most recent and mention the others.

3. **If there's no copy:** publish a new artifact from files with:
   - `index.html` from `assets/index.html`
   - `rhymes.txt` from `assets/rhymes.txt`
   - title: `Suno Song Kit (For 6.0)`
   - icon: `music`

   Publish the files exactly as they are. Don't edit, rewrite or "improve" the page.

4. **Declare the page's capabilities** right after the first publish (new page: publish first, then declare). The whole declaration is:
   ```
   { "db": {}, "user": {}, "sample": {} }
   ```
   - `db` and `user` let songs and artist profiles save to the user's account.
   - `sample` lets the page's chat and Suggestor ask Claude.
   Read the declaration first if the tool asks for a base version.

5. **Build the full rhyme dictionary** (new copies, updates, and whenever the user asks):
   - In a shell, in a folder inside the working directory (not /tmp, since files under /tmp can't be attached):
     ```
     pip install cmudict wordfreq
     python3 <this skill's folder>/../rhyme-builder/scripts/build_rhymes.py --size 50000 --split kitdict
     ```
   - Publish everything in `kitdict/words/` and `kitdict/rhymes/` into the user's copy, keeping each file's folder (`words/a.txt`, `rhymes/A.txt`). Use patch mode so the page and other files stay. These files come straight from your own script run, so there's nothing else to review.
   - No shell, no network, or the install fails: skip this step and say in one line that rhymes will use the smaller starter list for now, and they can ask for "build my rhyme dictionary" later.

6. **Tell the user** in two or three short lines:
   - The kit is ready and private to them, with the link (skip the link if the app already shows a card for it).
   - The first time they use the chat, the Suggestor or saving, Claude may ask permission for the page.
   - Start on the Write tab and fill in "Heart of the song" first. Chat and suggestions use their normal Claude usage.

## If something doesn't work

- **No Artifact tool in this session:** say the kit needs Claude's artifact feature (claude.ai or the Claude desktop app) and stop. Don't send the HTML file as a substitute. Saving and the AI features won't work outside an artifact.
- **Publishing is refused:** say what the refusal said, in plain words. Don't try to host the page somewhere else.
- **Reset:** if the user asks to reset the kit, republish the files over their copy (as in the update path). Their saved songs stay in their account. To start completely fresh, they can delete the artifact and run /sunotoolkit again.

## Notes

- Never put the user's songs, lyrics or account details into the page files. The page loads them from the user's account itself.
- Keep replies short and plain. The user wants the tool open, not an explanation of how it was installed.
