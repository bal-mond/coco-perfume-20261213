# Candidates judged vs criteria (on-subject > clear steps > true notes >
# ordinary/no long maceration > distinct inspired-by idea):
# A) ml-only formula, 4-week maceration: precise but fails beginner/afternoon
#    and no-long-maceration; lab feel.
# B) drops in alcohol, all 9 notes grouped top/heart/base, 48h rest,
#    FCF bergamot + patch test, lychee added last as the bridge: clear,
#    true, ordinary, distinct. WINNER, tightened in revision.
# C) solid perfume in wax: easy, but citrus top is muted and spray
#    character of the original is lost.
import os

TEXT = (
    "Citrus-Rose Patchouli (inspired-by, not Chanel) - one 30ml spray.\n"
    "Need: 27ml perfumer's alcohol (or 190-proof vodka), 30ml glass spray "
    "bottle, dropper.\n"
    "Drops - Top: bergamot FCF 12, Sicilian orange 10. Heart: May rose 8, "
    "jasmine 7, lychee fragrance oil 4. Base: patchouli 6, vetiver 3, "
    "vanilla 4, white musk fragrance oil 6. (60 drops, about 3ml.)\n"
    "1) Alcohol into bottle. 2) Base drops in, swirl 10 seconds. "
    "3) Rose and jasmine. 4) Orange and bergamot, lychee last - the twist: "
    "its juicy lift bridges citrus into rose. 5) Cap, shake 30 seconds, "
    "rest 48 hours dark, shake daily; wear day 3.\n"
    "Safety: patch-test inner elbow first, flammable, no sun on sprayed "
    "skin (citrus), stop if irritated."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
