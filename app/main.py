from fastapi import FastAPI

app = FastAPI(
    title="Academic System API",
    description="API for managing students, teachers, subjects and academic performance.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Academic System API is running 🚀"}