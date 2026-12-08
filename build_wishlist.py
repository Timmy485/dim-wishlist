"""Build a strict DIM wishlist: only rolls the community curators tagged as god rolls.

Usage:
    python build_wishlist.py voltron.txt overrides.txt > strict-godrolls.txt

voltron.txt   : https://raw.githubusercontent.com/48klocs/dim-wish-list-sources/master/voltron.txt
overrides.txt : your own dimwishlist lines (keeps and trash), appended as is. Optional.
"""
import re
import sys

GOD = re.compile(r"(?i)\b(pv[ep]-god\w*|god-pv[ep]|pve-pve-god)\b")


def mode_of(tags: str) -> str:
    t = tags.lower()
    pve, pvp = "pve" in t, "pvp" in t
    return "PvE+PvP" if pve and pvp else "PvE" if pve else "PvP" if pvp else "?"


def blocks(lines):
    """Yield (name_comment, tags, [dimwishlist lines]) groups."""
    name, tags, rolls = "", "", []
    for raw in lines:
        line = raw.rstrip("\n")
        if line.startswith("dimwishlist:"):
            inline = line.split("|tags:", 1)
            if len(inline) == 2:
                tags = tags or inline[1]
            rolls.append(line.split("#", 1)[0])
            continue
        if rolls:
            yield name, tags, rolls
            name, tags, rolls = "", "", []
        if line.startswith("//notes:") and "|tags:" in line:
            tags = line.split("|tags:", 1)[1]
        elif line.startswith("// ") and not name:
            name = line[3:].strip()
        elif not line.strip():
            name, tags = "", ""
    if rolls:
        yield name, tags, rolls


def main(src, overrides=None):
    with open(src, encoding="utf-8") as f:
        src_lines = f.readlines()
    out = [
        "title:Timmy strict god rolls (PvE + PvP)",
        "description:Only rolls community curators tagged as god rolls, from voltron, plus personal overrides.",
        "",
    ]
    seen, kept = set(), 0
    for name, tags, rolls in blocks(src_lines):
        if not GOD.search(tags or ""):
            continue
        new = [r for r in rolls if r not in seen]
        if not new:
            continue
        seen.update(new)
        kept += len(new)
        out.append(f"// {name}")
        out.append(f"//notes:{mode_of(tags)} god roll")
        out.extend(new)
        out.append("")
    if overrides:
        with open(overrides, encoding="utf-8") as f:
            out.append("// ---- personal overrides ----")
            out.extend(l.rstrip("\n") for l in f)
    sys.stdout.write("\n".join(out) + "\n")
    print(f"kept {kept} god roll lines", file=sys.stderr)


if __name__ == "__main__":
    main(*sys.argv[1:3])
