import random
import timeit
from search_engine.inverted_index import Invertedindex
from search_engine.search import search
from .brute_force import brute_force

random.seed(1)
vocab=[f"w{n}" for n in range(5000)]
docs = {i: " ".join(random.choices(vocab, k=50)) for i in range(10000)}

index = Invertedindex()
for i, text in docs.items():
    index.add(i, text)

query = "w1 w2"
a = search(index, query)
b = brute_force(docs, query)
print(len(a), a[:3])
print(len(b), b[:3])
slow = timeit.timeit(lambda: brute_force(docs, query), number=20) / 20
fast = timeit.timeit(lambda: search(index, query), number=20) / 20

print(f"Brute force {slow * 1000:.3f} ms")
print(f"Indexed: {fast * 1000:.3f} ms")
print(f"Speedup: {slow/fast:.0f}x")