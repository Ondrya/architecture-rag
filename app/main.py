import os
from config import config
from scripts import data_loading, data_changing

from fastapi import FastAPI
import uvicorn

app = FastAPI()

def init_app():
    if not os.path.exists(config.raw_docs_dir):
        data_loading.main()
    if not os.path.exists(config.processed_docs_dir):
        data_changing.main()


def main():
    print("=== Первичная инициализация (база знаний + замена) ===")
    init_app()
    print("=== Инициализация закончена ===")
    

    #uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()