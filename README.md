# playlab
DeltaNuva PlayLab: learning made simple through games and stories.

| Game | Path | Live link |
|---|---|---|
| AI Olympiad Cup (iAIO Class 4 practice) | `/` | https://legend7364.github.io/playlab/ |
| Spell Bee (Class 4 spelling practice) | `/spellbee/` | https://legend7364.github.io/playlab/spellbee/ |

## Spell Bee
A single-page game (`spellbee/index.html`, no build step) where children help Buzzy the bee refill the hive by spelling words.

- **4 worlds, 60 Class 4 words:** Word Meadow, Spelling Jungle, Dictionary Mountain, Champion's Hive. British/Indian spelling, with American variants accepted.
- **5 attempts per word:** 10, 8, 6, 4 or 2 points. The hints grow on each try: slow audio and meaning, then the letter count, then the first and last letters, then most letters filled in. After 5 tries the word is shown and the child types it once for a +1 "Brave Try". The word then goes to the **Word Garden** for review.
- **Friendly feedback:** the joke is always on the word or on Buzzy, never on the child.
- **Speak letters (optional):** uses browser speech recognition (Chrome/Edge). It understands "bee", "see", "double L", "B for ball", "oops" and "done".
- **Progress** is saved only in the browser on that device. Grown-ups can download an anonymous-style attempt log (CSV) from "For teachers & parents".

To edit words, change the `WORLDS` array near the top of the script in `spellbee/index.html`. Each entry is `[word, meaning, sentence, tip, [accepted variants]]`.

### Embedding on deltanuva.com
```html
<iframe src="https://legend7364.github.io/playlab/spellbee/"
        style="width:100%;height:900px;border:0;border-radius:16px"
        allow="microphone; autoplay; fullscreen" title="Spell Bee · DeltaNuva PlayLab"></iframe>
```
`allow="microphone"` is required for the Speak letters feature to work inside an iframe.
