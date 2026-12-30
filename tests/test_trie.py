from search_engine.trie import Trie

def test_auto_complete():
    trie = Trie()
    trie.insert("python")
    trie.insert("programming")
    assert trie.auto_complete("p") == ["programming", "python"]
    assert trie.auto_complete("z") == []