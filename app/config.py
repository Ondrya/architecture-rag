from pydantic_settings import BaseSettings


class Config(BaseSettings):
    docs_dir: str = "knowledge_base"
    raw_docs_dir: str = "knowledge_base/raw"
    processed_docs_dir: str = "knowledge_base/processed"
    
config = Config()