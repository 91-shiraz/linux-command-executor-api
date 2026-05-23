from fastapi import FastAPI
from routes.system_routes import router

app = FastAPI(
    title="Linux Command Executor API",
    description="Execute Predefined Linux System Commands",
    version="1.0.0",
)

app.include_router(router)


@app.get("/")
def root():
    return {"message": "Welcome to the Linux Command Executor API!!"}


@app.get("/health")
def health_check():
    return {"status": "healthy!!"}
