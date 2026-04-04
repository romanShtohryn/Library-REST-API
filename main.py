from fastapi import FastAPI
from api import books

app = FastAPI(title="Library API")

app.include_router(books.router)