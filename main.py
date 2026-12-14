"""The Product Photo Prompt Formula.

Gate: entry.txt 1-780 chars. Judge: reusable fill-in template plus one
filled example; locks lighting, background, angle, lens and style as
slots; new product drops in with one or two word swaps; paste-ready.
"""

import os

LIMIT = 780

CANDIDATES = [
    "Take a nice photo of [product] with good lighting on a clean background.",
    (
        "FORMULA: Studio e-commerce photo of [PRODUCT, material, colour], "
        "centred on [BACKGROUND: seamless matte colour], [LIGHTING: softbox "
        "key left + fill right, soft shadow], [ANGLE: 45-degree three-quarter], "
        "[LENS: 85mm, f/8, sharp front-to-back], [STYLE: clean catalogue, true "
        "colour, no props], negative: no text, hands, watermark, distortion. "
        "EXAMPLE: Studio e-commerce photo of a speckled stoneware mug, matte "
        "cream, centred on seamless warm-grey, softbox key left + fill right, "
        "soft shadow, 45-degree three-quarter, 85mm f/8, clean catalogue, true "
        "colour, no props, negative: no text, hands, watermark, distortion."
    ),
    "Prompt: [product] on white, bright light, professional, high quality, 8k.",
    "Photograph [product] like a luxury ad: dramatic light, dark backdrop, cinematic mood.",
    "Use [product], [colour] background, daylight window, phone camera, lifestyle style, add props.",
]

# Every photographic decision locked as a slot, plus a filled example.
SLOTS = ["[product", "[background", "[lighting", "[angle", "[lens", "[style", "negative:"]
EXAMPLE = ["example:", "stoneware mug", "85mm", "f/8", "softbox"]
BAD = ["8k", "nice photo"]


def score(text):
    low = text.lower()
    points = 0
    points += 6 * sum(w in low for w in SLOTS)
    points += 4 * sum(w in low for w in EXAMPLE)
    points -= 10 * sum(w in low for w in BAD)
    if len(text) + 1 > LIMIT:
        points -= 1000
    return points


def main():
    for cand in CANDIDATES:
        print(f"{score(cand):4d}  {len(cand) + 1:3d} chars  {cand[:80]}")
    best = max(CANDIDATES, key=score)
    assert "\n" not in best, "gate: one text block"
    assert all(s in best.lower() for s in SLOTS), "gate: all slots locked"
    assert 1 <= len(best) + 1 <= LIMIT, f"gate: {len(best)} chars over {LIMIT}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(best + "\n")
    print("WINNER:", best)


if __name__ == "__main__":
    main()
