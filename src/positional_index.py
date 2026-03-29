from preprocessing import preprocess
import json

tokens_per_doc = preprocess()

def create_positional_index():
    positional_index = {}

    for doc_id, tokens in tokens_per_doc.items():
        for position, token in tokens:
            
            if token not in positional_index:
                positional_index[token] = {}
            
            if str(doc_id) not in positional_index[token]:
                positional_index[token][str(doc_id)] = []
            
            positional_index[token][str(doc_id)].append(position)

    # sort positions
    for token in positional_index:
        for doc_id in positional_index[token]:
            positional_index[token][doc_id] = sorted(positional_index[token][doc_id])
        
        # sort doc_ids numerically
        positional_index[token] = dict(
            sorted(positional_index[token].items(), key=lambda x: int(x[0]))
        )

    # sort tokens alphabetically
    positional_index = dict(sorted(positional_index.items()))

    with open("positional_index.json", "w", encoding="utf-8") as f:
        json.dump(positional_index, f, indent=4)

    return positional_index


if __name__ == "__main__":
    create_positional_index()