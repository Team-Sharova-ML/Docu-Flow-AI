class Settings:
    OLLAMA_URL: str = "http://localhost:11434/api/generate"
    OLLAMA_MODEL: str = "llama3"
    LLM_TIMEOUT: float = 60.0

settings = Settings()