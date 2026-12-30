"""P1 stays the default for existing generation commands. Add --p2 for slim."""
from pathlib import Path
import sys

slim = '--p2' in sys.argv
if slim:
    import p2 as d
else:
    import p1 as d
rev = 'P2' if slim else 'P1'
root = Path(__file__).resolve().parents[1]
out = root/'build'/'p2' if slim else root/'build'
out.mkdir(exist_ok=True, parents=True)
