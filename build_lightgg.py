"""Turn lightgg-top3.txt into a DIM wishlist (lightgg-popular.txt).

lightgg-top3.txt holds, for each legendary weapon Timmy owns, light.gg's three
most popular trait combos (enhanced and normal versions merged), collected
from each weapon's light.gg page:

    // Weapon Name
    #1 Perk A + Perk B
    <itemHash>&<perkA>,<perkB>      (one line per enhanced/normal variant)

Usage:
    python build_lightgg.py lightgg-top3.txt > lightgg-popular.txt
"""
import sys


def main(path):
    out = [
        "title:Timmy light.gg popular combos",
        "description:light.gg's top 3 community trait combos for weapons Timmy owns. Popularity, not theorycraft.",
        "",
    ]
    weapons = rolls = 0
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if line.startswith("// "):
                if weapons:
                    out.append("")
                out.append(line)
                weapons += 1
            elif line.startswith("#"):
                rank, combo = line.split(" ", 1)
                out.append(f"//notes:light.gg {rank} popular combo: {combo}")
            elif "&" in line:
                item, perks = line.split("&", 1)
                out.append(f"dimwishlist:item={item}&perks={perks}")
                rolls += 1
    sys.stdout.write("\n".join(out) + "\n")
    print(f"{weapons} weapons, {rolls} roll lines", file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1])
