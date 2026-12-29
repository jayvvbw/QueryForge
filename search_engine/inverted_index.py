from .preprocessing import tokenize

class Invertedindex:
    def __init__(self):
        self.index = {}
        self.doc_length = {}

    def add(self,doc_id,text):
        tokens = tokenize(text)
        self.doc_length[doc_id] = len(tokens)
        for word in tokens:
            if word not in self.index:
                self.index[word] = {}
            if doc_id not in self.index[word]:
                self.index[word][doc_id] = 0
            self.index[word][doc_id] += 1

    def lookup(self, word):
        return self.index.get(word.lower(),{})