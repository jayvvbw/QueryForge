# QueryForge

A local search engine built with Python, Flask and MySQL

# Features
- Inverted index with TF-IDF ranking
- Auto complete using a trie
- LRU Cache for repeated searches
- Contains benchmark for speed testing
- Test dataset - sample performance timings:
- Brute force 170.050 ms
- Indexed: 0.065 ms
- Speedup: 2624x
