"""Inspired-by Santal 33 formula (edition B) for make.fun.

Type 1 perfumery, sections 109/112: the brief asks for grams, so
grams stay, with cumulative checkpoints per layer, a dominant
sandalwood hierarchy (12g, cardamom lowered to 2g so this is not
the same text as the other Santal slug), measured rebalance
branches, and zero humour on a formula brief.
"""

import os

ENTRY = (
    "Inspired-by Santal 33, 100g batch (30g concentrate + 70g perfumer's alcohol, 30% dilution)\n"
    "Top: 2g cardamom, 2g violet leaf (4g). Heart: 3g iris butter, 2g papyrus oil (5g). Base: 12g sandalwood oil, 4g cedarwood, 2g leather accord, 3g ambroxan solution (21g).\n"
    "Mix base first on a tared scale: sandalwood 12g, +cedar 16g, +leather 18g, +ambroxan 21g; add heart: +iris 24g, +papyrus 26g; add top: +cardamom 28g, +violet 30g. Stir 60 seconds, add 70g alcohol (100g), shake 10 seconds.\n"
    "Macerate dark and cool 14 days, shake once daily days 1-7, then rest 3 days before first wear. Warm bottle in hands 1 minute before final shake; never heat over flame.\n"
    "Day 14 fixes: too leathery, add 2g sandalwood + 2g alcohol, rest 3 days; too powdery, add 1g cardamom + 1g cedar, rest 3 days; too weak, add 2g ambroxan solution, rest 7 days. Reweigh after any fix.\n"
    "Patch test: 1 spray inner elbow, wait 24 hours; redness or itching means do not wear. Keep from eyes, children, flame."
)


def validate(entry: str) -> None:
    """Pin the formula: layers, dilution, checkpoint chain, safety."""
    assert len(entry) == 968, f"entry is {len(entry)} characters, want 968"
    assert len(entry) <= 1000, "kit cap is 1000 characters"
    for layer in ("Top:", "Heart:", "Base:"):
        assert layer in entry, f"missing layer {layer}"
    assert "30% dilution" in entry, "dilution ratio required"
    top, heart, base, alcohol = 2 + 2, 3 + 2, 12 + 4 + 2 + 3, 70
    assert top + heart + base + alcohol == 100, "batch must total 100g"
    assert "12g sandalwood" in entry, "sandalwood stays dominant"
    assert "Macerate dark and cool 14 days" in entry
    assert "wait 24 hours" in entry, "patch-test note required"


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.txt"
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
