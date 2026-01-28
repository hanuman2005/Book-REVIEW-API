from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    DATABASE_URL: str  # Required field - must exist in .env
    JWT_SECRET_KEY: str  # Required field - must exist in .env
    JWT_ALGORITHM: str 
    
    model_config = SettingsConfigDict(
        env_file=".env",    # Look for .env file
        extra="ignore"      # Ignore extra variables in .env
    )  

Config = Settings()  # Instantiate to read .env and populate DATABASE_URL