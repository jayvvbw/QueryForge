from .preprocessing import tokenize
from .inverted_index import Invertedindex
from .ranking import tf_idf

def search(index, query):
    words = tokenize(query)
    return tf_idf(index,words)

if __name__=="__main__":
    index = Invertedindex()
    index.add(1," AB BV CD")
    index.add(3,"Flask is flasking")
    print(search(index,"AB"))