# main.py

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.engine import get_engine_instance, refresh_index
from api.routes import api_router

app = FastAPI()

# Add CORS middleware to allow all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount the API router
app.include_router(api_router)

# Initialize the RAG engine
@app.on_event("startup")
async def startup_event():
    try:
        engine = get_engine_instance()
        await refresh_index(engine)
    except Exception as e:
        app.logger.error(f"Failed to initialize RAG engine: {e}")
        raise

# Main function to run the app
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=5000)