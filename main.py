"""One line in the voice of the Moon, reviewing Earth after four billion years."""

import os

LINE = "I pulled your oceans for four billion years. You repaid me with a flag, a golf ball, and fifty years of silence."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
