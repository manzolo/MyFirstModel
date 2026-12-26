#!/usr/bin/env python3
"""Voice, subtitles and final file of the lesson videos.

    python3 video/make.py voice [LESSON...]    speak every line (XTTS) and note how long it lasts
    python3 video/make.py check [LESSON...]    listen back (Whisper) and list the lines that sound wrong
    python3 video/make.py mux TAKES [LESSON...]    put voice on the takes recorded in TAKES/<lesson>/

LESSON is a folder name such as 02-loss; none means every script in video/clips/.
Writes video/<lesson>.mp4 (not in git), .it.vtt, .en.vtt and .chapters.json. The voice
model (XTTS-v2) allows non-commercial use only.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUILD = HERE / "build"
SPEAKER = "Damien Black"

# How to say what the synthesizer reads badly. Only the voice changes, never the subtitles.
SPOKEN = [
    (r"\blearning rate\b", "lerning reit"), (r"\bbackpropagation\b", "bek propaghéscion"),
    (r"\bbias\b", "baias"), (r"\bBias\b", "Baias"), (r"\bPython\b", "Paiton"), (r"\bPyTorch\b", "Pai torch"),
    (r"\bGPT\b", "gi pi ti"), (r"\bChatGPT\b", "ciat gi pi ti"), (r"\bseed\b", "sid"), (r"\bembedding\b", "embeddin"),
    (r"\battention\b", "attenscion"), (r"\btoken\b", "tòken"), (r"\bNumPy\b", "nam pai"), (r"\bGPU\b", "gi pi u"),
    (r"\bCPU\b", "ci pi u"), (r"\bXOR\b", "csor"),
    (r"\bbassa\b", "bàssa"),  # came out "bassà"; chosen by ear among three samples (Manzolo, 2026-12-26)
]


def scripts(names):
    script = ("const [,, ...files] = process.argv; const out = {};"
              "for (const f of files) { const m = await import(f); out[f.split('/').pop().replace('.mjs','')] = m.scenes.map(({id,it,en,label}) => ({id,it,en,label})); }"
              "console.log(JSON.stringify(out));")
    files = [HERE / "clips" / f"{n}.mjs" for n in names] or sorted((HERE / "clips").glob("[0-9]*.mjs"))
    result = subprocess.run(["node", "--input-type=module", "-e", script, "x", *map(str, files)], capture_output=True, text=True)
    if result.returncode:
        sys.exit(result.stderr)
    return json.loads(result.stdout)


def spoken(text):
    for pattern, sound in SPOKEN:
        text = re.sub(pattern, sound, text)
    text = re.sub(r"[«»]", "", text)
    return text.rstrip(".,; ")


def seconds(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                                capture_output=True, text=True, check=True).stdout)


def voice(names):
    jobs = []
    for name, scenes in scripts(names).items():
        folder = BUILD / name
        folder.mkdir(parents=True, exist_ok=True)
        said = folder / "said.json"
        before = json.loads(said.read_text()) if said.exists() else {}
        now = {}
        for scene in scenes:
            text, wav = spoken(scene["it"]), folder / f"{scene['id']}.wav"
            now[scene["id"]] = text
            if len(text) > 210:
                sys.exit(f"{name}/{scene['id']}: {len(text)} characters, XTTS garbles lines over 210")
            if before.get(scene["id"]) != text:
                wav.unlink(missing_ok=True)
            if not wav.exists():
                jobs.append({"text": text, "out": str(wav), "lang": "it", "speaker": SPEAKER})
        said.write_text(json.dumps(now, ensure_ascii=False, indent=1))
    if jobs:
        BUILD.mkdir(exist_ok=True)
        (BUILD / "jobs.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1))
        print(f"{len(jobs)} lines to speak", flush=True)
        subprocess.run(["mbot", "tts", "--jobs", str(BUILD / "jobs.json")], check=True, stdout=subprocess.DEVNULL)
    for name, scenes in scripts(names).items():
        lengths = {s["id"]: round(seconds(BUILD / name / f"{s['id']}.wav"), 3) for s in scenes}
        (BUILD / name / "durations.json").write_text(json.dumps(lengths, indent=1))
        print(f"{name}: {len(lengths)} lines, {sum(lengths.values()) + 0.45 * len(lengths):.0f} s")


def check(names):
    jobs = [{"file": str(BUILD / n / f"{s['id']}.wav"), "expect": s["it"]} for n, scenes in scripts(names).items() for s in scenes]
    (BUILD / "listen.json").write_text(json.dumps(jobs, ensure_ascii=False, indent=1))
    subprocess.run(["mbot", "whisper", "--jobs", str(BUILD / "listen.json"), "--lang", "it"])


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02}.{ms % 1000:03}"


def mux(takes, names):
    for name, scenes in scripts(names).items():
        take = Path(takes) / name
        starts = {c["id"]: float(c["start"]) for c in json.loads((take / "cues.json").read_text())["cues"]}
        raw = take / "raw.mkv"
        lines, free = [], 0.0
        for scene in scenes:
            wav = BUILD / name / f"{scene['id']}.wav"
            start = max(starts[scene["id"]] + 0.1, free)
            length = seconds(wav)
            if start > starts[scene["id"]] + 0.6:
                print(f"  {name}/{scene['id']}: voice {start - starts[scene['id']]:.1f} s late")
            lines.append((start, start + length, scene, wav))
            free = start + length + 0.15
        end = lines[-1][1] + 1.2
        for lang in ("it", "en"):
            body = "\n".join(f"{stamp(a)} --> {stamp(b)}\n{s[lang]}\n" for a, b, s, _ in lines)
            (HERE / f"{name}.{lang}.vtt").write_text(f"WEBVTT\n\n{body}")
        chapters = [{"label": s["label"], "t": round(a, 1)} for a, _, s, _ in lines if s.get("label")]
        (HERE / f"{name}.chapters.json").write_text(json.dumps(chapters, ensure_ascii=False, indent=1) + "\n")

        cmd = ["ffmpeg", "-v", "error", "-y", "-i", str(raw)]
        for *_, wav in lines:
            cmd += ["-i", str(wav)]
        parts = "".join(f"[{k}:a]aresample=48000,adelay={round(a * 1000)}:all=1[a{k}];" for k, (a, *_) in enumerate(lines, 1))
        mix = "".join(f"[a{k}]" for k in range(1, len(lines) + 1))
        cmd += ["-filter_complex", f"{parts}{mix}amix=inputs={len(lines)}:normalize=0,apad[o];[0:v]fps=25,tpad=stop_mode=clone:stop_duration=5[v]",
                "-map", "[v]", "-map", "[o]", "-t", f"{end:.3f}", "-c:v", "h264_nvenc", "-preset", "p6", "-cq", "27",
                "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", str(HERE / f"{name}.mp4")]
        subprocess.run(cmd, check=True)
        size = (HERE / f"{name}.mp4").stat().st_size / 1e6
        print(f"{name}: {end:.0f} s, {len(chapters)} chapters, {size:.1f} MB")


def main():
    args = sys.argv[1:]
    if not args or args[0] not in ("voice", "check", "mux") or (args[0] == "mux" and len(args) < 2):
        sys.exit(__doc__)
    if args[0] == "mux":
        mux(args[1], args[2:])
    else:
        {"voice": voice, "check": check}[args[0]](args[1:])


if __name__ == "__main__":
    main()
