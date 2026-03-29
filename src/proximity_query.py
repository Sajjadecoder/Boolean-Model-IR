# proximity_query.py

import json
import os
from nltk.stem import PorterStemmer

BASE = os.path.dirname(__file__)

with open(os.path.join(BASE, "positional_index.json"), "r") as f:
    positional_index = json.load(f)

ps = PorterStemmer()


def stem(term):
    return ps.stem(term.lower())


def proximity_query(term1, term2, k):
    """
    Returns list of doc IDs where term1 and term2 occur within k distance
    """

    term1 = stem(term1)
    term2 = stem(term2)

    if term1 not in positional_index or term2 not in positional_index:
        return []

    results = []

    docs1 = set(positional_index[term1].keys())
    docs2 = set(positional_index[term2].keys())
    common_docs = docs1 & docs2

    for doc_id in common_docs:
        pos1 = positional_index[term1][doc_id]
        pos2 = positional_index[term2][doc_id]

        i, j = 0, 0

        # ✅ optimized two-pointer (O(n+m) instead of n*m)
        while i < len(pos1) and j < len(pos2):
            if abs(pos1[i] - pos2[j]) <= k:
                results.append(int(doc_id))
                break

            if pos1[i] < pos2[j]:
                i += 1
            else:
                j += 1

    return sorted(results)


# ── optional CLI (SAFE) ─────────────────────────────
def run_cli():
    print("Format: t1 t2 /k | type 'exit' to quit\n")

    while True:
        q = input("Enter Proximity Query: ").strip()
        if q.lower() == "exit":
            break
        
        parts = q.split()
        if len(parts) != 3 or not parts[2].startswith("/") or not parts[2][1:].isdigit():
            print("Invalid format. Use: t1 t2 /k\n")
            continue

        t1, t2 = parts[0], parts[1]
        k = int(parts[2][1:])

        results = proximity_query(t1, t2, k)
        print(f"Docs: {results}\n")


if __name__ == "__main__":
    run_cli()