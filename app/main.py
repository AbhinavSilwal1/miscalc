from fastapi import FastAPI

app = FastAPI(
    title="MisCalc",
    description="A real-time calculus misconception tracker.",
    version="0.1.0",
)


@app.get("/")
def root():
    return {"message": "Welcome to MisCalc!"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
