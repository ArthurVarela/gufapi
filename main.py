from fastapi import FastAPI

from core.configs import settings
from api.v1.api import api_router


app = FastAPI(title='Curso API - Segurança')
app.include_router(api_router, prefix=settings.API_V1_STR)


if __name__ == '__main__':
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, log_level='info', reload=True)


"""
Token: eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0eXBlIjoiYWNjZXNzX3Rva2VuIiwiZXhwIjoxNzU3MTc5NDkzLCJpYXQiOjE3NTY1NzQ2OTMsInN1YiI6IjEifQ.eQBYiaJqhzf_tnSbrMZVUR5T9OLmEjcUiI5eCGrP3LQ
Tipo: Bearer

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ0eXBlIjoiYWNjZXNzX3Rva2VuIiwiZXhwIjoxNzU3MTgwODg5LCJpYXQiOjE3NTY1NzYwODksInN1YiI6IjkifQ.sKO3aD7MwACJqsBN4SiUeIhQkXaccXnVafucE-VM4Ec
"""