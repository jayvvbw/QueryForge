import math
from search_engine.preprocessing import tokenize

def brute_force(docs, query):
    scores = {}
    tokens = {i: tokenize(t) for i, t in docs.items()}
    for word in tokenize(query):
        matches = {i: t.count(word) for i, t in tokens.items() if word in t}
        if not matches:
            continue
        idf = math.log(len(docs)+1)/(len(matches) + 1) + 1
        for i, count in matches.items():
            tf = count / len(tokens[i])
            scores[i] =scores.get(i, 0) + count / len(tokens[i]) * idf
    return sorted(scores.items(), key=lambda x: x[1], reverse=True)