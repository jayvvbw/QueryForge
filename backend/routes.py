from flask import Blueprint, jsonify, request
from search_engine.inverted_index import Invertedindex
from search_engine.search import search
from .database import connection
from search_engine.trie import Trie
from search_engine.cache import LRUCache

bp = Blueprint("api",__name__)

def build_index():
    connect = connection()
    cursor = connect.cursor(dictionary=True)
    cursor.execute("SELECT id, title, content FROM documents")
    docs = {row["id"]: row for row in cursor.fetchall()}
    cursor.close()
    connect.close()

    index = Invertedindex()
    for doc_id, doc in docs.items():
        index.add(doc_id, doc["title"] + " " + doc["content"])
    return index, docs

index, docs = build_index()
trie = Trie()
for word in index.index:
    trie.insert(word)

@bp.get("/auto_complete")
def auto_complete_route():
    prefix = request.args.get("q","")
    return jsonify(trie.auto_complete(prefix) if prefix else [])

cache = LRUCache()

@bp.get("/search")
def search_route():
    query = request.args.get("q","").lower().strip()
    results = cache.get(query)
    if results is None:
        results = [
            {"id": doc_id, "title": docs[doc_id]["title"], "score": score}
            for doc_id, score in search(index, query)
        ]
        cache.put(query,results)

    return jsonify(results)