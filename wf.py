import re, sys
from collections import Counter

STOP = set("the a an and or of to in is it that for on with as at by be this".split())

def words(text):
    return re.findall(r"[a-z']+", text.lower())

def top(text, n=10, skip_stop=True):
    c = Counter(w for w in words(text) if not (skip_stop and w in STOP))
    return c.most_common(n)

if __name__ == "__main__":
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    with open(sys.argv[1], encoding="utf-8") as f:
        for w, k in top(f.read(), n):
            print(f"{k:5} {w}")
