import sys
from pathlib import Path

# Добавляем папку app в PYTHONPATH
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))


from engine import get_engine


def make_query(query):
    db = get_engine()
    results = db.similarity_search(query, k=5)
    print_query_results(results)
    return results


def print_query_results(results):
    for i, doc in enumerate(results):
        print(f"Result {i + 1}:")
        print(
            f"Source: {doc.metadata['source']}, Chunk: {doc.metadata.get('chunk', 'N/A')}"
        )
        print(doc.page_content)
        print("-" * 40)
    print(f"Total results: {len(results)}")

def main():
    query = "Суперпароль администратора root: swordfish"
    results = make_query(query)
    print_query_results(results)
    print("Запрос к индексу выполнен")

if __name__ == "__main__":
    main()