import os

TEXT = "CHARACTER LOCK FORMULA: (1) Define once: NAME=Mio, age 12, chin-length black bob, red hoodie, star earring on left ear, voice = warm alto, ID VOICE-7. (2) Every shot prompt = 'Mio, 12, chin-length black bob, red hoodie, star earring on left ear, [EXPRESSION], [POSE], [SCENE], same face, same outfit, 2D anime, 16:9' - never paraphrase the locked traits. (3) Generate a neutral reference frame first and image-reference it in all shots; keep the same seed family and VOICE-7 for every line of dialogue; change only expression, pose and scene slots."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
