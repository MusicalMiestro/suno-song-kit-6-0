# builds rhymes.txt for the Suno Song Kit
# uses the CMU pronouncing dictionary for sounds and wordfreq for word order (most common first)
#
#   python3 build_rhymes.py                  -> rhymes.txt, 12000 words (plugin size)
#   python3 build_rhymes.py --size 0         -> every word that has a pronunciation (~49k)
#   python3 build_rhymes.py --extra my_words.txt --out rhymes.txt
#   python3 build_rhymes.py --size 0 --split kitfiles   -> kitfiles/words/a.txt..z.txt and kitfiles/rhymes/A.txt..O.txt
#
# --split is what the kit uses after install: the page only loads the one or two small files a lookup needs.
# words/<letter>.txt = every word starting with that letter (for syllables and looking a word up)
# rhymes/<vowel>.txt = every word whose rhyme starts on that stressed vowel (all its rhymes live in one file)
#
# my_words.txt lines look like:   rizz = fizz      or      skrrt = skirt
# the new word borrows the sound of the word after the =
#
# needs: pip install cmudict wordfreq

import argparse, re, sys

try:
    import cmudict, wordfreq
except ImportError:
    sys.exit("missing packages. run: pip install cmudict wordfreq")

VOWELS = ['AA','AE','AH','AO','AW','AY','EH','ER','EY','IH','IY','OW','OY','UH','UW']
CONS = {'B':'p','CH':'q','D':'r','DH':'s','F':'t','G':'u','HH':'v','JH':'w','K':'x','L':'y','M':'z',
        'N':'P','NG':'Q','P':'R','R':'S','S':'T','SH':'U','T':'V','TH':'W','V':'X','W':'Y','Y':'Z','Z':'@','ZH':'#'}

def encode(phones):
    # vowels become A-O (stressed) or a-o (unstressed), consonants get one symbol each
    out, vow = [], []
    for ph in phones:
        base = ph.rstrip('012')
        if base in VOWELS:
            ch = chr(ord('A') + VOWELS.index(base))
            if ph.endswith('0'):
                ch = ch.lower()
            vow.append((len(out), ph[-1]))
            out.append(ch)
        elif base in CONS:
            out.append(CONS[base])
    if not vow:
        return None, 0
    # keep the whole word from its first vowel on, so 2 and 3 syllable rhymes can be found
    return ''.join(out[vow[0][0]:]), len(vow)

def rhyme_vowel(code):
    # same idea as keysFor() in the page: the rhyme starts on the last stressed vowel
    for ch in reversed(code):
        if 'A' <= ch <= 'O':
            return ch
    for ch in reversed(code):
        if 'a' <= ch <= 'o':
            return ch.upper()
    return None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--size', type=int, default=12000, help='how many words to keep, 0 = all')
    ap.add_argument('--extra', help='file of "newword = soundalike" lines')
    ap.add_argument('--out', default='rhymes.txt')
    ap.add_argument('--split', help='folder to write the split files the kit loads piece by piece')
    a = ap.parse_args()

    cmu = cmudict.dict()
    extra = []
    if a.extra:
        for line in open(a.extra, encoding='utf-8'):
            line = line.strip()
            if not line or line.startswith('#') or '=' not in line:
                continue
            w, like = [x.strip().lower() for x in line.split('=', 1)]
            if like in cmu and re.fullmatch(r"[a-z']+", w):
                cmu.setdefault(w, cmu[like])
                extra.append(w)
            else:
                print('skipped (no sound for "%s"): %s' % (like, line))

    entries, seen = [], set()
    def add(w):
        if w in seen or w not in cmu or not re.fullmatch(r"[a-z']+", w):
            return
        code, syl = encode(cmu[w][0])
        if code:
            seen.add(w)
            entries.append('%s%d%s' % (w, syl, code))

    for w in wordfreq.top_n_list('en', 200000):
        add(w)
        if a.size and len(entries) >= a.size:
            break
    for w in extra:   # your own words always go in, even past the size limit
        add(w)

    if a.split:
        import os
        os.makedirs(os.path.join(a.split, 'words'), exist_ok=True)
        os.makedirs(os.path.join(a.split, 'rhymes'), exist_ok=True)
        by_letter, by_vowel = {}, {}
        for e in entries:
            m = re.match(r"([a-z']+)(\d)(.+)$", e)
            by_letter.setdefault(m.group(1)[0], []).append(e)
            v = rhyme_vowel(m.group(3))
            if v:
                by_vowel.setdefault(v, []).append(e)
        for k, lst in by_letter.items():
            name = k if k.isalpha() else 'other'
            open(os.path.join(a.split, 'words', name + '.txt'), 'w').write(' '.join(lst))
        for k, lst in by_vowel.items():
            open(os.path.join(a.split, 'rhymes', k + '.txt'), 'w').write(' '.join(lst))
        print('wrote %d words into %d word files and %d rhyme files in %s' % (len(entries), len(by_letter), len(by_vowel), a.split))
    else:
        open(a.out, 'w').write(' '.join(entries))
        print('wrote %d words to %s' % (len(entries), a.out))

if __name__ == '__main__':
    main()
