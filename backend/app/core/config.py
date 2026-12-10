"""Configuration lue dans les variables d'environnement (voir .env.example)."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    database_url: str = "postgresql+psycopg://claireau:claireau@localhost:5432/claireau"
    cors_origin: str = "http://localhost:5173"

    # Authentification des comptes « alertes » (EAU-030)
    jwt_secret: str = "change-me-in-dev"

    # true : données factices du seed ; false : vraies API publiques
    use_mock_data: bool = True
    hubeau_base_url: str = "https://hubeau.eaufrance.fr/api"
    vigieau_base_url: str = "https://api.vigieau.gouv.fr"
    geo_api_url: str = "https://geo.api.gouv.fr"


settings = Settings()
