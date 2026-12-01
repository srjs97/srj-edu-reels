"""Render a voice-over maths reel: python3 -m maths.voice_make <slug> <voice.wav> <out.mp4>
Voice is the main track; code-made music + soft sfx (maths/sound.py) sit under it, ducked by the voice."""
import importlib, os, subprocess, sys, tempfile
from maths import engine, sound


def main():
    slug, voice, out = sys.argv[1:4]
    topic = importlib.import_module(f"maths.topics.{slug}")
    with tempfile.TemporaryDirectory() as td:
        silent, bed = os.path.join(td, "v.mp4"), os.path.join(td, "bed.wav")
        sound.mix(topic.DURATION, topic.sfx(), topic.WOW_AT, topic.MUSIC_SEED, bed)
        engine.render(topic, silent)
        fc = ("[1:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:%.2f,asplit=2[v][sc];"
              "[2:a]aresample=48000,volume=0.55[bg];"
              "[bg][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[duck];"
              "[v][duck]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]") % topic.DURATION
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", voice, "-i", bed,
                        "-filter_complex", fc, "-map", "0:v", "-map", "[a]",
                        "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-maxrate", "3000k", "-bufsize", "6000k",
                        "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
                        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", "-t", str(topic.DURATION),
                        out], check=True)
    print("wrote", out)


if __name__ == "__main__":
    main()
