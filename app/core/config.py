from pydantic_settings import BaseSettings

class Settings(BaseSettings):
  APP_ENV: str = 'dev'
  API_TITLE: str = 'Game Library API'
  API_VERSION: str = '0.1.0'
  
  class config:
    env_file = '.env'
    
settings = Settings()
