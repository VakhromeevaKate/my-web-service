from fastapi import FastAPI

app = FastAPI(
    title="Task API",
    description="API для работы с задачами, написанное с FastAPI",
    version="0.1.0"
)

@app.get("/")
def root():
    return {"message": "Hello, Fas API service!!!"}