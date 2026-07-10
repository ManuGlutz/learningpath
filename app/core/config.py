from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    # extra="ignore": .env enthält auch Variablen, die nur Docker Compose braucht
    # (z.B. POSTGRES_*) — die App liest daraus nur ihre eigenen Settings.
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_env: str = "development"
    database_url: str
    # Reserviert für künftige Session-/CSRF-/JWT-Signierung, sobald ein auf diesem
    # Template basierendes Projekt Authentifizierung einführt. Aktuell ungenutzt,
    # aber Teil der Basis-Architektur.
    secret_key: str


# pydantic-settings befüllt die Pflichtfelder zur Laufzeit aus Env/.env — pyright kennt
# diesen Mechanismus nicht und meldet sie als fehlende Konstruktor-Argumente.
settings = Settings()  # type: ignore[call-arg]
