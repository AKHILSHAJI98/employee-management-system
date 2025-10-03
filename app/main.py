from fastapi import FastAPI, status
from router import router
from database import engine, Base

# create tables
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)

