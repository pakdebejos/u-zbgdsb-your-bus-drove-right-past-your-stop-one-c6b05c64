# The bus speaks for itself in this entry
# One sentence only, with the excuse in its own voice
# A wing mirror detail carries the joke here
# The program writes exactly that sentence and nothing else
import os

LINE = 'I saw you waving in my wing mirror as I rolled past your stop, but you looked so cheerful I assumed you were waving goodbye to someone luckier.'
assert 1 <= len(LINE) <= 280
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
