from fastapi import FastAPI
from app.core.config import settings
from app.api.routes import games

app = FastAPI(
  title=settings.API_TITLE,
  version=settings.API_VERSION,
  docs_url='/docs',
  redoc_url=None
)

app.include_router(games.router)

@app.get('/health')
def health() -> dict:
  return {'status': 'ok', 'env': settings.APP_ENV}
