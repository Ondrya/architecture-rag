import os
from config import config
from scripts import data_loading, data_changing, create_index, request_index, top_secret
from api.ask import ask_router

from fastapi import FastAPI
import uvicorn

app = FastAPI()
app.include_router(ask_router)


def init_app():
    print("=== Первичная инициализация ===")
    if not os.path.exists(config.raw_docs_dir):
        print("- скачивание базы знаний")
        data_loading.main()
    if not os.path.exists(config.processed_docs_dir):
        print("- замена ключевых данных")
        data_changing.main()
    if not os.path.exists(config.index_dir):
        print("- индексация")
        create_index.main()

    print("=== Ввод инъекции ===")
    top_secret.main()
    print("=== Инициализация закончена ===")


def main():
    init_app()
    request_index.main()
    
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()