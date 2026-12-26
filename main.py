"""Write the one-sentence entry: the small lie told every morning.

The lie is postponed by its own terms. The email waits for the first
sip of coffee, so the sips stay tiny and the coffee goes cold first.
The condition is never quite met, which is exactly the point.
"""

import os

# The entry is exactly one sentence; keep its wording unchanged.
LINE = (
    "I tell myself I'll open the scary email after the first sip of coffee, "
    "then I spend the whole mug taking sips so small the coffee goes cold "
    "before I have to."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
