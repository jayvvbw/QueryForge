import math

def tf_idf(index,words):
    scores = {}
    total = len(index.doc_length)

    for word in words:
        docs = index.lookup(word)
        if not docs:
            continue
        idf = math.log((total+1)/(len(docs)+1)) + 1

        for doc_id, count in docs.items():
            tf = count / index.doc_length[doc_id]
            scores[doc_id] = scores.get(doc_id, 0) + tf * idf

    return sorted(scores.items(), key=lambda x: x[1], reverse = True)