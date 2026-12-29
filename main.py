


from fastapi import FastAPI
from pydantic import BaseModel
# from controller.auth_controller import register, login
from controller import auth_controller


app = FastAPI(title="Fast API")
app.include_router(
    auth_controller.router,
    prefix="/api/v1/register",
    tags=["Register"]
)
# app.include_router(auth_controller.router, prefix="/api/v1/register", tage=['router'])
# app.include_router(auth_controller.register, prefix="/api/v1/register", tage=['register'])
# app.include_router(auth_controller.login, prefix="/api/v1/login", tags=["Login"])



