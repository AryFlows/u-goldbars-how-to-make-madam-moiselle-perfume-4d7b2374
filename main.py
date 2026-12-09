import os

ENTRY = (
    "18ml perfumer alcohol + 2ml oils: 35% top (bergamot, orange, mandarin, "
    "orange blossom), 40% heart (Turkish rose, jasmine, ylang ylang, mimosa), "
    "25% base (patchouli, white musk, vanilla, vetiver, tonka, opoponax). "
    "Macerate 4 weeks in the dark, shake daily. Patch-test; flammable."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
