"""
Make clear, studio-quality recordings for Spell Bee.

Uses Microsoft's free neural voice "Sonia" (British English, female) through the
open-source edge-tts package. Run this once on your own computer, then upload the
new spellbee/audio/ folder to GitHub. The game plays these recordings automatically
and falls back to the device voice for anything missing.

Steps (Windows, Mac or Linux, with Python 3 installed):
    pip install edge-tts
    python make_audio.py                # run from inside the spellbee/tools folder

Optional:
    python make_audio.py --voice en-GB-LibbyNeural    # another British female voice
    python make_audio.py --only basket,necessary      # remake just a few words
"""
import argparse, asyncio, json, pathlib, re, sys

try:
    import edge_tts
except ImportError:
    sys.exit("Please install edge-tts first:  pip install edge-tts")

HERE = pathlib.Path(__file__).resolve().parent
GAME = HERE.parent / "index.html"
OUT = HERE.parent / "audio"


def load_words():
    html = GAME.read_text(encoding="utf-8")
    start = html.index("const ALL_WORDS = ") + len("const ALL_WORDS = ")
    end = html.index("];", start) + 1
    data = json.loads(re.sub(r"/\*.*?\*/", "", html[start:end]))
    # the list is grouped by level: [[level 1 words], [level 2 words], ...]
    return [w for level in data for w in level] if data and isinstance(data[0][0], list) else data


async def speak(text, path, voice, rate):
    await edge_tts.Communicate(text, voice, rate=rate).save(str(path))


async def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--voice", default="en-GB-SoniaNeural")
    ap.add_argument("--only", default="", help="comma-separated words to (re)make")
    args = ap.parse_args()

    OUT.mkdir(exist_ok=True)
    only = {w.strip().lower() for w in args.only.split(",") if w.strip()}
    words = load_words()
    made = 0
    for entry in words:
        word, meaning, sentence = entry[0], entry[1], entry[2]
        key = word.lower()
        if only and key not in only:
            continue
        jobs = [
            (key, word + ".", "-8%"),             # the word, clear and a little slow
            (key + "-meaning", meaning[0].upper() + meaning[1:] + ".", "-5%"),
            (key + "-sentence", sentence, "-5%"),
        ]
        for name, text, rate in jobs:
            await speak(text, OUT / f"{name}.mp3", args.voice, rate)
            made += 1
        print(f"  ✓ {word}")

    manifest = sorted(p.stem for p in OUT.glob("*.mp3"))
    (OUT / "manifest.json").write_text(json.dumps(manifest, indent=0), encoding="utf-8")
    print(f"\nDone: {made} clips made, {len(manifest)} in spellbee/audio/. Upload that folder to GitHub.")


if __name__ == "__main__":
    asyncio.run(main())
