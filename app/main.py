from fastapi import FastAPI
from app.api.routes import router
from app.containers import Container

app = FastAPI()
container = Container()
app.container = container
app.include_router(router)