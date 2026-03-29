import os
import re
from nltk.stem import PorterStemmer

documents = {}
tokens_per_doc = {}

def documents_loading():
    #saving the document ids along with its content 
    doc_id = 0
    speeches_dir = os.path.join(os.path.dirname(__file__), "..", "speeches")
    for file in sorted(os.listdir(speeches_dir), key=lambda x: int(re.search(r'\d+', x).group())):#prevent lexiographic sorting
        file_path = os.path.join(speeches_dir, file)
        with open(file_path, "r", encoding="utf-8") as f:
            documents[doc_id] = f.read()
            doc_id += 1
    

def stop_words_removal(tokens, stopwords):
    filtered_tokens = []
    for token in tokens:
        if token not in stopwords:
            filtered_tokens.append(token)
    return filtered_tokens
    
def tokenization():
    #storing all the stopwords in a set
    stopwords = set()
    stopwords_path = os.path.join(os.path.dirname(__file__), "..", "stopwords", "stopwords.txt")
    with open(stopwords_path, "r") as f:
        for word in f:
            stopwords.add(word.strip())
            
    ps = PorterStemmer()  
    
    for doc_id, speech in documents.items():
        speech = speech.lower().replace("'", "")
        tokens = re.findall(r'\b[a-z]+\b', speech)  # handling case folding and punctuations
        
        # enumerate befoer stop-word removal to preserve real word positions
        tokens_with_positions = []
        for position, token in enumerate(tokens):
            if token not in stopwords:
                stemmed = ps.stem(token)
                tokens_with_positions.append((position, stemmed))
        
        tokens_per_doc[doc_id] = tokens_with_positions  # list of (position, stemmed_token) tuples
    
def preprocess():
    documents_loading()
    tokenization()
    return tokens_per_doc
