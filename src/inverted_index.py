import json
import os
from preprocessing import preprocess

tokens_per_doc = preprocess()

def create_inverted_index():
    inverted_index = {}
    for doc_id, tokens in tokens_per_doc.items():
        for token in tokens:
            if token not in inverted_index:
                inverted_index[token] = set() #make a new set for the token that doesnt exists in the inverted index
            inverted_index[token].add(doc_id)
    
    # Sorting the posting lists of each term        
    for term in inverted_index:
        inverted_index[term] = sorted(inverted_index[term])
    
    sorted_inverted_index = dict(sorted(inverted_index.items()))
    
    # Save to inverted_index.json
    output_path = os.path.join(os.path.dirname(__file__), "inverted_index.json")
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(sorted_inverted_index, f, indent=4)
    
    return sorted_inverted_index

create_inverted_index()