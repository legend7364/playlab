# playlab
DeltaNuva PlayLab: learning made simple through games and stories.

| Game | Path | Live link |
|---|---|---|
| AI Olympiad Cup (iAIO Class 4 practice) | `/` | https://legend7364.github.io/playlab/ |
| Spell Bee (Grade 4 spelling practice) | `/spellbee/` | https://legend7364.github.io/playlab/spellbee/ |

## Spell Bee
A single-page game (`spellbee/index.html`, no build step). Children climb Spelling Mountain by spelling words and ring the Summit Bell at the top.

- **6 levels × 25 words (150 Grade 4 words); each climb picks 10, preferring words the child hasn't seen yet:** Base Camp, Meadow Trail, Pine Forest, Rocky Ridge, Snow Field and Summit. Words get harder as you climb. After each level, the climber walks up the map to the next camp and plants a flag. At the top, the Summit Bell rings.
- **Voice:** the game says the word, pauses, and says it again. The meaning and example sentence play only when tapped. If `spellbee/audio/` holds studio recordings (listed in `audio/manifest.json`), they are played on every device. Otherwise the game picks the clearest British female voice on the device. Teachers can choose a different voice under Settings → Voice.
- **5 attempts per word:** 10, 8, 6, 4 or 2 points, with growing hints: slow audio, then the letter count, then the first and last letters, then most letters filled in. After 5 tries the word is shown, the child types it once for a +1 "Brave Try", and the word goes to the **Practice Tent**.
- **Speak letters (optional):** browser speech recognition (Chrome/Edge). It understands "bee", "see", "double L", "B for ball", "oops" and "done".
- **Progress** is saved only in the browser on that device. A CSV attempt log is available under "For teachers & parents".

**Making the studio recordings** (British female neural voice "Sonia"), on any computer with Python 3:
```
pip install edge-tts
cd spellbee/tools
python make_audio.py
```
Then upload the new `spellbee/audio/` folder (450 small MP3s + `manifest.json`) to GitHub. Re-run with `--only word1,word2` after adding words.

To edit words, change the `ALL_WORDS` list in `spellbee/index.html`. It holds one group of words per level, from easiest to hardest; groups can be any size of 10 or more. Each entry is `[word, meaning, sentence, tip, [accepted variants]]`.

### Embedding on deltanuva.com
```html
<iframe src="https://legend7364.github.io/playlab/spellbee/"
        style="width:100%;height:900px;border:0;border-radius:16px"
        allow="microphone; autoplay; fullscreen" title="Spell Bee · DeltaNuva PlayLab"></iframe>
```
`allow="microphone"` is required for the Speak letters feature to work inside an iframe.
