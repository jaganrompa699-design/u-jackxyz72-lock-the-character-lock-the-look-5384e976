#!/usr/bin/env python3
"""Write the Lock the Character, Lock the Look formula to entry.txt."""
import os

TEXT = """LOCK THE LOOK
1 REF: sheet front/side/back+6 expr.+4 poses. Anchors e.g. Milo,9,round face,amber eyes,black bob+red clip,teal hoodie#0E7C86,mustard shorts,sneakers,4-head proportions. Paste unchanged every prompt.
2 SHOT 5s/24fps:"[anchors],[action+expression],[place],[wide/med/close],[camera move],[soft key-left light],flat2D storybook" Neg:"new face/hair/outfit,extra fingers,morph,text,watermark,blur"
3 LOCK:seed4217;ref/IP-Adapter.8;LoRA.7 if supported;same wardrobe/props/palette/background plates;last frame N=first N+1;match-cut transition,match eyeline/direction.
4 SOUND:dialogue first,ONE voice profile(same clone/pitch/140wpm/room-tone);lip-sync visemes to vowels,blink on pauses;ambience-28dB,music-12dB under speech,SFX on action frame;master-14LUFS.
5 QC:reject face/clip/colour drift;deflicker+denoise,2x upscale,interpolate if choppy;export1920x1080 H.264 CRF16 AAC320k.
FIX drift:ref.9,less motion|hands:close-up/hide|voice:re-render same profile|flicker:lower CFG,lock seed."""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

if __name__ == "__main__":
    main()
