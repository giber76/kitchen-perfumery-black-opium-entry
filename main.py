import os

ENTRY = """Kitchen Black Opium-inspired perfume (original, public notes only) - 30.0g batch
Use skin-safe cosmetic fragrance oils; obey each supplier's max skin rate.
Top: pear 0.4g, pink pepper 0.2g
Heart: jasmine 0.6g, orange blossom 0.5g
Base: black coffee 1.0g, vanilla 0.9g, cedar 0.5g, patchouli 0.4g
Perfumer's alcohol 25.5g. Oils total 4.5g (15%); batch total 30.0g.
1. Put a clean 50ml glass spray bottle on a 0.1g scale; tare it.
2. Add base, then heart, then top oils, checking each weight. Coffee+vanilla lead; florals soften; pear/pink pepper lift.
3. Add alcohol slowly, cap, swirl 1 minute until clear. Never add water.
4. Label/date. Macerate 3 weeks cool and dark; shake gently daily in week 1, then every few days. Rest 2 days; test on a paper strip before skin. If harsh, cure 1 more week.
Safety: patch-test inside elbow 24h; do not wear if it stings, reddens or itches. Avoid eyes/broken skin; flammable, do not ingest, keep from children/heat."""


def main():
    # Gate: 1-1000 chars. Oils 0.4+0.2+0.6+0.5+1.0+0.9+0.5+0.4 = 4.5g; +25.5g alcohol = 30.0g.
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
