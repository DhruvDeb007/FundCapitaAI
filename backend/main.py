from fastapi import FastAPI

app = FastAPI(title="FundCapitaAI API")


@app.get("/")
def root():
    return {
        "message": "Welcome to FundCapitaAI Backend 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "ok"
    }