from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware  # New import
from routes import router

app = FastAPI(
    title="Auth Backend API",
    description="Simple signup, login, and password reset with PostgreSQL and bcrypt",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (for dev; restrict to her frontend URL in prod, e.g., ["http://192.168.1.101:3000"])
    allow_credentials=True,
    allow_methods=["*"],  # Allow all methods (GET, POST, etc.)
    allow_headers=["*"],  # Allow all headers
)

app.include_router(router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Auth API. Use /docs for Swagger UI."}