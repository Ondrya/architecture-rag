import sys
from pathlib import Path

# Добавляем папку app в PYTHONPATH
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from calendar import c
import os
import time
from engine import get_engine
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader

from config import config


def chunk_docs():
    print("=== Splitting documents into chunks ===")
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=config.chunk_size, chunk_overlap=config.chunk_overlap
    )

    all_docs = []
    for fn in sorted(os.listdir(config.processed_docs_dir)):
        path = os.path.join(config.processed_docs_dir, fn)

        docs = splitter.split_documents(TextLoader(path, encoding="utf-8").load())
        for i, doc in enumerate(docs):
            doc.metadata["source"] = fn
            doc.metadata["chunk"] = i
        all_docs.extend(docs)

    print(f"Всего чанков: {len(all_docs)}")
    return all_docs

def build_and_save_embeddings(chunks):
    print("=== Loading embedding model ===")
    db = get_engine()

    for i in range(0, len(chunks), config.batch_size):
        batch = chunks[i : i + config.batch_size]
        print(f"Добавляем чанки {i}–{i + len(batch)} из {len(chunks)}...")
        db.add_documents(batch)

    print(f"Индекс сохранён в: {config.index_dir}")


def main():
    os.makedirs(config.index_dir, exist_ok=True)
    now = time.time()
    chunks = chunk_docs()
    build_and_save_embeddings(chunks)
    elapsed = time.time() - now
    print(f"Сборка индекса завершена за {elapsed:.2f} секунд")


if __name__ == "__main__":
    main()