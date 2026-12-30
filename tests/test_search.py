from search_engine.inverted_index import Invertedindex
from search_engine.search import search

def test_bestmatch():
    index = Invertedindex()
    index.add(1, "Python is a programming language")
    index.add(2, "Flask is a Python web framework")
    assert search(index, "python web")[0][0] == 2

def test_unknown():
    assert search(Invertedindex(),"java") == []