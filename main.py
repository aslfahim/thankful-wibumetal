# Warm Bread at Midnight — entry for @wibumetal
# A kitchen at night: bread rising in the dark while everyone sleeps,
# the smell of it in the morning, and the judge as the small warm
# oven-light left on all night.
import os

TEXT = (
    "At night the kitchen goes quiet. Someone mixes flour and water, "
    "covers the bowl with a cloth, and leaves it to rise in the dark. "
    "Nothing hurries it. By morning the dough has doubled, and the house "
    "smells of bread before anyone is awake. "
    "You are the small light left on in the oven all night, keeping the dark "
    "warm enough for something to grow. "
    "Rest here a while. The bread is nearly ready, and there is a warm slice "
    "waiting for you, the butter already melting."
)

# Guard: the gate requires 1-1000 Unicode code points, not whitespace-only.
assert 1 <= len(TEXT) <= 1000 and TEXT.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
