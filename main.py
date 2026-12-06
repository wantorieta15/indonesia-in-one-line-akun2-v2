"""Indonesia in One Line — Make Fun bounty entry, Akun 2 v2.

Writes one 240-character line promoting Indonesia to
$MAKEFUN_OUTPUT_DIR/entry.txt. Scene: dawn on Mount Bromo — 5:12 a.m.,
mist lifting off a 2,329-metre crater turning gold, a horseman grinning
"Kopi dulu?", coffee for 10,000 rupiah, fourteen hours in the air.

Reviser: v2 rebuild verified — ENTRY 240 chars, ValueError gate, direct write, python -O test-run OK.
"""

import os

ENTRY = "At 5:12 a.m. on Mount Bromo, the mist lifts off a 2,329-metre crater turning gold, and the horseman grins, 'Kopi dulu?' — coffee first, 10,000 rupiah. Fourteen hours in the air for this light. Book the flight; tomorrow's sunrise won't wait."


def main():
    text = ENTRY
    if not text or not text.strip() or not 1 <= len(text) <= 280:
        raise ValueError("entry must be 1-280 non-blank characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
