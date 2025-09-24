from fastapi import FastAPI

app = FastAPI(
  title='Games Library API',
  version='0.1.0',
  docs_url='/docs',
  redoc_url=None
)

@app.get('/health')
def health() -> dict:
  return {'status': 'ok'}