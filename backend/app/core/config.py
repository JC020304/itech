from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "Insurance Claim AI Assistant"
    API_V1_STR: str = "/api/v1"
    # Minimax Key will be provided later, setting a placeholder or env var
    MINIMAX_API_KEY: str = "sk-api-mgha1RQQj5p10ooPcduIlIppKQAvPYdwUbVd63xU2ZmMk-e01ktjUav01gQ4oME2rozccaDzQN1sUOSzWIxy4kNgSMbxXXMqTBEdeuTFr2kuq2uRtyXWwqg"
    MINIMAX_GROUP_ID: str = "2001182264431481708"
    
    # Storage
    UPLOAD_DIR: str = "storage/uploads"
    VECTOR_DB_DIR: str = "storage/vectordb"

    class Config:
        env_file = ".env"

settings = Settings()
