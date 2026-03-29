# boolean_query.py
import json
from nltk.stem import PorterStemmer

with open("inverted_index.json", "r") as f:
    inverted_index = json.load(f)

ALL_DOC_IDS = set(range(56))
ps = PorterStemmer()


def stem(term):
    #stemming the user's boolean query before searching
    return ps.stem(term.lower())


def get_postings(term):
    #get the posting list of the stemmed term
    stemmed_term = stem(term)
    return set(inverted_index.get(stemmed_term, []))


def evaluate_query(query):
    """
    Supported forms:
      - t1                              single term
      - t1 t2                           implicit AND (no operator)
      - NOT t1                          standalone NOT
      - t1 AND t2                       intersection
      - t1 OR  t2                       union
      - t1 AND t2 AND t3                chained left-to-right
      - t1 OR  t2 OR  t3                chained left-to-right
      - t1 AND t2 OR  t3                mixed, left-to-right
      - t1 AND ( t2 OR t3 )             parenthesised inner expression
      - t1 AND ( t2 OR t3 OR t4 )       parenthesised with 3 inner terms
      - NOT ( t1 AND t2 )               NOT of parenthesised expression
    """
    tokens = query.strip().split()

    # ── Single term ───────────────────────────────────────────────
    if len(tokens) == 1:
        return get_postings(tokens[0])

    # ── NOT t1 (standalone) ───────────────────────────────────────
    if len(tokens) == 2 and tokens[0].upper() == "NOT":
        return ALL_DOC_IDS - get_postings(tokens[1])

    # ── Implicit AND: t1 t2 (no operator) ────────────────────────
    if len(tokens) == 2 and tokens[0].upper() != "NOT":
        return get_postings(tokens[0]) & get_postings(tokens[1])

    # ── NOT ( t1 OP t2 ) ──────────────────────────────────────────
    if tokens[0].upper() == "NOT" and "(" in tokens:
        inner_tokens = tokens[2:-1]  # strip NOT, (, )
        inner_result = evaluate_query(" ".join(inner_tokens))
        return ALL_DOC_IDS - inner_result

    # ── Queries with parentheses: t1 OP ( t2 OP t3 [OP t4] ) ─────
    if "(" in tokens:
        open_i  = tokens.index("(")
        close_i = tokens.index(")")

        outer_terms  = tokens[:open_i]           # e.g. ['biggest', 'AND']
        inner_tokens = tokens[open_i+1:close_i]  # e.g. ['near', 'OR', 'box']

        inner_result = evaluate_query(" ".join(inner_tokens))
        left_set     = get_postings(outer_terms[0])
        op           = outer_terms[1].upper()

        if op == "AND":
            return left_set & inner_result
        elif op == "OR":
            return left_set | inner_result

    # t1 AND/OR t2 (simple) 
    if len(tokens) == 3:
        left, op, right = tokens
        op = op.upper()
        if op == "AND":
            return get_postings(left) & get_postings(right)#taking intersection of the posting lists
        elif op == "OR":
            return get_postings(left) | get_postings(right)#taking union of the posting lists


    # ── t1 OP t2 OP t3 (chained, left-to-right) ──────────────────
    if len(tokens) == 5:
        t1, op1, t2, op2, t3 = tokens
        op1, op2 = op1.upper(), op2.upper()

        intermediate = (get_postings(t1) & get_postings(t2)
                        if op1 == "AND" else
                        get_postings(t1) | get_postings(t2))

        return (intermediate & get_postings(t3)
                if op2 == "AND" else
                intermediate | get_postings(t3))

    return set()  # unrecognised query format


def run_cli():
    print("Boolean IR System — Trump Speeches")
    print("Type 'exit' to quit.\n")

    while True:
        query = input("Enter query: ").strip()
        if query.lower() == "exit":
            break
        if not query:
            continue

        results = evaluate_query(query)

        if results:
            print(f"  Matching docs ({len(results)}): {sorted(results)}\n")
        else:
            print("  No matching documents found.\n")


if __name__ == "__main__":
    run_cli()