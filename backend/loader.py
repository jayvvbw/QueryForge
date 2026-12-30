import csv
import sys
from .database import connection

def load(path):
    with open(path,encoding="utf-8-sig",newline="") as f:
        docs = [(r["title"], r["content"]) for r in csv.DictReader(f)]

        connect = connection()
        cursor = connect.cursor()
        cursor.executemany(
            "INSERT IGNORE INTO documents (title, content) VALUES (%s,%s)", docs
        )
        connect.commit()
        print(f"Added {cursor.rowcount} of {len(docs)} documents")
        cursor.close()
        connect.close()

if __name__ == "__main__":
    load(sys.argv[1])