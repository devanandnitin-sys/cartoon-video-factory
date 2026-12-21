from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_env: str = "development"
    app_secret_key: str = "change-me"
    database_url: str = "sqlite:///./cartoon_factory.db"
    demo_mode: bool = True
    max_monthly_budget_inr: int = 15000
    max_concurrent_jobs: int = 1
    llm_provider: str = "demo"
    llm_api_key: str = ""
    llm_model: str = ""
    video_provider: str = "demo"
    video_api_key: str = ""
    video_model: str = ""
    storage_endpoint_url: str = ""
    storage_bucket: str = ""
    storage_access_key_id: str = ""
    storage_secret_access_key: str = ""
    storage_region: str = "auto"
    youtube_publishing_enabled: bool = False

settings = Settings()
