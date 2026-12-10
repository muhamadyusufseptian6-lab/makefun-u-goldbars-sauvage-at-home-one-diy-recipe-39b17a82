"""Sauvage at Home: One DIY Recipe (make.fun).

Writes one short DIY recipe that recreates the Dior Sauvage scent at home
from its public notes to /output/entry.txt via MAKEFUN_OUTPUT_DIR.

Standard library only. Deterministic: the same bytes on every run.
"""

import os

ENTRY = (
    "Sauvage at Home \u2014 20 ml EDP, 15%\n"
    "\n"
    "Concentrate, 60 drops (~3 ml): Calabrian bergamot 18, lavender 12, "
    "ambroxan 10, vanilla absolute 10, Sichuan pepper 6, star anise 4. "
    "Drip into a 30 ml amber glass bottle in that order: bright bergamot "
    "first, peppered lavender heart next, ambroxan-vanilla base last.\n"
    "\n"
    "Macerate 21 days: cap, swirl, rest in a dark cupboard at room "
    "temperature, swirling every 3 days until the scent turns round and warm.\n"
    "\n"
    "Dilute: add 17 ml perfumer's alcohol (190 proof) for a 15% EDP. "
    "Rest 48 hours, chill 24 hours, filter through coffee paper into a "
    "spray bottle.\n"
    "\n"
    "Safety: patch-test 1 diluted drop on your inner forearm, wait 24 "
    "hours. Alcohol is flammable: no flame, mix by an open window. "
    "Bergamot is phototoxic, keep sprayed skin out of sun 12 hours. "
    "Store upright, dark and cool."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
