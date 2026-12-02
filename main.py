# Entry program for the Where the GPS Finally Gives Up bounty: writes
# the line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
import os

TEXT = 'Recalculating... recalculating... You know what? You live here now. I have updated your home address to this roundabout. Good luck in there.'

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT), "chars")
