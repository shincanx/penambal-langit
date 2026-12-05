#!/usr/bin/env python3
"""Write the short-story entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

One complete short story (783 characters, Bahasa Indonesia):
Pak Wiryo, a roofer who patches village roofs every night, finds a crack
in the sky itself leaking starlight — and patches it with the last piece
of his late wife's batik cloth. The patch becomes a new star. Deterministic:
the same bytes every run.
"""

import os
import sys

ENTRY = (
    "Pak Wiryo tukang tambal atap. Setiap malam ia memanjat genting desa, "
    "menambal bocor yang tak terlihat siang hari. Suatu malam, di atas atap "
    "rumahnya sendiri, ia mendongak dan melihatnya: langit retak. Cahaya "
    "bintang menetes seperti air hujan, jatuh ke genting, menggenang di "
    "talang. Ia merogoh tasnya dan mengeluarkan potongan kain batik terakhir "
    "milik istrinya yang sudah tiada. Dengan tangan gemetar ia menempelkan "
    "kain itu ke retakan \u2014 tetesan cahaya berhenti, dan kain itu menyala "
    "lembut seperti lentera. Pagi harinya, anak-anak desa menunjuk ke langit "
    "sambil berteriak: di sana ada tambalan baru, berbentuk bunga batik, "
    "bersinar lebih terang dari bintang mana pun. Sejak malam itu Pak Wiryo "
    "berhenti memanjat. Langit sudah utuh \u2014 dan istrinya akhirnya punya "
    "tempat untuk pulang."
)


def main():
    if not ENTRY.strip() or len(ENTRY) > 1000:
        print("entry violates the 1-1000 character limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
