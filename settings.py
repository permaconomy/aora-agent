
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    fireworks_api_key: str = ""
    fireworks_base_url: str = "https://api.fireworks.ai/inference/v1"
    allowed_models: str = ""
    environment: str = "development"
    supabase_url: str = ""
    supabase_service_key: str = ""

    @property
    def model_list(self) -> List[str]:
        if not self.allowed_models:
            return []
        return [m.strip() for m in self.allowed_models.split(",") if m.strip()]

    model_config = {"env_prefix": ""}


settings = Settings()

