from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(
    title="AI Task Assistant",
    version="1.0.0"
)

# include all API routes
app.include_router(router)

@app.get("/")
def home():
    return {"message": "AI Task Assistant API is running!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
