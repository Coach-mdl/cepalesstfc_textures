"""Regenerate the turnip field guide overrides from a TerraFirmaCraft checkout.

Usage: python3 tools/regen_guide.py <path to TerraFirmaCraft> <path to cepalesstfc>

Patchouli does not merge entries, so each override is a whole-file copy of TFC's entry with
the visible onion text replaced. Re-run this whenever TFC changes these entries, otherwise the
pack will overwrite TFC's newer text.
"""
import os
import sys

TFC, PACK = sys.argv[1], sys.argv[2]
BOOK = f"{TFC}/src/main/resources/assets/tfc/patchouli_books/field_guide/en_us/entries"
OUT_B = f"{PACK}/src/assets/tfc/patchouli_books/field_guide/en_us/entries"


def override(rel, subs):
    src = open(f"{BOOK}/{rel}", encoding="utf-8").read()
    for old, new, n in subs:
        assert src.count(old) == n, (rel, old, src.count(old))
        src = src.replace(old, new)
    # Only invisible ids/anchors/config keys may still mention onions
    for line in src.splitlines():
        if "onion" in line.lower():
            assert any(k in line for k in ('"tfc:', '"anchor"', 'cfg:climate.onion')), line
    os.makedirs(os.path.dirname(f"{OUT_B}/{rel}"), exist_ok=True)
    open(f"{OUT_B}/{rel}", "w", encoding="utf-8").write(src)


override("food/crops.json", [
    ('Onions are a single block crop. Onion seeds can be planted on farmland and will produce $(thing)Onions$() and $(thing)Onion Seeds$() as a product.',
     'Turnips are a single block crop. Turnip seeds can be planted on farmland and will produce $(thing)Turnips$() and $(thing)Turnip Seeds$() as a product.', 1),
    ('"title": "Onions"', '"title": "Turnips"', 1),
])
override("the_world/wild_crops.json", [
    ('"text": "Onion"', '"text": "Turnip"', 1),
])
print("ok")
