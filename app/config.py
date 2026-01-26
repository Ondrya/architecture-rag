from pydantic_settings import BaseSettings


class Config(BaseSettings):
    docs_dir: str = "knowledge_base"
    raw_docs_dir: str = "knowledge_base/raw"
    processed_docs_dir: str = "knowledge_base/processed"

    chunk_size: int = 500
    chunk_overlap: int = 100
    batch_size: int = 1000

    collection_name: str = "starwars"
    index_dir: str = "indexes/chroma_all_MiniLM"
    embedding_model: str = "intfloat/multilingual-e5-base"

    llm_model: str = "mistral-7b"
    llm_url: str = "http://localhost:11434"
    
config = Config()