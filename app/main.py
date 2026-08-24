from fastapi import FastAPI

from app.database.database import Base, engine
from app.models.user import User

from app.router.user import router as user_router
from app.router.auth.register import router as register_router
from app.router.auth.login import router as login_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="DevConnect Authentication API"
)

app.include_router(register_router)
app.include_router(login_router)
app.include_router(user_router)


@app.get("/")
def home():
    return {
        "msg": "API chạy bình thường"
    }