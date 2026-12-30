class Node:
    def __init__(self):
        self.children = {}
        self.is_end = False

class Trie:
    def __init__(self):
        self.root = Node()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = Node()
            node = node.children[ch]
        node.is_end = True

    def auto_complete(self, prefix, limit=5):
        node = self.root
        for ch in prefix.lower():
            if ch not in node.children:
                return[]
            node = node.children[ch]

        results = []
        def collect(node, word):
            if len(results)>=limit:
                return
            if node.is_end:
                results.append(word)
            for ch in sorted(node.children):
                collect(node.children[ch],word + ch)
        collect(node, prefix.lower())
        return results